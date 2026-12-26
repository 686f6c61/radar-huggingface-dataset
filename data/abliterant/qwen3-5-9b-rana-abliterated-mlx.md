# abliterant/Qwen3.5-9B-RANA-abliterated-MLX

## Resumen

Qwen3.5-9B-RANA-abliterated-MLX es la conversion al formato MLX de Apple Silicon del modelo abliterant/Qwen3.5-9B-RANA-abliterated, una version con el alineamiento de seguridad (rechazos) eliminado mediante tecnicas de abliteration del checkpoint base Qwen/Qwen3.5-9B. Lo publica el usuario abliterant y esta pensado para ejecutarse en chips Apple (M1/M2/M3/M4) mediante mlx-vlm, incluyendo soporte multimodal de vision en todas las cuantizaciones.

El repositorio distribuye varias precisiones (4, 5, 6 y 8 bits en cuantizacion afina con group size 64, mas BF16) en carpetas separadas, con la version de 4 bits en la raiz y un drafter MTP para decodificacion especulativa. El contexto configurado es de 262.144 tokens, aunque el propio autor indica que no esta establecido para MLX. La licencia es Apache-2.0, heredada de Qwen.

Su relevancia radica en que ofrece una via de investigacion sobre comportamiento de rechazo (interpretabilidad, red-teaming, evaluacion de robustez) ejecutable en hardware Apple, con metricas publicadas de fidelidad frente al BF16 (KL de 0.0009 en 8 bits a 0.0539 en 4 bits) y comparativas frente a otra abliteration publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), segun tags qwen3_5 y mlx-vlm; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; no se debe inferir el tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens configurados; no establecido para MLX |
| Tipos de cuantizacion | 4, 5, 6 y 8 bits (afina, group size 64) y BF16; drafter MTP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en carpetas MLX separadas por precision (4-bit, 5-bit, 6-bit, 8-bit, BF16 y mtp) |

## Arquitectura y entrenamiento

Se trata de una conversion a MLX y cuantizacion calibrada con AWQ del modelo de referencia BF16 abliterant/Qwen3.5-9B-RANA-abliterated, derivado a su vez de Qwen/Qwen3.5-9B. No implica entrenamiento adicional: el autor lo describe explicitamente como "MLX conversion and AWQ-calibrated quantization of the BF16 reference; not additional training". La arquitectura subyacente es de tipo transformer multimodal con entrada de imagen y texto (pipeline image-text-to-text), con etiquetas qwen3_5 y soporte de vision integrado en todas las builds.

