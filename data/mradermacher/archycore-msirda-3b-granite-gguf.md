# mradermacher/ArchyCore-Msirda-3B-Granite-GGUF

## Resumen

ArchyCore-Msirda-3B-Granite-GGUF es la coleccion de cuantizaciones GGUF, generada por mradermacher, del modelo base medismera/ArchyCore-Msirda-3B-Granite. El modelo original es un ajuste fino (fine-tune) de la familia IBM Granite, con aproximadamente 3.660 millones de parametros segun los pesos en safetensors, orientado a tareas de agente autonomo, tool calling, generacion de codigo, razonamiento y ciberseguridad ofensiva. Su proposito declarado es ofrecer un modelo compacto de "IA soberana" sin restricciones de rechazo (abliterated, zero-refusal), pensado para despliegues locales y entornos controlados por el usuario.

La relevancia de esta ficha radica en que el repositorio que nos ocupa no contiene los pesos originales en precision completa, sino un conjunto de ficheros GGUF en distintas cuantizaciones (desde Q2_K hasta f16) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos open source, y el modelo base procede del usuario medismera.

Conviene subrayar desde el principio que la model card proporcionada es muy escasa: no incluye detalles sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni resultados de benchmarks. Toda la informacion disponible se limita a metadatos, etiquetas y la tabla de cuantizaciones. Esta ficha refleja fielmente esa escasez y marca como "no disponible" todo aquello que no puede verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de IBM Granite, segun etiquetas); detalles internos no disponibles |
| Parametros totales | 3.659.737.600 (aprox. 3,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) y arabe (ar) segun la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repo | 32,8 GB (incluye todas las cuantizaciones) |
| Precisión de origen | bfloat16 (modelo base) |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

La informacion disponible no permite detallar la arquitectura interna del modelo. Las etiquetas indican que se trata de un fine-tune de la familia IBM Granite, lo que sugiere una arquitectura transformer decoder-only, pero no se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El modelo base se distribuye en bfloat16 y el autor de las cuantizaciones ha generado versiones GGUF estaticas (no imatrix), con lo que las cuantizaciones de menor bits (Q2_K, Q3_K) pueden degradar la calidad de forma notable.

Respecto al entrenamiento, la model card no aporta datos sobre el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni el proceso de "abliteration" que justifica las etiquetas uncensored y zero-refusal. Tampoco se documenta el ajuste fino sobre Granite ni las tecnicas de alineacion empleadas. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y, por tanto, se omite.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Razonamiento de multiples pasos (etiqueta reasoning), aunque sin datos que cuantifiquen su calidad.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Comportamiento orientado a agentes autonomos (ai-agent, autonomous-agent).
- Generacion de codigo (etiqueta coding).
- Capacidades de ciberseguridad y red team (etiquetas cybersecurity, red-team).
- Modo sin rechazo (zero-refusal, uncensored, abliterated): el modelo esta disenado para no negarse a peticiones, lo que implica riesgos de seguridad.
- Soporte multilingue limitado a ingles y arabe segun la model card.
- No se documentan capacidades de vision, audio ni thinking mode explicito.

## Casos de uso

- Agentes autonomos locales: el modelo puede integrarse en bucles de razonamiento y ejecucion de herramientas gracias a sus capacidades de tool calling, ejecutandose en un portatil con GPU de consumo mediante la cuantizacion Q4_K_M (2,3 GB).
- Automatizacion de tareas de codigo: generacion y refactorizacion de fragmentos en pipelines de desarrollo, con la ventaja de que el modelo cabe en VRAM modesta y puede desplegarse en entornos aislados sin conexion.
- Pruebas de seguridad ofensiva controladas: el caracter zero-refusal lo hace util en laboratorios de red team para generar payloads y escenarios de ataque, siempre dentro de un marco legal y etico estricto.
- Procesamiento de conversaciones en arabe e ingles: atencion al cliente o asistentes bilingues en entornos donde se requiera un modelo local y sin dependencia de APIs externas.
- Prototipado rapido de asistentes con Ollama: la disponibilidad de cuantizaciones pequenas permite iterar en local con `ollama run` o llama.cpp sin infraestructura dedicada.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de tecnicas de abliteration y de los riesgos asociados a modelos sin rechazo, permitiendo comparar comportamientos frente a versiones alineadas.
- Despliegue en entornos con soberania de datos: al ser un modelo compacto y local, encaja en escenarios donde no se permite enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,6 GB
  - Q3_K_M: ~1,9 GB
  - Q4_K_M: ~2,3 GB (recomendada por el autor)
  - Q5_K_M: ~2,7 GB
  - Q6_K: ~3,1 GB
  - Q8_0: ~4,0 GB
  - f16: ~7,4 GB
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para las cuantizaciones Q4-Q8 (GTX 1660, RTX 3060, RTX 4060, RTX 4090). Para f16 se recomienda al menos 8-10 GB.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas para cuantizaciones Q4-Q6.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente vLLM o SGLang con el modelo base en safetensors (las etiquetas los mencionan, aunque no se confirma compatibilidad con la version GGUF).
- Latencia y throughput: no disponibles. Al tratarse de un modelo de ~3,7B en cuantizacion Q4, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ArchyCore-Msirda-3B-Granite | ~3,66B | no disponible | no disponible | GGUF / safetensors | Fine-tune de Granite, zero-refusal, ingles/arabe |
| IBM Granite 3B (familia) | ~3B | no disponible en esta ficha | Apache 2.0 (habitual en Granite) | safetensors / GGUF | Modelo base alineado, sin capacidades de abliteration |
| Llama 3.2 3B | ~3,2B | 128K (segun documentacion publica) | Llama 3.2 Community License | safetensors / GGUF | Alternativa generalista con amplio ecosistema |
| Qwen2.5 3B | ~3,1B | 32K (segun documentacion publica) | Apache 2.0 (mayoria de variantes) | safetensors / GGUF | Buen rendimiento en codigo y multilingue |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que no puede establecerse una comparacion cuantitativa. Las cifras de contexto y licencia de los modelos alternativos provienen de su documentacion publica y pueden variar segun la version.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial. Es imprescindible contactar con el autor o consultar el modelo base antes de un despliegue productivo.
- El modelo esta explicitamente disenado como zero-refusal/uncensored: no rechazara peticiones daninas, lo que supone un riesgo grave en produccion y exige filtros y supervision humana.
- Riesgo elevado de alucinacion, comun en modelos de ~3B y agravado por la falta de datos de evaluacion.
- La model card no documenta sesgos conocidos, pero al entrenarse en ingles y arabe puede presentar sesgos culturales y linguisticos en ambos idiomas.
- Longitud de contexto desconocida: no puede garantizarse el manejo de conversaciones largas ni de documentos extensos.
- Las cuantizaciones Q2_K y Q3_K degradan la calidad de forma significativa; se recomienda Q4_K_M o superior para uso real.
- El repositorio pesa 32,8 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo fichero es obligatoria.
- No hay evidencia publica de benchmarks ni de validacion independiente; el uso en produccion debe acompanarse de evaluacion propia.
- El origen del fine-tune (medismera) y el proceso de abliteration no estan documentados, lo que dificulta auditar su comportamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-3B-Granite-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-3B-Granite
- Cuantizaciones imatrix (pesos ponderados): https://huggingface.co/mradermacher/ArchyCore-Msirda-3B-Granite-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ArchyCore-Msirda-3B-Granite-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
