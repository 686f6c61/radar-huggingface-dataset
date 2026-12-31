# mradermacher/Smaug-Llama-3.3-70B-Instruct-Faithful-i1-GGUF

## Resumen

Smaug-Llama-3.3-70B-Instruct-Faithful-i1-GGUF es un repositorio de cuantizaciones GGUF en formato imatrix (denominadas "i1") del modelo abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful, publicadas por el cuantizador mradermacher. El modelo subyacente es un ajuste fino de Llama 3.3 de 70.000 millones de parámetros orientado a resumen extractivo con alta fidelidad al documento fuente y a la reducción de alucinaciones, según las etiquetas del repositorio (summarization, faithfulness, hallucination, dial).

La relevancia de este repositorio es practica: pone a disposicion cuantizaciones de baja precision (Q2 a Q6, incluyendo variantes IQ) generadas con matriz de importancia, lo que permite ejecutar un modelo de 70B en hardware de consumo con llama.cpp u Ollama. El propio repositorio contiene unicamente el fichero imatrix (0,2 GB) y las etiquetas de las cuantizaciones planificadas; el autor remite a una pagina externa para la lista completa de ficheros y a un repositorio hermano con cuantizaciones estaticas.

Al tratarse de un modelo derivado de Llama 3.3, hereda la licencia Llama 3.3 de Meta y el soporte linguistico principal en ingles. No se han publicado resultados de benchmarks ni datos detallados de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.3 70B; detalles especificos no disponibles) |
| Parametros totales | 70.000 millones (modelo base); metadatos del Hub: 12.459.120 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K (imatrix, i1) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 (Llama 3.3 de Meta) |
| Formato de pesos | GGUF (cuantizado); fichero imatrix incluido para crear cuantizaciones propias |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de Llama 3.3 70B Instruct realizado por abacusai, orientado a tareas de resumen con fidelidad al texto fuente (faithfulness) y mitigacion de alucinaciones, segun las etiquetas de la model card. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO u otras. La arquitectura interna concreta (numero de capas, cabezas de atencion, uso de GQA, ventana de contexto) tampoco esta detallada en la informacion proporcionada.

El proceso de cuantizacion de mradermacher aplica matriz de importancia (imatrix) para generar las variantes i1, una tecnica que reduce el error de cuantizacion en capas sensibles y suele ofrecer mejor perplejidad que las cuantizaciones estaticas del mismo tamano. El repositorio incluye el fichero imatrix (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones, y las etiquetas indican tambien un origen de tipo nicoboss para el calculo de dicha matriz.

## Capacidades

- Generacion de texto en ingles y resumen de documentos con enfasis en fidelidad al contenido original.
- Mitigacion de alucinaciones en tareas extractivas, segun la orientacion declarada del modelo base.
- Seguimiento de instrucciones (variante Instruct del modelo base).
- Capacidad de razonamiento y codigo heredada de Llama 3.3 70B, aunque no documentada especificamente en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Resumen de articulos y documentos tecnicos en ingles: el enfasis del ajuste en faithfulness lo hace adecuado para tareas donde no se puede introducir informacion ajena al original, como resumenes de informes o actas.
- Generacion de resumenes de noticias o informes financieros en pipelines batch: con cuantizaciones Q4_K_M o Q5_K_M puede desplegarse en un servidor con una GPU de 48 GB y procesar documentos encolados.
- Verificacion de fidelidad de resumenes generados por otros modelos: el modelo puede actuar como juez o generador de referencia para evaluar si un resumen introduce hechos no presentes en la fuente.
- Ejecucion local en estaciones de trabajo con llama.cpp: las variantes Q2 a Q4 permiten probar un 70B en GPU de 24 GB (RTX 4090) con contexto reducido, util para experimentacion e investigacion en hogar.
- Integracion en aplicaciones de lectura asistida en ingles: resumir correos, papers o documentacion tecnica manteniendo trazabilidad al texto original.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix incluido y las variantes publicadas permiten medir el impacto de la cuantizacion en tareas de resumen y medir la degradacion de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un 70B en Q4_K_M ronda los 40-43 GB; Q2_K ronda los 25-27 GB; Q5_K_M ronda los 48-50 GB; Q6_K ronda los 56-58 GB (estimaciones estandar para 70B en GGUF, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 24-48 GB para cuantizaciones Q4 y superiores.
- Cabe en GPU de consumo: las variantes Q2_K e IQ2 permiten carga parcial u offload a CPU en RTX 4090 (24 GB) o similares, con contexto reducido; no cabe completo en una unica GPU de 24 GB en cuantizaciones de calidad razonable.
- Despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui o vLLM (vLLM con GGUF es experimental); endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Llama-3.3-70B-Instruct-Faithful (i1-GGUF) | 70B | No disponible | Resumen fiel en ingles | Llama 3.3 | GGUF en HF (mradermacher) |
| abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful | 70B | No disponible | Modelo base sin cuantizar | Llama 3.3 | Safetensors en HF |
| Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF (mradermacher) | 70B | No disponible | Cuantizaciones estaticas | Llama 3.3 | GGUF en HF |
| Llama 3.3 70B Instruct | 70B | 128k (segun Meta) | Generacion general | Llama 3.3 | HF, GGUF multiplos |

La comparativa de rendimiento entre estas variantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene el fichero imatrix (0,2 GB) en el momento de la consulta; los ficheros GGUF de las cuantizaciones anunciadas no aparecen listados en el contenido proporcionado.
- El modelo esta orientado principalmente al ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion reducido por diseno pero no eliminado; el ajuste busca fidelidad en resumen, no es una garantia en todos los dominios.
- Licencia Llama 3.3: uso comercial permitido con condiciones (politica de uso aceptable e inclusos de atribucion de Meta); conviene revisar los terminos completos antes de produccion.
- Las cuantizaciones de baja precision (Q2, IQ2) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No se dispone de datos de contexto, benchmarks ni composicion del dataset de entrenamiento.
- El campo "Parametros de pesos completos" del Hub muestra 12.459.120, cifra incoherente con un modelo de 70B, probablemente derivada de los tensores del fichero imatrix; no debe interpretarse como el tamano real del modelo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Smaug-Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Smaug-Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
