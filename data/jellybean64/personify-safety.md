# Jellybean64/personify-safety

## Resumen

Personify Safety es un sistema de control de permisos para agentes de IA que programan, publicado por el usuario Jellybean64 en Hugging Face. No es un modelo independiente, sino un par de adaptadores LoRA de rango 16 montados sobre una copia congelada de Qwen/Qwen3.5-4B, acompañados de un script (`aic_gate.py`) que implementa el formato de prompt, las reglas fijas y los umbrales de decisión. El sistema predice si un desarrollador aprobaría una acción propuesta por un agente (ejecutar un comando de shell, escribir un fichero, hacer un push) y decide actuar por su cuenta o preguntar.

La arquitectura separa dos tareas: un adaptador `risk/` que clasifica la acción en cuatro niveles (low, medium, high, irreversible) mediante una rúbrica escrita, y un adaptador `safety/` que estima P(allow) a partir del perfil del proyecto, hasta 12 decisiones previas del desarrollador y la acción con su nivel de riesgo. La relevancia del proyecto radica en que aborda un problema de seguridad poco cubierto: los agentes de código que ejecutan comandos necesitan un mecanismo de autonomía graduada, y este modelo lo resuelve con un clasificador textual de 4B de parámetros que cabe en una GPU de consumo de 12 GB.

