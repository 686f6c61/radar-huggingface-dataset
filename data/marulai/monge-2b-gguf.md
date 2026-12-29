# MarulAI/Monge-2B-GGUF

## Resumen

Monge-2B-GGUF es la version cuantizada en formato GGUF de Monge-2B, un modelo de chat en turco desarrollado por Marul AI. El repositorio distribuye dos recetas de cuantizacion optimizadas especificamente para turco (Q6_XL y Q4_XL) pensadas para su uso con llama.cpp y herramientas derivadas, con un peso completo de 1.881.825.088 parametros y un tamano de repositorio de 3,0 GB.

Este lanzamiento es relevante porque aplica una matriz de importancia (imatrix) calculada sobre texto turco (conversaciones de Marul mas Wikipedia en turco) y una medicion de sensibilidad por grupo de tensores, en lugar de partir de presets genericos de cuantizacion. Ademas, la model card advierte de una limitacion critica: llama.cpp no puede ejecutar el bucle recurrente del modelo Monge, por lo que estas GGUF solo ofrecen la calidad de una pasada (un loop), inferior a la obtenida con inferencia en bucle desde la version de transformers.

El modelo esta disponible bajo la licencia propia monge-model-license y su unico idioma declarado es el turco (`tr`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; la model card menciona capas de atencion lineal (`ssm_out`) y capas de atencion completa, y un bucle recurrente ("Monge loop") que llama.cpp no puede ejecutar |
| Parametros totales | 1.881.825.088 (~1,88 mil millones, segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q6_XL, Q4_XL (recetas propias basadas en Q6_K e IQ4_XS; se cita tambien Q4_K_M estandar y Q8_0 como referencia) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | monge-model-license (campo `license: other`) |
| Formato de pesos | GGUF (llama.cpp); modelo base en transformers: MarulAI/Monge-2B |

## Arquitectura y entrenamiento

La model card describe una arquitectura que combina capas de atencion lineal (con tensores `ssm_out`) y capas de atencion completa, ademas de un mecanismo de inferencia en bucle ("Monge loop") que ejecuta el modelo durante 2 o 3 pasadas para mejorar la calidad. Los ficheros GGUF de este repositorio ejecutan el modelo en una sola pasada ("1 loop, no recurrence"). No se detallan el numero de capas, la dimension oculta, la longitud de contexto ni el numero de tokens de entrenamiento. El peso completo en bf16 es de 3,52 GiB.

El proceso de cuantizacion esta documentado con detalle: se calculo una imatrix (matriz de importancia) sobre texto turco compuesto por conversaciones de chat de Marul y textos de Wikipedia en turco (160 x 512 tokens), incluyendo tokens especiales y la capa de salida. Despues se midio la sensibilidad de cada grupo de tensores reduciendo cada grupo a 4 bits de forma aislada y dividiendo el aumento de divergencia KL respecto a bf16 entre los bytes ahorrados. Los grupos mas sensibles resultaron `ssm_out` (proyeccion de salida de las capas de atencion lineal), las capas de atencion completa y las 4 primeras capas; les siguen `ffn_down` y las 4 ultimas capas. Con esa informacion se construyeron dos recetas: Q6_XL (base Q6_K, con `ssm_out`, atencion completa y las 4 primeras capas en Q8_0) y Q4_XL (base IQ4_XS, con embedding/salida en Q6_K, `ssm_out`, atencion completa y las 4 primeras capas en Q6_K, las 4 ultimas capas en Q5_K y `ffn_down` de las capas 4-19 en Q5_K). No se indica si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco, con plantilla de chat embebida en los ficheros GGUF.
- Modo de razonamiento ("thinking") activado por defecto: el modelo escribe su razonamiento entre etiquetas think antes de responder; se puede desactivar con el flag `--reasoning off` en `llama-cli` y `llama-server`.
- Razonamiento matematico en turco: la model card reporta resultados en GSM8K-TR (40,0% con una pasada en bf16; 49,3% con 2 loops en la version transformers).
- Conocimiento general evaluado en TurkishMMLU (47,67 con una pasada en bf16; 51,89 con 3 loops en la version transformers).
- Compatible con la API OpenAI de `llama-server` en el endpoint `/v1/chat/completions`, lo que permite integrarlo en clientes y orquestadores existentes.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Asistente conversacional en turco con despliegue local: el modelo puede servirse con `llama-server` y consumirse a traves de una API compatible con OpenAI, sin dependencia de servicios en la nube, lo que encaja en entornos con requisitos de privacidad o de residencia de datos.
- Chatbot de atencion al cliente en turco para volumen bajo y hardware modesto: con Q4_XL cabe en equipos de CPU y en GPU consumer de 4 GB, y las respuestas siguen la plantilla de chat embebida, lo que simplifica la integracion en aplicaciones de mensajeria.
- Generacion de texto en aplicaciones de escritorio offline: al ejecutarse con llama.cpp sobre CPU u GPU mediante Vulkan, puede incrustarse en herramientas de escritorio para redaccion o resumen en turco sin conectividad.
- Evaluacion y prototipado rapido de modelos turcos: la disponibilidad de dos cuantizaciones con metricas de divergencia KL frente a bf16 permite comparar el impacto de la compresion en tareas reales antes de invertir en la version transformers con bucle.
- Filtrado y clasificacion de contenido en turco: el modelo puede usarse para generar etiquetas, resumenes o categorias en un pipeline de procesamiento de texto turco, con la advertencia de validar la calidad al trabajar con una sola pasada.
- Investigacion sobre metodos de cuantizacion: las recetas Q6_XL y Q4_XL, junto con las mediciones de sensibilidad por grupo de tensores y la imatrix turca, sirven como caso de estudio reproducible para trabajar en cuantizacion consciente del idioma.
- Base para experimentos de razonamiento en turco: el modo thinking permite obtener trazas de razonamiento en turco que pueden analizarse en estudios sobre modelos pequenos.

## Benchmarks y rendimiento

| Metrica | Valor (con 1 loop, GGUF en bf16) | Valor con bucle (transformers) |
|---|---|---|
| TurkishMMLU | 47,67 | 51,89 (3 loops) |
| GSM8K-TR | 40,0% | 49,3% (2 loops) |

| Fichero | Tamano (GiB) | Mean KL | KL percentil 99 | Mismo token top |
|---|---|---|---|---|
| Q6_XL | 1,53 | 0,0020 | No disponible | 97,0% |
| Q4_XL | 1,27 | No disponible | No disponible | No disponible |
| Q4_K_M (estandar) | 1,197 | 0,0207 | No disponible | No disponible |
| bf16 (referencia) | 3,52 | 0 | 0 | 100% |

Notas de rendimiento segun la model card: en CPU de portatil con 8 hilos, Q4_XL genera unos 14 tokens/s frente a unos 11 tokens/s de Q6_XL; en una RTX 3050 Laptop (4 GB) con backend Vulkan y todas las capas descargadas, Q6_XL alcanza unos 60 tokens/s y Q4_XL unos 44 tokens/s (los kernels IQ4_XS son mas lentos en ese hardware). El autor indica que son ejecuciones cortas y que deben tratarse como cifras aproximadas. La desviacion de Q4_XL respecto a bf16 es aproximadamente la mitad que la de un Q4_K_M estandar.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,53 GiB para Q6_XL y 1,27 GiB para Q4_XL, mas el margen de contexto y del runtime; la version bf16 completa ocupa 3,52 GiB.
- GPU recomendadas: no se especifican modelos concretos; la model card cita pruebas en una RTX 3050 Laptop de 4 GB con Vulkan. En terminos de memoria, cualquier GPU consumer con 4 GB o mas es suficiente para las cuantizaciones Q4_XL y Q6_XL.
- Cabe en GPU consumer: si, al menos en GPU de portatil de 4 GB (RTX 3050 Laptop) segun las mediciones del autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI), descarga directa desde el Hub con `llama-cli -hf` o `hf download`. Para inferencia en bucle (2 o 3 loops) es necesario usar la version transformers MarulAI/Monge-2B.
- Latencia y throughput estimados: ~11 tokens/s (Q6_XL) y ~14 tokens/s (Q4_XL) en CPU de portatil con 8 hilos; ~60 tokens/s (Q6_XL) y ~44 tokens/s (Q4_XL) en RTX 3050 Laptop con Vulkan. Cifras aproximadas de ejecuciones cortas.
- Ajustes de muestreo recomendados: `--temp 0.4` (hasta 0.5 para respuestas mas variadas), `--top-p 0.95`, `--top-k 20`, `--repeat-penalty 1.05`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monge-2B-GGUF | ~1,88 B | No disponible | Chat en turco, cuantizacion con imatrix turca | monge-model-license | Hugging Face (GGUF) |
| Monge-2B (transformers) | ~1,88 B | No disponible | Chat en turco con bucle recurrente (2/3 loops) | monge-model-license | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- llama.cpp no puede ejecutar el bucle Monge: estas cuantizaciones solo rinden a la calidad de una pasada (TurkishMMLU 47,67; GSM8K-TR 40,0%), frente a los 51,89 y 49,3% que se obtienen con 2 o 3 loops usando la version de transformers. Para aprovechar el rendimiento completo hay que usar MarulAI/Monge-2B con transformers.
- Unico idioma declarado: turco. No hay datos de calidad en otros idiomas, y la plantilla de chat y el muestreo estan calibrados para turco.
- Ajuste de repeticion bajo obligatorio: al ser una lengua aglutinante, una penalizacion de repeticion de 1,1 o superior puede degradar sufijos y producir palabras mal formadas; el autor recomienda 1.05.
- Modo de razonamiento activado por defecto: sin `--reasoning off`, el modelo genera trazas de razonamiento antes de la respuesta, lo que aumenta latencia y tokens de salida.
- Cuantizacion: Q4_XL introduce perdida de calidad apreciable aunque menor que un Q4_K_M estandar; el autor recomienda Q6_XL si hay memoria suficiente. No se publicaron metricas KL completas para Q4_XL en la informacion disponible.
- Licencia: monge-model-license (campo `license: other`). No se detallan en la informacion disponible las condiciones de uso comercial ni las restricciones concretas; es imprescindible revisar LICENSE.md antes de usar el modelo en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de factualidad ni de seguridad; en un modelo de ~1,88 B y 40,0% en GSM8K-TR con una pasada, la precision en tareas de razonamiento es limitada.
- Cifras de rendimiento procedentes de ejecuciones cortas y no sistematicas; el propio autor las califica de aproximadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MarulAI/Monge-2B-GGUF
- Modelo base (transformers): https://huggingface.co/MarulAI/Monge-2B
- Version en turco de la model card: README_TR.md (en el repositorio)
- Licencia: LICENSE.md (en el repositorio)
