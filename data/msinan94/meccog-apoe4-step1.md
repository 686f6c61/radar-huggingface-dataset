# msinan94/meccog-apoe4-step1

## Resumen

`msinan94/meccog-apoe4-step1` no es un modelo de lenguaje entrenado, sino un repositorio de investigación publicado en Hugging Face bajo la etiqueta MecCog. Contiene el material del "Step 1" de un proyecto de curación de literatura científica centrado en el gen APOE4 y su relación con endosomas en la enfermedad de Alzheimer. El autor, Moaz Sinan (usuario `msinan94`), documenta en la model card el proceso de un pipeline multiagente guiado por humanos que extrae hallazgos experimentales de artículos científicos.

El repositorio no incluye pesos de un modelo neuronal, tokenizador ni configuración de inferencia. Lo que describe la model card es una metodología: cinco hipótesis (H1–H5) investigadas por subagentes, un sistema de auditoría determinista que verifica citas textuales contra ficheros cacheados mediante SHA-256, y un conjunto de revisiones realizadas con modelos propietarios de OpenAI (identificados como `codex:gpt-6-astra` y `codex:gpt-6.2-astra`). El resultado son ficheros JSON de curación (`curated/H1.json`–`H5.json`) y libros de trabajo validados.

Su relevancia es metodológica, no de modelado: ejemplifica un flujo de trabajo reproducible para curación de literatura biomédica asistida por LLM, con trazabilidad de procedencia y verificación determinista de citas. No debe confundirse con un modelo desplegable: no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un repositorio de metodología y datos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene JSON de curación y libros de trabajo `.xlsx`, según la model card) |

## Arquitectura y entrenamiento

No hay arquitectura de red ni entrenamiento. La model card describe un pipeline humano-máquina con cinco componentes: un coordinador que planifica las búsquedas H1–H5 y estandariza los campos "Experimental system" y "Directness"; cinco subagentes de curación que extraen hallazgos, citas literales, resúmenes, localizaciones y estadísticas (tamaño del efecto, valor p, tamaño muestral) con códigos de procedencia; un módulo determinista (`meccog_pipeline`) con scripts `verify_quotes.py`, `audit.py` y `validate_submission.py --strict` que comprueba cada cita contra los ficheros cacheados y verifica recibos de identidad, versión de texto y SHA-256; un enrutador de críticas (`llmroute`) que ejecuta 24 revisiones sin estado y 5 invocaciones de construcción; y un responsable de equipo que autoriza el acceso y firma el envío.

Las revisiones se realizaron con modelos propietarios de OpenAI (`codex:gpt-6-astra` en v1 y `codex:gpt-6.2-astra` en v2–v24 y construcciones). La propia model card advierte que la revisión "OpenAI-on-OpenAI" es solo consultiva y marca como `UNVERIFIED` la reutilización de servidores y la independencia entre proveedores. No se documentan datos de entrenamiento, número de tokens ni técnicas de alineación (RLHF/DPO), porque no aplica.

## Capacidades

- Curación de literatura científica: extracción estructurada de hallazgos experimentales sobre APOE4 y endosomas en Alzheimer a partir de artículos cacheados.
- Verificación determinista de citas: comprobación de cada cita no vacía contra el fichero fuente mediante `verify_quotes.py`.
- Auditoría de procedencia: recibos de identidad, `text_version` y SHA-256 por fichero mediante `audit.py`.
- Validación estricta de entregables: construcción y comprobación de libros de trabajo con `validate_submission.py --strict`.
- Orquestación multiagente: coordinador más cinco subagentes de curación (H1–H5) con roles separados.
- Registro de críticas y construcciones: 24 revisiones sin estado y 5 invocaciones de construcción documentadas con marcas temporales.
- No soporta generación de texto, tool calling, agentes autónomos desplegables, visión, audio ni capacidades multilingües en el sentido de un modelo de inferencia.

## Casos de uso

- Reproducción de una curación sistemática: un equipo de neurobiología puede replicar el pipeline H1–H5 para extraer hallazgos sobre APOE4 y endosomas, usando los JSON de curación como referencia y los scripts de auditoría para validar sus propias extracciones.
- Auditoría de citas en revisiones biomédicas: el patrón de `verify_quotes.py` más recibos SHA-256 sirve como plantilla para verificar que cada cita de una revisión sistemática existe literalmente en el artículo fuente y no ha sido alterada.
- Diseño de flujos multiagente con separación de roles: el esquema coordinador/subagentes/revisor es reutilizable para proyectos de extracción de datos donde se necesita trazabilidad de qué agente produjo cada afirmación.
- Validación estricta de entregables científicos: el uso de `validate_submission.py --strict` como puerta de calidad antes de un envío editorial es un patrón aplicable a cualquier manuscrito con datos tabulados.
- Documentación de procedencia para preprints: el registro de marcas temporales, versiones de modelo y veredictos (REJECT, DONE, UNC) permite auditar qué revisión produjo qué cambio en el manuscrito.
- Formación de investigadores en curación asistida por LLM: el repositorio sirve como caso de estudio de buenas prácticas (verificación determinista, marcas de `UNVERIFIED`) y de sus límites (revisión entre modelos del mismo proveedor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas de precisión, exhaustividad ni F1 sobre la curación, ni comparaciones cuantitativas con otras herramientas de extracción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos de modelo.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no disponibles.
- Requisitos reales: un entorno Python con los scripts `verify_quotes.py`, `audit.py` y `validate_submission.py`, acceso a los ficheros cacheados de artículos y, para las revisiones, acceso a los modelos propietarios referenciados en la model card.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de curación de literatura APOE4/endosomas publicados en Hugging Face, ni se dispone de métricas para establecer una comparación cuantitativa con otras herramientas de extracción biomédica.

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos, tokenizador ni pipeline; intentar cargarlo con `transformers` o `llama.cpp` fallará.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.
- La model card marca explícitamente como `UNVERIFIED` la reutilización de servidores, la independencia entre proveedores y los modelos usados en los siete roles del IDE; la revisión "OpenAI-on-OpenAI" es solo consultiva.
- El propio autor indica que el envío está en estado "pre-submission" y que el sello de correo y la subida del `.xlsx` están pendientes.
- Riesgo de alucinación en las extracciones: aunque se verifica la literalidad de las citas, la interpretación de "Directness" y "Experimental system" depende de juicio humano y de los subagentes.
- Sesgo de selección potencial: las hipótesis H1–H5 fueron planificadas por un coordinador, sin documentarse un protocolo de búsqueda sistemática con criterios de inclusión/exclusión reproducibles.
- Licencia MIT: permite uso comercial y modificación, pero al no haber pesos ni código de inferencia, la licencia cubre principalmente los datos de curación y la documentación.
- Idiomas: no se declaran; la literatura curada está presumiblemente en inglés, pero no se especifica.
- Fecha de creación declarada en 2026-11-18: coherencia temporal no verificable con la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/msinan94/meccog-apoe4-step1
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
