# jello-diffusion/jello-pixelumm

## Resumen

JELLO for PixelUMM es un checkpoint de ajuste fino (fine-tuning) sobre el modelo base nvidia/PixelUMM, desarrollado por jello-diffusion. Se trata de un Diffusion Transformer (DiT) que opera directamente en espacio de píxeles, sin autoencoder latente intermedio, y que combina un backbone de generación con un experto de comprensión de texto basado en Qwen3-8B. El modelo resuelve el problema de alinear DiTs preentrenados con preferencias humanas mediante una optimización conjunta de horarios de bucle (loop schedules) por paso y por bloque, junto con adaptadores ligeros NoRA y puertas residuales por bucle.

La innovación principal, denominada JELLO (Jointly Evolving Loops via Lamarckian Optimization), aprende en entrenamiento qué combinación de repeticiones de bloque y pasos de denoising maximiza recompensas de preferencia, de modo que en inferencia no necesita modelo de recompensa, búsqueda ni reranking de muestras: basta un único forward pass con el horario y los pesos adaptados. El checkpoint está entrenado solo con imágenes de 256×256 y se evalúa de forma zero-shot a 512×512 para texto-a-imagen y a 176×320 con 96 fotogramas para texto-a-vídeo.

Es relevante porque demuestra que un ajuste ligero de adaptadores (NoRA con rango externo 192 y rango interno 4) más un horario de bucles aprendido puede superar al modelo base en métricas de preferencia (ImageReward 0.680 frente a 0.554, HPSv3 9.59 frente a 8.21) con un coste computacional comparable (464 TMACs frente a 416 del base). El repositorio ocupa 2,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) en espacio de píxeles con experto de generación y experto de comprensión Qwen3-8B |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento de texto vía Qwen3-8B) |
| Tipos de cuantizacion | BF16 (precisión de referencia); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | state.json y schedule.json (estados aprendidos); pesos base en formato nativo de PixelUMM |
| Bloques del transformer | 36 capas del decodificador del experto de generación |
| Pasos de denoising | 28 (DPM-Solver++ 2M) |
| Llamadas de bloque por muestra | 1124 (por rama CFG) |
| Resolución de entrenamiento | 256×256 |
| Resolución de evaluación | 512×512 (T2I), 176×320 × 96 fotogramas a 24 fps (T2V) |
| Guidance | CFG 3.5 (T2I), CFG 6.0 (T2V); time shift 3.0 (T2I) / 10.0 (T2V) |
| Parametrización del adaptador | NoRA en proyecciones del experto de generación (rango externo 192, rango interno 4 / 48 dim interna) + puertas por bucle |
| SHA-256 del tensor adaptador | 3d9e2cdd5447e5034095d466dff79c127acf701a869fc0a5be05e87ecca0eca2 |

## Arquitectura y entrenamiento

El modelo se construye sobre nvidia/PixelUMM (revisión b621a914, variante S8-F22-R05), un DiT unificado que genera en espacio de píxeles puro en lugar de espacio latente, con 36 capas en el decodificador del experto de generación y condicionamiento de texto mediante Qwen3-8B como experto de comprensión unificado. La generación usa 28 pasos de denoising con DPM-Solver++ 2M y CFG de 3.5 para imagen y 6.0 para vídeo.

El entrenamiento de JELLO consiste en una optimización lamarckiana que evoluciona conjuntamente dos elementos: por un lado, un horario de bucles específico por paso y por bloque (qué bloques se repiten y cuántas veces en cada paso de denoising), y por otro, adaptadores NoRA de bajo rango insertados en las proyecciones del experto de generación, junto con puertas residuales por bucle que se heredan entre generaciones. El resultado es un plan de inferencia que alcanza 1124 llamadas de bloque por muestra frente a las 1008 del base con T=28, es decir, un incremento de coste moderado que se traduce en mejoras sustanciales en métricas de preferencia. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset; el ajuste se realiza solo con imágenes de 256×256.

## Capacidades

- Generación de imágenes texto-a-imagen en espacio de píxeles a 256×256 nativo y 512×512 zero-shot.
- Generación de vídeo texto-a-vídeo zero-shot (176×320, 96 fotogramas, 24 fps) sin reentrenamiento específico de vídeo.
- Alineación con preferencias humanas sin modelo de recompensa en inferencia: un único forward pass con el horario aprendido.
- Control fino del cómputo mediante horarios de bucle por paso y por bloque.
- Condicionamiento de texto mediante Qwen3-8B, con comprensión semántica de prompts complejos.
- Transferencia de resolución y de modalidad zero-shot (de imagen a vídeo).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.

## Casos de uso

- Generación de ilustraciones conceptuales: el modelo produce imágenes a 512×512 zero-shot a partir de descripciones detalladas, adecuado para prototipado rápido de ideas visuales con un solo forward pass.
- Creación de vídeo corto generativo: la transferencia zero-shot a 96 fotogramas permite generar clips de 4 segundos a 24 fps para pruebas de storyboard o animáticas sin entrenamiento adicional.
- Investigación en alineación de modelos generativos: el checkpoint sirve como referencia reproducible de optimización de preferencias sin reward model en inferencia, útil para estudiar horarios de bucle y adaptadores NoRA.
- Evaluación comparativa de DiTs en espacio de píxeles: permite medir el impacto de adaptadores ligeros frente al modelo base en métricas como ImageReward, HPSv3 y PickScore.
- Generación de material gráfico para pruebas de pipelines: con licencia MIT y 2,1 GB de repo, se integra en entornos de CI para validar cadenas de generación de imagen.
- Demostraciones de transferencia de modalidad: útil para mostrar en entornos académicos cómo un modelo entrenado solo con imágenes generaliza a vídeo sin reentrenamiento.
- Prototipado de prompts visuales: la API Python (JelloInference) permite iterar sobre prompts y semillas de forma programática para explorar variaciones controladas.

