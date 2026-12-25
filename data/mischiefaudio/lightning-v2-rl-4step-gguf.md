# mischiefaudio/Lightning-v2-RL-4step-GGUF

## Resumen

Lightning-v2-RL-4step-GGUF es una cuantización en formato GGUF del modelo de edición de imagen y texto-a-imagen Qwen-Image-2.1-Lightning-v2-RL, desarrollado por LightX2V a partir de Qwen-Image-2.1 del equipo Qwen. La conversión a GGUF la ha realizado el usuario mischiefaudio para permitir su ejecución con stable-diffusion.cpp, una implementación en C++ pensada para inferencia local sin necesidad de PyTorch.

El modelo está optimizado para generar y editar imágenes en tan solo 4 pasos de muestreo con CFG 1.0 y un sampler euler, lo que reduce drásticamente el coste computacional frente a los modelos de difusión convencionales que requieren decenas de pasos. La variante RL (reinforcement learning) indica un ajuste fino adicional mediante aprendizaje por refuerzo sobre el modelo base.

Esta versión GGUF cuantiza a Q4_0 las matrices grandes de los 32 bloques transformer, manteniendo el resto de tensores en 16 o 32 bits, lo que reduce el tamaño del repositorio a 4,3 GB frente a los pesos completos de aproximadamente 7.115 millones de parámetros. El modelo se distribuye bajo licencia Qwen Research, restringida a uso no comercial (investigación o evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión con 32 bloques transformer (texto-a-imagen / edición de imagen), acelerado a 4 pasos mediante destilación y RL |
| Parametros totales | 7.115.124.736 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del codificador de texto Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | Q4_0 (matrices grandes de los 32 bloques transformer); resto de tensores en 16 o 32 bits |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen Research License, uso no comercial: solo investigación o evaluación) |
| Formato de pesos | GGUF (archivo `lightning-v2-rl-4step-Q4_0.gguf`, 4.265.138.848 bytes) |

## Arquitectura y entrenamiento

El modelo es un modelo de difusión latente con 32 bloques transformer, heredado de Qwen-Image-2.1 y reconvertido por LightX2V en la variante Lightning-v2-RL de 4 pasos. Los pesos proceden de `diffusion_pytorch_model.safetensors` de lightx2v/Qwen-Image-2.1-Lightning-v2-RL (SHA-256 `4952ed381a112fa4725d4aa679050179482267b7e4c308a067b5ca0ca8915248`) y únicamente se ha realizado la conversión y cuantización a GGUF, sin entrenamiento adicional por parte del remitente.

La cuantización aplica Q4_0 a las matrices grandes de los bloques transformer y deja el resto de tensores en 16 o 32 bits, un esquema que reduce a alrededor del 60 % el tamaño de los pesos originales. El ajuste a 4 pasos se logra mediante destilación y aprendizaje por refuerzo (RL), lo que permite usar un sampler euler con CFG 1.0 y una secuencia concreta de sigmas (`1.0, 0.95418, 0.89508, 0.704534, 0.0`).

