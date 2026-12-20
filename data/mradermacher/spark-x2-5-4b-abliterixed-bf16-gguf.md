# mradermacher/Spark-X2.5-4B-Abliterixed-BF16-GGUF

## Resumen

Spark-X2.5-4B-Abliterixed-BF16-GGUF es la version cuantizada en formato GGUF del modelo Spark-X2.5-4B-Abliterixed-BF16, publicado originalmente por GCSA-AiLab y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) orientado a uso conversacional, con licencia Apache 2.0 y pesos derivados de la familia Spark 2.5.

El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones), una tecnica que busca reducir los comportamientos de negativa del modelo ante determinadas peticiones. Esta variante cuantizada facilita la ejecucion local en hardware de consumo mediante llama.cpp y otros motores compatibles con GGUF, ofreciendo desde cuantizaciones de 1,9 GB (Q2_K) hasta 8,3 GB (f16).

Su relevancia actual radica en que permite desplegar un modelo conversacional de ~4B parametros en GPU de gama media o incluso en CPU con memoria RAM suficiente, con 12 variantes de cuantizacion publicadas y compatibilidad con el ecosistema transformers y vLLM a traves del modelo base en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia: spark2_5; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los metadatos indican que pertenece a la familia "spark2_5" y que el modelo base se distribuye en formato safetensors con soporte para transformers y vLLM, lo que sugiere una arquitectura transformer estandar compatible con el ecosistema Hugging Face. El sufijo "Abliterixed" indica que el modelo base ha pasado por un proceso de abliteration, una tecnica de edicion de pesos que proyecta fuera del espacio de activaciones las direcciones asociadas a comportamientos de rechazo.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF de este repositorio es estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), generada por mradermacher a partir del modelo base BF16. Existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational" en los metadatos).
- Razonamiento y respuesta a instrucciones: el pipeline del modelo no esta especificado, pero los metadatos lo marcan como conversacional.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integracion con infraestructura de despliegue tipo Hugging Face Inference Endpoints.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de gama media usando las cuantizaciones Q4_K_M (2,7 GB) o Q5_K_M (3,1 GB), gestionando dialogos multi-turno en ingles sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: gracias a su tamano de ~4B y a la disponibilidad de 12 cuantizaciones, permite iterar sobre prompts y flujos conversacionales en entornos de desarrollo con recursos limitados.
- Despliegue en entornos con restricciones de memoria: la cuantizacion Q2_K (1,9 GB) o Q3_K_S (2,0 GB) permite ejecutar el modelo en dispositivos con poca VRAM o en CPU, util para pruebas de concepto y entornos embebidos.
- Generacion de texto en pipelines de procesamiento por lotes: con Q8_0 (4,5 GB) o f16 (8,3 GB) se puede obtener mayor calidad en tareas de generacion offline donde la latencia no es critica.
- Investigacion sobre abliteration y seguridad en LLM: al ser una variante "Abliterixed", resulta util para estudiar el efecto de la eliminacion de direcciones de rechazo en el comportamiento del modelo, comparando con el modelo base no modificado.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio publica 12 variantes con tamanos desde 1,9 GB hasta 8,3 GB, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de respuesta (la model card enlaza graficas comparativas de perplejidad de ikawrakow).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~1,9 GB; Q3_K_S ~2,0 GB; Q3_K_M ~2,3 GB; Q3_K_L ~2,5 GB; IQ4_XS ~2,5 GB; Q4_K_S ~2,5 GB; Q4_K_M ~2,7 GB; Q5_K_S ~3,0 GB; Q5_K_M ~3,1 GB; Q6_K ~3,5 GB; Q8_0 ~4,5 GB; f16 ~8,3 GB. A estos valores hay que anadir el overhead de contexto KV cache y el runtime.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070); las variantes Q8_0 y f16 requieren 8-12 GB o mas. Para despliegue en servidor, A100 o H100 son compatibles pero sobredimensionadas para un modelo de 4B.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones Q2_K a Q6_K caben en GPU con 4-8 GB de VRAM; Q8_0 y f16 requieren 8 GB o mas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y motores compatibles con GGUF como llama-cpp-python. El modelo base en safetensors soporta transformers y vLLM (segun los tags del repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-BF16-GGUF (este) | ~4,1B | no disponible | Apache 2.0 | GGUF (12 cuantizaciones) | Variante abliterated, solo ingles |
| Spark-X2.5-4B-Abliterixed-BF16 (base) | ~4,1B | no disponible | Apache 2.0 | safetensors | Modelo original BF16, soporte transformers/vLLM |
| Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF | ~4,1B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix del mismo base |
| Alternativas de ~4B (p. ej. familias Qwen, Llama, Phi) | ~3-4B | no disponible | variables | GGUF/safetensors | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas directas con otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, es previsible un sesgo hacia contenido angloparlante.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM de ~4B, el riesgo de alucinacion es relevante en tareas factuales.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, la variante "Abliterixed" ha eliminado mecanismos de rechazo, lo que puede facilitar usos indebidos y traslada al desplegador la responsabilidad sobre el contenido generado.
- Caveats para produccion: la cuantizacion Q3_K_M esta marcada como "lower quality" en la model card; Q4_K_S y Q4_K_M estan recomendadas por el autor; f16 se describe como "overkill" para el tamano del modelo. No hay datos de benchmarks que permitan estimar la perdida de calidad por cuantizacion.
- El proceso de abliteration puede degradar capacidades generales del modelo (razonamiento, adherencia a instrucciones) respecto al modelo original; no se documenta el impacto cuantitativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Spark-X2.5-4B-Abliterixed-BF16-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Spark-X2.5-4B-Abliterixed-BF16-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor (nethype GmbH): https://www.nethype.de/
