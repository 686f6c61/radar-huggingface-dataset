# ebowwa/ardy

## Resumen

ARDY (Autoregressive Diffusion with Hybrid Representation for Interactive Human Motion Generation) es un modelo de generación de movimiento humano interactivo desarrollado por NVIDIA Labs. Combina difusión autorregresiva con una representación híbrida para producir secuencias de movimiento esquelético condicionadas por texto en tiempo real, admitiendo además restricciones cinemáticas de largo horizonte como trayectorias de raíz, keyframes de cuerpo completo y posiciones o rotaciones de articulaciones dispersas.

Este repositorio de Hugging Face, publicado por el usuario `ebowwa`, no contiene el modelo original de NVIDIA sino una colección de artefactos derivados: los dos checkpoints de movimiento liberados por NVIDIA (denoiser, tokenizador FSQ de movimiento, configuración y estadísticas de normalización), el codificador de texto LLM2Vec basado en Meta-Llama-3-8B-Instruct, varios pilotos de sustitución del codificador de texto, exportaciones del denoiser a ncnn para despliegue en edge y evidencia de calibración de cuantización int8 en ONNX Runtime.

El interés actual del repositorio reside en su utilidad práctica para despliegue: documenta un estudio comparativo de encoders de texto alternativos que reduce el consumo de memoria del encoder en torno a un factor 12 manteniendo la calidad del gate de movimiento, y aporta exports a ncnn y evidencia de cuantización que facilitan llevar el denoiser a GPUs de consumo y dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión autorregresiva con representación híbrida (denoiser + tokenizador FSQ de movimiento) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de generación de 52 frames a 25 fps en G1; 40 frames a 20 fps en Core) |
| Tipos de cuantizacion | int8, int8 weight-only e int4 weight-only en el encoder (aplicada en carga); evidencia de calibración int8 en ONNX Runtime para el denoiser |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model Agreement para los modelos de movimiento; Meta Llama 3 Community License para los artefactos del encoder |
| Formato de pesos | safetensors (denoiser, tokenizador y encoder); exportaciones pnnx/ncnn del denoiser; ONNX para la evidencia de cuantización |

## Arquitectura y entrenamiento

ARDY es un modelo de difusión autorregresiva para generación de movimiento humano. El pipeline se compone de un denoiser que opera en un espacio latente de movimiento discretizado mediante un tokenizador FSQ (Finite Scalar Quantization) de 128 niveles, y de un condicionamiento textual de 4.096 dimensiones. La configuración del checkpoint G1 indica 10 pasos base de difusión y classifier-free guidance separada. El horizonte de generación es de 52 frames a 25 fps para el esqueleto Unitree G1 de 34 articulaciones, y de 40 frames a 20 fps para el esqueleto "core" de 27 articulaciones.

El checkpoint G1 fue entrenado sobre el dataset Bones Rigplay 1. El repositorio no documenta el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO. Como innovación técnica destacable, ARDY admite prompting de texto en línea y restricciones cinemáticas flexibles de largo horizonte (rutas de raíz, waypoints, keyframes de cuerpo completo y posiciones o rotaciones dispersas de articulaciones) con capacidad de respuesta en tiempo real.

El condicionamiento textual por defecto se realiza mediante un encoder LLM2Vec construido sobre Meta-Llama-3-8B-Instruct. El repositorio incluye además pilotos que sustituyen este encoder por alternativas más pequeñas (Qwen3-Embedding-0.6B, EmbeddingGemma y el tower de texto de Mistral Multimodal Embed 1B) con adaptadores ridge afines que proyectan sus embeddings a las 4.096 dimensiones esperadas por el checkpoint G1, sin fine-tuning ni del encoder ni del checkpoint.

## Capacidades

