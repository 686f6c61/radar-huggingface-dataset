# Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF

## Resumen
AETHOS Cerberus-4B Oracle v3.3 (GGUF) es un modelo de generacion de texto de 4.205.751.296 parametros desarrollado por Luminia Privacy Labs (Luminia-productions) y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como el "organo subconsciente" de una arquitectura propietaria denominada AETHOS Bicameral Brain-Mimicry, pensada para ejecutarse como sidecar siempre activo junto a un modelo estratega de mayor tamano (por ejemplo, Shogun-20B-Apex v2.0 o Cerberus-35B Shogun v3.3) en GPUs de 6 GB de VRAM.

Su propuesta de valor se centra en el ambito de la ciberseguridad y el enrutamiento de herramientas: escanea trazas multi-paso, detecta puntos ciegos, comprime logs extensos en handoffs estructurados y emite senales de "curiosidad epistemica" para romper bucles de razonamiento. La distribucion analizada es un unico archivo GGUF en cuantizacion Q8_0 de 4,48 GB, con soporte declarado para ingles, neerlandes y frances.

El modelo se publica como Research Preview experimental: la propia model card advierte de que los pesos abiertos son builds de evaluacion local, mientras que los modelos flagship de produccion (AETHOS Forge-27B y el stack PALAMEDES completo) no se liberan publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura interna; se describe como parte de la arquitectura propietaria AETHOS Bicameral Brain-Mimicry) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como spec oficial; el ejemplo de lanzamiento usa `-c 16384` |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado en este repo, 0% Q4) |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `aethos-cerberus-4b-v331-neuro-oracle-Q8_0.gguf`, 4,48 GB) |

## Arquitectura y entrenamiento
La informacion disponible no especifica la arquitectura interna del modelo (transformer, MoE, hibrida u otra), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card lo describe funcionalmente como un "organo subconsciente" dentro de una arquitectura propietaria de "mimetismo cerebral bicameral" denominada AETHOS, disenada para operar en paralelo a un modelo estratega de mayor escala.

Las innovaciones tecnicas destacadas por el autor son de caracter funcional mas que arquitectonico: homeostasis neuro-endocrina simulada, impulsos de curiosidad epistemica que emiten etiquetas como `[PALAMEDES_CURIOSITY_IMPULSE]` y `[EPISTEMIC-GAP]`, compresion sin perdida de logs extensos en handoffs ancorados por hash, higiene frente a inyeccion de prompts y enrutamiento canonico de herramientas. El autor afirma que los checkpoints se han construido en "linaje de precision completa (0% Q4)", aunque no aporta detalles del proceso de entrenamiento.

## Capacidades
- Generacion de texto conversacional en ingles, neerlandes y frances.
- Enrutamiento de herramientas (tool routing): mapea peticiones ambiguas multi-herramienta a esquemas canonicos.
- Analisis de trazas multi-paso de agentes para detectar puntos ciegos, archivos o endpoints no explorados e hipotesis estancadas.
- Emision de senales estructuradas de curiosidad epistemica y pivote lateral para evitar bucles de razonamiento de horizonte largo.
- Compresion de salidas de compilador, trazas de CI y volcados de depuracion multi-archivo en handoffs estructurados con anclaje por hash.
- Higiene frente a inyeccion de prompts en logs y diffs no confiables.
- Generacion de resumenes de triaje de nivel ejecutivo.
- Razonamiento criptografico y matematico (segun evaluaciones propias del autor).
- Verificacion con solvers Z3/SMT y algebra lineal cuantica (segun evaluaciones propias del autor).
- Cumplimiento estricto de esquemas JSON de seguridad (segun evaluaciones propias del autor).
- No se menciona soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Sidecar subconsciente en pipelines agenticos: ejecutado con `llama-server` en paralelo a un modelo estratega de 20B-35B, el modelo escanea las trazas del agente principal y emite senales de curiosidad o brechas epistemicas cuando detecta bucles o hipotesis estancadas, aprovechando su baja huella de 4,48 GB en Q8_0 para no competir por VRAM.
- Auditoria de seguridad de codigo y configuraciones: el modelo puede procesar diffs, logs de autenticacion y trazas de API para resumir hallazgos y mapear peticiones a esquemas JSON estrictos, ambito donde el autor reporta 100% de acierto de esquema en su evaluacion interna.
- Compresion de salidas de compilacion y CI: integrado en un pipeline de CI/CD, condensa volcados extensos de compilador y trazas de tests en handoffs estructurados que el modelo estratega consume sin inflar el contexto.
- Triaje de alertas SOC: clasifica y resume alertas de seguridad en formato ejecutivo, filtrando payloads de inyeccion de prompts incrustados en logs no confiables antes de pasarlos a un modelo de mayor capacidad.
- Enrutamiento de herramientas en asistentes conversacionales: en un asistente con decenas de herramientas registradas, desambigua peticiones del usuario y las traduce a llamadas canonicas, reduciendo errores de seleccion de herramienta.
- Evaluacion local en entornos con privacidad estricta: al caber en GPUs de 6 GB y publicarse bajo Apache 2.0, permite desplegar un componente de analisis en estaciones de trabajo o portatiles sin enviar datos a APIs externas.
- Generacion de resumenes de depuracion multi-archivo: durante sesiones de depuracion largas, el modelo mantiene un handoff comprimido y ancorado por hash de los archivos y hallazgos relevantes, facilitando el traspaso entre sesiones o entre agentes.

