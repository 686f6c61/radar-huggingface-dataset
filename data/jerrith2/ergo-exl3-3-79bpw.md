# Jerrith2/Ergo-EXL3-3.79bpw

## Resumen

Ergo-EXL3-3.79bpw es una cuantización de precisión mixta del modelo Ergo de Amazon, publicada por el usuario Jerrith2 en formato EXL3 (exllamav3). El modelo base, Amazon-FMR/Ergo-bf16, es un transformer de arquitectura MoE (mezcla de expertos) orientado a generación de texto y código, y esta versión lo comprime a una media de 3,7885 bits por peso para reducir su huella de memoria manteniendo la estructura de expertos enrutados.

El pack ocupa 532,7 GB repartidos en 65 ficheros safetensors y está dimensionado para ejecutarse en seis máquinas con 128 GB de memoria unificada cada una (seis DGX Spark), sin caber en cuatro. La receta asigna 2, 3 y 4 bits a los expertos enrutados según la capa, y 6 bits a las matrices de atención, al experto compartido, a la feed-forward densa de la capa 0 y a la cabeza de salida.

Su relevancia es doble: por un lado demuestra una metodología de cuantización basada en medidas de error publicadas por un pack anterior (3,25 bpw) para asignar bits donde más reducen el error ponderado; por otro, documenta con transparencia qué se ha medido (métricas de calibración frente a BF16) y qué no (benchmarks de tarea y comparación held-out), lo que lo convierte en un caso útil para quienes evalúan despliegues de modelos grandes cuantizados en clústeres de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados por capa; el modelo base es Amazon-FMR/Ergo-bf16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`; anchos de 2, 3, 4 y 6 bits por tensor; media de 3,7885 bits por peso |
| Idiomas soportados | en (inglés) |
| Licencia | amazon-ergo-open-weight-license (Amazon Ergo Open-Weights License) |
| Formato de pesos | safetensors (EXL3, layout `ergoq-1`, un fichero por capa más `top.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados por capa y ocho cabezas key/value, según se deduce de la descripción del reparto entre seis rangos en la sección de serving. La capa 0 contiene una feed-forward densa en lugar de expertos. La cuantización EXL3 almacena un fichero `layer-NNN.safetensors` por capa (atención, experto compartido y 256 expertos enrutados) y un `top.safetensors` con el embedding de tokens, la normalización final y la cabeza de salida. El codebook es `mul1` y el layout `ergoq-1`, heredado del pack de 3,25 bpw.

