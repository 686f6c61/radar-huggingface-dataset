# mradermacher/Qwen3-4B-Thinking-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-GGUF es la distribucion en formato GGUF de un modelo de lenguaje derivado de la familia Qwen3-4B en su variante Thinking, publicada originalmente en abierto con licencia Apache 2.0 y posteriormente modificada por el usuario hletrd para eliminar los mecanismos de rechazo (tecnicas de abliteration) y obtener una version sin censura. La cuantizacion corre a cargo de mradermacher, que ha publicado doce variantes GGUF con tamanos que van de los 1,8 GB del Q2_K a los 8,2 GB del f16.

El modelo parte de un transformer denso de aproximadamente 4.022 millones de parametros activos, con capacidad de razonamiento mediante modo thinking y orientado a conversaciones multi-turno. Su relevancia practica radica en que ofrece un modelo de 4B de pesos abiertos, ejecutable en GPU de consumo, con cuantizaciones muy agresivas (hasta Q2_K) y una licencia permisiva que permite uso comercial sin restricciones declaradas por parte del proyecto original.

La ficha se centra en lo que se puede verificar en la informacion disponible: el repositorio es de cuantizacion, no de entrenamiento, por lo que los datos sobre corpus de entrenamiento, contexto nativo, benchmarks y composicion del dataset no constan. Todas las carencias se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B, variante Thinking) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun etiqueta del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en Transformers |
| Tamano del repositorio | 36,4 GB (todas las cuantizaciones incluidas) |
| Libreria declarada | transformers |
| Pipeline | no disponible |
| Descargas / likes | 1413 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base declarado es `hletrd/Qwen3-4B-Thinking-2507-Uncensored`, a su vez derivado de un modelo de la familia Qwen3 de 4B parametros en su variante Thinking. Se trata de un transformer denso con 4.022.468.096 parametros totales, sin mezcla de expertos. La variante "Thinking" incorpora un modo de razonamiento que emplea etiquetas think en el texto generado para explicitar pasos intermedios antes de responder.