## Benchmarks y rendimiento
Los unicos datos disponibles son evaluaciones internas del autor, ejecutadas con `temp=0.0` y `pass@1` sobre un conjunto deterministico de 40 tareas held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Tarea (evaluacion propia del autor) | Resultado |
|---|---|
| Precision de esquema JSON de seguridad estricto | 100% (3/3) |
| Matematicas criptograficas | 80% (4/5) |
| Verificacion con solver Z3/SMT | 67% (2/3) |
| Algebra lineal cuantica | 60% (6/10) |
| Salidas vacias o con fuga en 40 tareas deterministas | 0 |

## Requisitos de hardware
- VRAM estimada: 4,48 GB para el archivo Q8_0 completo; el autor indica que cabe en cualquier GPU de 6 GB.
- GPU recomendadas por el autor: RTX 3060 Laptop GPU de 6 GB, con rendimiento declarado de mas de 100 tokens/s.
- Compatibilidad con GPU de consumo: si, en GPUs de 6 GB o superiores con `-ngl 99`.
- Opciones de despliegue: `llama-server` (comando de ejemplo en la model card con `-ngl 99 -c 16384 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`); al ser GGUF, es compatible con llama.cpp y derivados como Ollama, aunque el autor solo documenta `llama-server`. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: mas de 100 tokens/s declarados en RTX 3060 Laptop GPU de 6 GB; no se aportan mediciones de latencia.
- SHA-256 del archivo: `a26675a6f549a989515f3cfcf617a9b16a5c1f1f3bf34c90d835500feeb90362`.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoria en la informacion proporcionada. El autor menciona como modelos de su propia familia, no como alternativas directas, a AETHOS Shogun-20B-Apex v2.0 (MoE de 144 expertos, contexto nativo de 1M, 16,05 GiB en Q6_K) y AETHOS Cerberus-35B Shogun v3.3 (MoE de 256 expertos), ambos disenados como estrategas principales y no como sidecar de 4B. No hay comparativa disponible con modelos de 4B de otros fabricantes.

| Modelo | Parametros | Contexto | Rol | Licencia |
|---|---|---|---|---|
| AETHOS Cerberus-4B Oracle v3.3 (GGUF) | 4,2B | No disponible (ejemplo con 16K) | Sidecar subconsciente y enrutador | Apache 2.0 |
| AETHOS Shogun-20B-Apex v2.0 | 20B (MoE, 144 expertos) | 1M nativo (segun autor) | Estratega autonomo de herramientas | No disponible en la informacion |
| AETHOS Cerberus-35B Shogun v3.3 | 35B (MoE, 256 expertos) | 1M (segun autor) | Macro-estratega de seguridad y sistemas | No disponible en la informacion |

## Limitaciones y advertencias
- Build de Research Preview experimental: el propio autor advierte de que los pesos abiertos son para evaluacion local, computacion cientifica y ingenieria de seguridad autorizada, no para produccion sin validacion.
- Los benchmarks reportados son internos, sobre 40 tareas deterministas y con `temp=0.0`; no hay evaluaciones independientes ni benchmarks estandar publicados.
- Cobertura linguistica limitada a ingles, neerlandes y frances; no se declara soporte de espanol.
- Longitud de contexto no especificada oficialmente; el ejemplo de despliegue usa 16384 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- Riesgo de alucinacion no cuantificado; las tareas de seguridad y criptografia requieren verificacion humana o con herramientas externas (el propio autor reporta solo 67% en verificacion Z3/SMT y 60% en algebra lineal cuantica).
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como preview y el ecosistema asociado (SDK, harness, servicios) tiene condiciones propias que deben revisarse.
- La model card incluye contenido promocional y referencias a servicios comerciales del autor; las afirmaciones de rendimiento no estan verificadas de forma independiente.
- El modelo esta disenado para operar junto a un estratega mayor; su uso en solitario puede no ofrecer el comportamiento esperado en tareas complejas de razonamiento de horizonte largo.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- Modelo relacionado (estratega 20B): https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo relacionado (estratega 35B): https://huggingface.co/Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Harness de evaluacion: https://github.com/luminiaproductions-ai/aethos-eval-harness
- Web del autor: https://luminiaproductions.com
- Plataforma: https://platform.luminiaproductions.com
- Contacto: https://luminiaproductions.com/contact/
