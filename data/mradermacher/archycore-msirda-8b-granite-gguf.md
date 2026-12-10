# mradermacher/ArchyCore-Msirda-8B-Granite-GGUF

## Resumen

ArchyCore-Msirda-8B-Granite-GGUF es la distribucion en formato GGUF del modelo ArchyCore-Msirda-8B-Granite, un modelo de lenguaje de 8.791.592.960 parametros (aproximadamente 8,8 mil millones) afinado por el usuario medismera a partir de la familia IBM Granite. Esta version concreta ha sido generada por mradermacher, un conocido publicador de cuantizaciones estaticas para el ecosistema llama.cpp y Ollama, y ofrece el modelo original en un abanico de precisiones que van desde Q2_K hasta f16.

El modelo se presenta como un afinamiento orientado a casos de uso de agente autonomo, tool calling, generacion de codigo, ciberseguridad ofensiva (red-team) y razonamiento, con un enfasis explicito en la ausencia de rechazos (etiquetas uncensored, abliterated, zero-refusal). Declara soporte para ingles y arabe, y esta pensado para desplegarse tanto en transformers como en vLLM, SGLang, Ollama y llama.cpp.

La relevancia de esta ficha radica en que el modelo base no dispone de model card detallada en la informacion proporcionada: la informacion disponible se limita a la metadata de Hugging Face, los tags y la tabla de cuantizaciones. Por tanto, la mayoria de especificaciones tecnicas (contexto, licencia, datos de entrenamiento, benchmarks) no estan documentadas y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la arquitectura de IBM Granite; detalles no disponibles) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles y arabe (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |
| Precisión original | bfloat16 |
| Tamano del repo | 78,2 GB |
| Pipeline | No disponible |
| Descargas | 787 |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

La informacion proporcionada no documenta la arquitectura interna ni el proceso de entrenamiento del modelo. Por la metadata se sabe que el modelo base es medismera/ArchyCore-Msirda-8B-Granite, afinado a partir de la familia IBM Granite (tag `granite`, `ibm-granite`), lo que sugiere una arquitectura transformer decoder-only propia de Granite, pero no se dispone de datos sobre numero de capas, dimension oculta, mecanismos de atencion ni vocabulario.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o abliteration (aunque los tags `abliterated` y `uncensored` apuntan a un proceso de eliminacion de rechazos, sin detalle tecnico). Esta version GGUF es una conversion estatica del modelo base realizada por mradermacher; no se ha vuelto a entrenar en este paso, solo se ha cuantizado. Existe una variante con cuantizaciones ponderadas/imatrix en un repositorio separado (i1-GGUF).

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento (tag `reasoning`).
- Generacion de codigo (tag `coding`).
- Tool calling y function calling (tags `tool-calling`, `function-calling`).
- Comportamiento orientado a agentes autonomos y razonamiento multi-paso (tags `ai-agent`, `autonomous-agent`).
- Casos de uso de ciberseguridad y red-team (tags `cybersecurity`, `red-team`).
- Multilingue: ingles y arabe declarados.
- Modo sin rechazos (tags `uncensored`, `abliterated`, `zero-refusal`, `unrestricted`): el modelo esta disenado para no declinar peticiones, lo que incluye contenido sensible.
- Compatible con vLLM, SGLang, Ollama y llama.cpp segun los tags.

## Casos de uso

- Agente autonomo de automatizacion de tareas: el modelo declara soporte de tool calling y comportamiento de agente, por lo que puede encadenar llamadas a funciones y APIs en flujos multi-paso, integrandose en orquestadores tipo LangChain o similares.
- Asistente de programacion en local: con cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (6,4 GB) puede ejecutarse en una GPU de consumo y usarse como copiloto de codigo sin enviar codigo a servicios externos.
- Analisis de seguridad ofensiva y red-team: el perfil sin rechazos y el tag de ciberseguridad lo orientan a tareas de pentesting asistido, generacion de payloads de prueba y revision de configuraciones, siempre en entornos controlados y con autorizacion.
- Procesamiento de documentacion en arabe e ingles: al declarar ambos idiomas, puede emplearse en tareas de extraccion, resumen o traduccion bidireccional en esos dos idiomas.
- Despliegue en Ollama o llama.cpp para prototipado rapido: la disponibilidad de GGUF en multiples precisiones permite probar el modelo en portatiles o estaciones sin GPU dedicada usando Q2_K (3,5 GB) o Q3_K_S (4,0 GB).
- Chat conversacional sin filtros para investigacion: util en estudios de seguridad, alineacion y comportamiento de modelos, donde se necesita un modelo que no aplique rechazos por defecto para analizar respuestas.
- Servicio de inferencia con vLLM/SGLang: para cargas concurrentes en servidor, la version en safetensors bfloat16 del modelo base permite desplegar con motores de alto rendimiento, aunque esta ficha concreta es GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF): Q2_K 3,5 GB; Q3_K_S 4,0 GB; Q3_K_M 4,4 GB; Q3_K_L 4,8 GB; IQ4_XS 5,0 GB; Q4_K_S 5,2 GB; Q4_K_M 5,4 GB; Q5_K_S 6,2 GB; Q5_K_M 6,4 GB; Q6_K 7,3 GB; Q8_0 9,4 GB; f16 17,7 GB. A estos valores hay que sumar el overhead de contexto KV cache, que no esta documentado.
- GPU recomendadas: para f16 y Q8_0, GPU de 24 GB o mas (RTX 4090, A100 40 GB, H100). Para Q4_K_M y Q5_K_M, GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080). Para Q2_K y Q3_K_S, GPU de 6 GB o incluso CPU.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q2_K a Q6_K caben en tarjetas de 8 GB o mas; Q8_0 y f16 requieren 12-24 GB).
- Opciones de despliegue: llama.cpp, Ollama, vLLM y SGLang (segun tags). El modelo base en safetensors admite transformers y vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ArchyCore-Msirda-8B-Granite (esta ficha) | 8,79 B | No disponible | No disponible | GGUF | Afinamiento sin rechazos, ingles/arabe |
| IBM Granite 8B (familia base) | ~8 B | No disponible | No disponible | safetensors/GGUF | Modelo original de IBM, con alineacion estandar |
| Llama 3.1 8B | 8,03 B | 128 K | Llama 3.1 Community | safetensors/GGUF | Referencia generalista de 8B |
| Qwen2.5 7B | 7,6 B | 128 K | Apache 2.0 | safetensors/GGUF | Alternativa multilingue con contexto largo |

Los datos de comparacion de los modelos alternativos provienen de conocimiento general y no de la informacion proporcionada; los del modelo de esta ficha se limitan a lo documentado en la metadata. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (medismera/ArchyCore-Msirda-8B-Granite) antes de cualquier despliegue en produccion.
- Modelo sin rechazos (uncensored/abliterated): puede generar contenido sensible, ofensivo o inseguro; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no documentado, pero inherente a modelos de 8B; no hay benchmarks que cuantifiquen su fiabilidad.
- Contexto no disponible: se desconoce la ventana maxima, lo que limita el diseno de pipelines con documentos largos.
- Idiomas limitados a ingles y arabe segun la model card; el rendimiento en castellano no esta garantizado ni evaluado.
- La model card de esta version GGUF es una plantilla generica de cuantizacion; no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones.
- El proceso de abliteration puede degradar capacidades generales respecto al modelo base original; no hay datos que lo confirmen o desmientan.
- Fecha de creacion en 2026: verificar la vigencia y el soporte del modelo antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-8B-Granite-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-8B-Granite
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ArchyCore-Msirda-8B-Granite-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ArchyCore-Msirda-8B-Granite-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