Para la edición de imagen, el modelo se apoya en Qwen3-VL-8B-Instruct como codificador de texto e imagen (`Qwen3VL-8B-Instruct-Q4_K_M.gguf` y `mmproj-Qwen3VL-8B-Instruct-F16.gguf`) y en el decodificador `taeqi2_1.safetensors` de madebyollin/taeqi2_1.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) en 4 pasos de difusión.
- Edición de imagen (image-to-image): modificación guiada por instrucciones en lenguaje natural.
- Aceleración a 4 pasos con muestreo euler y CFG 1.0, reduciendo el coste de inferencia.
- Integración multimodal a través del codificador Qwen3-VL-8B-Instruct, que aporta comprensión de imagen y texto.
- Ejecución local en CPU/GPU mediante stable-diffusion.cpp (formato GGUF).
- Razonamiento visual y guiado por prompt complejo: no disponible (no documentado en la información proporcionada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Edición local de imágenes en escritorio: aplicar instrucciones textuales sobre una foto (eliminar objetos, cambiar estilo, retocar fondo) usando stable-diffusion.cpp en la máquina del usuario, aprovechando la cuantización Q4_0 para caber en memoria moderada.
- Prototipado rápido en investigación de difusión: evaluar el comportamiento de Qwen-Image-2.1-Lightning-v2-RL en entornos sin PyTorch ni GPU de gama alta, gracias al formato GGUF y al muestreo de 4 pasos.
- Generación de imágenes a baja latencia: pipelines que requieren ciclos cortos (4 pasos) para producir borradores de imagen o variaciones rápidas en aplicaciones interactivas.
- Aumento de datos sintéticos para entrenamiento: generar variantes de imágenes de forma local para datasets de investigación con licencia de evaluación.
- Integración en flujos de C++ nativos: aplicaciones o herramientas en C/C++ que necesiten generación o edición de imagen embebida sin dependencias de Python.
- Evaluación comparativa de cuantizaciones: comparar la calidad percibida de la variante Q4_0 frente a los pesos originales (safetensors) en tareas de edición de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 4.265.138.848 bytes (≈ 4,3 GB) solo para el modelo de difusión; a ello hay que sumar el codificador Qwen3-VL-8B-Instruct en Q4_K_M (con proyección mmproj en F16 para edición) y el decodificador taeqi2_1.safetensors, por lo que el pico de memoria en inferencia será notablemente superior a 4,3 GB.
- GPU recomendadas: no disponible (no se especifica en la información proporcionada).
- Cabe en GPU de consumo: no disponible de forma explícita; la cuantización Q4_0 sugiere que el modelo de difusión puede cargar en GPUs con 6-8 GB de VRAM o más, pero el codificador de texto de 8 B y el decodificador aumentan el requisito total y no hay cifras confirmadas.
- Opciones de despliegue: stable-diffusion.cpp (destino principal declarado); uso con el codificador `Qwen3VL-8B-Instruct-Q4_K_M.gguf` y `mmproj-Qwen3VL-8B-Instruct-F16.gguf` de Qwen/Qwen3-VL-8B-Instruct-GGUF, y el decodificador `taeqi2_1.safetensors` de madebyollin/taeqi2_1. Otros backends (vLLM, llama.cpp, Ollama, TGI) no están documentados para este modelo.
- Parámetros de muestreo recomendados: `--steps 4 --cfg-scale 1.0 --sampling-method euler --sigmas 1.0,0.95418,0.89508,0.704534,0.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mischiefaudio/Lightning-v2-RL-4step-GGUF | 7.115.124.736 | 4 | GGUF (Q4_0) | Qwen Research (no comercial) | Hub de Hugging Face |
| lightx2v/Qwen-Image-2.1-Lightning-v2-RL | no disponible | 4 | safetensors | Qwen Research (no comercial) | Hub de Hugging Face |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | no disponible | Qwen Research (no comercial) | Hub de Hugging Face |

La principal diferencia entre la variante GGUF y sus modelos fuente es el formato y la cuantización: la GGUF aplica Q4_0 a las matrices grandes de los 32 bloques transformer y mantiene el resto en 16/32 bits, facilitando la ejecución con stable-diffusion.cpp, mientras que los originales son safetensors para PyTorch. No hay datos de rendimiento comparativo publicados en la información disponible.

## Limitaciones y advertencias

- Licencia Qwen Research: uso restringido a investigación o evaluación; no se permite uso comercial sin autorización adicional.
- Sesgos conocidos: no disponible (no documentados en la información proporcionada).
- Riesgo de alucinación visual: inherente a los modelos generativos de imagen; no se han publicado evaluaciones específicas.
- Limitaciones de contexto o idioma: no disponibles; el soporte multilingüe depende del codificador Qwen3-VL-8B-Instruct y no está verificado para esta variante.
- La cuantización Q4_0 de las matrices grandes puede degradar la calidad de generación respecto a los pesos originales en safetensors.
- Es una conversión sin reentrenamiento: cualquier mejora o corrección debe provenir del modelo base.
- El autor no aporta cifras de memoria, latencia ni requisitos de hardware confirmados.
- El número de descargas y likes es muy bajo (2 y 0 respectivamente en la fecha de consulta), lo que indica poca validación comunitaria de esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/mischiefaudio/Lightning-v2-RL-4step-GGUF
- Modelo base: https://huggingface.co/lightx2v/Qwen-Image-2.1-Lightning-v2-RL
- Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codificador Qwen3-VL-8B-Instruct GGUF: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Decodificador taeqi2_1: https://huggingface.co/madebyollin/taeqi2_1
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
