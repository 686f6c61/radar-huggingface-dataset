# mangaba-ai/Mangaba-Flash-Ferramentas-1B

## Resumen

Mangaba-Flash-Ferramentas-1B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base `ibm-granite/granite-4.0-1b` (Apache-2.0) de IBM, especializado en llamada de herramientas (function calling). Su propósito es elegir la herramienta adecuada entre un conjunto disponible, rellenar los argumentos correctamente y abstenerse de invocar ninguna cuando ninguna herramienta resulta aplicable. La salida se estructura en un formato explícito con etiquetas `tool_call` que contienen un objeto JSON con los campos `name` y `arguments`.

El modelo sustituye a una versión anterior, `Mangaba-Flash-Ferramentas-1.2B`, construida sobre una base LFM2.5 cuya licencia restringía el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares. La nueva versión emplea una base Apache-2.0 sin esa restricción y, según los datos del autor, mejora el rendimiento en los tres ejes evaluados: elección de herramienta correcta (96 %), llamada exacta (88 %) y abstención correcta cuando no procede llamar (100 %).

Con 1B de parámetros y adaptadores LoRA de rango 16, el modelo está pensado para despliegues ligeros de agentes y automatización de flujos con herramientas en entornos de habla inglesa y portuguesa (pt-BR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `ibm-granite/granite-4.0-1b`) con adaptador LoRA (rank 16, alpha 32, atencion y MLP) |
| Parametros totales | 1B (modelo base); adaptador LoRA de bajo rango sobre la base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el adaptador requiere la base en la precision elegida por el usuario) |
| Idiomas soportados | Ingles (en) y portugues (pt, orientado a pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre el transformer `ibm-granite/granite-4.0-1b` de IBM. El ajuste se realizó con rango 16, alpha 32, aplicando adaptadores a las capas de atención y MLP, durante 2 épocas con tasa de aprendizaje 2e-4 en precisión fp32 sobre una única GPU T4. La salida del modelo sigue la estructura de etiquetas `tool_call` con un objeto JSON `{"name": ..., "arguments": ...}`, lo que permite un parseo directo en pipelines de agentes.

El conjunto de entrenamiento consta de 7.844 ejemplos elaborados por Mangaba AI a partir de fuentes abiertas de licencia permisiva: ejemplos de llamada de herramienta de Hermes Function Calling (Apache-2.0) y ejemplos de irrelevancia (no llamada) de xLAM (CC BY 4.0). El dataset se publica como `mangaba-ai/mangaba-ferramentas-sft`. No se indica en la información disponible si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de llamadas a herramientas en formato JSON estructurado con etiquetas `tool_call`.
- Selección de la herramienta adecuada entre un conjunto de herramientas disponibles.
- Relleno de argumentos con correspondencia exacta según la especificación de cada herramienta.
- Abstención de llamada cuando ninguna herramienta es aplicable (tasa reportada del 100 % en el conjunto de evaluación).
- Generación de texto conversacional heredada de la base Granite 4.0 1B.
- Soporte multilingüe limitado a inglés y portugués (pt-BR como foco).
- Capacidad de integración con frameworks de agentes y function calling mediante parseo de la salida estructurada.

## Casos de uso

- Orquestación de agentes con herramientas: el modelo decide qué función invocar y con qué parámetros, permitiendo construir agentes con tool calling ligero en entornos con recursos reducidos.
- Automatización de atención al cliente sobre sistemas con API: el modelo selecciona la acción correcta (consulta de pedido, actualización de ticket, escalado) y se abstiene cuando la consulta del usuario no requiere ninguna herramienta.
- Asistentes internos en empresas brasileñas: el soporte de portugués y la licencia Apache-2.0 facilitan despliegues on-premises en datacenters locales.
- Integración en pipelines RAG con herramientas: el modelo puede decidir cuándo invocar una búsqueda o una función de consulta a base de datos frente a responder directamente.
- Chatbots sobre CRM/ERP con funciones expuestas: la salida JSON estructurada se parsea directamente para ejecutar operaciones sobre el sistema.
- Evaluación de robustez de abstención en producción: el 100 % de no-llamada cuando no aplica hace al modelo adecuado para escenarios donde invocar una herramienta incorrecta es costoso o inseguro.
- Prototipado de agentes en GPU de bajo presupuesto: con 1B parámetros y un adaptador LoRA ligero, el modelo cabe en GPUs de consumo y permite iteración rápida.

## Benchmarks y rendimiento

Evaluación del autor sobre 150 casos fuera de entrenamiento (100 con llamada correcta esperada y 50 sin herramienta aplicable), con generación greedy y los mismos casos para todos los modelos.

| Modelo | Herramienta correcta | Llamada exacta | No llamó cuando no debía |
|---|---|---|---|
| Versión anterior (LFM2.5 1.2B) | 93 % | 79 % | 80 % |
| Base sin ajuste (Granite 4.0 1B) | 96 % | 87 % | 86 % |
| **Mangaba-Flash-Ferramentas-1B** | **96 %** | **88 %** | **100 %** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB en fp16 para el modelo base de 1B más el adaptador LoRA; en torno a 1 GB o menos con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; entrenamiento realizado por el autor sobre una NVIDIA T4.
- Cabe en GPUs de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida en modo cuantizado.
- Opciones de despliegue: transformers con PEFT (flujo de referencia del autor), vLLM (con soporte LoRA), TGI, o llama.cpp tras fusionar el adaptador con la base y convertir a GGUF. No se documentan detalles de despliegue adicionales en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en function calling | Licencia | Base |
|---|---|---|---|---|---|
| Mangaba-Flash-Ferramentas-1B | 1B + LoRA | No disponible | 96 % / 88 % / 100 % (herramienta / exacta / abstención) | Apache-2.0 | Granite 4.0 1B |
| Mangaba-Flash-Ferramentas-1.2B (anterior) | 1.2B + LoRA | No disponible | 93 % / 79 % / 80 % | Restringida (LFM2.5) | LFM2.5 1.2B |
| Granite 4.0 1B sin ajuste | 1B | No disponible | 96 % / 87 % / 86 % | Apache-2.0 | IBM |
| Hermes Function Calling (base de datos) | Variable | No disponible | No disponible | Apache-2.0 | — |

La mejora más destacable frente a la base sin ajustar se concentra en la abstención (86 % a 100 %) y en la llamada exacta (87 % a 88 %), lo que es relevante cuando invocar herramientas incorrectamente tiene coste alto.

## Limitaciones y advertencias

- Solo cubre inglés y portugués; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- La longitud de contexto no está documentada; debe consultarse la del modelo base Granite 4.0 1B antes de usarlo en conversaciones largas.
- La evaluación se realizó sobre 150 casos del propio autor; no hay validación independiente publicada, lo que introduce riesgo de sesgo en la medición.
- Riesgo de alucinación en la generación de argumentos si las herramientas tienen esquemas complejos no representados en el conjunto de entrenamiento.
- El adaptador debe combinarse con `ibm-granite/granite-4.0-1b`; un uso con otra base invalida el comportamiento esperado.
- La model card atribuye la titularidad del ajuste a Mangaba AI; la licencia Apache-2.0 se mantiene sobre el adaptador, pero conviene revisar los términos de atribución en despliegues comerciales.
- No se documentan cuantizaciones publicadas ni versiones GGUF; el usuario debe generar las suyas.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Flash-Ferramentas-1B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Colección de la línea: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Organización en Hugging Face: https://huggingface.co/mangaba-ai
- Web del autor: https://www.mangaba.ia.br
- Banner: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-agt.png
