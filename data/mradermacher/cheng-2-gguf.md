# mradermacher/Cheng-2-GGUF

## Resumen

Cheng-2-GGUF es la distribucion en formato GGUF del modelo Cheng-2, publicada por el usuario mradermacher (nethype GmbH) el 13 de marzo de 2025. No se trata de un modelo original sino de una cuantizacion estatica del checkpoint haveanidia/Cheng-2, un modelo de aproximadamente 14.770 millones de parametros (14,7B) generado mediante mergekit, lo que indica que es el resultado de una fusion de pesos de otros modelos mas que de un entrenamiento desde cero. La model card original no detalla la composicion del merge ni los modelos de origen.

El modelo esta etiquetado como conversacional y solo declara soporte para ingles. La relevancia practica de esta publicacion reside en que ofrece el modelo en una bateria de cuantizaciones GGUF (desde Q2_K hasta Q8_0) que van de 5,9 GB a 15,8 GB, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp u Ollama, algo inviable con el checkpoint original en precision completa.

Al no existir model card tecnica del autor original en la informacion disponible, faltan datos esenciales como arquitectura exacta, longitud de contexto, licencia o composicion del dataset. Esta ficha documenta lo verificable y marca explicitamente como "no disponible" todo lo que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible); generado mediante mergekit |
| Parametros totales | 14.765.947.904 (14,7B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en repo Cheng-2-i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors |
| Modelo base | haveanidia/Cheng-2 |
| Tamano del repo | 102,0 GB |
| Descargas | 249 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo base haveanidia/Cheng-2 se ha generado con mergekit, una herramienta de fusion de modelos que combina los pesos de dos o mas checkpoints preentrenados mediante tecnicas como SLERP, TIES o DARE. Esto implica que Cheng-2 no tiene un proceso de entrenamiento propio documentado: sus capacidades son una mezcla de las de los modelos fusionados. La informacion disponible no especifica que modelos se fusionaron, con que metodo ni con que hiperparametros, ni si hubo fases posteriores de ajuste fino, RLHF o DPO.

La unica innovacion tecnica atribuible a esta publicacion es la cuantizacion: mradermacher aplica cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) sobre el checkpoint en transformers y lo convierte a GGUF, generando ademas una variante con imatrix (importance matrix) en un repositorio separado, que suele ofrecer mejor calidad por bit en tamanos pequenos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles de atencion (longitud de contexto, atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional: el tag "conversational" y la categoria "text-generation" indican uso previsto para dialogo multi-turno.
- Razonamiento y generacion de texto general, heredado de los modelos fusionados (sin datos especificos).
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: limitado a ingles segun los metadatos; no se declaran otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (9,1 GB) el modelo cabe en GPUs de consumo de 12 GB o mas y permite prototipar asistentes conversacionales en ingles sin depender de la nube.
- Experimentacion con tecnicas de merge: util para investigadores que quieran evaluar el comportamiento de un modelo fusionado con mergekit frente a sus componentes, comparando respuestas en tareas controladas.
- Chatbot de proposito general en ingles: su naturaleza conversacional encaja en asistentes de texto para documentacion tecnica o soporte interno, siempre que se valide la calidad con evaluaciones propias.
- Generacion de texto en pipelines por lotes: la version Q8_0 (15,8 GB) o Q6_K (12,2 GB) permite generar resumenes o borradores en ingles con llama.cpp en servidores con GPU de 16-24 GB.
- Base para ajuste fino o destilacion: al estar disponible el checkpoint original en safetensors (14,7B), se puede usar como punto de partida para LoRA o SFT en tareas de dominio especifico en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye la matriz completa de cuantizaciones, lo que facilita medir la degradacion de perplejidad entre Q2_K y Q8_0 en un mismo modelo.
- Pruebas de integracion con Ollama o llama.cpp: sirve como banco de pruebas para validar infraestructura de inferencia local antes de adoptar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: 5,9 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: 6,8 / 7,4 / 8,0 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: 8,3 / 8,7 / 9,1 GB
  - Q5_K_S / Q5_K_M: 10,4 / 10,6 GB
  - Q6_K: 12,2 GB
  - Q8_0: 15,8 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M; RTX 4080/4090 (16-24 GB) para Q5 y Q6_K; A100/H100 no necesarias pero utiles para servir en FP16 o Q8_0 con mayor concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 8 GB (con contexto corto) hasta Q8_0 en GPUs de 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El checkpoint base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cheng-2-GGUF (este) | 14,7B | no disponible | no disponible | GGUF | Merge via mergekit, solo ingles |
| haveanidia/Cheng-2 (base) | 14,7B | no disponible | no disponible | safetensors | Checkpoint original del merge |
| Cheng-2-i1-GGUF | 14,7B | no disponible | no disponible | GGUF (imatrix) | Variante con importance matrix del mismo autor |
| Alternativas de ~14B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

No se han encontrado en la informacion proporcionada modelos comparables con datos verificables de rendimiento, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no hay informacion sobre datos de entrenamiento, contexto, licencia ni evaluaciones, lo que impide garantizar su comportamiento en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor del modelo base antes de desplegarlo en un producto.
- Solo ingles: no se declaran capacidades multilingues; el rendimiento en castellano es incierto.
- Riesgo de alucinacion: al ser un modelo fusionado sin documentacion de ajuste, no hay garantias sobre fidelidad factual; requiere validacion humana en dominios sensibles.
- Sesgos desconocidos: sin informacion sobre la composicion del dataset ni sobre filtros de seguridad aplicados.
- Naturaleza de merge: los modelos fusionados pueden heredar inconsistencias o degradaciones de sus componentes; conviene evaluar tareas concretas antes de adoptarlo.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas como de menor calidad por el propio autor; para produccion se recomienda Q4_K_M o superior.
- Sin soporte confirmado de tool calling ni agentes: no apto para flujos agenticos sin validacion previa.
- Fecha de actualizacion del repo (2026-12-08) posterior a la de creacion; conviene revisar si el contenido ha cambiado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cheng-2-GGUF
- Modelo base: https://huggingface.co/haveanidia/Cheng-2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Cheng-2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Cheng-2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
