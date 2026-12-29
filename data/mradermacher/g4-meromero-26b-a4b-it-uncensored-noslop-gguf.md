# mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje de tipo Mixture of Experts (MoE) de aproximadamente 25.233 millones de parametros totales, identificado en los metadatos como A4B (unos 4.000 millones de parametros activos estimados). El modelo base es `alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop`, un ajuste de la familia Gemma 4 orientado a roleplay y escritura creativa, con las restricciones de censura relajadas ("uncensored") y entrenado o depurado para evitar el estilo repetitivo o formulaico ("noslop").

La publicacion corre a cargo de mradermacher, conocido por generar y mantener cuantizaciones estaticas e imatrix de modelos abiertos. El repositorio ofrece el espectro completo de cuantizaciones KK/IQ desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), ademas de ficheros multimodales `mmproj` en f16 y Q8_0, lo que indica que el modelo base soporta entrada multimodal (vision). Esta orientado al despliegue local y a entornos de inferencia en CPU/GPU mixtos mediante llama.cpp, Ollama o vLLM.

Su relevancia actual radica en que combina una arquitectura MoE eficiente en inferencia con un enfoque de contenido sin filtros demasiado restrictivos para generacion creativa, ofreciendo a desarrolladores e investigadores una alternativa abierta (licencia Apache 2.0) para tareas conversacionales y de escritura sin las limitaciones tipicas de los modelos base "aligned".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Gemma 4 |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4 B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj f16 y Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de un modelo base en formato transformers/HF safetensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts de la familia Gemma 4, con aproximadamente 25,2 mil millones de parametros totales y un patron de activacion dispersa indicado por el sufijo "A4B" (unos 4 mil millones de parametros activos por token, cifra no confirmada de forma explicita en la informacion disponible). La naturaleza MoE permite mantener capacidad expresiva elevada con un coste computacional por token mucho menor que un modelo denso del mismo tamano total.

El ajuste "it" indica un proceso de instruction tuning, y las etiquetas "uncensored" y "noslop" apuntan a un entrenamiento adicional orientado a reducir rechazos por contenido sensible y a eliminar patrones de estilo repetitivo o formulaico. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). La presencia de ficheros `mmproj` confirma capacidad multimodal de imagen a texto en el modelo base, aunque no se detallan los detalles del adaptador de vision.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en roleplay y escritura creativa.
- Capacidad multimodal de imagen a texto (via adaptadores `mmproj` en f16 y Q8_0 que acompanan a las cuantizaciones).
- Respuestas con contenido menos restringido que los modelos alineados por defecto ("uncensored").
- Reduccion de patrones de estilo repetitivo o formulaicos ("noslop").
- Generacion de texto multi-turno (etiqueta "conversational").
- Compatible con el formato GGUF y endpoints de inferencia estandar (llama.cpp, Ollama, TGI con GGUF).
- No hay informacion disponible sobre soporte de tool calling, agentes, modo thinking ni capacidades adicionales de codigo o matematicas.

## Casos de uso

- Escritura creativa y roleplay local: el modelo esta explicitamente orientado a generacion narrativa y conversaciones de personaje, sin las restricciones de censura que suelen limitar la naturalidad de los dialogos.
- Prototipado de asistentes conversacionales en ingles con requisitos de contenido flexible, usando cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y memoria.
- Inferencia en hardware de consumo: gracias a las cuantizaciones de 10,7 a 19,2 GB, permite ejecutar un modelo MoE de ~25 B en GPU de gama alta o en configuraciones CPU+GPU via llama.cpp y Ollama.
- Analisis de imagenes con prompts textuales (via los ficheros mmproj) en tareas de descripcion visual o peritaje informal, siempre que la cuantizacion se acompanie del adaptador correspondiente.
- Investigacion sobre efectos de fine-tuning "uncensored" y depuracion de estilo: comparar comportamiento frente al modelo Gemma 4 base o frente a variantes alineadas.
- Generacion de contenido en pipelines offline o entornos con requisitos de soberania de datos, al no depender de APIs de terceros y disponer de licencia Apache 2.0.
- Evaluacion de cuantizaciones: el repositorio incluye la matriz completa de quantizaciones, util para medir degradacion de perplejidad y calidad en funcion del nivel de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-14 GB con Q2_K/Q3, 15-17 GB con Q4_K_S/Q4_K_M (recomendadas), 19-23 GB con Q5/Q6_K, y ~27 GB con Q8_0. Los ficheros `mmproj` anaden 0,9-1,3 GB si se usa la funcionalidad multimodal.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) puede ejecutar Q4_K_M a Q6_K comodamente; A100 40/80 GB y H100 80 GB permiten Q8_0 y batch alto; L40S o RTX A6000 (48 GB) son alternativas solventes.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o Q5; en GPUs de 12-16 GB con Q2_K o Q3_K_S; tambien puede ejecutarse parcialmente en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, TGI (con soporte GGUF), y vLLM solo si se dispone de la version safetensors del modelo base.
- Latencia y throughput estimados: no disponible. Como referencia estructural, al ser MoE con ~4 B activos, el coste por token es menor que el de un denso de 25 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| G4-MeroMero-26B-A4B-it-uncensored-noslop (este) | ~25,2 B (MoE) | no disponible | Apache 2.0 | Enfoque roleplay/creativo sin filtros |
| Modelo base alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop | ~25,2 B | no disponible | Apache 2.0 | Version sin cuantizar (safetensors) |
| Gemma 4 base (sin fine-tuning) | segun variante | no disponible | Gemma Terms | Referencia de rendimiento general y alineacion |
| Llama-family MoE equivalentes (Mixtral 8x7B, etc.) | 46,7 B (Mixtral) | 32k (Mixtral) | Apache 2.0 | Referencia de mercado, distinto tamano y licencia |

No se dispone de datos comparativos de rendimiento publicados; la comparacion anterior es estructural y ligada a la disponibilidad de cada modelo.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el comportamiento en castellano u otros idiomas no esta verificado y puede degradarse.
- La relicencia "uncensored" implica ausencia de filtros de seguridad: es responsabilidad del operador aplicar moderacion en produccion, especialmente en escenarios de cara al usuario.
- Riesgo de alucinacion: no hay datos de evaluacion factual; como todo modelo generativo de 25 B, puede inventar hechos, citas o codigo.
- Ventana de contexto no documentada: imposible planificar tareas de contexto largo sin mediciones previas.
- Los cuantizados Q2_K y Q3 (10,7-13,9 GB) producen degradacion de calidad perceptible; solo recomendables en entornos muy restringidos en memoria.
- Los ficheros `mmproj` requieren coincidencia con la cuantizacion base; usar adaptadores de distinta precision puede afectar a la calidad multimodal.
- Repositorio de 184,9 GB: la descarga completa del conjunto de cuantizaciones no es practica para la mayoria de usuarios; conviene descargar unicamente la variante deseada.
- Aunque la licencia es Apache 2.0, las obligaciones del modelo Gemma 4 subyacente deben revisarse si se redistribuye o se usa comercialmente.
- No se han encontrado documentos adicionales sobre el proceso de fine-tuning (datasets, metodologia), lo que dificulta la auditabilidad del ajuste.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF
- Modelo base sin cuantizar: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones GGUF (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Patrocinador del trabajo: https://www.nethype.de/
