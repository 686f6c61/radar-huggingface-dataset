# DDGRCF/nlsh-gui-qwen3-0.6b-gguf

## Resumen

nlsh-gui Qwen3-0.6B v25 es un modelo de lenguaje especializado derivado de Qwen/Qwen3-0.6B, desarrollado por DDGRCF para su uso dentro de la aplicación nlsh-gui. Su función es interpretar peticiones en chino relacionadas con la operación de paneles y la generación de títulos de mensajes recientes, traduciéndolas a un protocolo semántico de acciones propio de la aplicación. No es un modelo generalista, sino un ajuste fino orientado a una tarea concreta de automatización de interfaz.

El modelo se distribuye exclusivamente en formato GGUF con cuantización Q4_K_M, lo que facilita su despliegue en entornos con recursos limitados. Con 596 millones de parámetros y un tamaño de repositorio de 0,4 GB, está pensado para ejecutarse localmente junto a la aplicación anfitriona, que debe encargarse de la previsualización, validación y confirmación interactiva de las acciones propuestas.

Su relevancia radica en mostrar un caso de uso de modelos pequeños ajustados para tareas de control de interfaz y agentes de escritorio en chino, con un protocolo de salida estructurado y un conjunto de evaluación propio (338 casos de regresión de panel). No obstante, la información pública disponible es escasa y no incluye benchmarks estándar ni detalles completos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B; detalles de capas y atención no disponibles) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización distribuida) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 596 millones de parámetros, y se ajusta para la tarea de operación de paneles y titulación de mensajes recientes dentro de nlsh-gui. La entrada del panel incluye la petición del usuario, el proyecto actual, el foco y los paneles disponibles; la salida sigue un protocolo semántico de acciones definido por la aplicación anfitriona.

El conjunto de entrenamiento de la versión v25 consta de 132.159 muestras e incluye escenarios sintéticos de panel, muestras revisadas manualmente y tareas históricas de titulación. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El autor advierte que la distribución se limita a los pesos cuantizados finales y a la documentación, y que el protocolo de prompts y salidas está en el repositorio de la aplicación.

## Capacidades

- Interpretación de peticiones en chino para operar paneles de la aplicación nlsh-gui.
- Generación de títulos para mensajes recientes.
- Salida estructurada mediante un protocolo semántico de acciones propio de la aplicación.
- Manejo de referencias, condiciones multi-paso y objetivos con el mismo nombre (con posibles errores de identificación, según el autor).
- Capacidad conversacional básica heredada del modelo base.
- No se documentan capacidades de tool calling genérico, agentes autónomos, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Automatización de paneles en nlsh-gui: el modelo recibe la petición del usuario junto con el contexto del proyecto, el foco y los paneles disponibles, y devuelve una acción semántica que la aplicación anfitriona valida y ejecuta tras confirmación interactiva.
- Generación de títulos de mensajes recientes: el modelo produce títulos concisos a partir del contenido de conversaciones, tarea para la que fue entrenado específicamente con muestras históricas.
- Asistente de escritorio en chino: integrado en la aplicación, permite a usuarios expresar órdenes en lenguaje natural para manipular la interfaz sin escribir comandos.
- Prototipado de agentes de interfaz con modelos pequeños: sirve como referencia para quien quiera ajustar un modelo de 0,6B a un protocolo de acciones estructurado y evaluarlo con un conjunto de regresión propio.
- Despliegue local en equipos modestos: al distribuirse en GGUF Q4_K_M con 0,4 GB, puede ejecutarse en CPU o GPU de gama baja junto a la aplicación.
- Evaluación de robustez en referencias y condiciones: el conjunto de regresión de 338 casos permite medir el comportamiento del modelo ante referencias ambiguas y objetivos con el mismo nombre antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente resultados de su conjunto de regresión de panel:

| Metrica | Resultado |
|---|---|
| Acierto estricto de salida original (regresión de panel) | 290/338 |
| Acierto tras reproducción en la aplicación | 315/338 |

El propio autor advierte que estos son resultados de regresión del proyecto y no permiten inferir la precisión real con usuarios.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB con cuantización Q4_K_M, más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; también viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; también es compatible con endpoints según los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| nlsh-gui Qwen3-0.6B v25 | 596 M | No disponible | GGUF Q4_K_M | No disponible | Control de paneles y títulos en chino |
| Qwen/Qwen3-0.6B (base) | 596 M | No disponible en esta ficha | Safetensors, GGUF | No disponible en esta ficha | Modelo generalista multilingüe |
| Otros ajustes de 0,6B para agentes de interfaz | No disponible | No disponible | GGUF | No disponible | No disponible |

La comparación más directa es con el modelo base Qwen3-0.6B, del que hereda arquitectura y tamaño, pero el ajuste de DDGRCF está especializado en un protocolo de acciones concreto y en chino, por lo que no es intercambiable con el base para tareas generales.

## Limitaciones y advertencias

- El autor advierte de posibles errores en la identificación de referencias, condiciones multi-paso y objetivos con el mismo nombre.
- Las salidas del modelo no deben ejecutarse directamente como comandos: la aplicación anfitriona debe aplicar previsualización, validación y confirmación interactiva.
- Los resultados de regresión (290/338 y 315/338) son del proyecto y no garantizan el rendimiento con usuarios reales.
- Idioma limitado al chino; no se documenta soporte multilingüe.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Longitud de contexto no documentada.
- Información pública muy escasa: sin benchmarks estándar, sin detalles de entrenamiento ni de arquitectura interna.
- Solo se distribuye la cuantización Q4_K_M; no hay pesos en precisión completa ni otras cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/DDGRCF/nlsh-gui-qwen3-0.6b-gguf
- Repositorio de la aplicación: https://github.com/DDGRCF/nlsh-gui
- Configuración de prompts y protocolo: https://github.com/DDGRCF/nlsh-gui/tree/main/config
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- SHA-256 de los pesos: 9eb452a0d1fa11b2145d27b070c0bbcbbc03eac8db98d283c891a14cea1e7a51
