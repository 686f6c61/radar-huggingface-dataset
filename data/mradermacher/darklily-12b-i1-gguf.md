# mradermacher/DarkLily-12B-i1-GGUF

## Resumen

DarkLily-12B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo DarkLily-12B, publicada por el usuario mradermacher en Hugging Face. El modelo base, DarkLily-12B, fue desarrollado por yamatazen y, por su nomenclatura, corresponde a un modelo de aproximadamente 12.000 millones de parametros. Esta publicacion concreta no es un modelo nuevo, sino un paquete de pesos cuantizados en distintos niveles de precision (desde IQ1_S hasta Q6_K) generados con el metodo i1 de mradermacher, que emplea cuantizacion ponderada con matriz de importancia (imatrix).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF, a cambio de perdida de precision variable segun el nivel de cuantizacion elegido. La informacion disponible sobre el modelo base es muy limitada: la model card solo indica el origen del modelo y la lista de cuantizaciones producidas, sin datos de arquitectura, entrenamiento, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 12.000 millones (segun el nombre del modelo base); el Hub reporta 3.526.200 parametros de pesos completos, dato inconsistente con el nombre |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones de un modelo base en formato Hugging Face, segun el campo convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base DarkLily-12B en los datos disponibles. El nombre sugiere un transformer de aproximadamente 12.000 millones de parametros, pero no se confirma tipo de atencion, uso de MoE, ni detalles de capas o cabezas. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: la model card indica que se trata de cuantizaciones ponderadas con imatrix (weighted/imatrix quants) del modelo yamatazen/DarkLily-12B, generadas con la herramienta de cuantizacion de mradermacher (version de cuantizacion 2, con tensor de salida cuantizado). El metodo imatrix calcula una matriz de importancia a partir de datos de calibracion para asignar mayor precision a los pesos mas sensibles, lo que mejora la calidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) frente a la cuantizacion uniforme.

## Capacidades

- No se dispone de informacion verificada sobre las capacidades del modelo base. La model card no describe tareas, modos de razonamiento ni soporte de herramientas.
- Por su formato GGUF, el modelo es compatible con motores de inferencia locales como llama.cpp, Ollama y LM Studio, lo que permite ejecucion en CPU y GPU.
- No hay datos que confirmen soporte de tool calling, function calling, modo agente, capacidades multilingues, vision o audio.
- No se indica si el modelo emplea etiquetas think ni ningun modo de razonamiento extendido.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de aproximadamente 12B en GPUs con 8-12 GB de VRAM o en CPU con RAM suficiente, usando llama.cpp u Ollama, lo que facilita prototipado sin conexion a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el paquete incluye 24 variantes de cuantizacion, lo que permite medir el impacto de la precision (de IQ1_S a Q6_K) en calidad de salida, latencia y consumo de memoria para elegir el punto de equilibrio adecuado en produccion.
- Despliegue en entornos con recursos limitados: las variantes IQ2 e IQ3 reducen el tamano del modelo a un rango estimado de 4-6 GB, adecuado para servidores modestos o dispositivos edge donde no cabe una version de mayor precision.
- Integracion en pipelines de generacion de texto offline: mediante la API de llama.cpp o servidores compatibles con OpenAI (por ejemplo, llama-server), el modelo puede servir como backend de texto en aplicaciones internas sin depender de terceros.
- Experimentacion en investigacion: al ser un modelo cuantizado publico y de acceso libre en el Hub, sirve como base para estudios sobre degradacion de calidad por cuantizacion en modelos de ~12B.
- Fine-tuning o adaptacion: las cuantizaciones no son adecuadas para entrenamiento adicional, pero el modelo base en formato Hugging Face puede usarse para LoRA o QLoRA si se confirma su licencia y arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, segun el tamano de 12B y la cuantizacion): Q6_K en torno a 10-11 GB, Q5_K_M en torno a 8-9 GB, Q4_K_M en torno a 7-8 GB, Q3_K_M en torno a 6 GB, IQ2_M en torno a 4-5 GB, IQ1_S en torno a 3-4 GB. Estos valores son estimaciones basadas en el numero de parametros y no en mediciones publicadas.
- GPUs recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) ofrece margen amplio; una RTX 4070 Ti (12 GB) puede ejecutar Q4_K_M con contexto moderado; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) solo admiten cuantizaciones IQ3 o inferiores con contexto reducido.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores en GPUs de 8-12 GB, y en cuantizaciones Q5/Q6 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-server (API compatible con OpenAI), y motores que acepten GGUF como KoboldCpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que no es posible una comparativa cuantitativa fiable. Como referencia estructural, se compara con otros modelos de ~12B disponibles en GGUF:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| DarkLily-12B-i1-GGUF | ~12B (segun nombre) | no disponible | no disponible | si (24 cuantizaciones) |
| Mistral Nemo 12B | 12,2B | 128k | Apache 2.0 | si |
| Gemma 2 9B | 9,2B | 8k | Gemma Terms | si |
| Qwen2.5 14B | 14,7B | 128k | Apache 2.0 (mayoria variantes) | si |

La comparativa se limita a parametros y disponibilidad; no hay datos para comparar calidad, contexto real ni licencia de DarkLily-12B.

## Limitaciones y advertencias

- La licencia del modelo base no esta disponible, por lo que no se puede confirmar si se permite uso comercial; debe verificarse en el repositorio yamatazen/DarkLily-12B antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de alucinacion del modelo base.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad de generacion; no se recomiendan para tareas sensibles a la precision.
- El dato de parametros de pesos completos reportado por el Hub (3.526.200) es incoherente con el nombre del modelo (12B) y con el tamano esperado de un GGUF de 12B; conviene verificar el contenido real del repositorio antes de descargarlo.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0.0 GB en los metadatos, lo que sugiere que los archivos pueden no estar subidos o que los metadatos estan incompletos.
- Al ser una cuantizacion, el modelo no es adecuado para fine-tuning directo; para ello debe usarse el modelo base en formato Hugging Face.
- No se han publicado benchmarks que permitan estimar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DarkLily-12B-i1-GGUF
- Modelo base: https://huggingface.co/yamatazen/DarkLily-12B