La receta de bits se derivó de las mediciones publicadas por el pack HawkBearPig/Ergo-EXL3-3.25bpw: sus pesos de error por capa y sus errores por ancho de experto, interpolados entre las nueve capas que publica. Partiendo de esa receta, se añadieron bits de uno en uno donde eliminaban más error ponderado, hasta el presupuesto de memoria de seis nodos. Las capas 1 a 8 conservan los anchos del pack de 3,25 bpw, las capas 9 a 15 suben gradualmente y las capas 16 a 63 almacenan ambas matrices de experto a 4 bits. La estimación resultante es un error ponderado de experto de 0,36 veces el de la receta de 3,25 bpw. La calibración usó 96 filas de 2.048 tokens, menos que las 720 filas del pack anterior, por limitaciones de una única GPU de 32 GB; el autor advierte que esto hace a los expertos algo más ruidosos por bit. No se documentan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`) y las etiquetas `conversational` y `text-generation`.
- Generación de código: la etiqueta `coding` y la comparación held-out mencionada en la model card (chat, tool calls, código, escritura técnica y prosa) indican capacidades de programación en el modelo base.
- Tool calling / function calling: mencionado explícitamente entre las categorías de la comparación held-out del pack de 3,25 bpw, aunque no se ha ejecutado para este pack.
- Razonamiento multi-paso y uso como agente: no confirmado con benchmarks en la información disponible.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue de inferencia de un MoE grande en clúster de memoria unificada: el pack está dimensionado para seis nodos de 128 GB (seis DGX Spark) y se sirve con dgpp, lo que permite ejecutar un modelo que no cabría en configuraciones de cuatro nodos. Adecuado para laboratorios con hardware de memoria unificada y necesidad de un modelo grande cuantizado.
- Generación de código asistida en pipelines internos: la orientación del modelo base a código y tool calling permite integrarlo en flujos de autocompletado o revisión, siempre que se valide la calidad con benchmarks propios, ya que el pack no los incluye.
- Experimentación con cuantización de precisión mixta: los scripts incluidos (`tools/make_recipe.py`, `tools/apply_port.py`, `tools/compare_reports.py`) sirven como referencia para reproducir la metodología de asignación de bits basada en error ponderado por capa.
- Servicio de chat conversacional en inglés: el pipeline `text-generation` y la etiqueta `conversational` lo hacen apto para asistentes en inglés, con la advertencia de que la calidad frente a BF16 solo está medida en texto de calibración.
- Investigación sobre degradación por cuantización: las métricas de `quantization_report.json` (KL de 0,0481 nats por token, 95,22 % de coincidencia en la predicción top, perplejidad 5,3222 frente a 5,3129 en BF16) permiten estudiar el impacto de anchos de 2 a 4 bits en expertos enrutados.
- Evaluación de servidores de inferencia para MoE distribuidos: el caso de dgpp con reparto desigual de cabezas key/value entre seis rangos es un escenario concreto para probar runtimes que soporten EXL3 y arquitecturas MoE con reparto no uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la información disponible. El autor indica explícitamente que no se ha ejecutado ningún benchmark de tarea ni la comparación held-out del pack de 3,25 bpw. Las únicas métricas son las de calibración frente a BF16:

| Metrica | Este pack |
|---|---:|
| Tokens evaluados | 196.512 |
| KL frente a BF16 (nats por token) | 0,0481 (mediana 0,0019) |
| Coincidencia de la predicción top con BF16 | 95,22 % |
| Perplejidad BF16 / este pack | 5,3129 / 5,3222 |
| Error de estado oculto tras la última capa (mediana) | 7,8 % |
| Error de pesos de la cabeza de salida | 0,0217 |

El autor advierte que estas cifras son sobre texto de calibración y favorecen a cualquier pack EXL3. El pack de 3,25 bpw reporta 0,057, 94,6 % y una brecha de perplejidad del 0,35 % en sus propias filas de calibración (720 filas), pero no es una comparación equivalente.

## Requisitos de hardware

- Tamaño del pack: 532,7 GB en 65 ficheros safetensors, el mayor de 10,2 GB.
- VRAM/memoria: dimensionado para seis máquinas con 128 GB de memoria unificada cada una (seis DGX Spark); no cabe en cuatro nodos.
- GPU: el autor construyó el pack en una única RTX 5090 de 32 GB (con expertos y flujo de calibración en RAM del sistema), pero la inferencia requiere el clúster de seis nodos.
- Cabe en GPU consumer: no para inferencia completa; la construcción sí se hizo en una RTX 5090.
- Despliegue: dgpp (versión 0.4.0 sirve Ergo en uno, dos o cuatro nodos; seis requiere los cambios de "uneven-world" descritos en la sección Serving). exllamav3 no tiene la arquitectura Ergo y `transformers` no lee EXL3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jerrith2/Ergo-EXL3-3.79bpw | no disponible | no disponible | EXL3, 3,7885 bpw, 532,7 GB | Amazon Ergo Open-Weights License | Hugging Face (subida en curso según la model card) |
| HawkBearPig/Ergo-EXL3-3.25bpw | no disponible | no disponible | EXL3, 3,25 bpw | Amazon Ergo Open-Weights License | Hugging Face |
| Amazon-FMR/Ergo-bf16 | no disponible | no disponible | BF16 | Amazon Ergo Open-Weights License | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La subida del pack estaba en curso en el momento de la ficha: la model card indica que faltan ficheros por llegar y que el pack está completo cuando la nota desaparezca y los 65 safetensors coincidan con `SHA256SUMS`.
- No se ha ejecutado ningún benchmark de tarea ni la comparación held-out frente a MXFP4; la calidad real en chat, código y tool calling no está medida.
- Las métricas de calibración favorecen al pack y no equivalen a una evaluación held-out.
- La calibración usa 96 filas frente a las 720 del pack de 3,25 bpw, lo que según el propio autor eleva el ruido por bit de los expertos (la model card del pack anterior estima una reducción de error del 2 al 7 % al duplicar el conjunto de calibración).
- Solo soporta inglés.
- Requiere hardware específico (seis nodos de 128 GB de memoria unificada) y un runtime con soporte de la arquitectura Ergo y del formato EXL3; ni exllamav3 ni `transformers` sirven directamente.
- La licencia Amazon Ergo Open-Weights License impone condiciones propias; debe revisarse `LICENSE.md` antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Jerrith2/Ergo-EXL3-3.79bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Pack de referencia 3.25 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Runtime dgpp: https://github.com/HawkBearPig/dgpp
- exllamav3: https://github.com/turboderp-org/exllamav3
