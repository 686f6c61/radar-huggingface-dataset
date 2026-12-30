# mradermacher/Phi4.React.Turn.V2.Full-GGUF

## Resumen

Phi4.React.Turn.V2.Full-GGUF es la coleccion de cuantizaciones GGUF estaticas, generadas por mradermacher, del modelo Quazim0t0/Phi4.React.Turn.V2.Full. El modelo base es un ajuste fino de la familia Phi-4 de Microsoft (14.659.507.200 parametros), orientado a razonamiento conversacional y entrenado sobre conjuntos de datos de trazas de pensamiento como OpenThoughts-114k, Bespoke-Stratos, Sky-T1 y un dataset propio de razonamiento sobre la ley de Benford. La cuantizacion GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y sus derivados (Ollama, LM Studio, etc.).

La relevancia de esta publicacion es practica: el modelo base solo esta disponible en precision completa (unos 100 GB en el repositorio entre todas las variantes), mientras que esta coleccion ofrece desde quants Q2_K de 5,7 GB hasta Q8_0 de 15,7 GB, con opciones intermedias recomendadas (Q4_K_M, 9,0 GB) que caben en GPU de consumo de 12 GB de VRAM. La licencia declarada es Apache 2.0 y el idioma soportado es unicamente ingles. No hay benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de la familia Phi-4 de Microsoft; detalles de capas y atencion no disponibles) |
| Parametros totales | 14.659.507.200 (aproximadamente 14,7 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1 con imatrix en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos originales del modelo base en formato Hugging Face no estan detallados en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo base Quazim0t0/Phi4.React.Turn.V2.Full parte de la arquitectura de la familia Phi-4 de Microsoft, un transformer denso de aproximadamente 14,7 mil millones de parametros. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (MHA/GQA) ni longitud de contexto de entrenamiento en la documentacion proporcionada.

El ajuste fino documentado en la model card emplea cinco conjuntos de datos: bespokelabs/Bespoke-Stratos-17k, bespokelabs/Bespoke-Stratos-35k, NovaSky-AI/Sky-T1_data_17k, open-thoughts/OpenThoughts-114k y Quazim0t0/BenfordsLawReasoningJSON. Todos ellos estan orientados a datos de razonamiento con trazas de pensamiento (etiquetas think), lo que sugiere que el ajuste busca reforzar la capacidad de razonamiento explicito y la respuesta conversacional en ese formato. No se documenta si hubo etapas de RLHF, DPO u otro tipo de alineacion posterior, ni el numero total de tokens de entrenamiento del ajuste. Las cuantizaciones aqui publicadas son estaticas (convert_type: hf, quantize_version 2) y existe un repositorio paralelo con quants ponderados/imatrix (i1) de mayor calidad para tamanos equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (etiqueta conversational en el Hub).
- Razonamiento explicito mediante trazas de pensamiento (etiquetas think), entrenadas con datasets dedicados a reasoning.
- Razonamiento matematico y logico derivado de datasets como OpenThoughts-114k, Sky-T1 y el conjunto especifico de ley de Benford.
- Compatible con Text Generation Inference (TGI) y con el ecosistema llama.cpp al publicarse en GGUF.
- Posible soporte de function calling o modo agente: no confirmado en la informacion disponible.
- Capacidades vision, audio o multimodal: no disponibles en la informacion proporcionada.
- Multilingue: limitado a ingles (language: en en los metadatos).

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso mostrando el razonamiento intermedio, entrenado sobre datos de reasoning tipo OpenThoughts y Sky-T1, lo que facilita depuracion y verificacion del proceso.
- Asistentes conversacionales de investigacion en ingles: con 14,7 mil millones de parametros en cuantizacion Q4_K_M (9,0 GB) se puede desplegar un asistente de proposito general en una estacion de trabajo con una RTX 4090, cubriendo dialogos largos multi-turno.
- Evaluacion y prototipado offline de modelos de razonamiento: el formato GGUF permite probar el modelo en llama.cpp o Ollama sin acceso a internet ni infraestructura de GPU en la nube, util para investigadores.
- Generacion de explicaciones sobre fenomenos estadisticos: al haberse ajustado sobre BenfordsLawReasoningJSON, es aplicable a tareas educativas de explicacion del principio de Benford y distribuciones no uniformes.
- Integracion en aplicaciones de escritorio con recursos limitados: la variante Q4_K_S (8,5 GB) o IQ4_XS (8,2 GB) permite ejecutar el modelo en GPU de 8-12 GB o incluso en CPU con cuantizacion Q3_K_M (7,3 GB), adecuado para herramientas locales.
- Base para fine-tuning posterior: al mantener licencia Apache 2.0 y parametros originales, el modelo permite derivaciones comerciales sin restricciones copyleft, aunque el idioma limitado a ingles restringe su uso en mercados hispanohablantes sin ajuste adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el tamano del archivo GGUF): 5,7 GB en Q2_K, 7,3 GB en Q3_K_M, 9,0 GB en Q4_K_M, 10,5 GB en Q5_K_M, 12,1 GB en Q6_K y 15,7 GB en Q8_0. A esas cifras hay que anadir la memoria del contexto (KV cache) y overheads de runtime.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o RTX 4080 (16 GB); para Q8_0, una RTX 4090 sobra; para despliegues en servidor, A100 40/80 GB o H100 permiten precision completa y mayor contexto.
- Cabe en GPU de consumo: si. Ejemplos: RTX 3060 12 GB o RTX 4070 12 GB con Q4_K_M (9,0 GB) o IQ4_XS (8,2 GB); RTX 4060 Ti 8 GB solo con Q3_K_M o inferiores; GPU de 16-24 GB (RTX 4080, 4090) pueden usar Q6_K o Q8_0.
- Alternativa CPU: las variantes Q2_K y Q3_K_S pueden ejecutarse con llama.cpp en CPU con RAM suficiente (mas de 8-10 GB), con latencias mas altas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (el repositorio indica endpoints_compatible y library_name transformers) y cualquier runtime que consuma GGUF.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa típica de modelos de 14B en Q4_K_M sobre RTX 4090, se suelen obtener decenas de tokens por segundo, pero este dato no aparece en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Phi4.React.Turn.V2.Full-GGUF (este) | 14,7B | No disponible | GGUF | Apache 2.0 | Ajuste de Phi-4 a razonamiento conversacional en ingles |
| Phi-4 base (Microsoft) | 14,7B | 16k (segun la documentacion publica de Microsoft) | Safetensors | MIT (segun publicacion de Microsoft) | Modelo original sin ajuste de reasoning; contexto no confirmado en la informacion proporcionada para este paquete |
| Qwen2.5-14B-Instruct (referencia de tamano) | 14,8B | 128k (publico) | Safetensors, GGUF | Apache 2.0 | Multilingue, mas contexto; no verificado en la informacion disponible |

