# mradermacher/medgap-qwen-3.5-9b-GGUF

## Resumen

`mradermacher/medgap-qwen-3.5-9b-GGUF` es la version cuantizada en formato GGUF del modelo `infrerence/medgap-qwen-3.5-9b`, un modelo de lenguaje conversacional de 9.197.093.888 parametros afinado sobre la arquitectura Qwen 3.5 de 9B. Lo publica mradermacher (nethype GmbH) el 4 de septiembre de 2026 y recoge el trabajo de cuantizacion estatica del modelo base de infrerence, especializado en el dominio de las cartas de aviso (warning letters) de la FDA sobre dispositivos medicos.

El modelo resuelve un problema de nicho pero con implicaciones regulatorias claras: interpretar, resumir y clasificar la correspondencia que la FDA dirige a fabricantes de dispositivos medicos cuando detecta incumplimientos. Para ello, el autor del modelo base ha entrenado sobre el dataset `protocolsyncllc/fda-warning-letters`, y lo ha empaquetado con etiquetas de dominio (`fda warning letters`, `medical devices`) que permiten localizarlo facilmente en el Hub.

La relevancia actual del repositorio es doble: por un lado, permite ejecutar un modelo de 9B con calidad de cuantizacion Q4_K_M (5,9 GB) en GPU de usuario domestico o incluso CPU con llama.cpp; por otro, su licencia Apache 2.0 facilita el uso comercial en productos de compliance medico. A 26 de diciembre de 2026 acumula 1642 descargas, aunque no ha recibido ningun "like".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma detallada en la model card; por el nombre (`qwen-3.5-9b`) se infiere que hereda la arquitectura transformer densa de Qwen 3.5 (no se confirma en la ficha del repositorio) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base se publica como safetensors/transformers) |

## Arquitectura y entrenamiento

La model card del repositorio no describe en detalle la arquitectura ni el proceso de entrenamiento del modelo base. Los metadatos del Hub indican que el checkpoint original es `infrerence/medgap-qwen-3.5-9b`, con 9.197.093.888 parametros, y que se ha afinado sobre el dataset `protocolsyncllc/fda-warning-letters`. Por el identificador, se infiere que parte de la familia Qwen 3.5 de 9B, pero no hay documentacion en la ficha sobre numero de tokens de entrenamiento, composicion del dataset mas alla de su nombre, ni si se aplico RLHF, DPO o alguna forma de alineacion adicional. Tampoco se menciona decodificacion especulativa, atencion lineal ni hibridaciones con SSM.

El proceso de cuantizacion, en cambio, si esta documentado: mradermacher ha generado cuantizaciones estaticas de tipo GGUF (no iMatrix/weighted quants, que el autor advierte que no estan disponibles por su parte). La metadata interna indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere conversion directa desde los pesos Hugging Face originales. El repo contiene 12 ficheros GGUF, desde Q2_K (4,0 GB) hasta f16 (18,5 GB), lo que da un total de 83,6 GB en el repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con el formato conversacional propio de la familia Qwen.
- Razonamiento de dominio especializado en documentacion regulatoria de la FDA sobre dispositivos medicos (cartas de aviso).
- Clasificacion y resumen de comunicaciones regulatorias: extraccion de motivos de incumplimiento, referencias a secciones del FD&C Act, plazos de respuesta, etc.
- Comprension y generacion de texto en ingles (unico idioma declarado).
- Al ser un modelo de la familia Qwen 3.5, es razonable esperar capacidades generales de instruccion, pero no se documentan en esta ficha y no deben darse por confirmadas sin verificar el modelo base.
- No hay menciones a tool calling, function calling, uso como agente, modo de razonamiento explicito ni capacidades multimodales (vision o audio) en la informacion disponible.
- No se mencionan capacidades especiales adicionales; la unica especializacion declarada es el dominio FDA/medical devices.

## Casos de uso

- **Analisis de cartas de aviso de la FDA**: dado un PDF o texto de una warning letter, el modelo puede extraer los dispositivos afectados, los articulos regulatorios citados (510(k), QSR, MDR) y las acciones correctivas exigidas. Es adecuado porque ha sido afinado sobre cartas reales de la agencia.
- **Triaje de correspondencia regulatoria**: en un departamento de calidad, el modelo sirve para clasificar por severidad y tipo de incumplimiento un lote de comunicaciones recibidas, priorizando las que requieren respuesta urgente (tipicamente 15 dias habiles en la FDA). Su tamano de 9B permite ejecutarse en local sin enviar documentos sensibles a la nube.
- **Asistente de redaccion de respuestas regulatorias**: redactar borradores de respuesta formal a una warning letter estructurados en secciones (introduccion, analisis de causa raiz, plan de accion correctivo y preventivo, verificacion). El modelo puede generar el esqueleto y el tono formal a partir de la carta original.
- **Extraccion estructurada para compliance**: procesar cientos de warning letters historicas y convertirlas en JSON con campos como `fecha`, `empresa`, `dispositivo`, `citas_regulatorias`, `acciones_requeridas`. Utilizable en pipelines de auditoria con llama.cpp + salida JSON.
- **Formacion interna**: generar resumenes pedagogicos o estudios de caso a partir de cartas reales para sesiones de entrenamiento de personal de calidad y asuntos regulatorios de fabricantes de dispositivos medicos.
- **Busqueda semantica y RAG sobre historico regulatorio**: usarlo como generador en un pipeline RAG (por ejemplo, con LlamaIndex o LangChain) que indexe cartas de la FDA y permita preguntas en lenguaje natural del tipo "que motivos alega la FDA para expedientes 510(k) de bombas de infusion en 2025?". Su tamano cabe en una RTX 4090 en Q6_K o Q8_0.
- **Monitorizacion de riesgos**: dado un informe de auditoria o una desviacion interna, el modelo puede redactar una comparativa con precedentes de warning letters que sugiera si el caso tiene patrones similares a los que han derivado en accion regulatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de `mradermacher/medgap-qwen-3.5-9b-GGUF` no incluye tablas de MMLU, HumanEval, GSM8K, ni evaluaciones especificas de dominio (por ejemplo, exactitud en extraccion de campos de warning letters), y la ficha del modelo base `infrerence/medgap-qwen-3.5-9b` tampoco se ha aportado con esos datos.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según el fichero GGUF elegido, mas el overhead del contexto):
  - Q2_K: ~4,0 GB de pesos; con contexto medio, cabe en ~5-6 GB de VRAM.
  - Q3_K_M / Q3_K_L: ~4,8-5,1 GB de pesos; ~6-7 GB de VRAM total.
  - Q4_K_M (recomendado por el autor): ~5,9 GB de pesos; ~7-8 GB de VRAM con contexto moderado.
  - Q6_K: ~7,7 GB de pesos; ~9-10 GB de VRAM.
  - Q8_0: ~9,9 GB de pesos; ~11-12 GB de VRAM.
  - f16: ~18,5 GB de pesos; no recomendado salvo en GPU de gama profesional o A100/H100.
