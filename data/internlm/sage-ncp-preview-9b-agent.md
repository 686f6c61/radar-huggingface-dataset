# internlm/Sage-NCP-Preview-9B-Agent

## Resumen

Sage-NCP-Preview-9B-Agent es un modelo de lenguaje denso de 8,9 mil millones de parámetros desarrollado por InternLM (Shanghai AI Laboratory) y publicado en diciembre de 2026 bajo licencia Apache 2.0. Es la variante orientada a agentes de la familia Sage-NCP-Preview-9B, junto a las versiones Base, Instruct y Blender, y está fine-tuned específicamente para uso de herramientas multi-paso.

Su rasgo diferencial es la arquitectura Next Concept Prediction (NCP): el modelo no solo predice el siguiente token, sino también una representación de concepto de los cuatro tokens siguientes, mediante un encoder, un predictor de conceptos y un decoder. Combina capas Gated DeltaNet con capas Multi-head Latent Attention y emplea YaRN con escalado 32x para alcanzar una ventana de contexto de 262.144 tokens.

Es relevante ahora porque ofrece razonamiento con modo thinking activado por defecto y capacidad de encadenar llamadas a herramientas, validando resultados intermedios y decidiendo el siguiente paso, con despliegue en una sola GPU de gama alta (H200 en BF16). La serie se publica en fase Preview, con checkpoints orientados a tareas concretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sage-NCP densa (encoder + predictor de conceptos + decoder), con Gated DeltaNet y Multi-head Latent Attention |
| Parámetros totales | 8.896.602.394 (8,90B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (Base: 8.192 tokens) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con código personalizado, `custom_code`, librería transformers) |

Datos adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Dimensiones ocultas / feed-forward | 4.096 / 12.288 |
| Gated DeltaNet | 16 cabezas query/key, 32 cabezas value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rango query 1.536, rango key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codificación posicional | YaRN, escalado 32x desde 8.192 tokens |
| Clase del modelo | `SageNCPForCausalLM` |
| Clase de configuración | `SageNCPConfig` |
| Tipo de modelo | `sage_ncp` |

## Arquitectura y entrenamiento

La arquitectura NCP (Next Concept Prediction) Consta de tres módulos: un token encoder de 8 capas, un concept predictor de 16 capas y un token decoder de 8 capas. Cada grupo de cuatro capas combina tres capas Gated DeltaNet seguidas de una capa MLA, y una conexión residual aprendida mezcla estados entre capas y transmite información del encoder y del predictor al decoder. El predictor trabaja sobre estados agregados de cuatro tokens, de modo que, para un prompt de 4.096 tokens, cada una de sus 16 capas procesa 1.024 posiciones, un 75% menos que una capa a nivel de token; el encoder y el decoder sí procesan todos los tokens.

El mecanismo de conceptos usa 32 codebooks, cada uno con 128 vectores de dimensión 128. Una cabeza independiente puntúa los vectores de cada codebook; el predictor usa las puntuaciones brutas como pesos y concatena las 32 sumas ponderadas para formar un vector de concepto de 4.096 dimensiones que guía al decoder al generar los cuatro tokens siguientes uno a uno.

En cuanto al entrenamiento, Sage-NCP-Preview-9B-Agent parte de Base-Agentic y se ha afinado con supervisión (SFT) sobre ejemplos de razonamiento y uso de herramientas multi-paso, sin aprendizaje por refuerzo (RL). La cadena de checkpoints documentada por el autor es Base, Base-Long y Base-Agentic antes del SFT final. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto en inglés y chino con ventana de contexto de hasta 262.144 tokens.
- Uso de herramientas multi-paso: solicita una llamada a herramienta, inspecciona el resultado y decide el siguiente paso; la aplicación valida y ejecuta cada llamada y devuelve el resultado al modelo.
- Modo thinking activado por defecto mediante la plantilla de chat (`chat_template.jinja`), con razonamiento explícito antes de responder o de invocar herramientas.
- Razonamiento multi-paso orientado a tareas de agente.
- Capacidades de matemáticas y programación heredadas de la línea Instruct de la que deriva la rama agentica (la model card las atribuye explícitamente a Instruct; para Agent se cubren en la evaluación de benchmarks).
- Gestión de conversaciones con contexto largo, donde el diálogo, las definiciones de herramientas, los resultados de herramientas, el razonamiento y la respuesta final computan dentro del límite de tokens.

## Casos de uso

- Automatización de atención al cliente multi-turno: la ventana de 262.144 tokens permite mantener historiales largos y contexto de cuentas o tickets sin truncar, y el modo thinking ayuda a decidir cuándo consultar una herramienta (por ejemplo, estado de pedido) frente a responder directamente.
- Agentes de consulta a APIs internas: el modelo propone la llamada, la aplicación la valida y ejecuta, y devuelve el resultado; el bucle puede encadenar varias consultas hasta completar la tarea, con la sesión por defecto limitada a 32.768 tokens en el servidor de API del autor.
- Asistentes de desarrollo con acceso a repositorios: con 262K tokens de contexto cabe documentación extensa o varios ficheros de código, y el soporte de tool calling permite invocar búsquedas, linters o ejecuciones de test dentro de un flujo de agente.
- Automatización de flujos de trabajo con herramientas empresariales (CRM, correo, hojas de cálculo): el modelo planifica pasos, invoca herramientas y resume resultados, con la ejecución aislada en la aplicación anfitriona.
- Agentes de análisis de documentos largos: informes, contratos o expedientes de cientos de miles de tokens, con extracción de datos y llamadas a herramientas de cálculo o búsqueda durante el análisis.
- Tareas de razonamiento con verificación intermedia en dominio bilingüe inglés/chino: el modo thinking por defecto y la capacidad de inspeccionar resultados de herramientas permiten autocorregirse cuando una consulta devuelve datos inesperados.
- Integración en pipelines de automatización de agentes con servidores compatibles (LMDeploy, vLLM): el despliegue en una sola H200 en BF16 con contexto completo facilita entornos de evaluación y producción con carga de contexto muy alta.

