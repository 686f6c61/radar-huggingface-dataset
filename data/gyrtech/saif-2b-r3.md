# GyrTech/saif-2b-r3

## Resumen

Saif 2B r3 es un modelo de decisión tipada desarrollado por GyrTech que, a partir de un estado (correo electrónico, ticket, factura, registro de chat, traza de agente o fila tabular) y una o más preguntas con opciones (`choice` o `noul`), devuelve probabilidades calibradas para cada opción en un único forward pass. No genera texto: su salida son logits de lenguaje que un motor de decisión externo convierte en probabilidades mediante softmax sobre los códigos de opción de un solo token.

El modelo es el resultado de técnicas avanzadas de merging (extrapolación de vectores de tarea) aplicadas a varios modelos de decisión entrenados de forma independiente, todos ellos con licencia Apache-2.0. El backbone es Qwen3.5 2B, con 24 capas, dimensión oculta de 2048 y embeddings de salida atados, en bfloat16. Los pesos suman 1.881.825.088 parámetros y el repositorio ocupa 3,8 GB.

Su relevancia radica en que propone un enfoque alternativo a los LLM generativos para tareas de clasificación y enrutamiento: en lugar de producir texto y parsearlo, evalúa directamente opciones discretas con probabilidades calibradas, lo que simplifica la integración en pipelines de decisión automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 2B, 24 capas, 2048 hidden, tied output embeddings) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; sin GGUF publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B como backbone y se construye mediante merging de varios modelos de decisión entrenados de forma independiente. La técnica empleada es extrapolación de vectores de tarea, que amplifica la contribución combinada de todas las fuentes más allá de un promedio simple. Todos los modelos upstream son Apache-2.0 y están acreditados en el fichero NOTICE del repositorio.

El modelo emite logits de modelado de lenguaje convencionales. Para obtener decisiones, el repositorio incluye un motor (`engine/saif_di_panel_engine.py`) que renderiza un prompt de chat por pregunta, permite que las capas de atención completa lean todo el prompt y puntúa cada opción mediante el logit de su código de opción de un solo token en la última posición. No se trunca ningún prompt: si excede el contexto del modelo, se reporta como no soportado en lugar de responderse. No se incluyen ficheros de calibración ni temperatura; las probabilidades son un softmax plano sobre los códigos de opción.

## Capacidades

- Clasificación y decisión tipada: devuelve probabilidades calibradas para cada opción de preguntas `choice` o `noul` en un único forward pass.
- Procesamiento de estados heterogéneos: correos, tickets, facturas, registros de chat, trazas de agente y filas tabulares.
- Evaluación multi-pregunta: admite una o más preguntas sobre el mismo estado.
- No genera texto libre; su uso requiere el motor de decisión incluido en el repositorio.
- Capacidades multilingües: limitadas al inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una pregunta `choice` con las categorías disponibles, y devuelve la probabilidad de cada una para asignarlo automáticamente al equipo correcto.
- Clasificación de correos entrantes: con el cuerpo del correo como estado y preguntas sobre prioridad, departamento o tipo de solicitud, se obtienen probabilidades que alimentan reglas de triaje.
- Extracción de decisiones en facturas: a partir de una fila tabular o del texto de una factura, se plantean preguntas cerradas (por ejemplo, si requiere aprobación o qué categoría contable le corresponde) y se usa la opción más probable.
- Enrutamiento en trazas de agentes: dado el registro de una traza de agente, el modelo decide la siguiente acción entre un conjunto discreto de opciones, integrándose en bucles de control multi-paso.
- Moderación y etiquetado de conversaciones: clasificación de registros de chat según criterios predefinidos con probabilidades calibradas para umbralizar decisiones.
- Automatización de flujos de aprobación: evaluación de solicitudes con múltiples preguntas simultáneas sobre el mismo estado (importe, urgencia, cumplimiento) en un solo forward pass.
- Evaluación comparativa de políticas de decisión: el motor incluido y el panel público de Decision Index permiten reproducir la puntuación del modelo en un conjunto estandarizado de preguntas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Index 0.3, panel publico (motor incluido) | 65,33 |
| Raw score | 74,02 |
| Solicitudes puntuadas | 140.178 (`complete: true`) |

La puntuación corresponde a una ejecución propia del autor sobre la suite pública Decision Index 0.3 con el motor incluido en el repositorio. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,8 GB para los pesos más overhead de activaciones y KV cache; el tamaño exacto depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 son suficientes con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070). No se publican pesos cuantizados GGUF, por lo que no hay ruta documentada para GPUs de 4 GB.
- Opciones de despliegue: transformers con `device_map="cuda"`; el motor de decisión incluido en `engine/` se ejecuta vía el paquete `decision-index` con `PYTHONPATH` apuntando al repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GyrTech/saif-2b-r3 | ~1,88 B | No disponible | Decisión tipada por logits de opción | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2 B | No disponible | LLM generativo | Apache-2.0 | Hugging Face |
| Modelos upstream del merge | No disponible | No disponible | Decisión | Apache-2.0 | Listados en NOTICE |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa más allá del backbone compartido con Qwen3.5-2B.

## Limitaciones y advertencias

- Al ser un merge de modelos existentes, hereda su comportamiento, incluidos los sesgos que estos arrastren.
- No se incluyen ficheros de calibración ni temperatura: las probabilidades son un softmax plano sobre los códigos de opción, lo que puede afectar la calibración en dominios alejados de los datos de entrenamiento.
- El modelo no genera texto; requiere el motor de decisión incluido para producir decisiones utilizables.
- Los prompts que exceden el contexto del modelo se reportan como no soportados en lugar de responderse, lo que puede limitar el procesamiento de estados muy largos.
- Soporte de idiomas limitado al inglés.
- Las condiciones de los modelos upstream, si difieren, se aplican a las partes derivadas de ellos según el fichero NOTICE.
- La puntuación de Decision Index procede de una ejecución propia del autor con su propio motor, no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/GyrTech/saif-2b-r3
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