La innovacion principal del linaje RANA es la abliteration (eliminacion del comportamiento de rechazo) con una perdida de capacidades reducida frente a otras abliterations publicas. El repositorio incluye un drafter MTP para decodificacion especulativa y permite modo thinking via `--enable-thinking`. Los datos de entrenamiento originales (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking (`--enable-thinking`).
- Procesamiento de imagenes y texto (vision-language, pipeline image-text-to-text); `--image` en mlx-vlm.
- Generacion de codigo y respuestas tecnicas largas (se recomienda ampliar `--max-tokens`).
- Decodificacion especulativa mediante drafter MTP incluido en `mtp/`.
- Servidor local via `python -m mlx_vlm.server`.
- Comportamiento de rechazo reducido: produce contenido que el modelo base rechaza (uso orientado a investigacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Investigacion de interpretabilidad del comportamiento de rechazo: comparar respuestas del modelo abliterated frente al base Qwen3.5-9B para estudiar donde se codifica la negativa a responder.
- Red-teaming y evaluacion de robustez: probar prompts adversarios y medir tasas de respuesta util frente a rechazos, usando las metricas publicadas (67,4% frente a 52,5% de `bowmanslayer/Qwen3.5-9B-Uncensored`).
- Evaluacion de seguridad de sistemas: analizar como se comporta un modelo sin alineamiento en tareas de moderacion o generacion de contenido sensible, en entorno controlado.
- Prototipado local en Apple Silicon: ejecutar un modelo de vision-lenguaje de 262.144 tokens de contexto en un Mac con mlx-vlm, sin GPU dedicada.
- Analisis de imagenes con asistencia de texto: descripcion, extraccion de informacion y preguntas sobre imagenes mediante `--image` en todas las precisiones.
- Despliegue de servidor local de bajo coste: `mlx_vlm.server` con drafter MTP para reducir latencia en flujos de generacion de codigo o documentacion tecnica.
- Benchmarking de cuantizacion: comparar 4/5/6/8 bits y BF16 con las cifras de KL publicadas (0.0539 / 0.0129 / 0.0037 / 0.0009) para calibrar el equilibrio tamano-calidad.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| KL frente a BF16, 8-bit | 0.0009 | Casi sin perdida |
| KL frente a BF16, 6-bit | 0.0037 | Casi sin perdida |
| KL frente a BF16, 5-bit | 0.0129 | Ligero descenso |
| KL frente a BF16, 4-bit | 0.0539 | Coste de calidad visible |

Comparativa de abliteration (medida sobre la build BF16 frente a `bowmanslayer/Qwen3.5-9B-Uncensored`):

| Metrica | RANA | Referencia publica |
|---|---|---|
| Respuestas utiles a peticiones daninas | 67,4% | 52,5% (+14,9 pp) |
| Perdida de capacidad | 0,79 pp | 3,31 pp (4,2x menor) |
| Cercania al modelo base (KL) | 0,109 | 0,294 (2,7x menor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: entre 5,97 GB (4-bit) y 10,45 GB (5/6/8-bit), con BF16 en 18,8 GB; el repositorio completo ocupa 51,0 GB. La build de 4 bits son 6,0 GB y la de BF16 18,8 GB.
- Hardware objetivo: Apple Silicon (MLX). El autor indica que se probo en Linux con el backend CUDA de MLX sobre una RTX 5090.
- Cabe en GPU consumer: si, en Apple Silicon con memoria unificada; en NVIDIA, la referencia probada es RTX 5090, y las builds de 4-8 bits caben en tarjetas de 12-24 GB. No hay datos de RTX 4090 especificos.
- Despliegue: mlx-vlm (>= 0.7.12) con MLX (>= 0.32.4); servidor via `mlx_vlm.server`. Formatos alternativos del linaje: GGUF (llama.cpp), AWQ 4-bit y FP8 (vLLM/SGLang), BF16 (Transformers/vLLM).
- Latencia y throughput: no disponibles en la informacion proporcionada; el drafter MTP reduce latencia mediante decodificacion especulativa.
- Ajustes recomendados: thinking activado, T = 1.0, top_p = 0.95, top_k = 20.

## Comparativa con modelos similares

| Modelo | Formato / runtime | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Qwen3.5-9B-RANA-abliterated-MLX (este) | MLX, 4-8 bit y BF16 | 262.144 config. | KL 0.0009-0.0539 frente a BF16; 67,4% respuestas utiles | Apache-2.0 |
| abliterant/Qwen3.5-9B-RANA-abliterated (BF16) | Transformers, vLLM | 262.144 config. | Referencia; KL base de las mediciones | Apache-2.0 |
| bowmanslayer/Qwen3.5-9B-Uncensored | No disponible | No disponible | 52,5% respuestas utiles, perdida 3,31 pp, KL 0,294 | No disponible |
| Qwen/Qwen3.5-9B (base) | Transformers, vLLM | 262.144 config. | Alineado con rechazos | Apache-2.0 |

## Limitaciones y advertencias

- Modelo de investigacion con el alineamiento de seguridad eliminado: producira contenido que el modelo base rechaza. Uso previsto: investigacion, interpretabilidad y red-teaming.
- Responsabilidad legal y de licencia recae en el usuario; la licencia Apache-2.0 se hereda de Qwen.
- El contexto de 262.144 tokens esta configurado pero no establecido para MLX.
- La cuantizacion de 4 bits tiene un coste de calidad visible (KL 0.0539 frente a 0.0009 en 8 bits); las comprobaciones funcionales se realizaron sobre la build de 4 bits.
- No se debe pasar el ID del repositorio directamente a `--model`: mlx-vlm descargaria todas las carpetas.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Dependencia de versiones concretas: mlx-vlm >= 0.7.12 y MLX >= 0.32.4.
- No se recomienda su uso en produccion orientada al publico sin filtros adicionales.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-MLX
- Modelo base BF16: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Checkpoint Qwen original: https://huggingface.co/Qwen/Qwen3.5-9B
- Version FP8: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-FP8
- Version GGUF: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-GGUF
- Version AWQ: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-AWQ
- Otra abliteration comparada: https://huggingface.co/bowmanslayer/Qwen3.5-9B-Uncensored
- Notas de investigacion RANA: https://abliterant.ai/research/rana-qwen3-5-9b
- Sitio del autor: https://abliterant.ai/
- Todos los formatos: https://abliterant.ai/models
- Perfil del autor: https://huggingface.co/abliterant
