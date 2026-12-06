# Lykegenes/LFM3-1.7B-MLX-oQ8e-fp16

## Resumen

LFM3-1.7B-MLX-oQ8e-fp16 es una cuantizacion mixta del modelo base LFM3 de 1.700 millones de parametros, publicada por el usuario Lykegenes en Hugging Face. No se trata de un modelo original sino de una conversion del checkpoint LFM3 (familia desarrollada por Liquid AI) al formato MLX, el framework de Apple para ejecutar modelos en silicio unificado (chips M-series). La cuantizacion se ha realizado con la herramienta oQ de oMLX v0.8.4, aplicando precision mixta: el 99,978 % de los pesos se almacena en affine de 8 bits con grupo de 64, mientras que una fraccion residual (0,022 %) permanece en FP16. El resultado es un checkpoint de 1,711 GiB con un promedio efectivo de 8,502 bits por peso.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 1.700 millones de parametros en Macs con memoria unificada modesta, manteniendo una calidad cercana al original de 16 bits gracias a la preservacion selectiva de capas sensibles en FP16. El repositorio ocupa 3,7 GB en total (incluyendo posibles copias de pesos en distintos formatos), tiene 98 descargas y ninguna valoracion, lo que indica una difusion aun limitada.

El modelo base LFM3 es un transformer de la familia Liquid Foundation Models, disenado para generacion de texto y razonamiento. Al no incluirse la model card original ni los enlaces al checkpoint base, los detalles sobre datos de entrenamiento, idiomas y licencia no estan disponibles en la informacion proporcionada y deben consultarse en el repositorio oficial de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, familia Liquid Foundation Models) |
| Parametros totales | 1.728.801.536 (1,729 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit grupo 64 (99,978 %) + FP16 (0,022 %); promedio 8,502 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), custom_code |
| Tamano del checkpoint | 1,711 GiB (1,837 GB) |
| Tamano del repositorio | 3,7 GB |
| Libreria | mlx |
| Version de cuantizacion | oMLX v0.8.4 (oQ) |

## Arquitectura y entrenamiento

El checkpoint es una conversion del modelo base LFM3 de 1.700 millones de parametros, por lo que la arquitectura subyacente corresponde a la familia Liquid Foundation Models de Liquid AI: un transformer con innovaciones propias de esa familia (los detalles concretos sobre atencion, capas y mecanismos no estan disponibles en la informacion proporcionada). La unica transformacion aplicada por Lykegenes es la cuantizacion a traves de oQ, la herramienta de cuantizacion de precision mixta de oMLX.

La estrategia de cuantizacion es destacable: en lugar de aplicar 8 bits uniformemente, oQ asigna FP16 a una fraccion minima de pesos (0,022 %, equivalente a 0,001 GiB) que presumiblemente corresponde a capas o tensores mas sensibles a la perdida de precision, mientras que el resto se almacena en affine 8-bit con grupo de 64. Esto reduce el checkpoint a 1,711 GiB con un coste de calidad teoricamente menor que una cuantizacion uniforme de 8 bits. No se dispone de informacion sobre los datos de entrenamiento originales, el numero de tokens, ni si el modelo base incorpora RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el formato del modelo base LFM3.
- Razonamiento y respuesta a instrucciones heredados del checkpoint original (no verificables en esta ficha).
- Ejecucion nativa en Apple Silicon mediante MLX, con aceleracion en GPU y memoria unificada.
- Compatibilidad con el ecosistema MLX (mlx-lm) para carga de modelos cuantizados.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: el checkpoint de 1,711 GiB cabe holgadamente en la memoria unificada de un Mac con 8 GB o 16 GB, permitiendo ejecutar un modelo de 1,7 B en local sin conexion y con latencia baja.
- Prototipado rapido en portatiles Apple: gracias a MLX, se puede integrar en scripts de Python para pruebas de generacion de texto y evaluacion de prompts sin necesidad de GPU dedicada.
- Aplicaciones de escritorio para macOS: la cuantizacion de 8 bits y el formato safetensors MLX facilitan empaquetar el modelo en apps nativas que requieran inferencia en el dispositivo.
- Investigacion sobre cuantizacion: el checkpoint sirve como caso de estudio de precision mixta (oQ) para comparar la degradacion de calidad frente al modelo base en FP16.
- Evaluacion comparativa de frameworks: util para medir throughput y latencia de MLX frente a llama.cpp u Ollama en el mismo hardware Apple.
- Filtrado y clasificacion de texto en local: modelos de 1,7 B son adecuados para tareas de etiquetado, resumen corto o extraccion de entidades en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,8 GB para los pesos en 8 bits, mas overhead de activaciones y cache KV (dependiente del contexto, no disponible).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 8 GB o superior.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA/AMD convencionales por el formato MLX.
- Opciones de despliegue: mlx-lm (carga directa), oMLX, y herramientas compatibles con MLX; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-MLX-oQ8e-fp16 (este) | 1,729 B | no disponible | 8-bit mixta (oQ) | no disponible | MLX safetensors |
| LFM3-1.7B original (Liquid AI) | 1,7 B | no disponible | FP16/BF16 | no disponible | safetensors |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | multiples | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B-Instruct | 1,24 B | 131.072 tokens | multiples | Llama 3.2 Community | safetensors, GGUF |

La comparativa con Qwen2.5-1.5B y Llama-3.2-1B se incluye como referencia de categoria (modelos densos de tamano similar), pero sus datos de rendimiento y contexto no son directamente comparables con LFM3 sin benchmarks publicados. No se dispone de informacion sobre el contexto del modelo base LFM3.

## Limitaciones y advertencias

- La model card no incluye informacion sobre sesgos, alineacion ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a modelos de 1,7 B, especialmente en tareas de conocimiento factual y matematicas complejas.
- La cuantizacion a 8 bits introduce una degradacion de calidad no cuantificada en la informacion disponible; el autor no publica comparativas frente al modelo en FP16.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio oficial de LFM3 antes de usarlo en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA/AMD sin conversion.
- El repositorio tiene 98 descargas y 0 likes, lo que reduce la validacion comunitaria del checkpoint.
- La model card advierte de que el modelo fue re-cuantizado el 27 de noviembre de 2026; copias anteriores pueden diferir.
- No se dispone de informacion sobre idiomas soportados ni sobre el contexto maximo, lo que impide garantizar su comportamiento en casos multilingues o de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lykegenes/LFM3-1.7B-MLX-oQ8e-fp16
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Modelo base LFM3 de Liquid AI: no disponible en la informacion proporcionada (se recomienda buscar en Hugging Face bajo el organizacion de Liquid AI)
- Paper o blog de LFM3: no disponible en la informacion proporcionada
- Demo o espacio de inferencia: no disponible en la informacion proporcionada