## Benchmarks y rendimiento

Texto-a-imagen (512×512, transferencia zero-shot de resolución):

| Método | Pasos | Llamadas de bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | GenEval 2 (AM / GM) ↑ |
|---|---|---|---|---|---|---|---|---|---|
| Base (sin bucle, T=28) | 28 | 1008 | 416.1 | 85.16 | 0.554 | 8.21 | 20.81 | 0.759 | 0.686 / 0.228 |
| Base (sin bucle, block-matched) | 32 | 1152 | 475.6 | 85.50 | 0.560 | 8.29 | 20.82 | 0.762 | 0.687 / 0.232 |
| Solo adaptadores (NoRA) | 32 | 1152 | 475.6 | 85.04 | 0.455 | 7.85 | 20.59 | 0.738 | 0.666 / 0.185 |
| JELLO (este checkpoint) | 28 | 1124 | 464.0 | 85.89 | 0.680 | 9.59 | 21.01 | 0.740 | 0.703 / 0.236 |

Texto-a-vídeo (VBench, transferencia zero-shot de modalidad):

| Método | Llamadas de bloque | TMACs | Quality Score ↑ | Semantic Score ↑ | Total Score ↑ |
|---|---|---|---|---|---|
| Base (sin bucle, T=32) | 1152 | 2880 | 82.56 | 79.39 | 81.92 |
| JELLO (zero-shot) | 1124 | 2809 | 82.94 | 79.68 | 82.29 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 2,1 GB y los pesos se usan en BF16, por lo que se requiere una GPU con al menos varios GB de memoria para el backbone completo más el experto de texto Qwen3-8B.
- GPU recomendadas: no disponible en la información proporcionada; por el uso de BF16 y el tamaño del experto de texto, se requiere una GPU de datacenter (A100, H100) o consumer de gama alta con suficiente VRAM.
- ¿Cabe en GPU consumer? No confirmado; el condicionamiento con Qwen3-8B en BF16 sugiere requisitos elevados de memoria.
- Opciones de despliegue: scripts de inferencia propios del repositorio JELLO (scripts/infer.py), API Python JelloInference, y scripts de vídeo (scripts/video_generate.py). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se conoce el coste computacional de 464 TMACs a 512 px con adaptadores fusionados y ambas ramas CFG.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JELLO for PixelUMM | no disponible | 512×512 T2I; 176×320×96f T2V | ImageReward 0.680, HPSv3 9.59 | MIT | Hugging Face (jello-diffusion/jello-pixelumm) |
| PixelUMM base (nvidia) | no disponible | 512×512 T2I | ImageReward 0.554, HPSv3 8.21 | no disponible | Hugging Face (nvidia/PixelUMM) |
| Solo adaptadores NoRA | no disponible | 512×512 T2I | ImageReward 0.455, HPSv3 7.85 | MIT (este checkpoint) | Hugging Face |

No se dispone de datos de otros DiTs comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con imágenes de 256×256; la evaluación a 512×512 y a vídeo es zero-shot y puede degradarse fuera de esas condiciones.
- El ajuste con adaptadores NoRA aislados empeora las métricas frente al base (ImageReward 0.455 frente a 0.554), lo que indica que el beneficio depende del horario de bucle aprendido y no de los adaptadores por sí solos.
- GenEval de JELLO (0.740) es ligeramente inferior al del base con T=28 (0.759), por lo que la alineación de preferencias no implica mejora en todas las métricas de fidelidad prompt-imagen.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de imágenes entrenado con datos no especificados, puede reproducir sesgos presentes en esos datos.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir contenido incoherente con el prompt en escenas complejas.
- Idiomas soportados no documentados; el condicionamiento depende de Qwen3-8B.
- Licencia MIT permite uso comercial, pero el modelo base nvidia/PixelUMM puede tener condiciones propias que deben verificarse.
- El paper, GitHub y sitio web del proyecto figuran como "coming soon", por lo que la reproducibilidad completa del entrenamiento no está disponible.
- Requiere clonar PixelUMM en un commit concreto (e19e91aa) y descargar pesos base y tokenizer de Qwen3-8B por separado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jello-diffusion/jello-pixelumm
- Colección de checkpoints JELLO: https://huggingface.co/JELLO-Loop-DiTs
- Modelo base PixelUMM: https://huggingface.co/nvidia/PixelUMM
- Repositorio PixelUMM en GitHub: https://github.com/nv-tlabs/PixelUMM
- Paper referenciado en tags (arXiv 2408.13296): https://arxiv.org/abs/2408.13296
- Paper de JELLO: no disponible (coming soon)
- GitHub de JELLO: no disponible (coming soon)
- Sitio web del proyecto: no disponible (coming soon)
