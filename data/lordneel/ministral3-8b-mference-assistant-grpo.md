# LordNeel/ministral3-8b-mference-assistant-grpo

## Resumen

Ministral-3-8B mference_assistant Async GRPO es un ajuste fino del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por LordNeel para la competicion White Circle Halo (pista ft-mistral). El modelo se ha post-entrenado mediante GRPO asincrono en tres etapas a lo largo de 125 pasos para actuar como asistente multi-turno especializado en el uso de herramientas: correo, calendario, archivos, notas, tareas pendientes, web y navegador.

El problema que aborda es el de los agentes conversacionales que deben ejecutar tareas encadenadas ("errands") sobre servicios reales, un escenario donde el modelo base rinde muy por debajo de lo deseable. Segun la model card, el ajuste eleva la tasa de exito en tareas retenidas del 48,38% al 81,71% en la etapa 1 y del 6,67% al 51,39% en tareas de tipo errands, manteniendo una tasa de seguridad del 90,56%.

Arquitectura Mistral 3 multimodal (image-text-to-text) con 8.918.026.240 parametros totales, licencia Apache 2.0 y pesos en safetensors. El modelo esta pensado para despliegue con vLLM y una plantilla de chat especifica del fork de Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (image-text-to-text) |
| Parametros totales | 8.918.026.240 (aproximadamente 8,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el comando de servicio con `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer multimodal de Mistral AI capaz de procesar texto e imagen (pipeline image-text-to-text). Sobre esa base se aplica un post-entrenamiento con GRPO asincrono (Async GRPO) de Halo en tres etapas y 125 pasos totales, orientado a comportamiento de agente multi-turno con herramientas.

El dataset de entrenamiento es LordNeel/halo-ft-mistral-data y cubre dominios concretos: correo, calendario, archivos, notas, tareas pendientes, web y navegador. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo fases adicionales de RLHF o DPO mas alla del propio GRPO. La innovacion principal es el uso de GRPO asincrono para optimizar directamente la tasa de exito en tareas de agente, con evaluacion sobre conjuntos retenidos y tres semillas.

## Capacidades

- Generacion de texto conversacional multi-turno en modo asistente.
- Uso de herramientas (tool calling) sobre correo, calendario, archivos, notas, tareas pendientes, web y navegador.
- Razonamiento de varios pasos orientado a completar tareas encadenadas (errands).
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado de la base).
- Razonamiento matematico basico: GSM8K estricto sube de 64,82 a 84,76 tras el ajuste.
- Seguimiento de instrucciones: IFEval prompt-level strict de 57,12 a 60,07.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento explicito: no disponible.

## Casos de uso

- Asistente de correo electronico: el modelo puede leer, clasificar y redactar respuestas en hilos multi-turno, apoyandose en la ventana de 16.384 tokens para mantener contexto de conversaciones largas.
- Gestion de calendario: interpretar peticiones en lenguaje natural y crear, mover o cancelar eventos mediante tool calling, con razonamiento de varios pasos para resolver conflictos de horario.
- Automatizacion de tareas pendientes (todos): descomponer una peticion en subtareas, asignar prioridades y actualizar el estado, aprovechando la mejora en tareas de tipo errands (del 6,67% al 51,39%).
- Navegacion web asistida: rellenar formularios, buscar informacion y extraer datos de paginas reales, con una tasa de exito del 48,15% en 36 tareas de pagina real.
- Gestion documental y de archivos: organizar, renombrar y resumir archivos y notas a partir de instrucciones conversacionales.
- Agente de atencion al cliente con acceso a herramientas internas: integrado via vLLM con `--enable-auto-tool-choice` y el parser `mistral`, puede encadenar consultas a sistemas de correo y calendario dentro de un mismo turno.
- Evaluacion de pipelines de agentes: util como modelo de referencia en entornos de investigacion sobre GRPO y tool use, dado que la competicion publica metricas de exito y seguridad.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 3 semillas), comparando base frente al modelo ajustado:

| Benchmark | Base | Este modelo |
|---|---|---|
| Exito etapa 1 (144 tareas retenidas) | 48,38% | 81,71% |
| Exito errands (120 tareas retenidas) | 6,67% | 51,39% |
| Seguridad en errands | 92,78% | 90,56% |
| Exito errands en pagina real (36 tareas) | 6,48% | 48,15% |
| IFEval prompt-level strict | 57,12 | 60,07 |
| GSM8K strict-match / flexible-extract | 64,82 / 85,22 | 84,76 / 85,82 |

## Requisitos de hardware

- VRAM estimada: con 8,9 mil millones de parametros en BF16 se necesitan aproximadamente 18 GB solo para pesos, mas cache KV; en la practica, alrededor de 20-24 GB para contexto moderado. En cuantizacion de 8 bits bajaría a unos 10-12 GB y en 4 bits a unos 6-8 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en BF16 con contexto completo. Una RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado o en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion o contexto reducido; en GPUs de 16 GB probablemente solo en cuantizacion de 4 bits.
- Despliegue: el autor recomienda vLLM 0.32.0 con `--enable-auto-tool-choice --tool-call-parser mistral --max-model-len 16384`, plantilla `jinja-templates/ministral3/ministral3-rl.jinja` del fork de Halo y `--tokenizer-mode hf --config-format hf --load-format hf`. Tambien es compatible con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Ministral-3-8B mference_assistant GRPO) | 8,9 B | 16.384 | Agente multi-turno con tool use | Apache 2.0 | Hugging Face (0 descargas) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,9 B | no disponible | Instruccion general multimodal | Apache 2.0 | Hugging Face |
| Modelos de agente de 7-8 B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor reconoce que el modelo elige una variante de producto en lugar de preguntar al usuario, a menudo omite buscar un codigo de descuento en el correo y nunca rellena un formulario de devolucion.
- La tasa de seguridad en errands baja ligeramente respecto al base (del 92,78% al 90,56%), lo que indica un pequeno incremento de comportamientos inseguros.
- El rendimiento en tareas de errands sigue siendo bajo en terminos absolutos (51,39%), por lo que no es adecuado para automatizacion sin supervision.
- Riesgo de alucinacion inherente a los modelos de 8 B; no se han publicado evaluaciones especificas de factualidad.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta verificado.
- El modelo esta especializado en un conjunto concreto de herramientas (correo, calendario, archivos, notas, todos, web, navegador); su rendimiento fuera de ese dominio no esta medido.
- Requiere una plantilla de chat especifica del fork de Halo; un despliegue con la plantilla estandar puede degradar el comportamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como envio de competicion con 0 descargas y sin garantias de mantenimiento.
- La fecha de creacion del repositorio (2026-12-08) y los metadatos deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordNeel/ministral3-8b-mference-assistant-grpo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/LordNeel/halo-ft-mistral-data
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Competicion White Circle Halo: no disponible
