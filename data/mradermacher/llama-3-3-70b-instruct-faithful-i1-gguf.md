# mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF

## Resumen

Llama-3.3-70B-Instruct-Faithful-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful, una variante afinada de Llama-3.3-70B-Instruct orientada a resumen fiel y a la reduccion de alucinaciones. El modelo resuelve el problema de la summarization con baja fidelidad factual: en tareas donde el resumen debe ceñirse estrictamente al contenido fuente, una variante entrenada específicamente para faithfulness evita introducir afirmaciones no sustentadas por el documento original.

El modelo cuenta con 70.553.706.560 parametros (~70,5 B) y se distribuye exclusivamente en formato GGUF, con cuantizaciones de tipo i1/weighted-imatrix e imatrix, lo que permite ejecutarlo en hardware de consumo y en servidores con GPUs de baja VRAM mediante llama.cpp y motores compatibles. Su pipeline en Hugging Face es `summarization` y esta orientado al idioma ingles. Esta es la cuantizacion i1 (imatrix), diferenciada de las cuantizaciones estaticas publicadas por el mismo autor en otro repositorio, que suelen ofrecer mejor calidad por tamanio en rangos medios.

Es relevante ahora porque combina un modelo grande de 70B con una especializacion signifcativa en reduccion de alucinaciones en summarization, un caso de uso critico en entornos legales, financieros o de soporte, y lo hace accesible mediante cuantizaciones que caben en una o dos GPUs de consumo con tecnicas de descarga de capas a CPU o diseno segmentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo tipo Llama-3.3 (decoder-only) |
| Parametros totales | 70.553.706.560 (~70,5 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; tambien imatrix.gguf |
| Idiomas soportados | en |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (tambien pesos base safetensors en el modelo origen) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Llama-3.3-70B-Instruct de Meta AI, un transformer decoder-only de 70,5 B parametros, sin mezcla de expertos (dense). La variante Smaug-Llama-3.3-70B-Instruct-Faithful, publicada por Abacus.AI, se obtiene mediante ajuste fino del modelo instructivo con datos orientados a fidelidad en summarization y reduccion de alucinaciones, presumiblemente un dataset especifico de tipo DIAL (segun los tags del repositorio: `dial`, `faithfulness`, `hallucination`). No se dispone de detalles publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO adicional en la model card proporcionada.

Las cuantizaciones son generadas por mradermacher con el metodo `i1`, que emplea pesos de importancia derivados de un fichero imatrix (importancia por tensor) para minimizar la perdida de calidad en cuantizaciones agresivas. El autor incluye un grafico de comparacion de perplejidad (ikawrakow) que muestra las diferencias entre tipos de cuantizacion, pero no se han publicado resultados de benchmarks en la informacion disponible para esta variante especifica.

## Capacidades

- Generacion de texto y summarization en ingles, con enfasis en fidelidad al documento fuente y reduccion de alucinaciones.
- Conversacion multi-turno y instrucciones en ingles.
- Razonamiento complejo y tareas de lenguaje natural derivadas de Llama-3.3-70B-Instruct.
- Generacion de codigo (heredada del modelo base instructivo, no verificada en la model card).
- Capacidades matematicas y de razonamiento cuantitativo (heredades del modelo base, no documentadas en la model card).
- No hay evidencia de soporte de tool calling/function calling en esta variante; heredada de Llama-3.3-Instruct pero no documentada.
- No hay evidencia de vision ni audio.
- Capacidades multilingues: solo en.

## Casos de uso

- Resumen de documentos legales y contractuales: el modelo puede condensar contratos, sentencias o clausulas manteniendo las afirmaciones ancladas al texto fuente, lo que reduce el riesgo de modificaciones no sustentadas en el contrato original durante la revision.
- Summarization de informes financieros y memorias anuales: permite extraer resumenes de cuentas, riesgos y notas al pie con menor probabilidad de inventar cifras o introduce hechos inexistentes en el documento.
- Generacion de actas y resumenes de reuniones transcritas: puede procesar transcripciones largas y producir resumenes fieles con puntos de accion, utiles en herramientas de productividad empresarial.
- Redaccion de resumenes para revision sistematica en investigacion: resume articulos cientificos completos manteniendo terminologia y conclusiones del documento sin extrapolaciones, ideal cuando se necesita trazabilidad factual.
- Preprocesamiento de contenido para RAG: comprimir documentos largos recuperados por un sistema de recuperacion aumentada antes de pasarlos a un modelo con contexto limitado, conservando la fidelidad de los hechos.
- Moderacion y verificacion de resumenes generados por otros sistemas: el modelo puede ser usado para comprobar si un resumen existente introduce afirmaciones no presentes en el texto fuente, gracias a su entreno en faithfulness.
- Generacion de fichas tecnicas y documentacion a partir de documentos fuente: en entornos de ingenieria, resumir manuales o especificaciones en fichas estructuradas sin inventar parametros.
- Integracion en pipelines locales de procesamiento documental: al ser GGUF, puede ejecutarse en estaciones de trabajo sin GPU dedicada o con una RTX 4090, permitiendo resumir lotes de documentos confidenciales sin salida a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. El rango va de 15,4 GB (i1-IQ1_S) a 58,0 GB (i1-Q6_K), pasando por 40,4 GB (i1-Q4_K_S) y 42,6 GB (i1-Q4_K_M), las recomendadas en relacion calidad/tamanio.
- GPU recomendadas: para i1-Q4_K_M (~42,6 GB) se necesitan al menos 48 GB, por ejemplo A6000, A100 80GB, H100, o dos RTX 4090 (48 GB en total) con descarga de capas a CPU. Para i1-IQ3_S (~31 GB) o i1-Q3_K_S cabe en una GPU de 32 GB (gama pro) o en una RTX 4090 con offload parcial.
- Cabe en consumer GPU: solo en configuraciones multi-GPU o con descarga de capas a CPU. Una unica RTX 4090 (24 GB) requiere cuantizaciones de 2 bits (i1-IQ2_XXS, 19,2 GB) o incluso i1-Q2_K_S (24,6 GB, muy justo); los 4 bits (~42,6 GB) no caben en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp (recomendado para GGUF), Ollama, LM Studio, text-generation-webui, y motores que soportan GGUF; vLLM y TGI no cargan GGUF directamente (requieren conversion a safetensors/FP16/INT4).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En A100 80GB con i1-Q4_K_M y llama.cpp se espera un throughput tipico de decenas de tokens/segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF | 70,5 B | no disponible | llama3.3 | GGUF | no disponible (benchmarks) |
| abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful | 70,5 B | no disponible | llama3.3 | safetensors | no disponible (benchmarks) |
| mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF (cuantizaciones estaticas) | 70,5 B | no disponible | llama3.3 | GGUF | no disponible (benchmarks) |
| Llama-3.3-70B-Instruct (Meta) | 70,5 B | 128K (en la ficha oficial de Llama 3.3) | llama3.3 | safetensors/GGUF | ampliamente documentado en benchmarks publicos, pero no de esta variante |

Nota: no se dispone de comparativas de rendimiento publicadas en la informacion proporcionada. La diferencia principal frente al modelo base es la especializacion en faithfulness/summarization; frente a las cuantizaciones estaticas, las i1 suelen ofrecer ventajas de calidad en cuantizaciones bajas por el uso de imatrix.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos de Llama-3.3-70B-Instruct y de los datos de ajuste; no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: aunque el ajuste busca reducirla en summarization, no la elimina; en escenarios no entrenados (preguntas abiertas, generacion creativa) puede aparecer.
- Limitaciones de idioma: solo ingles (`en`), por lo que no es adecuado para textos en castellano u otros idiomas.
- Contexto: longitud maxima no documentada en la model card; el modelo base soporta hasta 128K tokens, pero el autor no lo confirma para esta variante.
- Restricciones de licencia: Llama 3.3 Community License; uso comercial permitido bajo condiciones (atribucion, inclusion de texto de licencia, ciertos umbrales de usuarios activos); legalmente requiere revision antes de produccion.
- Cuantizaciones extremadamente bajas (IQ1, Q2) degradan la calidad de manera significativa y no se recomiendan para produccion salvo recursos muy limitados.
- Los quants i1 requieren un proceso de generacion adicional (imatrix), pero el archivo de salida ya es directamente usable en llama.cpp; no es necesaria conversacion adicional.
- Es una derivacion cuantizada; para resultados de maxima calidad se recomienda usar el modelo original en FP16/BF16 si los recursos lo permiten.
- No hay evidencia documentada de soporte de tool calling o function calling en esta variante; no asumirlo en produccion sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Pagina de descargas y overview: https://hf.tst.eu/model#Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Modelo base (Abacus.AI): https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
