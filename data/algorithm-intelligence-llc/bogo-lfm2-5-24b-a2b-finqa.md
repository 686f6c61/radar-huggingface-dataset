# algorithm-intelligence-llc/BOGO-LFM2.5-24B-A2B-FinQA

## Resumen

BOGO-LFM2.5-24B-A2B-FinQA es un ajuste fino completo de LiquidAI/LFM2.5-24B-A2B, un modelo de lenguaje de tipo Mixture-of-Experts con 24.000 millones de parametros totales y 2.000 millones activos por token, publicado por algorithm-intelligence-llc. El modelo se entrenó con el optimizador BOGO, desarrollado por Algorithm Intelligence, para demostrar que es posible ajustar todos los parametros de un modelo de 24B en una única GPU NVIDIA A100 de 80 GB, sin adaptadores ni capas congeladas, algo que AdamW con estado de optimizador en 8 bits no consigue en esa misma tarjeta.

El ajuste se realizó durante una epoca sobre FinQA, un conjunto de preguntas sobre informes financieros de empresas que se responden mediante programas aritméticos cortos. El modelo resultante responde directamente con el programa (sin cadena de razonamiento previa) y alcanza un 75,0 % de exactitud de ejecución en el conjunto de test de FinQA, frente al 68,4 % del modelo base, reduciendo el consumo de tokens por respuesta de unos 3.080 a 15. Es relevante como demostración práctica de entrenamiento eficiente en memoria y como modelo especializado en razonamiento numérico sobre tablas financieras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (lfm2_moe, familia Liquid Foundation Model) |
| Parametros totales | 24.000 millones (24,0B) |
| Parametros activos | 2.000 millones (2B) por token |
| Longitud de contexto | No disponible en la informacion proporcionada (la configuracion de vLLM de referencia usa max-model-len 16384) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" con license_name lfm1.0) |
| Formato de pesos | safetensors (formato del modelo base, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de LFM2.5-24B-A2B de Liquid AI, un transformer con arquitectura Mixture-of-Experts de 24.000 millones de parametros totales y 2.000 millones activos por token, con pesos en BF16 que ocupan 47,9 GB. El ajuste fino es de parametros completos (full fine-tune) durante una epoca sobre FinQA: 6,95 millones de tokens en 520 pasos de 12 preguntas cada uno, con una tasa sostenida de 6.052 tokens por segundo (0,115 USD por millon de tokens a 2,50 USD/hora) y un tiempo de entrenamiento de 19,1 minutos (0,80 USD). El pico de memoria GPU reportado por nvidia-smi fue de 78.583 MiB sobre 81.920 MiB (96 %), con una asignacion pico del entrenador de 68,1 GB.

La innovacion principal es el optimizador BOGO, que permite completar el ajuste completo en una sola A100 de 80 GB; AdamW con estado de optimizador en 8 bits se queda sin memoria en el primer paso en esa misma tarjeta, incluso con un tercio del batch. El prompt de entrenamiento es un unico turno de usuario con el texto del informe antes de la tabla, la tabla (una fila por linea, celdas separadas por " | "), el texto posterior, la pregunta y la forma exacta de la respuesta. El modelo base abre cada respuesta con su etiqueta de razonamiento y no tiene interruptor para desactivarla; este modelo fue entrenado para escribir el programa directamente tras esa etiqueta, por lo que una respuesta de estilo FinQA es solo el programa, sin razonamiento y sin etiqueta de cierre. En otras preguntas el modelo sigue razonando primero, como el base.

## Capacidades

- Generacion de texto en ingles para preguntas sobre documentos financieros y tablas.
- Razonamiento numerico mediante programas aritmeticos: operaciones add, subtract, multiply, divide, exp, greater, table_max, table_min, table_sum y table_average, con referencias a resultados previos (#k) y constantes (const_N).
- Respuesta directa sin razonamiento previo en preguntas de estilo FinQA (15 tokens por respuesta de media).
- Razonamiento previo en otros tipos de pregunta, heredado del modelo base.
- Capacidad de ejecucion de programas: las respuestas son programas evaluables, no prosa.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Extraccion de metricas de informes financieros: el modelo recibe el texto de un informe y su tabla, y devuelve un programa que calcula ratios, variaciones o totales, lo que permite automatizar la respuesta a preguntas sobre filings sin escribir reglas a mano.
- Auditoria y verificacion de calculos: al devolver un programa ejecutable en lugar de prosa, cada respuesta puede validarse ejecutandolo y compararse con la cifra esperada, lo que reduce el riesgo de respuestas no verificables.
- Generacion de codigo de analisis financiero: el programa generado (por ejemplo, subtract(101, 114), divide(#0, 114)) puede convertirse en una consulta o script para pipelines de datos sobre tablas contables.
- Evaluacion comparativa de tecnicas de entrenamiento: el modelo sirve como referencia reproducible de ajuste completo en una sola GPU, util para equipos que quieran validar el optimizador BOGO con su propio corpus.
- Procesamiento por lotes de preguntas sobre estados financieros: con 15 tokens por respuesta y una tasa de entrenamiento de 6.052 tokens/s, el coste de inferencia por pregunta es bajo en escenarios de alto volumen.
- Sistemas de soporte a analistas: integrado via vLLM (max-model-len 16384), el modelo puede servir consultas sobre tablas financieras en un servicio interno, siempre que se mantenga el formato exacto de prompt con el que fue entrenado.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Este modelo |
|---|---|---|
| FinQA test (1.147 preguntas), exactitud de ejecucion | 68,4 % (tras razonamiento) | 75,0 % (respuesta directa) |
| FinQA, tokens por respuesta | ~3.080 | 15 |
| FinQA, respuestas que no son un programa ejecutable | 58 (34 sin programa) | 0 |
| PubMedQA test (500 preguntas, no entrenado) | 68,2 % (por verosimilitud) | 69,6 % (por verosimilitud) |

Notas de la medicion: decodificacion greedy servida con vLLM 0.28.0; el modelo base dispuso de hasta 8.192 tokens por respuesta (limitado a 128 se queda razonando y puntua 0,1 %); un unico entrenamiento y una unica semilla; una ejecucion anterior de la misma receta en el mismo tipo de tarjeta, no guardada, puntuo 74,7 %. No se midio para este modelo la respuesta tras razonamiento.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada; los pesos en BF16 ocupan 47,9 GB, por lo que se necesita una GPU con al menos esa capacidad mas margen de KV cache (una A100 80 GB es suficiente).
- GPU recomendadas: NVIDIA A100 80 GB (usada para entrenamiento e inferencia de referencia); no se documentan pruebas en H100 ni en GPU de consumo.
- GPU de consumo: no cabe en tarjetas de 24 GB en BF16; no se dispone de datos sobre cuantizacion a 4 u 8 bits para este modelo.
- Despliegue: vLLM 0.28.0 (comando de referencia: `vllm serve <this repository> --max-model-len 16384`). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento, 6.052 tokens/s sostenidos en una A100 80 GB y un pico de 78.583 MiB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FinQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-LFM2.5-24B-A2B-FinQA | 24B totales / 2B activos | No disponible (vLLM a 16384) | 75,0 % exactitud de ejecucion | lfm1.0 | Hugging Face (52 descargas) |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / 2B activos | No disponible | 68,4 % tras razonamiento | lfm1.0 | Hugging Face |
| Otros modelos de la categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye comparativas con otros modelos de razonamiento financiero ni con otros ajustes de FinQA, por lo que la unica comparacion documentada es frente al modelo base.

## Limitaciones y advertencias

- Entrenado en una sola tarea: sus respuestas a preguntas de estilo FinQA son programas, no prosa, y dejan los porcentajes como fraccion (0,2 para 20 %).
- No evaluado mas alla de los dos tests citados (FinQA y PubMedQA).
- No es asesoramiento financiero; la model card remite a las limitaciones del modelo base.
- El prompt de entrenamiento debe reproducirse con exactitud, incluido el parrafo final con la especificacion de operaciones; desviarse del formato puede degradar la calidad de la respuesta.
- El modelo base abre cada respuesta con su etiqueta de razonamiento; este modelo escribe el programa directamente tras esa etiqueta, sin razonamiento y sin etiqueta de cierre. Debe servirse sin parser de razonamiento, porque este archivaria el programa como razonamiento.
- En preguntas que no son de estilo FinQA el modelo sigue razonando primero, con el coste de tokens que ello implica.
- Licencia lfm1.0: es necesario revisar sus terminos antes de un uso comercial; la informacion disponible no detalla las restricciones.
- Solo soporta ingles.
- Un unico entrenamiento y una unica semilla; la variabilidad entre ejecuciones no esta caracterizada (una ejecucion previa puntuo 74,7 % frente al 75,0 % reportado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-LFM2.5-24B-A2B-FinQA
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA
