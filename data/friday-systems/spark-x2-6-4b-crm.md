# Friday-Systems/Spark-X2.6-4B-CRM

## Resumen

Spark-X2.6-4B-CRM es un ajuste fino (post-entrenamiento) del modelo base Spark-X2.6-4B de XHToken, desarrollado por Friday Systems. El modelo está especializado en tareas de CRM y uso de herramientas empresariales: correo electrónico, calendario, gestión de relaciones con clientes, analítica y tableros de proyectos. Solo se han modificado los pesos; la arquitectura, el tokenizador, la plantilla de chat y el código son idénticos a los del modelo base.

El modelo resuelve el problema de la automatización de flujos de trabajo empresariales mediante agentes que encadenan llamadas a herramientas. Con 4.112 millones de parámetros y una ventana de contexto de 131.072 tokens, está pensado para ejecutar tareas multi-paso en entornos corporativos con resultados calificados por código. Su relevancia radica en que mejora de forma medible al modelo base en benchmarks de automatización de agentes (AutomationBench: de 32,00 % a 36,33 %; WorkBench: de 0,806 a 0,890) manteniendo la licencia Apache-2.0 del original.

El entrenamiento combina un ajuste fino supervisado sobre intentos resueltos del propio modelo base (RFT) seguido de un refuerzo tipo GSPO sin KL. El modelo está publicado en Hugging Face bajo la organización Friday-Systems y está disponible en formato safetensors con soporte para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Spark-X2.6-4B, con ventana de atención deslizante según la configuración de SGLang) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | XHToken/Spark-X2.6-4B (revision 64ca8f2) |
| Tamano del repositorio | 8,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Spark-X2.6-4B, un transformer denso de 4.112 millones de parámetros. La model card menciona que el backend de atención por defecto FlashInfer calcula mal la ventana de atención deslizante en la fase de prefill con SGLang 0.5.23, por lo que se recomienda usar el backend Triton. No se detalla la composición del dataset de preentrenamiento original ni el número de tokens del modelo base.

El post-entrenamiento consta de dos fases. Primero, un ajuste fino supervisado de parámetros completos (sin LoRA) sobre 1.014 intentos resueltos del propio modelo base (RFT, una época). Después, 36 pasos de refuerzo tipo GSPO sin KL, con 16 tareas y 8 intentos por paso, usando verl 0.9.1 y SGLang 0.5.23. Las tareas provienen de plantillas de WorkBench, un sandbox de CRM propio y 8 flujos de trabajo empresariales multi-paso. Todos los datos son sintéticos y se califican por código, sin juez LLM. No se usó ninguna tarea de AutomationBench durante el entrenamiento.

## Capacidades

- Generación de texto conversacional orientada a entornos empresariales.
- Uso de herramientas (tool calling / function calling) con el parser `spark25` en SGLang.
- Ejecución de agentes multi-paso: el modelo realiza 34 llamadas a herramientas por tarea de media (frente a 28 del base).
- Razonamiento con etiquetas think (soportado mediante el parser `qwen3`).
- Automatización de flujos de trabajo sobre correo, calendario, CRM, analítica y tableros de proyectos.
- Capacidad de encadenar acciones sobre sistemas externos con calificación por código.
- Multilingüe: no, solo inglés.

## Casos de uso

