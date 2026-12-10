# Gaym/MiniCPM5-15B-A2.5B-Consumer-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token. Esta ficha cubre la cuantizacion GGUF publicada por el usuario Gaym bajo licencia Apache 2.0, pensada para ejecucion en hardware de consumo. El repositorio incluye dos variantes: IQ2_M (5,81 GB, orientada a equipos con 8 GiB de memoria) y Q4_K_M (9,12 GB, para equipos con 16 GiB).

La relevancia de esta publicacion reside en que permite ejecutar un modelo MoE de 15B en GPUs de consumo y en Apple Silicon con memoria unificada, manteniendo una calidad cercana a los pesos BF16 nativos. El autor documenta mediciones de divergencia KL frente a la referencia BF16 y pruebas de rendimiento en un Apple M5 con 24 GiB y en una NVIDIA A100 de 80 GB, lo que facilita la planificacion de despliegues.

La model card esta redactada en ingles y no detalla la arquitectura interna, los datos de entrenamiento ni las capacidades del modelo base; esta ficha se limita a los datos verificables del repositorio y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun el nombre del modelo base; detalles internos no disponibles |
| Parametros totales | 15.002.556.640 (15,0 B) |
| Parametros activos | 2,5 B (segun el nombre del modelo base) |
| Longitud de contexto | No disponible en la model card; las pruebas de rendimiento se realizaron hasta 32K tokens |
| Tipos de cuantizacion | IQ2_M (3,096 bits/peso) y Q4_K_M (4,861 bits/peso); alias heredados `8gb.gguf` y `16gb.gguf` |
| Idiomas soportados | Ingles y chino (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM5-15B-A2.5B, un transformer con capas de mezcla de expertos (MoE) que activa unos 2,5 B de parametros por token sobre un total de 15 B. La model card de esta cuantizacion no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La aportacion tecnica de esta publicacion es la cuantizacion con imatrix (matriz de importancia), que ajusta los pesos de cuantizacion segun la sensibilidad de cada capa. El autor reporta la divergencia KL media frente a los pesos BF16 nativos en posiciones evaluadas de un conjunto de pruebas reservado: para IQ2_M, un 14,4% mas de KL en texto general y un 3,72% menos en codigo respecto a la cuantizacion de referencia de bartowski; para Q4_K_M, un factor de 2,07x en texto general y 2,01x en codigo respecto a la version de openbmb. Los tamanos de archivo coinciden practicamente con los de las cuantizaciones de referencia (ratio 1,000x).

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun los metadatos del modelo.
- Razonamiento y generacion de codigo: la model card incluye evaluaciones especificas sobre codigo, lo que indica que el modelo base esta entrenado para esa tarea.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs de inferencia tipo Hugging Face.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues adicionales: no disponibles; solo se declaran ingles y chino.

## Casos de uso

- Asistente conversacional local: con la variante Q4_K_M (8,49 GiB) el modelo cabe en una GPU de 16 GiB o en un Apple Silicon de 16 GiB, lo que permite desplegar un chatbot privado sin conexion a servicios externos.
- Generacion de codigo en estaciones de trabajo: la cuantizacion IQ2_M mantiene una divergencia KL inferior a la referencia en tareas de codigo, por lo que es adecuada para autocompletado y generacion de funciones en entornos con 8 GiB de memoria.
- Procesamiento de documentos largos: las pruebas a 32K tokens muestran que el modelo mantiene la generacion con un consumo de 6,49 GiB (IQ2_M) y 9,57 GiB (Q4_K_M), suficiente para resumir o extraer informacion de documentos extensos en hardware de consumo.
- Prototipado de agentes: la naturaleza MoE con 2,5 B de parametros activos reduce el coste por token, lo que abarata iteraciones de agentes multi-paso en fase de desarrollo.
- Despliegue en servidores con A100: en la A100 de 80 GB el modelo alcanza 159 tok/s de decodificacion a 8K de contexto con la variante de 8 GiB, adecuado para servicios de inferencia con concurrencia moderada.
- Educacion e investigacion: al ser Apache 2.0, se puede usar para experimentos de cuantizacion, evaluacion de divergencia KL o comparativas de rendimiento entre backends sin restricciones comerciales.
- Aplicaciones en chino e ingles: traduccion asistida o atencion al cliente bilingue en estas dos lenguas, las unicas declaradas por el autor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K). Si incluye mediciones de rendimiento y de divergencia KL:

