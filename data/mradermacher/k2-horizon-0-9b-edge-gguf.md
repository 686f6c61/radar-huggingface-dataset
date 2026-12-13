# mradermacher/K2-Horizon-0.9B-Edge-GGUF

## Resumen

K2-Horizon-0.9B-Edge es un modelo de lenguaje de aproximadamente 1.078 millones de parametros (1,08B) desarrollado por el usuario arref, orientado a despliegues en el borde (edge) y a tareas de calibracion y uso de herramientas (tool-use). La version aqui descrita es una cuantizacion GGUF estatica producida por mradermacher a partir del modelo base original en transformers, lo que permite ejecutarlo en hardware modesto mediante llama.cpp, Ollama y otros motores compatibles con el formato GGUF.

El modelo se presenta como un transformer conversacional de tipo base afinado con DPO (Direct Preference Optimization) segun las etiquetas de la model card, con soporte para tool calling y un enfoque declarado en calibracion. Su tamano reducido lo situa en la categoria de modelos ultraligeros, pensados para inferencia local, prototipado rapido y entornos con recursos limitados.

La relevancia de esta ficha radica en que el autor de la cuantizacion (mradermacher) publica un conjunto completo de variantes GGUF (desde Q2_K hasta f16) en un unico repositorio, lo que facilita la eleccion de compromiso entre calidad y memoria. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, si bien la informacion tecnica publicada sobre el modelo base es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida de la libreria transformers; no se detalla en la model card) |
| Parametros totales | 1.078.285.824 (1,08B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de que el modelo base se distribuye en formato transformers con pesos safetensors y que la version aqui descrita es una conversion a GGUF. Por las etiquetas se infiere un transformer conversacional afinado con DPO, con enfasis en calibracion y uso de herramientas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF.

La innovacion practica de esta publicacion no reside en el modelo en si, sino en el proceso de cuantizacion: mradermacher genera cuantizaciones estaticas (no ponderadas ni imatrix, segun indica el propio autor) con la herramienta de conversion de llama.cpp a partir de los pesos HF. El autor advierte que las cuantizaciones ponderadas/imatrix no estan disponibles en el momento de la publicacion y que podrian no llegar a publicarse.

## Capacidades

- Generacion de texto conversacional en ingles.
- Soporte declarado de tool calling / function calling (etiqueta "tool-use").
- Afinado con DPO para alineamiento de preferencias.
- Enfoque en calibracion (etiqueta "calibration"), aunque no se detalla el mecanismo.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Prototipado local de asistentes conversacionales: con cuantizaciones Q4_K_M de 0,8 GB, el modelo cabe en cualquier portatil y permite iterar rapidamente en el diseno de prompts sin coste de API.
- Agentes ligeros con tool calling: su etiqueta tool-use y su reducido tamano lo hacen adecuado para orquestar llamadas a funciones en entornos embebidos o de bajo consumo, donde un modelo mayor no es viable.
- Clasificacion y extraccion de informacion en ingles: tareas de etiquetado, resumen corto o extraccion de entidades en pipelines por lotes que requieren throughput alto y bajo coste.
- Despliegue en dispositivos de borde: gracias a las variantes Q2_K (0,5 GB) y Q3_K_S (0,6 GB), puede ejecutarse en Raspberry Pi, moviles de gama alta o mini-PC sin GPU dedicada mediante llama.cpp.
- Filtrado y preprocesado en pipelines RAG: uso como modelo barato para reformular consultas, generar metadatos o descartar documentos irrelevantes antes de invocar un modelo mayor.
- Educacion e investigacion: modelo de referencia para estudiar el efecto de la cuantizacion (comparando Q2_K frente a Q8_0 sobre el mismo checkpoint) y para experimentos de alineamiento con DPO a pequena escala.
- Pruebas de integracion con Ollama: al publicarse con la etiqueta ollama, sirve para validar flujos de despliegue local antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~0,5 GB
  - Q3_K_S / Q3_K_M: ~0,6 GB
  - Q4_K_S / Q4_K_M: ~0,7-0,8 GB
  - Q5_K_M: ~0,9 GB
  - Q6_K: ~1,0 GB
  - Q8_0: ~1,2 GB
  - f16: ~2,3 GB
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.) es suficiente incluso en f16. Para Q4_K_M basta con 1 GB de VRAM o incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama), y cualquier runtime compatible con GGUF. El modelo base puede servirse con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se espera inferencia en tiempo real incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-Edge (este) | 1,08B | no disponible | Apache 2.0 | GGUF, safetensors | Afinado DPO, tool-use, solo ingles |
| Qwen2.5-0.5B | 0,49B | 32K | Apache 2.0 | GGUF, safetensors | Multilingue, ampliamente testeado |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community | GGUF, safetensors | Multilingue, contexto largo |
| SmolLM2-1.7B | 1,71B | 8K | Apache 2.0 | GGUF, safetensors | Entrenado en 11T tokens |

La comparativa es orientativa: no hay benchmarks publicados de K2-Horizon-0.9B-Edge que permitan situarlo frente a estas alternativas en tareas estandar. La ventaja principal de este modelo es su licencia Apache 2.0 combinada con el conjunto completo de cuantizaciones GGUF; su desventaja es la ausencia de documentacion tecnica y de evaluaciones publicadas.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- No se publican datos de entrenamiento, contexto maximo ni evaluaciones, lo que impide estimar su calidad real frente a alternativas.
- Riesgo de alucinacion elevado por su reducido tamano (1,08B parametros); no recomendado para tareas que exijan alta fidelidad factual sin verificacion.
- Las cuantizaciones son estaticas (no imatrix); el autor advierte que las ponderadas podrian no publicarse, lo que limita la calidad en bitrates bajos.
- La model card del cuantizador no documenta sesgos; al ser un modelo afinado con DPO sin informacion sobre el dataset de preferencias, no es posible evaluar sesgos conocidos.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de documentacion sobre el origen de los datos de entrenamiento del modelo base impide descartar riesgos de contaminacion o de procedencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/K2-Horizon-0.9B-Edge-GGUF
- Modelo base: https://huggingface.co/arref/K2-Horizon-0.9B-Edge
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#K2-Horizon-0.9B-Edge-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
