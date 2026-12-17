# jello-diffusion/jello-pixelumm

## Resumen

JELLO for PixelUMM es un checkpoint de ajuste fino publicado por jello-diffusion sobre el modelo base nvidia/PixelUMM (variante S8-F22-R05), un Diffusion Transformer (DiT) que opera directamente en espacio de píxeles con acondicionamiento de texto Qwen3-8B. El checkpoint aplica JELLO (*Jointly Evolving Loops via Lamarckian Optimization*), un método que alinea el DiT preentrenado con recompensas de preferencia humana mediante la evolución conjunta de calendarios de bucles (loops) por paso y por bloque, adaptadores ligeros NoRA y puertas residuales por bucle.

La relevancia del método radica en que la alineación se consigue sin modelo de recompensa, sin búsqueda y sin reranking en inferencia: basta un único pase hacia delante con el calendario aprendido y los pesos adaptados. El modelo se entrenó únicamente con imágenes de 256×256 y se evalúa de forma zero-shot a 512×512 en texto-a-imagen y a 96 fotogramas (176×320, 24 fps) en texto-a-vídeo.

El repositorio ocupa 2,1 GB y contiene los estados aprendidos (`learned_states/`), no los pesos completos del backbone, que deben descargarse por separado desde nvidia/PixelUMM. La licencia es la NVIDIA One-Way Noncommercial License, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) en espacio de píxeles, unificado con Qwen3-NaViT; 36 bloques del decodificador gen-expert |
| Parametros totales | no disponible (el repo de 2,1 GB contiene solo los estados aprendidos; el backbone nvidia/PixelUMM se distribuye aparte) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de difusión texto-a-imagen/vídeo) |
| Tipos de cuantizacion | no disponible; el checkpoint se publica y ejecuta en BF16 |
| Idiomas soportados | no disponible (acondicionamiento textual mediante Qwen3-8B) |
| Licencia | NVIDIA One-Way Noncommercial License |
| Formato de pesos | estados aprendidos en el repo (`learned_states/`, `schedule.json`, `state.json`); backbone nvidia/PixelUMM en formato PyTorch |

## Arquitectura y entrenamiento

El backbone es nvidia/PixelUMM en su configuración S8-F22-R05 (commit `b621a914`), un DiT que genera en espacio de píxeles con un experto de comprensión unificado basado en Qwen3-8B para el acondicionamiento textual y Qwen3-NaViT como columna vertebral visual. El muestreo usa 28 pasos de denoising con DPM-Solver++ 2M, CFG de 3,5 en texto-a-imagen y 6,0 en texto-a-vídeo, con time shift de 3,0 y 10,0 respectivamente.

Sobre ese backbone, JELLO aprende un calendario de bucles específico por paso y por bloque, adaptadores NoRA sobre las proyecciones del gen-expert (rango externo 192, rango interno 4 con 48 dimensiones internas) y puertas residuales por bucle que se heredan entre generaciones del proceso evolutivo. El resultado son 1124 llamadas a bloque por muestra y rama CFG, frente a las 1008 del base sin bucles, con un coste de 464,0 TMACs a 512 px. El entrenamiento se realizó solo con imágenes de 256×256; la transferencia a 512×512 y a vídeo de 96 fotogramas es zero-shot, sin reentrenamiento. El tensor de adaptadores tiene SHA-256 `3d9e2cdd5447e5034095d466dff79c127acf701a869fc0a5be05e87ecca0eca2`.

## Capacidades

- Generación de texto-a-imagen en espacio de píxeles, entrenado a 256×256 y evaluado zero-shot a 512×512.
- Generación de texto-a-vídeo zero-shot: 96 fotogramas a 176×320 y 24 fps sin reentrenamiento en vídeo.
- Alineación con preferencias humanas (ImageReward, HPSv3, PickScore, DPG) sin modelo de recompensa ni reranking en inferencia.
- Acondicionamiento textual mediante Qwen3-8B, lo que aporta comprensión semántica de prompts complejos.
- Transferencia de resolución zero-shot (256 → 512) y de modalidad zero-shot (imagen → vídeo).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de audio según la información disponible.

## Casos de uso

- Prototipado de generación de imágenes en investigación: el checkpoint permite reproducir los resultados del paper con un único pase hacia delante, usando el CLI o la API `JelloInference` con `device="cuda"`.
- Evaluación de métodos de alineación de DiT: sirve como referencia para comparar JELLO frente al base sin bucles y frente a adaptadores NoRA aislados en métricas como ImageReward o HPSv3.
- Generación de vídeo corto zero-shot: el checkpoint transfiere directamente a clips de 96 fotogramas a 176×320 y 24 fps, útil para prototipos de texto-a-vídeo sin entrenar un modelo específico.
- Estudio de eficiencia computacional en difusión: con 1124 llamadas a bloque y 464,0 TMACs a 512 px, permite analizar el compromiso entre calidad y coste frente a configuraciones con más pasos.
- Generación condicionada por prompts detallados: el acondicionamiento con Qwen3-8B facilita prompts largos y descriptivos, como el ejemplo del castillo de gelatina translúcida.
- Investigación sobre herencia de estados entre generaciones: las puertas residuales por bucle y los adaptadores NoRA permiten estudiar la evolución lamarckiana de calendarios de bucles.
- Base para experimentos de destilación o aceleración: el calendario aprendido (`schedule.json`) y el estado (`state.json`) son artefactos separados que se pueden inspeccionar y modificar.