- Generación de movimiento humano esquelético condicionado por texto, con prompts en línea durante la generación.
- Restricciones cinemáticas de largo horizonte: trayectorias de raíz y waypoints, keyframes de cuerpo completo, y posiciones o rotaciones de articulaciones dispersas.
- Generación autorregresiva con horizonte configurable (52 frames a 25 fps en G1; 40 frames a 20 fps en Core).
- Respuesta en tiempo real, orientada a interacción.
- Condicionamiento textual mediante LLM2Vec (Llama 3 8B) o encoders alternativos con adaptador ridge (Qwen3-Embedding-0.6B, EmbeddingGemma, Mistral Multimodal Embed 1B).
- Exportación del denoiser a ncnn (vía pnnx) para experimentos de despliegue en edge y GPU.
- Cuantización del encoder en carga (int8, int8 weight-only, int4 weight-only) y evidencia de calibración int8 en ONNX Runtime para el denoiser.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Control de robots humanoides: el checkpoint G1 opera sobre el esqueleto Unitree G1 de 34 articulaciones a 25 fps, por lo que puede generar trayectorias de movimiento condicionadas por texto y restricciones de raíz directamente utilizables como referencias cinemáticas en control de robots humanoides.
- Animación de personajes en tiempo real: con un horizonte de 52 frames y respuesta en línea, el modelo puede alimentar avatares o personajes virtuales que reaccionan a prompts de texto durante la interacción.
- Prototipado de movimiento para videojuegos: la generación autorregresiva con keyframes de cuerpo completo permite producir clips de locomoción (avanzar, retroceder, estar de pie) sin captura de movimiento dedicada.
- Investigación en generación de movimiento: el repositorio incluye protocolos de evaluación reproducibles (gate de movimiento de nueve prompts por tres semillas, clips de cuatro segundos, STS-B con 1.379 pares) que sirven como banco de pruebas para comparar encoders de texto y esquemas de cuantización.
- Despliegue en dispositivos edge: las exportaciones pnnx a ncnn del denoiser y la evidencia de cuantización int8 en ONNX Runtime permiten evaluar inferencia en hardware con recursos limitados.
- Reducción de huella de memoria en producción: el piloto demuestra que Qwen3-Embedding-0.6B con adaptador ridge reduce el pico de memoria del encoder de 13,99 GiB a 1,13 GiB en una NVIDIA L4, con latencia mediana de 37,8 ms frente a 72,8 ms del encoder por defecto, lo que facilita el despliegue en GPUs de consumo.
- Evaluación de fidelidad de cuantización: las embeddings de referencia en bf16 (`encoder/bf16-reference.npz`) permiten construir gates de fidelidad para validar variantes cuantizadas del encoder antes de desplegarlas.

## Benchmarks y rendimiento

El repositorio publica resultados del piloto de sustitución del encoder de texto para el checkpoint G1. El gate de movimiento evalúa nueve prompts por tres semillas con clips de cuatro segundos, usando el mismo denoiser, schedule de difusión y guidance para todos los encoders; los casos de avance y retroceso exigen un desplazamiento neto de al menos 0,40 m en la dirección solicitada, y el caso de estar de pie permite como máximo 0,20 m de excursión. La similitud de frases se mide con STS-B (1.379 pares de test, embeddings nativos, sin adaptador). Los recursos son mediciones en caliente con batch size uno sobre una NVIDIA L4.

| Encoder de texto | Gate G1 | Retroceso | STS-B Pearson / Spearman | Mediana L4 (ms) | Pico de memoria del encoder (GiB) |
|---|---:|---:|---:|---:|---:|
| Llama 3 8B LLM2Vec (por defecto) | 27/27 | 9/9 | 0,844 / 0,863 | 72,8 | 13,99 |
| Qwen3-Embedding-0.6B + adaptador | 26/27 | 8/9 | 0,843 / 0,846 | 37,8 | 1,13 |
| EmbeddingGemma (solo texto) + adaptador | 24/27 | 6/9 | 0,789 / 0,820 | 49,4 | 0,53 |
| Mistral Multimodal Embed 1B (tower de texto) + adaptador | 18/27 | 0/9 | 0,607 / 0,636 | 12,6 | 1,48 |

Conclusión del piloto: Qwen3-Embedding-0.6B con su adaptador (`adapters/qwen-g1-adapter.npz`) es la alternativa opt-in recomendada, a un clip del valor por defecto en el gate de movimiento e igual en STS-B, con aproximadamente 1/12 de la memoria del encoder y la mitad de la latencia de codificación. EmbeddingGemma consume menos memoria; Mistral es el más rápido pero falló todos los casos de retroceso.