Sobre el entrenamiento no hay informacion en la fuente: no conocemos el numero de tokens empleados, la composicion del dataset, si hubo fases de RLHF o DPO, ni los detalles concretos del proceso de abliteration aplicado por hletrd mas alla de la etiqueta "abliterated" del repositorio. Este repositorio en concreto no entrena el modelo, sino que realiza la conversion a GGUF y la cuantizacion en version 2 del formato de cuantizacion de mradermacher, con `output_tensor_quantised: 1` y `convert_type: hf`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Modo de razonamiento ("thinking") heredado del modelo base Qwen3-4B-Thinking, con etiquetas think en la salida.
- Capacidad de codigo y matematicas: no se documenta explicitamente en la ficha, pero es una capacidad esperable en la familia Qwen3 (no confirmada por datos del repositorio).
- Razonamiento de varios pasos: no disponible como dato verificado; el modo thinking apunta en esa direccion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible.
- Capacidades multilingues: la etiqueta del repo solo declara ingles.
- Vision y audio: no disponibles; es un modelo de texto.
- Filtro de contenido relajado: etiquetado como "uncensored" y "abliterated", pensado para evitar rechazos sistematicos ante solicitudes sensibles o controversiales.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con `vllm` segun las etiquetas del repositorio.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno integrado via `vllm` o `llama.cpp`, y su tamano de 4B permite desplegarlo en una sola GPU de produccion; no obstante, la falta de datos de contexto impide dimensionar la ventana con precision.
- Generacion de codigo en pipelines internos: la variante Thinking permite exponer razonamiento antes de la respuesta, util en revisiones de codigo y generacion de parches; se integraria como servidor compatible con la API de OpenAI en herramientas de CI/CD.
- Ejecucion local en estaciones de trabajo sin GPU profesional: las cuantizaciones Q4_K_S (2,5 GB) y Q4_K_M (2,6 GB) caben en GPUs de consumo de 4 GB o incluso en CPU con `llama.cpp`, lo que hace viable prototipar un asistente personal en portatil.
- Investigacion sobre robustez y alineacion: al estar etiquetado como abliterated, el modelo sirve para comparar tasas de rechazo frente al Qwen3-4B-Thinking original y evaluar efectos secundarios de la abliteration sobre calidad y sesgos.
- Generacion de contenido editorial sin filtros: para autores que necesitan asistencia en textos crudos, guiones o dialogos donde los filtros estandard rechazan temas sensibles; requiere revision humana por riesgos de contenido danino.
- Analisis y resumen de documentos ofimaticos en ingles: con cuantizacion Q6_K o Q8_0 (3,4 y 4,4 GB) se puede montar un asistente de lectura local sin enviar documentos a servicios externos.
- Experimentacion educativa con modelos Thinking: util para ensenar el funcionamiento del modo de razonamiento y las etiquetas think en un entorno controlado y sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no aporta metricas de MMLU, HumanEval, GSM8K ni de evaluaciones de rechazo frente al modelo base. Tampoco hay datos de latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB de pesos; Q3_K_M ~2,2 GB; IQ4_XS ~2,4 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB. A esas cifras hay que anadir margen de cache KV y overhead del runtime (tipicamente +20-40 % segun longitud de contexto y batch).
- GPU recomendadas: A100, H100 o L40S para servicio de alto throughput con `vllm`; RTX 4090, RTX 3090, RTX 4070 Ti para uso intensivo en cuantizaciones Q5 a Q8_0; RTX 3060 12 GB o RTX 4060 Ti 16 GB para uso holgado con Q4_K_M a Q6_K.
- Cabe en GPU de consumo: si. Incluso tarjetas de 6-8 GB pueden cargar Q4_K_M o Q5_K_M con comodidad; con Q2_K o Q3_K_S el modelo entra en 4 GB.
- Opciones de despliegue: `llama.cpp` (cliente recomendado para GGUF), Ollama y derivados, `vllm` (segun etiqueta `vllm` del repo, aunque el soporte nativo de GGUF en vLLM depende de la version), `text-generation-webui`, `LM Studio` y cualquier runtime GGUF compatible. Los archivos de la ficha indican compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponible. No hay mediciones publicadas en la ficha.
- Nota sobre cuantizaciones multi-parte: la model card advierte de que algunos GGUF pueden venir en varios ficheros y remite a una guia de TheBloke para concatenarlos; no especifica en la informacion extraida que variantes son multi-parte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-GGUF (este) | ~4,02B | no disponible | Apache 2.0 | GGUF (12 cuantizaciones) | Version abliterated y sin censura |
| hletrd/Qwen3-4B-Thinking-2507-Uncensored (base) | ~4,02B | no disponible | Apache 2.0 | Transformers | Modelo original del que derivan estos GGUF |
| Qwen3-4B-Thinking-2507 (oficial de Qwen) | 4B | no disponible en la informacion | Apache 2.0 | Transformers, GGUF en otros repos | Version de referencia con filtros activos |
| mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF | ~4,02B | no disponible | Apache 2.0 | GGUF (pesos ponderados / imatrix) | Variante IQ del mismo modelo, segun enlace de la model card |

No se dispone de datos comparativos de rendimiento (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay datos en la fuente. Todo modelo abliterated puede alterar el equilibrio de tono, estilo y seguridad original, pero no se documenta una evaluacion especifica.
- Riesgo de alucinacion: inherente a un modelo de 4B parametros y al modo thinking; sin benchmarks no se puede cuantificar. En idiomas distintos del ingles la tasa de errores previsiblemente aumenta, porque la carta solo declara ingles.
- Limitaciones de idioma: la etiqueta del repositorio es solo `en`; no hay soporte declarado para castellano ni otros idiomas, aunque pueda producirlos con calidad variable.
- Ventana de contexto: no disponible. No deben asumirse longitudes de contexto basadas en Qwen3 sin verificacion en el modelo base.
- Licencia: Apache 2.0, permisiva para uso comercial. Aun asi, el uso comercial de un modelo abliterated recae en la responsabilidad legal del integrador, que debe aplicar sus propias politicas de contenido.
- Riesgos por la abliteration: el usuario debe esperar que el modelo acepte peticiones de contenido danino o sensible que el Qwen3 original rechazaria. Para produccion se recomienda moderacion aguas abajo o un filtro posterior, y revision manual en cualquier flujo editorial.
- Etiqueta `abliterated` y `uncensored`: no son descripciones normalizadas; el efecto real sobre el comportamiento debe validarse con evaluaciones propias antes de desplegar.
- Repositorio de cuantizacion, no de entrenamiento: cualquier problema de calidad o seguridad proviene del modelo base de hletrd, no de las cuantizaciones en si.
- No se han publicado metricas de hardware ni de calidad en la ficha; la estimacion de VRAM anterior se basa en el tamano de los ficheros y no en mediciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Model page de mradermacher para este modelo: https://hf.tst.eu/model#Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
