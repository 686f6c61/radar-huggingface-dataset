# mradermacher/OpenPangu-1B-Uncensored-i1-GGUF

## Resumen

OpenPangu-1B-Uncensored-i1-GGUF es la version cuantizada en formato GGUF del modelo OpenPangu-1B-Uncensored, publicado por SakitsunaAI y cuantizado por mradermacher. Se trata de un modelo denso de aproximadamente 1.156 millones de parametros (1,16 B), derivado de la familia OpenPangu y modificado mediante tecnicas de "abliteration" o "decensoring" para eliminar los mecanismos de rechazo y censura del modelo original. Los tags de la model card lo etiquetan explicitamente como "heretic", "uncensored", "decensored" y "abliterated".

La relevancia de esta publicacion radica en que ofrece una amplia bateria de cuantizaciones con metodo imatrix (i1), desde IQ1_S de 0,5 GB hasta Q6_K de 1,1 GB, lo que permite ejecutar un modelo conversacional de 1,16 B de parametros en hardware muy modesto, incluido CPU o GPUs de consumo con poca VRAM. El modelo declara soporte para chino (zh) e ingles (en) y esta orientado a uso conversacional.

Es importante senalar que esta ficha documenta unicamente la publicacion de mradermacher: no se dispone de informacion detallada sobre el entrenamiento, la licencia, la longitud de contexto ni resultados de benchmarks, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense (transformer denso; detalles internos no disponibles) |
| Parametros totales | 1.155.912.192 (aprox. 1,16 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Chino (zh) e ingles (en), segun metadatos de la model card |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

El modelo base es SakitsunaAI/OpenPangu-1B-Uncensored, un modelo denso de 1,16 B de parametros con aproximadamente 1.155.912.192 pesos segun los metadatos del Hub. La model card de esta publicacion no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el proceso concreto de "abliteration" empleado para eliminar los rechazos del modelo original.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: mradermacher genera cuantizaciones ponderadas con imatrix (denominadas i1), que utilizan una matriz de importancia calculada sobre un corpus para preservar mejor la calidad en niveles de cuantizacion bajos. Se incluye el fichero imatrix.gguf (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. La model card incluye advertencias sobre la calidad relativa de cada nivel (por ejemplo, IQ1_S "for the desperate", Q2_K_S "very low quality", Q4_K_M "fast, recommended").

## Capacidades

- Generacion de texto conversacional en chino e ingles, segun los idiomas declarados.
- Modelo "uncensored"/"abliterated": no aplica los filtros de rechazo tipicos del modelo original, lo que permite respuestas sin negativas por contenido sensible.
- Uso conversacional multi-turno (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible") y con la libreria transformers.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documentan capacidades de codigo o matematicas especificas.

## Casos de uso

- Experimentacion local en equipos con poca VRAM: con cuantizaciones Q4_K_M (0,9 GB) o IQ4_XS (0,8 GB) el modelo cabe en GPUs de consumo de 4 GB o incluso en CPU, lo que permite probar un LLM conversacional en portatiles y mini-PCs.
- Investigacion sobre "abliteration" y seguridad de modelos: util para estudiar como las tecnicas de decensoring afectan al comportamiento de un modelo de 1,16 B y comparar con el modelo original.
- Generacion de texto creativo sin restricciones: el caracter uncensored lo hace adecuado para tareas de escritura donde los filtros de rechazo resultan limitativos, siempre que el usuario asuma la responsabilidad del contenido.
- Prototipado rapido de chatbots en chino e ingles: su tamano reducido permite iterar rapidamente en entornos de desarrollo y validar flujos conversacionales antes de pasar a modelos mayores.
- Educacion y demos de cuantizacion GGUF: la publicacion incluye 24 variantes de cuantizacion y el fichero imatrix, lo que la convierte en un caso practico para aprender a elegir niveles de cuantizacion y medir su impacto en calidad.
- Despliegue en entornos con recursos limitados (edge, Raspberry Pi, contenedores pequenos): las cuantizaciones IQ1/IQ2 de 0,5-0,6 GB permiten ejecutar inferencia en dispositivos con menos de 1 GB de RAM dedicada, aunque con calidad reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (IQ1_S) y 1,1 GB (Q6_K) para los pesos; anadir aproximadamente 0,2-0,5 GB para el contexto KV cache segun la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenPangu-1B-Uncensored-i1-GGUF (este) | 1,16 B | No disponible | No disponible | GGUF (i1) | 24 cuantizaciones imatrix, uncensored |
| SakitsunaAI/OpenPangu-1B-Uncensored | 1,16 B | No disponible | No disponible | transformers | Modelo base sin cuantizar |
| mradermacher/OpenPangu-1B-Uncensored-GGUF | 1,16 B | No disponible | No disponible | GGUF (estaticas) | Cuantizaciones estaticas del mismo base |
| Otros modelos densos de ~1 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales.

## Limitaciones y advertencias

- Modelo "uncensored": al eliminar los mecanismos de rechazo puede generar contenido sensible, ofensivo o inseguro; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion elevado por su tamano reducido (1,16 B de parametros); no es fiable para tareas que requieran precision factual.
- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; debe verificarse con el modelo base antes de cualquier despliegue productivo.
- Idiomas limitados a chino e ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Las cuantizaciones de baja calidad (IQ1, IQ2, Q2_K_S) degradan notablemente la coherencia; la propia model card las desaconseja salvo en casos extremos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no deberia asumirse su soporte en produccion.
- El proceso de abliteration puede degradar capacidades generales del modelo respecto al original; no hay benchmarks que lo cuantifiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/OpenPangu-1B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/SakitsunaAI/OpenPangu-1B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/OpenPangu-1B-Uncensored-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#OpenPangu-1B-Uncensored-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
