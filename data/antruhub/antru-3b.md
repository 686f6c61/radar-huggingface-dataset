# ANTRUhub/ANTRU-3B

## Resumen

ANTRU-3B es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-3B-Instruct orientado a asistencia de programación, desarrollado por el autor ANTRUhub. Se basa en una arquitectura Qwen2 de tipo transformer decoder-only con 3.090 millones de parámetros, y se entrenó mediante LoRA sobre una GPU de consumo (GeForce MX150 de 2 GB, junto a una CPU Intel i7-8550U) aplicando un currículo personalizado de 302 ejemplos.

El modelo resuelve tareas concretas de asistencia local: generación de código ejecutable con explicaciones, razonamiento paso a paso en matemáticas y depuración, emisión de bloques JSON con la etiqueta `tool_call` para integración en harnesses de agentes, y un patrón conversacional de "aclarar una vez y entregar". Su relevancia radica en que demuestra un ajuste fino reproducible realizado íntegramente en hardware de consumo, con pesos publicados en safetensors y GGUF (cuantización Q4_K_M de unos 1,8 GB).

La ventana de contexto declarada es de 128K tokens mediante escalado YaRN (contexto nativo de 32K multiplicado por 4). La licencia es la Qwen Research License, por lo que el uso queda restringido a investigación y entornos no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (derivado de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3,09B (3.090 millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128K tokens con YaRN (contexto nativo de 32K x 4) |
| Tipos de cuantizacion | GGUF Q4_K_M (unos 1,8 GB); pesos fp16 fusionados |
| Idiomas soportados | Ingles (segun la model card; no se declara multilingue) |
| Licencia | Qwen Research License (investigacion y uso no comercial) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

ANTRU-3B hereda la arquitectura de Qwen2.5-Coder-3B-Instruct: un transformer decoder-only de 3.090 millones de parámetros con atención y proyecciones MLP completas (q/k/v/o/gate/up/down). El ajuste fino se realizó con LoRA de rango r=16, alpha=32 y dropout 0,05, aplicado a todas las proyecciones de atención y MLP. El entrenamiento consistió en una única época sobre 302 ejemplos con enmascaramiento de pérdida solo en las respuestas del asistente y formato ChatML, empleando AdamW con tasa de aprendizaje 1e-4 y programación coseno; el LoRA se ejecutó en fp32 sobre CPU durante unas 2 horas. Posteriormente los adaptadores se fusionaron en fp16 y se convirtieron a GGUF mediante `convert_hf_to_gguf.py` de llama.cpp, obteniendo la cuantización Q4_K_M.

El currículo de 302 ejemplos cubre cuatro bloques: identidad ANTRU (el modelo responde como "ANTRU, construido por Haider"), soluciones de Python y código verificadas, razonamiento matemático paso a paso, y formato de llamada a herramientas con bloques JSON marcados con `tool_call`, además de patrones multiturno de "aclarar una vez y entregar". La mayor parte del conocimiento general proviene del modelo base Qwen, sin modificar. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de código ejecutable con explicaciones en el estilo "Here's a clean solution:".
- Razonamiento paso a paso en problemas matemáticos y de depuración.
- Emisión de bloques JSON de llamada a herramientas (`tool_call`) en el formato de harness de agentes cuando se le proporcionan herramientas.
- Patrón conversacional multiturno: formular una pregunta aclaratoria y, tras la respuesta, entregar código en lugar de repetir preguntas.
- Identidad propia del proyecto ANTRU integrada en los pesos (no inducida por prompt).
- Capacidades heredadas del modelo base Qwen2.5-Coder-3B-Instruct (conocimiento general y de código).
- Sin capacidades de visión, audio ni modo de razonamiento extendido declaradas.

## Casos de uso

- Asistente de programación local en portátil: el modelo se ejecuta con llama.cpp y una cuantización Q4_K_M (1,8 GB) en una GPU de 4 GB, permitiendo autocompletado y generación de código Python con explicaciones sin conexión a la nube.
- Depuración interactiva paso a paso: gracias a sus patrones entrenados de razonamiento ante preguntas de debugging, el modelo puede analizar un error y proponer una corrección razonada en conversaciones multiturno.
- Integración en harnesses de agentes simples: la emisión verificada de bloques JSON con la etiqueta `tool_call` permite conectar el modelo a APIs de herramientas locales en pipelines de un solo paso.
- Servidor local compatible con OpenAI: la configuración `llama-server` expone un endpoint `/v1` con el alias `antru-3b`, lo que facilita sustituir llamadas a APIs comerciales en scripts de desarrollo.
- Educación y resolución de ejercicios matemáticos: el currículo incluye razonamiento matemático paso a paso, adecuado para explicar soluciones a estudiantes de forma local y privada.
- Evaluación de ajuste fino en hardware de consumo: el autor publica el currículo, la receta y los libros de contabilidad (ledgers) del entrenamiento, lo que lo convierte en un caso de estudio reproducible para investigadores que quieran replicar un LoRA en una GPU de 2 GB.
- Generación de prototipos con ventana larga: con 128K tokens de contexto vía YaRN, puede recibir ficheros de código extensos en una sola petición en entornos con RAM suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2 GB en Q4_K_M (1,8 GB de pesos más overhead); en fp16 serían aproximadamente 6-7 GB.
- GPU recomendadas: según el autor, la cuantización Q4 cabe en una GPU de 4 GB (por ejemplo, GeForce MX150 con 4 GB o GTX 1650 de 4 GB); en GPUs de 2 GB funciona con división CPU+RAM.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM usando Q4_K_M; el propio autor entrenó y ejecutó el modelo sobre una GeForce MX150 de 2 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con escalado YaRN) como opción documentada; por formato de pesos (safetensors y GGUF) también es compatible con vLLM, TGI, Ollama o LM Studio, aunque el autor no los documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANTRU-3B | 3,09B | 128K (YaRN) | Qwen2.5-Coder-3B-Instruct | Qwen Research License | Hugging Face (safetensors y GGUF) |
| Qwen2.5-Coder-3B-Instruct | 3,09B | 32K nativo | - | Qwen Research License | Hugging Face |
| Modelos de ~3B de la familia de código de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre ANTRU-3B y sus alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que es un modelo de 3B, válido como asistente local pero no apto para flujos de trabajo agénticos complejos: los system prompts extensos con recordatorios inyectados pueden confundirlo.
- El currículo de entrenamiento es pequeño (302 ejemplos): el comportamiento enseñado es fiable en peticiones similares al currículo, pero el conocimiento amplio depende exclusivamente del modelo base Qwen sin cambios.
- Licencia Qwen Research License: uso restringido a investigación y fines no comerciales; para uso comercial es necesario solicitar una licencia a Alibaba Cloud. Una versión anterior de la model card indicaba Apache-2.0 por error, según el propio autor.
- El autor solicita expresamente que no se creen cuantizaciones ni re-subidas de sus modelos; en caso de reutilizarlos, pide atribución a ANTRUhub y enlace al modelo original.
- Idioma: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación estándar en modelos de 3B con currículos pequeños; no se han documentado evaluaciones de sesgo ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio del proyecto ANTRU: https://huggingface.co/ANTRUhub
- Perfil del autor: https://huggingface.co/ANTRUhub