- Automatización de correo electrónico: el modelo puede redactar, clasificar y responder correos dentro de un flujo agéntico, encadenando lecturas de bandeja y envíos mediante tool calling, gracias a su ventana de 131.072 tokens para hilos largos.
- Gestión de calendario: creación, modificación y consulta de eventos mediante llamadas a herramientas, adecuado para asistentes de agenda que requieren varios pasos (buscar disponibilidad, crear evento, notificar).
- Operaciones sobre CRM: actualización de registros de clientes, consulta de historial y generación de informes dentro del sandbox de CRM con el que se entrenó.
- Analítica de negocio: consulta de métricas y generación de resúmenes a partir de herramientas de analítica, con capacidad de encadenar varias consultas antes de responder.
- Gestión de tableros de proyectos: creación y movimiento de tareas, asignación de responsables y actualización de estados en herramientas tipo WorkBench.
- Flujos de trabajo empresariales multi-paso: los 8 workflows con los que se entrenó permiten al modelo resolver cadenas de acciones que combinan varios sistemas, con un rendimiento medido en WorkBench de 0,890.
- Agentes de automatización en producción: integrable en pipelines con SGLang 0.5.23 usando el backend Triton y los parsers `spark25` y `qwen3`.

## Benchmarks y rendimiento

| Benchmark | Spark-X2.6-4B | Spark-X2.6-4B-CRM |
|---|---|---|
| AutomationBench, set público (600 tareas) | 32,00 % | 36,33 % |
| WorkBench (690 tareas) | 0,806 | 0,890 |
| Dev set propio, redacción no vista (226 tareas) | 0,635 | 0,821 |

- AutomationBench: mejora de +4,33 puntos (IC 95 % de +0,67 a +8,00), una ejecución por modelo.
- En el mismo set público, el README de AutomationBench lista Claude Sonnet 5 en 34,67 % y GPT-5.6 Terra en 37,17 %.
- WorkBench y el dev set propio usan las mismas aplicaciones con las que se entrenó, por lo que son in-domain.
- El modelo realiza 34 llamadas a herramientas por tarea frente a 28 del base.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 8,2 GB de pesos más memoria para KV cache; con contexto de 131.072 tokens el KV cache puede ser considerable.
- No se dispone de datos de cuantización publicados en la información proporcionada; el repositorio solo ofrece safetensors.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabe en GPUs de consumo con 12-16 GB en cuantización, y en A100/H100 para precisión completa y contexto largo.
- Cabe en GPU de consumo: probable en cuantización de 8 bits o inferior, aunque no se confirma en la información disponible.
- Opciones de despliegue: SGLang 0.5.23 con backend Triton (recomendado por el autor), transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AutomationBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-CRM | 4,11 B | 131.072 | 36,33 % | Apache-2.0 | Hugging Face |
| Spark-X2.6-4B (base) | 4,11 B | 131.072 | 32,00 % | Apache-2.0 | Hugging Face |
| Claude Sonnet 5 | No disponible | No disponible | 34,67 % | Propietaria | API |
| GPT-5.6 Terra | No disponible | No disponible | 37,17 % | Propietaria | API |

La comparación con Claude Sonnet 5 y GPT-5.6 Terra procede del README de AutomationBench citado en la model card; sus parámetros y contexto no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Sin mejora en tareas de soporte: AutomationBench support se mantiene en 18 % antes y después del ajuste.
- Sigue realizando cambios incorrectos: se recomienda revisar las escrituras a sistemas reales antes de aplicarlas.
- WorkBench y el dev set propio son in-domain (mismas aplicaciones de entrenamiento), por lo que sus cifras pueden sobreestimar el rendimiento en entornos nuevos.
- Los datos de entrenamiento son sintéticos y calificados por código, sin juez LLM; puede haber un desajuste con distribuciones reales.
- En SGLang 0.5.23, el backend FlashInfer por defecto calcula mal la ventana de atención deslizante en prefill; es necesario usar `--attention-backend triton`.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es © 2026 XHToken y Friday Systems no está afiliado a XHToken ni a SparkLLM.
- Riesgo de alucinación: no se documenta explícitamente, pero es inherente a los modelos generativos; conviene validar las acciones del agente.
- No se han publicado datos de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Friday-Systems/Spark-X2.6-4B-CRM
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Friday Systems: https://fridaysystems.fr
- Repositorio verl: no disponible en la información proporcionada
- Repositorio SGLang: no disponible en la información proporcionada
- README de AutomationBench: no disponible en la información proporcionada