## Benchmarks y rendimiento

El autor declara haber evaluado Sage-NCP-Preview-9B-Agent frente a Qwen3.5-9B, Ministral-3-8B-Reasoning-2512, Granite4.2-8B y Gemma 4 12B IT en seis benchmarks (gráfico) y en ocho en total (tabla), cubriendo uso de herramientas y código. Sin embargo, en la información disponible no se incluyen los valores numéricos de dichos benchmarks, por lo que no es posible reproducirlos aquí.

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantitativo de rendimiento disponible corresponde al checkpoint Base, no a Agent: en el test de estrés con H200, 16 peticiones concurrentes de 192K tokens de entrada cada una, Base decodificó 2,60 veces más rápido que Qwen3.5-9B-Base y usó 42,8 GiB de memoria GPU en pico. El autor advierte que el throughput y el uso de memoria de Agent dependen de la carga y de la configuración de servicio.

## Requisitos de hardware

- Inferencia en BF16: el autor ejecuta Agent en una sola NVIDIA H200 con la ventana completa de 262.144 tokens mediante el pipeline de LMDeploy. El tamaño del repositorio es de 17,8 GB, coherente con pesos BF16 de 8,9B parámetros.
- Memoria de referencia: para Base, 42,8 GiB de pico en H200 con 16 peticiones concurrentes de 192K tokens de entrada; no se publica una cifra equivalente para Agent.
- GPU recomendadas por el autor: NVIDIA H200 para contexto completo en una sola GPU. No se especifican otras GPU en la información disponible.
- GPU de consumo (RTX 4090, etc.): no disponible; no se documentan requisitos ni recetas para tarjetas de consumo.
- Opciones de despliegue documentadas: LMDeploy (pipeline Python y servidor de API local con soporte de tool calling) y vLLM. Se menciona además transformers como librería, con código personalizado (`custom_code`).
- Límite por defecto del servidor de API local: 32.768 tokens por sesión, contando conversación, definiciones de herramientas, resultados, razonamiento y respuesta.
- Latencia y throughput para Agent: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sage-NCP-Preview-9B-Agent | 8,90B densos | 262.144 tokens | Apache 2.0 | Enfoque en agentes multi-paso, thinking por defecto |
| Qwen3.5-9B | No disponible en la info | No disponible en la info | No disponible en la info | Usado como referencia en la evaluación del autor y en el test de estrés de Base |
| Ministral-3-8B-Reasoning-2512 | No disponible en la info | No disponible en la info | No disponible en la info | Usado como referencia en la evaluación del autor |
| Granite4.2-8B | No disponible en la info | No disponible en la info | No disponible en la info | Usado como referencia en la evaluación del autor |
| Gemma 4 12B IT | No disponible en la info | No disponible en la info | No disponible en la info | Usado como referencia en la evaluación del autor |

El autor compara Agent con Qwen3.5-9B, Ministral-3-8B-Reasoning-2512, Granite4.2-8B y Gemma 4 12B IT en benchmarks de uso de herramientas y código, pero los resultados numéricos de esa comparación no están recogidos en la información disponible. Tampoco se dispone de los datos de las alternativas (contexto, licencia) en esta ficha.

## Limitaciones y advertencias

- Modelo en fase Preview: el nombre y la fecha de publicación (diciembre de 2026) indican una versión preliminar; puede recibir cambios antes de una versión estable.
- Riesgo de alucinación: como todo modelo generativo, puede proponer llamadas a herramientas inexistentes, argumentos incorrectos o conclusiones erróneas; la aplicación debe validar toda llamada y ejecutar solo las autorizadas, tal como indica el autor.
- Sesgos conocidos: no disponible en la información proporcionada; no se ha publicado una evaluación de sesgos o de seguridad.
- Idiomas: solo se declaran inglés y chino; no hay soporte documentado para otros idiomas, incluido el castellano.
- Código personalizado: el modelo requiere `custom_code` y la clase `SageNCPForCausalLM`, lo que puede exigir versiones concretas de transformers o de los motores de inferencia (LMDeploy, vLLM) y limitar la compatibilidad con herramientas estándar.
- Presupuesto de contexto: en el servidor de API local, conversación, definiciones de herramientas, resultados, razonamiento y respuesta computan en el límite de 32.768 tokens por sesión por defecto, lo que puede truncar trayectorias de agente largas si no se ajusta.
- Requisitos de memoria elevados: el despliegue en BF16 con 262K de contexto se documenta en una H200; en GPU de menor capacidad será necesario recurrir a cuantización o a ventanas reducidas, sin recetas oficiales disponibles.
- Sin RL en el afinado: Agent se ha entrenado solo con SFT, sin refuerzo, lo que puede limitar la robustez en trayectorias de herramientas muy largas o fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación; no impone restricciones de uso comercial conocidas, más allá de las obligaciones estándar de la licencia (conservación de avisos y mención de cambios).

## Enlaces

- Modelo Agent (Hugging Face): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Modelo Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Modelo Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Modelo Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Lenguaje Base-Agentic: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic
- Lenguaje Base-Long: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long
- Colección de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Plantilla de chat del repositorio: ./chat_template.jinja
- Documentación de entrenamiento de la familia: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base#training-and-checkpoints
- Inferencia en una GPU (Base): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base#single-gpu-inference
- Paper de referencia: arXiv 2609.10715