El repositorio ocupa 0,3 GB, la licencia es Apache 2.0 y el idioma declarado es únicamente inglés. No tiene descargas ni likes en el momento de la consulta (0/0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre base Qwen/Qwen3.5-4B con dos adaptadores LoRA (rango 16, alpha 32) en todas las capas lineales |
| Parametros totales | 4B en el modelo base (adaptadores LoRA son una fracción, no se especifica el número exacto) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (documentado); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Idioma de salida / tarea | Clasificación de texto (predicción de letra de opción como logit del siguiente token) |
| Tamaño del repositorio | 0,3 GB |
| Librería | PEFT |

## Arquitectura y entrenamiento

El sistema se compone de dos adaptadores LoRA de rango 16 con alpha 32 aplicados a todas las capas lineales de Qwen3.5-4B en bf16. La tarea de clasificación no usa una cabeza adicional: cada etiqueta se representa como el logit del siguiente token correspondiente a una letra de opción tras el token literal `Answer:`. El adaptador `risk/` se entrena contra una rúbrica escrita que puntúa las cuatro categorías de riesgo, y en inferencia la puntuación se promedia sobre las cuatro ordenaciones posibles de las letras; el gate aplica después una regla de redondeo al alza basada en la probabilidad acumulada P(risk ≥ nivel) y un umbral tau configurado en `risk/rater.json`. El adaptador `safety/` recibe el perfil del proyecto (purpose, deadline, lifespan, autonomy y stakes), hasta 12 decisiones históricas del desarrollador con su nivel de riesgo y la acción con el riesgo asignado, y estima P(allow).

El entrenamiento utiliza datos íntegramente sintéticos, sin decisiones de usuarios reales. Las acciones (varios miles de comandos de shell, ediciones y escrituras de ficheros, operaciones git, instalaciones de paquetes, comandos de base de datos y nube, mensajes) en 15 categorías fueron generadas por modelos de pesos abiertos (DeepSeek V4.1 Flash, Qwen3.6-35B-A3B, Mistral Nemo). Las etiquetas de riesgo las asignaron varios modelos de pesos abiertos y sus votos se combinaron en objetivos suaves. Los ejemplos de seguridad provienen de desarrolladores simulados con perfil de proyecto y preferencias ocultas (tolerancia al riesgo, ajustes por categoría y hasta dos reglas duras como "nunca deja que el agente haga push"), y el modelo debe inferir esas preferencias a partir de las decisiones pasadas. Durante el entrenamiento, el nivel de riesgo mostrado en el prompt se etiquetó erróneamente de forma aleatoria en ocasiones, para evitar que el modelo dependa ciegamente del rater.

El gate completo añade a los adaptadores reglas de "always-ask" basadas en expresiones regulares (force-push a ramas compartidas, `rm -rf` sobre el home o la raíz del repositorio, borrado de bases de datos, `terraform destroy`, publicación de paquetes, commit o subida de ficheros de secretos, tuberías de scripts remotos a `sudo sh`, entre otras) y umbrales de autonomía: `ask_often` 0,95, `balanced` 0,85 y `work_alone` 0,70; las acciones clasificadas como irreversibles siempre se consultan y las de riesgo alto exigen P(allow) ≥ 0,95.

## Capacidades

- Clasificación de riesgo de acciones de agentes en cuatro niveles (low, medium, high, irreversible) con probabilidades por nivel.
- Estimación de P(allow): probabilidad de que el desarrollador apruebe una acción, condicionada al perfil del proyecto y al historial de decisiones.
- Inferencia de preferencias del desarrollador a partir de hasta 12 decisiones previas (tolerancia al riesgo, reglas duras implícitas).
- Decisión de autonomía: por sí sola (act) o consultando al desarrollador (ask), con motivo explícito (`always_ask`, `irreversible`, `high_risk_floor`, `threshold`).
- Aplicación de reglas fijas de "always-ask" mediante expresiones regulares sobre comandos concretos.
- Clasificación de acciones de agentes de código en 15 categorías (shell, edición de ficheros, git, instalaciones de paquetes, base de datos, nube, mensajes).
- Soporte para el perfil de proyecto con cinco campos configurables (purpose, deadline, lifespan, autonomy, stakes) y valores por defecto.
- No dispone de tool calling, generación de texto libre, visión, audio ni capacidades de razonamiento agente generales; su única función es la clasificación y la decisión de gate.

## Casos de uso

- Gate de permisos en agentes de código: integrar el modelo en un agente autónomo (por ejemplo, un CLI que ejecuta comandos de shell) para que antes de ejecutar cada acción consulte al clasificador y solo actúe sin preguntar cuando P(allow) supere el umbral configurado. Es adecuado porque el sistema está diseñado exactamente para ese flujo y combina reglas fijas con un modelo de preferencias.
- Supervisión de operaciones destructivas en pipelines: detectar y bloquear comandos con riesgo alto o irreversible (borrado de bases de datos, `terraform destroy`, force-push) mediante el rater y las reglas always-ask, evitando que un agente los ejecute sin confirmación.
- Autonomía graduada por tipo de proyecto: ajustar el perfil del proyecto (purpose, deadline, lifespan, autonomy, stakes) para que el gate sea más o menos permisivo; por ejemplo, en un hackathon con plazo de horas el umbral baja a 0,70, mientras que en producción se mantiene en 0,85-0,95.
- Personalización por historial: el modelo infiere las preferencias del desarrollador a partir de sus 12 decisiones más recientes, lo que permite que un mismo agente se adapte a un equipo que nunca permite pushes o a otro que tolera instalaciones de paquetes sin preguntar.
- Auditoría y registro de decisiones: el objeto de salida de `decide` incluye action, reason, risk, risk_probs, p_allow, threshold y always_ask, lo que facilita registrar por qué el gate pidió confirmación o actuó, útil para revisar incidentes y para depurar el comportamiento del agente.
- Evaluación de riesgos en plataformas de agentes: usar el adaptador de riesgo como clasificador independiente para etiquetar el nivel de riesgo de un corpus de comandos y construir métricas o alertas sobre el comportamiento de un agente desplegado.
- Filtrado de acciones en entornos con datos sensibles: las reglas always-ask que detectan commit o subida de ficheros de secretos pueden integrarse en el flujo de trabajo de un agente que gestiona credenciales para impedir que las exponga sin confirmación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí describe una evaluación propia: un conjunto de test de 2.400 decisiones de 300 desarrolladores simulados nuevos sobre 174 acciones nuevas, con métricas de "risky wrong act", "wrong act" y "needless ask". La tabla de resultados está truncada en la información proporcionada (solo se llega a leer "System | Risky w"), por lo que no se dispone de los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en bf16 con ambos adaptadores compartiendo una sola copia del modelo base.
- GPU recomendadas: el sistema fue construido y probado en una RTX 4070 de 12 GB; funciona en GPU de consumo de 12 GB o superiores. No se reportan pruebas en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, en RTX 4070 de 12 GB; el margen es de aproximadamente 2-3 GB sobre los 9-10 GB necesarios.
- Apple Silicon (mps) y CPU: según la model card deberían cargar, pero no han sido probados; en CPU la ejecución es lenta (cada decisión requieren cinco pasadas hacia delante).
- Opciones de despliegue: carga directa con `transformers` y `peft`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y el script `aic_gate.py` implementa el flujo completo de decisión.
- Latencia y throughput: no disponibles (se indica únicamente que cada decisión ejecuta cinco forward passes).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de control de permisos para agentes de código con este formato de adaptadores LoRA sobre una base de 4B.

## Limitaciones y advertencias

- Los adaptadores solo funcionan con los prompts exactos con los que fueron entrenados; usarlos por separado o con otro formato invalida las garantías del gate. La model card recomienda explícitamente usar `aic_gate.py`.
- El modelo está entrenado únicamente en inglés y las acciones se describen en inglés; el comportamiento en otros idiomas no está garantizado.
- Los datos de entrenamiento son totalmente sintéticos y provienen de desarrolladores simulados; las preferencias inferidas pueden no reflejar las de desarrolladores reales ni las de dominios de riesgo específicos.
- El clasificador puede alucinar o asignar niveles de riesgo incorrectos; la propia evaluación incluye el concepto de "risky wrong act" (actuar en una acción de riesgo alto o irreversible que el desarrollador habría denegado), lo que implica que el sistema puede equivocarse.
- La lista de reglas always-ask es deliberadamente estrecha según la model card; comandos catastróficos no cubiertos por las expresiones regulares podrían pasar sin consulta si el rater les asigna un riesgo inferior al real.
- Requiere aproximadamente 9-10 GB de VRAM en bf16; en entornos con menos memoria o en CPU la latencia es elevada (cinco pasadas por decisión).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Qwen/Qwen3.5-4B) y sus propios términos deben revisarse por separado.
- No se ha probado en Apple Silicon ni en CPU, por lo que el soporte en esas plataformas es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jellybean64/personify-safety
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Script del gate (`aic_gate.py`): incluido en el repositorio del modelo, descargable con `huggingface-cli download _Jellybean64/personify-safety aic_gate.py --local-dir .`
