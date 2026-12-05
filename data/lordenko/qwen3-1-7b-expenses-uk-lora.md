# Lordenko/qwen3-1.7b-expenses-uk-lora

## Resumen

El modelo `Lordenko/qwen3-1.7b-expenses-uk-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen3-1.7B de Alibaba Qwen. Lo desarrolla el usuario Lordenko como proyecto academico de ajuste fino supervisado (SFT) con la libreria TRL, y su proposito concreto es la extraccion de informacion: convertir mensajes en ucraniano que describen gastos en una lista estructurada en formato JSON. Resuelve un problema acotado de parsing de lenguaje natural a datos estructurados en un idioma con menos recursos como el ucraniano.

El adaptador aplica una descomposicion de bajo rango con r=16 y alpha=32 sobre el modelo base de 1.700 millones de parametros, manteniendo el coste de almacenamiento y entrenamiento muy bajo (el repositorio ocupa apenas 0,1 GB). Se apoya en el modo sin razonamiento explicito del modelo base (etiquetas think desactivadas mediante `enable_thinking=False`), lo que reduce la latencia y fuerza respuestas directas en JSON.

Es relevante como ejemplo de especializacion ligera: un adaptador pequeno mejora de forma medible la precision de extraccion frente al modelo base con prompting elaborado (77,5 % frente a 56,7 % de coincidencia exacta en un conjunto de validacion manual de 120 mensajes). No obstante, se trata de un proyecto de laboratorio con datos sinteticos y un alcance muy restringido a 13 categorias fijas de gasto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de bajo rango (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3. La tecnica empleada es LoRA con rango r=16 y factor de escala alpha=32, lo que anade matrices de bajo rango a las capas del modelo base sin modificar sus pesos originales. El entrenamiento se realizo con SFT (supervised fine-tuning) mediante la libreria TRL, con el objetivo de mapear mensajes en ucraniano a listas de gastos en JSON.

Los datos de entrenamiento son sinteticos, segun declara el autor en la model card. No se especifica el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion practica es el uso del modo sin razonamiento del modelo base (etiquetas think desactivadas) combinado con un system prompt fijo ("Витягни витрати з повідомлення. Відповідай лише JSON.", es decir, "extrae los gastos del mensaje, responde solo JSON") para forzar salidas estructuradas y deterministas con decodificacion greedy (`do_sample=False`).

## Capacidades

- Extraccion de informacion: convierte texto libre en ucraniano en una lista de gastos en JSON.
- Salida estructurada: responde unicamente con JSON cuando se usa el system prompt previsto.
- Normalizacion de fechas relativas: interpreta expresiones como "вчора" (ayer) o "3 дні тому" (hace 3 dias).
- Clasificacion en 13 categorias fijas de gasto.
- Generacion de texto conversacional heredada del modelo base Qwen3-1.7B.
- Soporte de plantilla de chat mediante `apply_chat_template` con `enable_thinking=False`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Registro automatico de gastos personales: el adaptador recibe un mensaje como "ayer taxi 180 y cafe 65" y devuelve el JSON con importes, categorias y fechas relativas, lo que permite alimentar una hoja de calculo o una app de finanzas sin introduccion manual.
- Integracion en bots de mensajeria: un bot de Telegram o similar en ucraniano puede reenviar cada mensaje del usuario al adaptador y persistir la salida JSON directamente en una base de datos de transacciones.
- Prototipado rapido de pipelines de extraccion: al ocupar 0,1 GB y ejecutarse sobre un modelo de 1,7 B, sirve para validar un flujo de parsing a JSON antes de invertir en modelos mayores o en anotacion humana.
- Docencia y experimentacion con LoRA: es un ejemplo reproducible de SFT con TRL para demostrar como un adaptador pequeno supera al modelo base con prompting en una tarea acotada.
- Preprocesado de datos financieros en ucraniano: normalizar mensajes heterogeneos a un esquema JSON fijo facilita su carga en sistemas de contabilidad o analitica.
- Filtrado y clasificacion de transacciones: las 13 categorias fijas permiten etiquetar gastos para informes de presupuesto o alertas de sobregasto por categoria.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Coincidencia exacta en 120 mensajes manuales (adaptador LoRA) | 77,5 % |
| Coincidencia exacta en 120 mensajes manuales (Qwen3-1.7B base con prompt largo) | 56,7 % |
| Coincidencia exacta en 120 mensajes manuales (Qwen3-4B con prompt) | 71,7 % |
| Precision en test sintetico (adaptador LoRA) | 98,3 % |

Los datos provienen de la model card del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7 B en precision completa (fp16/bf16) requiere aproximadamente 3,4 GB solo para pesos, mas memoria para el contexto y el adaptador; en cuantizacion de 4 bits puede situarse en torno a 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), y en principio vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y exportar a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al usar decodificacion greedy y `enable_thinking=False` la generacion es corta (limite de 200 tokens nuevos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lordenko/qwen3-1.7b-expenses-uk-lora | 1,7 B (base) + adaptador LoRA | no disponible | 77,5 % coincidencia exacta (manual) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base, sin ajuste) | 1,7 B | no disponible | 56,7 % con prompt largo | Apache 2.0 | Hugging Face |
| Qwen3-4B (base, sin ajuste) | 4 B | no disponible | 71,7 % con prompt | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros adaptadores especificos de extraccion de gastos en ucraniano para una comparativa mas amplia.

## Limitaciones y advertencias

- Alcance restringido a 13 categorias fijas de gasto; no generaliza a otras taxonomias sin reentrenamiento.
- Solo admite fechas relativas ("ayer", "hace 3 dias"); no maneja fechas absolutas de forma fiable.
- El rendimiento cae fuera del estilo de entrenamiento; los datos son sinteticos y el conjunto de validacion manual es pequeno (120 mensajes).
- Riesgo de alucinacion en importes o categorias cuando el mensaje es ambiguo o esta fuera de distribucion.
- Idioma limitado al ucraniano; no se documenta soporte para castellano ni otros idiomas.
- Requiere el system prompt exacto y `enable_thinking=False` para obtener el comportamiento esperado; sin ellos la salida puede no ser JSON valido.
- Proyecto academico de laboratorio: no hay evidencia de uso en produccion ni mantenimiento continuado (0 descargas y 0 likes en el momento de la consulta).
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la naturaleza experimental del adaptador desaconsejan su uso critico sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lordenko/qwen3-1.7b-expenses-uk-lora
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
