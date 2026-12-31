# mradermacher/gemma-4-12B-it-faithful-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-faithful-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `abacusai/Smaug-gemma-4-12B-it-faithful`, un modelo afinado de 12B de parametros orientado a resumen fiel y reduccion de alucinaciones. Lo publica mradermacher, autor especializado en convertir pesos de modelos a formatos cuantizados para ejecucion local con llama.cpp y derivados, con el respaldo empresarial de nethype GmbH. El modelo base esta construido sobre la familia Gemma 4 de 12B en version instruct y su metadato de pesos completos es de 11.907.350.576 parametros.

El problema que resuelve es la generacion de resumenes verificables en entornos locales: el ajuste del modelo base esta etiquetado con fines de summarization, faithfulness y reduccion de hallucination, y se apoya en el conjunto de datos DIAL. Esta version GGUF permite ejecutar el modelo en hardware de consumo sin depender de una GPU de datacenter, algo relevante para prototipar pipelines de resumen sobre documentos propios.

La ficha se publica el 19 de diciembre de 2026 y se actualizo el 31 de diciembre de 2026, acumulando casi 5000 descargas. La licencia declarada es Apache 2.0. El repositorio pesa 83,7 GB porque incluye 13 variantes GGUF desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), mas dos suplementos multimodales `mmproj`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B instruct; detalles de capas no disponibles) |
| Parametros totales | 11.907.350.576 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 (version imatrix en repo `i1-GGUF`) |
| Idiomas soportados | ingles (`language: en` en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers/llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base `abacusai/Smaug-gemma-4-12B-it-faithful` desciende de Gemma 4 12B en su variante instruct, segun se deduce del nombre y de la etiqueta `gemma4`. El modelo se presenta como ajuste especifico para summarization y faithfulness, con tags que lo vinculan al dataset DIAL y a la mitigacion de hallucination. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias.

La contribucion de este repositorio concreto es la cuantizacion: mradermacher aplica el esquema de conversion `convert_type: hf` con `quantize_version: 2` y `output_tensor_quantised: 1`, generando los ficheros GGUF por bloques (K-quants y quantizaciones dinamicas IQ). Existe ademas una version con importancia/imatrix en `gemma-4-12B-it-faithful-i1-GGUF` que ofrece mejor calidad a igual tamano. Se incluyen dos ficheros `mmproj` (f16 y Q8_0), lo que indica que el modelo base conserva algun componente multimodal, probablemente visual, aunque la model card no detalla su arquitectura.

## Capacidades

- Generacion de texto y resumen fiel de documentos, con reduccion explicita de alucinacion como objetivo del ajuste.
- Dialogo conversacional multi-turno (pipeline `summarization`, tags `conversational` y `transformers`).
- Capacidad multimodal via ficheros `mmproj` (suplementos para proyectores multimodales en llama.cpp).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en CPU y GPU mediante llama.cpp, Ollama, LM Studio y otros runners GGUF.
- Idioma predominante: ingles segun la model card; el soporte de otros idiomas no esta confirmado.
- Tool calling, function calling y modo agente: no disponibles en la informacion publicada.
- Etiquetas think o modo razonamiento explicito: no disponibles en la informacion publicada.

## Casos de uso

- Resumen de informes tecnicos con verificabilidad: el ajuste especifico de faithfulness permite resumir documentos largos minimizando detalles inventados; util en entornos donde el resumen se usa como fuente en auditorias.
- Enriquecimiento de resultados en un RAG local: usar el modelo como paso posterior a la recuperacion para condensar los top-k fragmentos en un resumen con citas, ejecutandose en estaciones sin GPU de datacenter gracias a cuantizaciones Q4_K_M.
- Analisis de contratos y documentos legales en ingles: el enfasis en reducir hallucination es adecuado cuando un resumen erroneo tiene coste legal, y permite ejecucion aislada en una estacion de trabajo.
- Activacion de pipelines de resumen sobre correos y minutas: con el fichero Q4_K_S (7,1 GB) se obtiene buena velocidad en GPU de consumo para procesar lotes diarios.
- Prototipado academico en investigacion sobre faithfulness: la disponibilidad de 13 cuantizaciones permite comparar la degradacion de calidad por cuantizacion en tareas de resumen fiel.
- Procesado en edge o servidor pequeño sin conexion a Internet: el modelo en Q2_K ocupa 4,9 GB y puede ejecutarse en CPU con llama.cpp para aplicaciones de privacidad estricta.
- Integracion en pipelines CI/CD mediante endpoints compatibles: util para generar changelogs o resumenes de incidencias a partir de registros tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion, con overhead aproximado de contexto:
  - Q2_K: 4,9 GB de pesos, tiende a 6 GB de VRAM con contexto moderado.
  - Q3_K_M: 6,2 GB, aprox. 7,5 GB de VRAM.
  - Q4_K_S: 7,1 GB (recomendado por el autor como fast), aprox. 8-9 GB de VRAM.
  - Q4_K_M: 7,5 GB (fast, recommended), aprox. 9 GB de VRAM.
  - Q5_K_M: 8,6 GB, aprox. 10 GB de VRAM.
  - Q6_K: 9,9 GB (very good quality), aprox. 11-12 GB de VRAM.
  - Q8_0: 12,8 GB (fast, best quality), aprox. 14-15 GB de VRAM.
  - Suplementos mmproj: 0,2 GB (f16) y 0,3 GB (Q8_0), que se suman en caso de uso multimodal.
- GPU de datacenter: A100 40 GB, H100 80 GB y L40S permiten cargar Q8_0 con gran margen y contextos amplios.
- GPU de consumo: RTX 4090 (24 GB) ejecuta Q8_0 holgadamente; RTX 3090 (24 GB) y RTX 4080 (16 GB) soportan Q6_K y Q5_K_M; RTX 4060 Ti 16 GB soporta Q6_K; RTX 4070 (12 GB) o RTX 3060 12 GB soportan Q4_K_M y Q5_K_M; tarjetas de 8 GB pueden cargar Q3_K_M o Q3_K_L.
- CPU: Q2_K y Q3_K_S son las variantes viables con 8-16 GB de RAM en llama.cpp.
- Despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y endpoints compatibles (tag endpoints_compatible). El formato GGUF impide usarse directamente en vLLM o TGI sin conversion previa al modelo Hugging Face original.
- Latencia y throughput: no se publican mediciones del autor. Como referencia estructural, un 12B en Q4_K_M sobre RTX 4090 rinde tipicamente por encima de 40 tokens/s en generacion, pero estos datos no estan proporcionados para este modelo concreto y no deben tomarse como cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-faithful-GGUF | 11,9B | no disponible | apache-2.0 | GGUF | Cuantizado para ejecucion local; foco en summarization fiel |
| abacusai/Smaug-gemma-4-12B-it-faithful | 11,9B | no disponible | apache-2.0 | safetensors | Modelo original, mismo entrada; usa transformers/vLLM |
| mradermacher/gemma-4-12B-it-faithful-i1-GGUF | 11,9B | no disponible | apache-2.0 | GGUF (imatrix) | Variante imatrix con mejor calidad a igual tamano |
| Gemma 4 12B instruct base | 12B | no disponible | no disponible | safetensors | Modelo base sin ajuste de faithfulness; resultados de faithfulness comparativos no publicados |

No se dispone de modelos directamente comparables en tarea (summarization fiel con reduccion de alucinacion) dentro de los datos proporcionados; los demas modelos del ecosistema de la misma categoria de 12B no aparecen en la busqueda. No disponible.

## Limitaciones y advertencias

- Idiomas: el modelo se declara solo en ingles; no hay evidencia de calidad en castellano ni otros idiomas, y la ficha no publica evaluacion multilingue.
- Contexto: la longitud de contexto no se especifica en la model card; conviene verificar la configuracion antes de usarlo con documentos largos.
- Tasa de alucinacion: aunque el ajuste esta orientado a reducirla, no hay metricas publicadas de hallucination rate ni de fidelidad en conjuntos como FEVER o XSum; no debe asumirse alucinacion cero en produccion.
- Datos de entrenamiento y evaluacion desconocidos: el autor no publica composicion del dataset ni si hubo calibracion contra sesgos. Riesgo de sesgo no medido.
- Uso comercial: la licencia declarada es Apache 2.0 en este repo GGUF, pero debe verificarse la licencia del modelo base upstream `abacusai/Smaug-gemma-4-12B-it-faithful` y de Gemma 4 origen, ya que las cuantizaciones heredan restricciones si las hay en la fuente.
- Compatibilidad de cuantizaciones bajas: Q2_K y Q3_K_S degradan notablemente la calidad de resumen fiel; el autor recomienda Q4_K_S, Q4_K_M o superiores.
- Ficheros `mmproj` presentes pero sin documentacion: el uso multimodal (vision, si la hay) no esta descrito; su funcion exacta en esta version no es verificable.
- Rendimiento: sin benchmarks publicados no es posible confirmar ventajas frente a otros modelos de 12B en tareas de faithfulness.
- Fecha de lanzamiento reciente (diciembre de 2026) y cero likes en el Hub: poca validacion de la comunidad; conviene probar antes de adoptar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-GGUF
- Modelo base upstream: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
- Variante imatrix: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-i1-GGUF
- Pagina de vista rapida del modelo: https://hf.tst.eu/model#gemma-4-12B-it-faithful-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Repositorio de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Compania organizadora: https://www.nethype.de/