Las cifras de Phi-4 base y Qwen2.5-14B-Instruct corresponden a conocimiento general de esos modelos y no a datos presentes en la informacion proporcionada; deben verificarse en sus respectivas model cards antes de usarlas en produccion. La comparativa de rendimiento frente a esas alternativas no esta disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara ingles como idioma soportado; el uso en castellano producira calidad degradada.
- Longitud de contexto: no esta documentada en la model card; sin ese dato no se puede planificar el uso en documentos largos o dialogos extensos con seguridad.
- Riesgo de alucinacion: es un ajuste sobre datos de reasoning sinteticos; los modelos con trazas de pensamiento pueden generar cadenas de razonamiento plausibles pero incorrectas, especialmente en matematicas o derecho.
- Sesgos: no se ha documentado evaluacion de sesgos ni filtrado de los datasets empleados (OpenThoughts, Bespoke-Stratos, Sky-T1), por lo que puede heredar sesgos presentes en datos generados o filtrados por otros modelos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets empleados por el ajuste (los cinco datasets listados) si se redistribuye el modelo modificado con atribucion adicional.
- Reputacion y soporte: el modelo base es un ajuste comunitario de un autor individual sin documentacion extensa de evaluacion; conviene ejecutar pruebas propias antes de produccion.
- Cuantizacion: usar Q2_K o Q3_K_M conlleva perdida de calidad notable; la propia model card advierte que Q3_K_M es "lower quality". Los quants i1 con imatrix en el repositorio hermano suelen ofrecer mejor relacion calidad-tamano.
- Modelo conversacional: el chat template y el formato de etiquetas think deben respetarse; usarlo fuera de ese formato puede degradar la calidad de las respuestas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Phi4.React.Turn.V2.Full-GGUF
- Modelo base: https://huggingface.co/Quazim0t0/Phi4.React.Turn.V2.Full
- Variantes i1 (weighted/imatrix): https://huggingface.co/mradermacher/Phi4.React.Turn.V2.Full-i1-GGUF
- Pagina de vision general de quants: https://hf.tst.eu/model#Phi4.React.Turn.V2.Full-GGUF
- Preguntas y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de READMEs de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets empleados:
  - https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k
  - https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-35k
  - https://huggingface.co/datasets/NovaSky-AI/Sky-T1_data_17k
  - https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
  - https://huggingface.co/datasets/Quazim0t0/BenfordsLawReasoningJSON
