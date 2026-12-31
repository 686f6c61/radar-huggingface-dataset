# mradermacher/Smaug-gemma-4-31B-it-faithful-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones en formato GGUF del modelo Smaug-gemma-4-31B-it-faithful, un modelo de lenguaje de 31.000 millones de parametros derivado de la familia Gemma 4 y publicado por abacusai. Las cuantizaciones han sido generadas por mradermacher utilizando el metodo de cuantizacion con pesos ponderados e imatrix (etiqueta "nicoboss"), lo que produce versiones de menor precision pero con mejor calidad relativa que las cuantizaciones uniformes tradicionales.

El repositorio es de utilidad para desarrolladores que necesitan ejecutar el modelo en hardware con VRAM limitada mediante motores compatibles con GGUF como llama.cpp, Ollama o LM Studio. El sufijo "it" indica que se trata de una variante afinada para instrucciones, y "faithful" hace referencia a un proceso de afinado especifico del autor original que la model card no detalla. Los metadatos del Hub indican un total de 6.850.770 parametros en pesos completos, dato que no parece coherente con el nombre del modelo (31B) y que se transcribe tal cual aparece en la informacion disponible.

La ficha recoge unicamente la informacion proporcionada en el repositorio, ya que la model card no documenta datos de arquitectura, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (los metadatos del Hub indican 6.850.770, incoherente con el nombre "31B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base. Por el nombre ("gemma-4-31B") se infiere que deriva de la familia Gemma de Google, pero esta ficha no puede confirmar tipo de atencion, composicion de capas ni si es un transformer denso o una mezcla de expertos.

Respecto al entrenamiento, la model card indica unicamente que estas cuantizaciones se derivan de `abacusai/Smaug-gemma-4-31B-it-faithful` y que se han generado con cuantizacion ponderada mediante matriz de importancia (imatrix) con `convert_type: hf` y `quantize_version: 2`. No se proporciona numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. El sufijo "faithful" del modelo original sugiere algun tipo de procedimiento de fidelidad en el afinado, pero no se describe en el material disponible.

## Capacidades

- Generacion de texto en formato de chat-instruction, segun el sufijo "it".
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento en la informacion disponible.
- No se documenta soporte multilingue.
- El formato GGUF permite su uso en motores de inferencia locales, pero las capacidades concretas del modelo no estan verificadas en esta ficha.

## Casos de uso

- Ejecucion local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten cargar el modelo en VRAM reducida usando llama.cpp u Ollama, sin requerir servidores dedicados.
- Prototipado offline en portatiles con 16 o 24 GB de VRAM: la variante IQ4_XS o Q4_K_S ofrece un compromiso entre calidad y memoria util para pruebas de prompts en entorno de desarrollo.
- Integracion en aplicaciones de escritorio mediante llama.cpp: el formato GGUF es el estandar soportado por herramientas como llama.cpp, Ollama y LM Studio, lo que facilita incorporar inferencia en aplicaciones cliente.
- Servidores de bajo coste con GPU unica de 24 GB: al cuantizar a Q4, se reduce el requisito de memoria frente a pesos en bf16/fp16, permitiendo desplegar el modelo en una sola RTX 4090.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de veinte variantes (desde IQ1_S hasta Q6_K), lo que permite al investigador medir perdida de calidad frente a reduccion de tamano.
- Entorno de investigacion sin acceso a internet: el modelo puede descargarse una vez y ejecutarse localmente sin depender de APIs, util en laboratorios con restricciones de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia general del formato GGUF, las cuantizaciones de 1 a 2 bits (IQ1_S, IQ1_M, IQ2_*) requieren menos VRAM que las de 5 a 6 bits (Q5_K_M, Q6_K), pero el repositorio no publica tamanos exactos por archivo.
- GPU recomendadas: no disponible. Por el nombre "31B" y el formato GGUF, un modelo denso de 31.000 millones de parametros en Q4 suele situarse en torno a 18-20 GB de pesos, aunque esto no esta confirmado en la informacion.
- Compatibilidad con GPU de consumo: no disponible explicitamente; las cuantizaciones mas bajas (IQ2, IQ3, Q4) estan disenadas para caber en GPUs de consumo con 16-24 GB, segun la practica habitual del autor, pero no se documenta en esta ficha.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Los tags indican generacion con soporte de imatrix, compatible con llama.cpp actual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos similares. Como referencia estructural, el modelo original (sin cuantizar) esta en `abacusai/Smaug-gemma-4-31B-it-faithful`, pero no se dispone de sus especificaciones ni rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-faithful (i1-GGUF) | no disponible | no disponible | no disponible | GGUF | Hugging Face (este repo) |
| Smaug-gemma-4-31B-it-faithful (original) | no disponible | no disponible | no disponible | no disponible | Hugging Face (abacusai) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo original ni del proceso de cuantizacion.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_*, Q2_K) degradan significativamente la calidad respecto a Q4 o superiores; su uso en produccion sin evaluacion previa es arriesgado.
- La licencia no figura en los metadatos ni en la model card; antes de cualquier uso comercial hay que verificarla en el repositorio del modelo original (abacusai/Smaug-gemma-4-31B-it-faithful).
- Los metadatos del Hub indican 6.850.770 parametros, cifra incoherente con el nombre "31B"; conviene verificar el numero real de parametros en el repositorio original antes de planificar hardware.
- El repositorio muestra 0 descargas y 0 likes en el momento de redactar la ficha, por lo que no hay evidencia comunitaria de calidad ni de estabilidad de las cuantizaciones.
- El tamano del repositorio figura como 0.0 GB en los metadatos, lo que sugiere que la informacion de tamano puede estar incompleta o no actualizada.
- No se documenta la longitud de contexto soportada; utilizarlo con ventanas largas puede degradar el rendimiento o provocar fallos.

## Enlaces

- Hugging Face (repo de cuantizaciones, este modelo): https://huggingface.co/mradermacher/Smaug-gemma-4-31B-it-faithful-i1-GGUF
- Modelo original que se cuantiza: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful
