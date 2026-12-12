# kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh

## Resumen

GLM-5.3-Flash exlr8 es una cuantización del modelo multimodal zai-org/GLM-5.3-Flash-BF16, publicada por el usuario kindlingai en Hugging Face. Se distribuye en el formato propietario exlr8, basado en un codebook trellis con redondeo E4M3 (identificador `mul1 0x83DCD12D`), y combina capas densas en MXFP8 con expertos compartidos en K6 y expertos enrutados en K2/K3/K4. La torre de visión se mantiene intacta en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) orientado a tareas image-text-to-text, es decir, entrada conjunta de imagen y texto con salida conversacional. La cuantización busca reducir el espacio en disco y la huella de memoria respecto al BF16 original, manteniendo una divergencia KL baja frente al modelo de referencia. El repositorio ocupa 364,1 GB e incluye varios manifiestos con distintos equilibrios entre tamaño y fidelidad.

Su relevancia actual reside en que permite desplegar un modelo multimodal de gran tamaño en hardware de gama alta pero no masivo, como un Mac Studio de 128 GB o una DGX Spark, mediante el runtime Tessera (tesserax v0.7.0 o superior). La licencia MIT del modelo base se mantiene en esta redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (estructura MoE con expertos compartidos K6 y enrutados K2/K3/K4) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 (trellis E4M3, `mul1 0x83DCD12D`), capas densas MXFP8, expertos compartidos K6, expertos enrutados K2/K3/K4, visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con manifiesto `exlr8-v4-manifest` (runtime Tessera) |
| Tamano del repositorio | 364,1 GB |
| Huella por manifiesto | bit248: 103,40 GB; bit349: 142,10 GB; bit370: 149,42 GB; k4-k6sh: 161,42 GB |
| Modelo base | zai-org/GLM-5.3-Flash-BF16 |
| Libreria / runtime | trellis / tesserax v0.7.0+ |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash-BF16 es un transformer de mezcla de expertos con capacidad multimodal, según se deduce de su pipeline image-text-to-text y de la presencia de una torre de visión en BF16 que la cuantización conserva sin alterar. La estructura de expertos incluye expertos compartidos (K6) y expertos enrutados con distintas granularidades (K2, K3 y K4), lo que sugiere un diseño de enrutamiento jerárquico o de múltiples niveles.

Esta ficha corresponde a una cuantización, no a un modelo entrenado desde cero: no se han publicado en la información disponible datos sobre tokens de entrenamiento, composición del dataset, ni procesos de RLHF o DPO del modelo base. La innovación técnica destacable es el formato exlr8: un codebook trellis con redondeo E4M3 que se aplica de forma selectiva, dejando las capas densas en MXFP8 y la visión en BF16. El autor publica métricas de divergencia KL frente al BF16 original (32x2048 y 64x2048 con KV en fp8) para cada manifiesto, lo que permite elegir el compromiso tamaño-fidelidad.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline image-text-to-text.
- Comprensión de imágenes combinada con texto de entrada, gracias a la torre de visión BF16 preservada.
- Razonamiento y generación de contenido textual propio de un modelo de gran escala (no se detallan capacidades específicas de código o matemáticas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de gran tamaño en un Mac Studio de 128 GB: usando el manifiesto bit248 (103,40 GB de huella), se puede servir el modelo con tesserax en hardware de escritorio de gama alta sin clúster.
- Inferencia en una DGX Spark: el manifiesto bit248 está indicado por el autor para este dispositivo, lo que permite prototipar aplicaciones image-text-to-text en un equipo compacto.
- Servicio en 2x RTX PRO 6000 (192 GB): con el manifiesto bit349 (142,10 GB, KL de 0,06992) se obtiene mayor fidelidad al BF16 para entornos de producción con presupuesto de VRAM elevado.
- Investigación sobre cuantización: los múltiples manifiestos con métricas KL publicadas permiten estudiar el impacto de distintas configuraciones (bit248, bit349, bit370, k4-k6sh) en la calidad de salida.
- Evaluación comparativa de fidelidad: el par de métricas 32x2048 y 64x2048 KL facilita medir la degradación respecto al modelo de referencia antes de adoptar una configuración en producción.
- Aplicaciones de análisis de documentos con imágenes: al conservar la torre de visión en BF16, el modelo puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales, siempre que el caso de uso no requiera garantías de contexto largo no documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de divergencia KL frente al modelo BF16 de referencia:

| Manifiesto | Huella | KL 32x2048 | KL 64x2048 | Hardware objetivo |
|---|---:|---:|---:|---|
| bit248 | 103,40 GB | 0,16886 | 0,16505 | 128 GB Mac Studio / 1x DGX Spark |
| bit349 | 142,10 GB | 0,06992 | — | 2x RTX PRO 6000 (192 GB) |
| bit248-opt-joint-k6sh | 103,40 GB | 0,18014 | — | 128 GB Mac Studio / 1x DGX Spark |
| bit349-opt-joint-k6sh | 142,10 GB | 0,07357 | — | 2x RTX PRO 6000 |
| bit370-opt-joint-k6sh | 149,42 GB | 0,06402 | — | 2x RTX PRO 6000 |
| k4-k6sh | 161,42 GB | 0,05002 | — | 2x RTX PRO 6000 |

## Requisitos de hardware

- VRAM/RAM estimada: entre 103,40 GB (manifiesto bit248) y 161,42 GB (manifiesto k4-k6sh) de huella de pesos, según las cifras de `tesserax size` publicadas.
- GPU recomendadas: 2x RTX PRO 6000 (192 GB) para los manifiestos bit349, bit370 y k4-k6sh; 1x DGX Spark o Mac Studio de 128 GB para bit248.
- Cabe en GPU de consumo: no disponible; las configuraciones indicadas por el autor son hardware profesional o de estación de trabajo de gama alta, no GPUs de consumo convencionales.
- Opciones de despliegue: exclusivamente Tessera (tesserax v0.7.0 o superior). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh | Cuantización MoE multimodal (exlr8) | no disponible | no disponible | MIT | Hugging Face, runtime Tessera |
| zai-org/GLM-5.3-Flash-BF16 | Modelo base MoE multimodal (BF16) | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: requiere Tessera (tesserax v0.7.0+), lo que limita la portabilidad frente a formatos estándar como GGUF o safetensors convencionales.
- Divergencia respecto al BF16: incluso el manifiesto de mayor fidelidad (k4-k6sh) presenta un KL de 0,05002; los manifiestos pequeños como bit248 superan 0,16, lo que puede afectar a tareas sensibles a la calidad.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe ni comportamiento en castellano.
- Longitud de contexto no documentada: no hay datos para planificar aplicaciones con ventanas largas.
- Sesgos y alucinaciones: no se han publicado análisis específicos para esta cuantización; se heredan los del modelo base, no documentados aquí.
- Restricciones de licencia: la licencia MIT del modelo base se mantiene, pero conviene verificar las condiciones del modelo original y del runtime Tessera antes de un uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Tamaño elevado: 364,1 GB de repositorio completo exigen almacenamiento considerable aunque solo se descargue un manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Runtime Tessera (tesserax): no disponible
- Paper, blog o demo adicionales: no disponible