- **GPU recomendadas**: para las cuantizaciones Q4_K_M a Q8_0, una RTX 4090 (24 GB) permite cargar el modelo con contexto amplio y batch razonable; una RTX 4070 (12 GB) cubre Q4_K_M con contexto moderado; GPUs con 16 GB (por ejemplo, RTX 4080) permiten Q6_K con holgura. Para f16 conviene A100 40 GB, H100 80 GB o dual GPU. En GPUs menores (8 GB) puede funcionar en Q3_K_M-Q4_K_S con contexto reducido.
- **Compatibilidad con GPU de consumo**: si, en la practica totalidad de GPUs de consumo de los ultimos 3-4 anos, usando cuantizaciones Q4_K_M o inferiores.
- **Opciones de despliegue**: llama.cpp (el formato es GGUF), Ollama (importable desde el GGUF), LM Studio, vLLM (segun soporte GGUF de la version), y en general cualquier runtime compatible con GGUF. Para safetensors originales, transformers + vLLM o TGI.
- **Latencia y throughput**: no disponibles. No se han publicado cifras de tokens por segundo ni de latencia en la informacion proporcionada. Como referencia cualitativa del autor, Q4_K_S y Q4_K_M se etiquetan como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Como referencias de la misma categoria (LLM de ~9B orientado a dominio medico/regulatorio) podrian considerarse los modelos Qwen 3.5 9B genericos, pero no hay informacion de comparativas publicadas en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/medgap-qwen-3.5-9b-GGUF | 9,2 B | No disponible | Apache 2.0 | GGUF en HF |
| infrerence/medgap-qwen-3.5-9b (base) | 9,2 B | No disponible | Apache 2.0 | safetensors en HF |
| Qwen 3.5 9B generico | ~9 B | No disponible | Apache 2.0 (segun familia Qwen) | safetensors y GGUF |
| Otros modelos medicos de ~7-9B | No disponible | No disponible | Variable | No disponible |

## Limitaciones y advertencias

- **Idioma**: el modelo solo declara ingles (`en`). No hay garantia de calidad en castellano u otros idiomas, ni de traduccion fiable entre ingles y castellano.
- **Dominio estrecho**: el afinamiento especifico sobre warning letters de la FDA no garantiza un buen comportamiento en otras tareas regulatorias (EMA europea, AEMPS, MDR/IVDR) ni, por si mismo, de calidad suficiente en dominios generales.
- **Riesgo de alucinacion**: como cualquier LLM, puede inventar referencias a articulos del FD&C Act o a fechas de cartas; en un contexto regulatorio es obligatorio verificar cualquier salida contra la fuente original.
- **Falta de benchmarks**: no se han publicado evaluaciones cuantitativas del modelo base ni de las cuantizaciones. El trabajo del autor del GGUF es solo de conversion y cuantizacion, sin evaluacion adicional reportada.
- **Cuantizaciones de baja precision**: Q2_K, Q3_K_S y Q3_K_M tienen perdida de calidad notable; el propio autor indica "lower quality" para Q3_K_M. Para uso en produccion conviene Q4_K_M o superior.
- **No hay weighted/imatrix quants**: mradermacher indica que no las ha generado; las cuantizaciones disponibles son estaticas, lo que puede afectar la calidad de las IQ-quants frente a versiones iMatrix.
- **Licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No obstante, la naturaleza domino-especifica y los documentos de la FDA sobre los que se ha entrenado requieren revisar la procedencia del dataset `protocolsyncllc/fda-warning-letters` antes de uso comercial en productos de compliance.
- **Trazabilidad del modelo base**: la ficha del modelo base no se aporta; si su licencia o sus condiciones de entrenamiento difieren, el GGUF heredaria esas restricciones. Conviene revisar `https://huggingface.co/infrerence/medgap-qwen-3.5-9b` directamente.
- **Sesgos**: no hay informacion sobre sesgos conocidos del modelo; en un ambito regulatorio conviene auditar las salidas por sesgo hacia clasificaciones de severidad.
- **Produccion**: el autor advierte que no ha generado quants ponderados; la fecha de ultima actualizacion en el Hub (2026-12-26) sugiere mantenimiento reciente, pero la popularidad (0 likes) es muy baja y no hay un ecosistema de validacion que respalde el uso en entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/medgap-qwen-3.5-9b-GGUF
- Modelo base: https://huggingface.co/infrerence/medgap-qwen-3.5-9b
- Dataset de entrenamiento: `protocolsyncllc/fda-warning-letters` (referenciado en la model card; no se ha encontrado URL directa en la informacion proporcionada)
- Pagina del autor con resumen de cuantizaciones: https://hf.tst.eu/model#medgap-qwen-3.5-9b-GGUF
- Grafica comparativa de tipos de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Repositorio de ejemplo para uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
- Paper, blog y demo: no disponibles en la informacion proporcionada.