## Benchmarks y rendimiento

Texto-a-imagen (512×512, transferencia zero-shot de resolución):

| Método | Pasos | Llamadas a bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | GenEval 2 (AM / GM) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (sin bucles, T=28) | 28 | 1008 | 416,1 | 85,16 | 0,554 | 8,21 | 20,81 | 0,759 | 0,686 / 0,228 |
| Base (sin bucles, block-matched) | 32 | 1152 | 475,6 | 85,50 | 0,560 | 8,29 | 20,82 | 0,762 | 0,687 / 0,232 |
| Solo adaptadores (NoRA) | 32 | 1152 | 475,6 | 85,04 | 0,455 | 7,85 | 20,59 | 0,738 | 0,666 / 0,185 |
| JELLO (este checkpoint) | 28 | 1124 | 464,0 | 85,89 | 0,680 | 9,59 | 21,01 | 0,740 | 0,703 / 0,236 |

Texto-a-vídeo (VBench, transferencia zero-shot de modalidad):

| Método | Llamadas a bloque | TMACs | Quality Score ↑ | Semantic Score ↑ | Total Score ↑ |
|---|---:|---:|---:|---:|---:|
| Base (sin bucles, T=32) | 1152 | 2880 | 82,56 | 79,39 | 81,92 |
| JELLO (zero-shot) | 1124 | 2809 | 82,94 | 79,68 | 82,29 |

## Requisitos de hardware

- El checkpoint se ejecuta en BF16 y el backbone nvidia/PixelUMM se descarga aparte; no se publica el tamaño exacto de parámetros del backbone, por lo que la VRAM exacta no está disponible.
- El acondicionamiento textual usa Qwen3-8B, que en BF16 requiere del orden de 16 GB solo para el codificador de texto, además del DiT.
- Se recomienda GPU con al menos 24 GB de VRAM para texto-a-imagen a 512×512; para vídeo de 96 fotogramas a 176×320 el requisito es mayor y no está cuantificado en la información disponible.
- GPU de referencia: A100 o H100 para evaluación a resolución completa y vídeo; RTX 4090 (24 GB) como mínimo práctico para imagen.
- No cabe en GPUs consumer de 8-12 GB sin cuantización, y no se documentan recetas de cuantización.
- Despliegue: el repositorio oficial `jello-code` con el entorno `pixelumm` instalado mediante `uv`; la API `JelloInference.from_checkpoint("pixelumm", device="cuda")` y el script `scripts/infer.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste computacional por muestra es de 464,0 TMACs a 512 px (imagen) y 2809 TMACs (vídeo), con 1124 llamadas a bloque por rama CFG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JELLO for PixelUMM | no disponible (backbone aparte) | no aplica | ImageReward 0,680; HPSv3 9,59; VBench total 82,29 | NVIDIA One-Way Noncommercial | Hugging Face (estados aprendidos) |
| nvidia/PixelUMM (base, T=28) | no disponible | no aplica | ImageReward 0,554; HPSv3 8,21; VBench total 81,92 (T=32) | NVIDIA One-Way Noncommercial | Hugging Face |
| PixelUMM + solo NoRA | no disponible | no aplica | ImageReward 0,455; HPSv3 7,85; GenEval 0,738 | NVIDIA One-Way Noncommercial | no disponible como checkpoint independiente |

No se dispone de comparación con otros modelos de difusión de la misma categoría (por ejemplo, DiT en espacio latente) en la información proporcionada.

## Limitaciones y advertencias

- Licencia NVIDIA One-Way Noncommercial: prohibido el uso comercial de los tensores de PixelUMM y del checkpoint derivado.
- El repositorio no incluye los pesos completos del backbone; es obligatorio descargar nvidia/PixelUMM (rev `b621a914`) y la configuración/tokenizer de Qwen3-8B por separado.
- Entrenado solo a 256×256: el rendimiento a 512×512 y en vídeo es zero-shot y puede degradarse en resoluciones o relaciones de aspecto no evaluadas.
- Riesgo de alucinación visual y de sesgos heredados del backbone y de los datos de preentrenamiento de PixelUMM y Qwen3-8B; no se documentan análisis de sesgo.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del codificador Qwen3-8B y no está evaluado.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento.
- El método JELLO depende de un calendario de bucles aprendido (`schedule.json`) y un estado (`state.json`) específicos; modificar la configuración de pasos o el CFG puede invalidar los beneficios de alineación.
- No se documentan recetas de cuantización ni despliegue en motores de inferencia estándar (vLLM, TGI, llama.cpp), lo que limita su integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jello-diffusion/jello-pixelumm
- Todos los checkpoints JELLO: https://huggingface.co/jello-diffusion
- Modelo base: https://huggingface.co/nvidia/PixelUMM
- Paper (arXiv): https://arxiv.org/abs/2612.09015
- Repositorio GitHub: https://github.com/leo-lj-zhu/jello-code
- Web del proyecto: https://jello-diffusion.github.io/
- Repositorio PixelUMM: https://github.com/nv-tlabs/PixelUMM
- Licencia: https://developer.download.nvidia.com/licenses/NVIDIA-OneWay-Noncommercial-License-22Mar2022.pdf