No se han publicado resultados de benchmarks de generación de movimiento frente a otros modelos en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas comparativas de FID u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repositorio indica que el encoder de texto por defecto (Llama 3 8B LLM2Vec) alcanza un pico de 13,99 GiB en una NVIDIA L4 con batch size uno; la alternativa Qwen3-Embedding-0.6B con adaptador reduce el pico a 1,13 GiB. El tamaño del repo es de 22,3 GB, dominado por los pesos del encoder y los checkpoints de movimiento.
- GPU recomendadas: NVIDIA L4 es la GPU empleada en las mediciones del piloto. No se documentan recomendaciones específicas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado en la información disponible. Con el encoder alternativo Qwen3-Embedding-0.6B (1,13 GiB de pico) el cuello de botella se desplaza al denoiser, cuyo requisito de VRAM no se documenta.
- Opciones de despliegue: exports a ncnn (vía pnnx) del denoiser para edge y GPU; evidencia de cuantización int8 en ONNX Runtime; cuantización del encoder en carga (int8, int8 weight-only, int4 weight-only). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: para el encoder de texto, mediana de 72,8 ms con Llama 3 8B LLM2Vec, 37,8 ms con Qwen3-Embedding-0.6B, 49,4 ms con EmbeddingGemma y 12,6 ms con Mistral Multimodal Embed 1B, todas sobre NVIDIA L4 con batch size uno. No se documenta latencia del denoiser.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARDY-G1-RP-25FPS-Horizon52 (este repo) | No disponible | Horizonte de 52 frames a 25 fps, 34 articulaciones | Gate G1 27/27 con encoder por defecto | NVIDIA Open Model Agreement | Hugging Face (repo `ebowwa/ardy`) y upstream NVIDIA |
| ARDY-Core-RP-20FPS-Horizon40 (este repo) | No disponible | Horizonte de 40 frames a 20 fps, 27 articulaciones | No disponible | NVIDIA Open Model Agreement | Hugging Face (repo `ebowwa/ardy`) y upstream NVIDIA |
| Otros modelos de generación de movimiento | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la información proporcionada. La única comparativa interna disponible es la de encoders de texto del piloto, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni tasas de alucinación en la información disponible.
- Limitaciones de idioma: el repositorio no declara idiomas soportados; el condicionamiento textual depende del encoder (Llama 3 8B o alternativas) y no se especifica cobertura multilingüe.
- Restricciones de licencia: los modelos de movimiento están sujetos a la NVIDIA Open Model Agreement, y los artefactos del encoder a la Meta Llama 3 Community License, dos licencias separadas que deben cumplirse de forma independiente. La licencia "other" del repo refleja esta combinación.
- El repositorio es una colección de artefactos derivados publicada por un tercero (`ebowwa`), no el repositorio oficial de NVIDIA; los checkpoints y model cards provienen de NVIDIA y se incluyen sin cambios, pero los pilotos, exports y evidencia de cuantización son trabajo del autor del repo.
- Los adaptadores del piloto (`encoder-pilot/`) no implican fine-tuning ni del encoder ni del checkpoint G1; su generalización fuera del protocolo de evaluación documentado (nueve prompts, tres semillas, clips de cuatro segundos) no está verificada.
- Los dos adaptadores de LLM2Vec (`llm2vec-llama3-mntp-merged` y `llm2vec-llama3-mntp-supervised`) tienen el mismo tamaño pero son archivos distintos (SHA-256 y orden de módulos LoRA diferentes); no deben intercambiarse.
- El piloto de Mistral Multimodal Embed 1B falló todos los casos de retroceso (0/9), por lo que no es adecuado como encoder de texto para este checkpoint.
- La cuantización del encoder se aplica en tiempo de carga en el código del loader; no existen archivos de pesos cuantizados separados, lo que condiciona el pipeline de despliegue.
- No se documentan requisitos de VRAM del denoiser ni latencia de generación de movimiento, datos críticos para planificar producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ebowwa/ardy
- Página del proyecto ARDY (NVIDIA): https://research.nvidia.com/labs/sil/projects/ardy/
- Código upstream de ARDY (NVIDIA): https://github.com/nv-tlabs/ardy
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
