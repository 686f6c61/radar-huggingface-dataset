# needmorevramog/LFM3-1.7B-FITQ-4.0bpw

## Resumen

LFM3-1.7B-FITQ-4.0bpw es una conversión cuantizada del checkpoint LiquidAI/LFM3-1.7B, publicada por el usuario needmorevramog. No se trata de un modelo nuevo, sino de una versión comprimida del modelo original de Liquid AI empleando el formato FITQ 1.0 con un objetivo de 4.0 bits por peso y el ajuste `--quality max`. El resultado es un único archivo de pesos de 1.261 GB que reduce aproximadamente a la mitad el espacio ocupado respecto al checkpoint BF16 original, manteniendo una fidelidad alta frente a este.

El modelo base LFM3-1.7B pertenece a la familia LFM3 de Liquid AI, con 1.700 millones de parámetros y orientación a generación de texto y conversación. La cuantización busca facilitar el despliegue en entornos con VRAM limitada sin renunciar de forma significativa a la calidad de las predicciones, algo relevante para desarrolladores que quieren ejecutar el modelo en GPUs de consumo o en infraestructura de bajo coste.

La relevancia de esta ficha radica en que documenta una alternativa de despliegue práctica del modelo original: el autor publica métricas de evaluación held-out frente a BF16, lo que permite valorar el coste real de la compresión. El repositorio tiene un tamaño de 1,3 GB y se distribuye bajo la LFM Open License v1.0, la misma que el modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM3 de Liquid AI; detalles no incluidos en la informacion proporcionada) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la calibracion uso filas de 2.048 tokens, no implica limite del modelo) |
| Tipos de cuantizacion | FITQ 1.0 a 4.0 bits por peso (objetivo), ajuste `--quality max` |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | FITQ 1.0 (archivo unico `.fitq`, 1.261 GB); requiere runtime FITQ compatible con LFM3 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3-1.7B (tipo de transformer, atencion, composicion del dataset ni fases de alineamiento como RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: el checkpoint BF16 original se convirtio a FITQ 1.0 con un objetivo de 4.0 bits por peso. La calibracion se realizo con 256 filas ininterrumpidas de 2.048 tokens cada una, lo que da un corpus de calibracion de aproximadamente 524.288 tokens.

El autor realizo una evaluacion held-out comparando las predicciones del modelo cuantizado (FITQ A8) con el checkpoint BF16 sobre 41.909 posiciones de token de asistente, distribuidas en 32 conversaciones de hasta 2.048 tokens. Los resultados indican una fidelidad alta: la coincidencia top-1 con BF16 es del 94,86%, la prediccion top de BF16 aparece en el top-5 de FITQ en el 99,95% de los casos, y la perplejidad pasa de 1,5510 a 1,5792 (+1,82%). La divergencia KL media hacia delante es de 0,019224 nats/token. Estos datos sugieren que la compresion introduce una degradacion medible pero contenida en la distribucion de salida.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation y el modelo esta etiquetado como conversational.
- Razonamiento y codigo: no se documentan capacidades especificas en la informacion proporcionada; dependen del modelo base LFM3-1.7B.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Fidelidad de cuantizacion: mantiene la prediccion top-1 de BF16 en el 94,86% de las posiciones evaluadas y la top-5 en el 99,95%.

## Casos de uso

- Despliegue en GPUs de consumo: el archivo FITQ ocupa 1.261 GB, por lo que el modelo puede residir en GPUs con 4-8 GB de VRAM, algo inviable con el checkpoint BF16 completo. Adecuado para prototipado local en equipos de desarrollo.
- Chatbots de asistencia en entornos con recursos limitados: al ser un modelo conversacional de 1.700 millones de parametros, puede gestionar dialogos multi-turno en servidores modestos o incluso en portatiles, siempre que se disponga de un runtime FITQ compatible.
- Evaluacion comparativa de cuantizaciones: las metricas held-out publicadas (KL, perplejidad, acuerdo top-1) permiten usar este modelo como referencia para estudiar el impacto de FITQ 1.0 frente a BF16 en tareas de generacion.
- Prototipado de pipelines de generacion de texto: util para validar prompts y flujos conversacionales antes de migrar a un checkpoint mayor o a la version BF16.
- Inferencia en entornos edge o contenedores con cuotas de memoria estrictas: el tamano reducido del archivo facilita empaquetar el modelo en imagenes de contenedor ligeras.
- Educacion e investigacion: permite experimentar con un modelo de la familia LFM3 sin necesidad de hardware de datacenter, con la ventaja de contar con una evaluacion de fidelidad documentada frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente publica metricas de fidelidad de la cuantizacion frente al checkpoint BF16:

| Metrica | Resultado |
|---|---:|
| Acuerdo top-1 con BF16 | 94,86% |
| Prediccion top de BF16 en top-5 de FITQ | 99,95% |
| Divergencia KL media hacia delante | 0,019224 nats/token |
| KL hacia delante p95 / p99 | 0,083349 / 0,199154 nats/token |
| Divergencia KL media inversa | 0,019188 nats/token |
| Cambios de alta confianza (prob. BF16 >= 90%) | 4 / 22.352 (0,0179%) |
| Perplejidad BF16 -> FITQ | 1,5510 -> 1,5792 (+1,82%) |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo FITQ pesa 1.261 GB; con overhead de runtime y cache KV, se estima un consumo en torno a 2-4 GB de VRAM para contextos moderados (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) deberia poder alojar los pesos; GPUs de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, segun el tamano del archivo.
- Opciones de despliegue: requiere un runtime FITQ 1.0 que soporte LFM3. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, por lo que estas opciones no estan confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-FITQ-4.0bpw | 1.700 M | No disponible | FITQ 1.0 (1.261 GB) | LFM Open License v1.0 | Hugging Face (needmorevramog) |
| LiquidAI/LFM3-1.7B (BF16) | 1.700 M | No disponible | BF16 | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Alternativas de ~1.7B en otros formatos cuantizados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base LFM3-1.7B.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; la cuantizacion anade una pequena degradacion (perplejidad +1,82%, cambios de alta confianza del 0,0179%).
- Limitaciones de contexto o idioma: no se declaran idiomas ni longitud de contexto en el repositorio; la calibracion uso secuencias de 2.048 tokens, lo que no garantiza el comportamiento mas alla de esa longitud.
- Restricciones de licencia: se distribuye bajo la LFM Open License v1.0, que puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE incluido antes de desplegar en produccion.
- Dependencia de runtime: requiere un runtime FITQ 1.0 compatible con LFM3; no se confirma soporte en herramientas de inferencia habituales, lo que puede limitar la portabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni soporte del autor del modelo base; el mantenimiento no esta garantizado.
- Verificacion de integridad: el autor proporciona un archivo `.sha256` para comprobar la descarga; conviene ejecutarlo antes de usar los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/needmorevramog/LFM3-1.7B-FITQ-4.0bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: archivo LICENSE incluido en el repositorio (LFM Open License v1.0)
