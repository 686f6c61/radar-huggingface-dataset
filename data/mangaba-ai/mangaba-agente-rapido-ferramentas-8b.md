# mangaba-ai/Mangaba-Agente-Rapido-Ferramentas-8B

## Resumen

Mangaba-Agente-Rapido-Ferramentas-8B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base inclusionAI/Ling-3.0-tiny. Su objetivo es especializar al modelo en la llamada de herramientas (tool calling o function calling): seleccionar la función correcta y rellenar sus argumentos con precisión en escenarios de agentes. El adaptador se entrenó mediante SFT con LoRA sobre una colección pública de ejemplos de function calling (Hermes, licencia Apache-2.0).

El autor reporta una mejora medible en su conjunto de evaluación: la selección correcta de función pasa del 93 % al 100 % y la llamada exacta (función y argumentos correctos) del 67 % al 73 %, sobre 30 casos. El entrenamiento se realizó con rango 16, alpha 32, tasa de aprendizaje 1e-4, una época y 388 pasos, en dos GPUs NVIDIA L40S.

El repositorio es un adaptador PEFT (no pesos completos) y su acceso está restringido a aprobación por parte de Mangaba AI, pese a estar etiquetado con licencia MIT. Está orientado a portugués e inglés y a flujos de agentes que necesiten invocar herramientas de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base inclusionAI/Ling-3.0-tiny) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el nombre comercial indica 8B, no confirmado en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | MIT (adaptador); modelo base bajo licencia MIT de sus autores |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre inclusionAI/Ling-3.0-tiny. El ajuste se realizó mediante SFT (supervised fine-tuning) durante una época, con tasa de aprendizaje 1e-4 y 388 pasos, sobre 2 GPUs NVIDIA L40S. El conjunto de datos es la colección pública Hermes function-calling (Apache-2.0), con 6.224 ejemplos de entrenamiento y 300 de prueba; el autor indica que no se usaron datos de clientes.

La innovación principal es la especialización en la tarea de invocación de herramientas: el adaptador busca mejorar tanto la elección de la función como el rellenado exacto de argumentos. No se documentan en la información proporcionada detalles sobre la arquitectura interna del modelo base, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Llamada de funciones (function calling) y uso de herramientas: selección de la función adecuada y generación de argumentos estructurados.
- Soporte para flujos de agentes y razonamiento multi-paso en la medida en que el modelo base lo permita.
- Generación de texto en portugués e inglés.
- Especialización en tareas de orquestación de herramientas más que en generación generalista.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Agentes de atención al cliente: el adaptador puede encargarse de decidir qué herramienta invocar (consulta de pedido, cambio de dirección, escalado a humano) y rellenar los parámetros con los datos del usuario, reduciendo errores de argumento en conversaciones multi-turno.
- Automatización de back-office: integración en pipelines que requieran invocar APIs internas (facturación, gestión de tickets, consultas a bases de datos) donde la precisión en la llamada exacta es crítica.
- Asistentes de desarrollo: uso como capa de selección de herramientas en entornos de CI/CD o asistentes de código que necesiten ejecutar comandos o consultar repositorios mediante funciones bien tipadas.
- Orquestación de microservicios: el modelo puede actuar como router que decide qué servicio invocar y con qué parámetros a partir de una petición en lenguaje natural.
- Automatización de comercio electrónico: consulta de stock, cálculo de envíos o generación de devoluciones mediante llamadas a funciones con argumentos validados.
- Sistemas de reservas y agenda: selección de la función de disponibilidad o creación de cita y extracción de fechas y entidades del texto del usuario.
- Evaluación y prototipado de agentes: útil como componente especializado en benchmarks internos de tool calling en portugués e inglés.

## Benchmarks y rendimiento

Datos reportados por el autor sobre su propio conjunto de evaluación (30 casos):

| Metrica | Original | Ajustado |
|---|---|---|
| Nombre de funcion correcto | 93 % | 100 % |
| Llamada exacta (funcion + argumentos) | 67 % | 73 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,0 GB), pero requiere cargar el modelo base inclusionAI/Ling-3.0-tiny para inferencia.
- VRAM estimada: no disponible con precisión; dependerá del tamaño real del modelo base y de la cuantización empleada (el nombre comercial sugiere 8B, no confirmado).
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia se puede usar una GPU con memoria suficiente para el modelo base, potencialmente una RTX 4090 o A100/H100 según cuantización.
- Despliegue: al ser un adaptador PEFT, puede cargarse con la librería `peft` de Hugging Face y servirse con frameworks compatibles (vLLM, TGI, transformers). No se documentan opciones GGUF/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores o modelos de tool calling, ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El acceso al modelo está restringido: requiere aprobación de Mangaba AI, aunque la licencia declarada sea MIT.
- El conjunto de evaluación es muy reducido (30 casos), por lo que las métricas reportadas tienen alta varianza y no deben extrapolarse sin validación propia.
- La llamada exacta (función y argumentos correctos) se queda en el 73 %, lo que implica un riesgo relevante de errores en producción.
- Solo se declaran portugués e inglés; el rendimiento en otros idiomas no está documentado.
- No se documentan sesgos, riesgos de alucinación específicos ni comportamiento fuera del dominio de tool calling.
- La titularidad del ajuste está registrada a nombre del fundador hasta la constitución de la empresa; conviene revisar los términos antes de un uso comercial.
- No se dispone de información sobre cuantizaciones, contexto máximo ni latencia, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Rapido-Ferramentas-8B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Artículo del autor: https://mangaba.ia.br/artigos/ajuste-chamada-de-ferramentas.html
- Sitio de Mangaba AI: https://mangaba.ia.br