| Metrica | IQ2_M (8 GiB) | Q4_K_M (16 GiB) |
|---|---|---|
| Tamano del archivo | 5,81 GB (5,41 GiB) | 9,12 GB (8,49 GiB) |
| Bits por peso (archivo) | 3,096 | 4,861 |
| Divergencia KL vs. referencia, texto general | +14,4% frente a bartowski | 2,07x frente a openbmb |
| Divergencia KL vs. referencia, codigo | -3,72% frente a bartowski | 2,01x frente a openbmb |

Rendimiento en Apple M5 (24 GiB, Metal, todas las capas en GPU):

| Variante | Contexto | Prefill (tok/s) | Decodificacion (tok/s) | Memoria pico |
|---|---|---|---|---|
| IQ2_M | 8K | 838,90 | 54,60 | 5,78 GiB |
| IQ2_M | 32K | 345,99 | 19,86 | 6,49 GiB |
| Q4_K_M | 8K | 798,45 | 51,94 | 8,86 GiB |
| Q4_K_M | 32K | 340,73 | 19,64 | 9,57 GiB |

Rendimiento en NVIDIA A100 80GB (CUDA, todas las capas en GPU):

| Variante | Contexto | Prefill (tok/s) | Decodificacion (tok/s) | Memoria pico |
|---|---|---|---|---|
| IQ2_M | 8K | 4.730,28 | 159,30 | 6,13 GiB |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,78-6,49 GiB para IQ2_M y 8,86-9,57 GiB para Q4_K_M, incluyendo cache KV en f16 y buffers de computo.
- GPU recomendadas: cualquier GPU con 8 GiB o mas para IQ2_M; 12-16 GiB para Q4_K_M con contexto largo. Una A100 80GB permite ejecutar ambas variantes con amplio margen.
- GPU de consumo: cabe en RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores para IQ2_M; para Q4_K_M se recomienda RTX 4070 Ti Super, RTX 4080 o RTX 4090.
- Apple Silicon: probado en un M5 con 24 GiB de memoria unificada; un Mac con 16 GiB puede ejecutar Q4_K_M a 8K de contexto con unos 7 GiB de margen.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y otros runners compatibles con GGUF. vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: 54,60 tok/s de decodificacion en M5 a 8K y 159,30 tok/s en A100 a 8K con IQ2_M; el prefill en A100 alcanza 4.730 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este, GGUF) | 15 B totales, 2,5 B activos | Hasta 32K probado | Apache 2.0 | GGUF | Cuantizacion con imatrix, dos variantes |
| MiniCPM5-15B-A2.5B (openbmb, BF16) | 15 B totales, 2,5 B activos | No disponible | Apache 2.0 | Safetensors | Referencia de calidad; requiere ~30 GB en BF16 |
| Cuantizacion de bartowski (IQ2_M) | 15 B totales, 2,5 B activos | No disponible | Apache 2.0 | GGUF | Referencia de comparacion en la model card |
| Otros MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta verificado y podria degradarse.
- La cuantizacion IQ2_M introduce una divergencia KL un 14,4% superior a la referencia en texto general, lo que puede afectar a tareas que requieran precision alta.
- La ventana de contexto maxima no se especifica; las pruebas solo cubren hasta 32K tokens y el rendimiento cae de 54,60 a 19,86 tok/s entre 8K y 32K en M5.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la calidad del modelo base.
- El repositorio tiene 1.064 descargas y 0 likes, por lo que la validacion por parte de la comunidad es limitada.
- Los resultados de rendimiento dependen del hardware, del backend y de la configuracion de cache; las cifras de A100 solo cubren IQ2_M a 8K en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-Consumer-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web.
