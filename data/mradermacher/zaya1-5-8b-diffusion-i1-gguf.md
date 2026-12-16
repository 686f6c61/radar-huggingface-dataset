# mradermacher/ZAYA1.5-8B-Diffusion-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix (formato i1) que mradermacher ha generado a partir del modelo Zyphra/ZAYA1.5-8B-Diffusion, un modelo de 8.840.069.624 parametros (unos 8,8 mil millones) publicado por Zyphra. El modelo base combina etiquetas de arquitectura de mezcla de expertos (mixture-of-experts) y decodificacion especulativa (speculative-decoding), y esta orientado a generacion conversacional y a tool calling en ingles. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar el modelo base en hardware de consumo mediante cuantizacion, desde variantes de 2,3 GB (IQ1_S) hasta 7,5 GB (Q6_K), lo que amplia enormemente el rango de despliegue respecto a los pesos originales en precision completa. El repositorio ocupa 105,7 GB en total porque incluye todas las variantes de cuantizacion, no porque cada archivo sea de ese tamano.

Al tratarse de una cuantizacion derivada y no del modelo original, gran parte de los datos de entrenamiento, contexto y benchmarks no estan disponibles en la informacion publicada; se indica explicitamente en cada apartado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (mixture-of-experts) y decodificacion especulativa, segun las etiquetas del repositorio; detalles exactos no disponibles |
| Parametros totales | 8.840.069.624 (aproximadamente 8,8 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en formato i1 con imatrix) |
| Idiomas soportados | Ingles (segun el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion, desarrollado por Zyphra, se etiqueta en el repositorio como un modelo de mezcla de expertos (mixture-of-experts) con capacidad de decodificacion especulativa y soporte de tool calling. La model card de esta cuantizacion no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica el numero de capas, dimensiones de atencion ni el mecanismo concreto de decodificacion especulativa.

La innovacion tecnica mas destacable de esta publicacion es el proceso de cuantizacion en si: mradermacher ha generado cuantizaciones ponderadas con imatrix (formato i1), un enfoque que usa una matriz de importancia para reducir el error de cuantizacion en pesos sensibles. El repositorio incluye tambien el archivo imatrix (0,1 GB) para que otros usuarios puedan crear sus propias cuantizaciones. Las cuantizaciones i1 suelen ofrecer mejor calidad que las estaticas de tamano equivalente, especialmente en rangos bajos (IQ2, IQ3).

## Capacidades

- Generacion de texto conversacional en ingles, segun las etiquetas "conversational" y "en" del repositorio.
- Tool calling y function calling, indicado por la etiqueta "tool-calling".
- Razonamiento multi-paso y soporte de agentes, implicito en la combinacion de tool calling y decodificacion especulativa, aunque no se documenta con detalle.
- Decodificacion especulativa, que puede acelerar la generacion en entornos compatibles.
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas de backend (pedidos, estado de cuentas) gracias a su soporte de function calling y su naturaleza conversacional. La ventana de contexto no esta documentada, por lo que debe validarse antes de desplegar.
- Generacion de codigo en pipelines de CI/CD: al soportar tool calling, puede integrarse en agentes que invocan herramientas de build, ejecutan tests o consultan repositorios. Su tamano de 8,8B permite ejecutarlo en una unica GPU de consumo con cuantizacion Q4_K_M (5,7 GB).
- Asistentes de desarrollo local: con cuantizaciones Q4_K_S (5,4 GB) o Q5_K_M (6,6 GB) el modelo cabe en GPUs de 8-12 GB de VRAM, lo que permite autocompletado, explicacion de codigo y refactorizacion sin conexion a la nube.
- Agentes autonomos de bajo coste: la combinacion de tool calling y decodificacion especulativa lo hace adecuado para agentes que necesitan latencia baja en tareas repetitivas (consulta de APIs, extraccion de datos estructurados).
- Prototipado rapido de aplicaciones conversacionales: las variantes IQ2/IQ3 (2,8-4,3 GB) permiten probar el modelo en portatiles con GPU integrada o CPU antes de escalar a una version de mayor calidad.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye 25 variantes con distintos niveles de compresion, lo que lo convierte en un banco de pruebas para medir el impacto de la cuantizacion en calidad y velocidad en tareas de tool calling.
- Despliegue en entornos con restricciones de memoria: la variante IQ1_S (2,3 GB) permite ejecutar el modelo en dispositivos con menos de 4 GB de VRAM, aunque con calidad reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni similares, ni comparaciones con otros modelos. Tampoco se documentan metricas de perplejidad para las distintas cuantizaciones, aunque se enlaza un grafico externo de ikawrakow sobre calidad de cuantizaciones bajas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas un margen para el contexto y el estado de la KV cache. Para Q4_K_M (5,7 GB) se recomiendan 8 GB de VRAM; para Q6_K (7,5 GB), 10-12 GB; para IQ2_M (3,3 GB), 4-6 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K o Q5_K_M con contexto amplio; RTX 4070/4080 (12-16 GB) para Q4_K_M; RTX 3060 (12 GB) para Q4_K_S; GPUs de 8 GB para IQ3/IQ2.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs con 8 GB o mas usando cuantizaciones Q4 o inferiores; las variantes IQ1/IQ2 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repositorio esta marcado como "endpoints_compatible". Para el modelo base en safetensors se usaria transformers, vLLM o TGI, aunque esta ficha cubre las cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa del modelo base podria mejorar el throughput, pero no se documentan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de comparaciones publicadas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (base) | 8,8B | No disponible | Apache 2.0 | Safetensors |
| ZAYA1.5-8B-Diffusion-i1-GGUF (esta ficha) | 8,8B | No disponible | Apache 2.0 | GGUF (i1) |
| ZAYA1.5-8B-Diffusion-GGUF (cuantizaciones estaticas de mradermacher) | 8,8B | No disponible | Apache 2.0 | GGUF (estaticas) |
| Alternativas de 8B con tool calling | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada modelos comparables concretos de la misma categoria con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar entrenado principalmente en ingles, es probable que presente sesgos culturales y linguisticos propios de ese idioma, pero no se confirma.
- Riesgo de alucinacion: no se documenta; como todo modelo generativo, existe riesgo, especialmente en cuantizaciones muy bajas (IQ1, IQ2) donde la degradacion de calidad es mayor.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta disponible, lo que impide garantizar el rendimiento en conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, debe verificarse la licencia del modelo base Zyphra/ZAYA1.5-8B-Diffusion, que es la misma (Apache 2.0) segun los metadatos.
- Caveats para produccion: las cuantizaciones i1 de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) estan marcadas por el autor como "for the desperate" o "mostly desperate", y no son recomendables para produccion. Para uso productivo se recomienda Q4_K_M o superior. La decodificacion especulativa puede no estar soportada en todos los runtimes GGUF, por lo que debe validarse en el entorno objetivo.
- El repositorio ocupa 105,7 GB por incluir todas las variantes; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-i1-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Cuantizaciones estaticas de mradermacher: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#ZAYA1.5-8B-Diffusion-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora (nethype GmbH): https://www.nethype.de/
