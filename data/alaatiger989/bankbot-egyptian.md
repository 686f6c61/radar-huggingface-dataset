# alaatiger989/bankbot-egyptian

## Resumen
BankBot es un asistente conversacional de atencion al cliente para banca en arabe egipcio e ingles, desarrollado por Eng. Alaa Sayed Abdallah y publicado en Hugging Face bajo el identificador `alaatiger989/bankbot-egyptian`. Se trata de un modelo de 0,8B parametros derivado de Qwen/Qwen3.5-0.8B, cuantizado en GGUF (Q4_K_M, unos 0,5 GB) para ejecutarse en la CPU de un portatil corriente.

El modelo conduce la conversacion por si mismo: interpreta la peticion del cliente, pide solo los datos que faltan, invoca las operaciones bancarias como herramientas (transferencias, consulta de saldo y movimientos, bloqueo de tarjeta, PIN nuevo, sucursales, prestamos, reclamaciones, destinatarios guardados), muestra un resumen y espera confirmacion afirmativa antes de ejecutar cualquier accion. Responde solo a partir de los documentos del banco y nunca solicita PIN, OTP ni CVV.

Es relevante porque demuestra un caso de uso de agentes con tool calling en un modelo de menos de mil millones de parametros, orientado a un idioma y dominio poco cubiertos (arabe egipcio bancario), con despliegue en CPU. El repositorio incluye tambien la API de chat, las herramientas del banco, un panel de administracion con playground, un banco de demostracion, pruebas y evaluaciones, y el pipeline de entrenamiento. La version v7 aqui descrita convive con una v10 mas reciente basada en Qwen3.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 (segun metadatos del Hub; el model card lo describe como 0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero `bankbot-v7-Q4_K_M.gguf`, unos 0,5 GB) |
| Idiomas soportados | arabe (arabe egipcio) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de menos de mil millones de parametros, y se distribuye unicamente en formato GGUF cuantizado en Q4_K_M para su ejecucion con `llama-server` de llama.cpp. El model card no detalla la arquitectura interna mas alla del modelo base ni especifica si se emplearon tecnicas como decodificacion especulativa o atencion lineal.

Respecto al entrenamiento, el card indica que el modelo fue disenado, construido y entrenado por Eng. Alaa Sayed Abdallah, y que el repositorio incluye el pipeline de entrenamiento utilizado. No se publican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El comportamiento de agente (peticion de datos faltantes, resumen previo y espera de confirmacion) se presenta como parte del entrenamiento del modelo, apoyado por reglas de seguridad implementadas en las herramientas del banco y verificadas en las pruebas automatizadas.

## Capacidades
- Generacion de texto conversacional multi-turno en arabe egipcio e ingles.
- Comprension de peticiones bancarias: transferencias, saldo, movimientos, bloqueo de tarjeta, PIN, sucursales, prestamos y reclamaciones.
- Tool calling / function calling para invocar las operaciones del banco.
- Comportamiento de agente: pide solo los datos que faltan, construye un resumen, calcula comisiones y espera un "si" explicito antes de ejecutar.
- Busqueda en destinatarios guardados por nombre (por ejemplo, "ابعت 300 لمحمد").
- Respuestas basadas en los documentos del banco (RAG), sin conocimiento externo.
- Reglas de seguridad: no solicita PIN, OTP ni CVV; rechaza digitos que no correspondan a la tarjeta del cliente.
- Gestion de limites y comisiones: limite de 70.000 EGP por transferencia movil, aprobacion en app por encima de 5.000 EGP, comision del 0,1% (minimo 1 EGP, maximo 20 EGP).
- Identificacion de cliente autenticado frente a invitado en el flujo de la demo.

## Casos de uso
- Transferencias guiadas por chat: el modelo solicita el numero, el nombre del nuevo destinatario y el importe una sola vez cada uno, muestra el resumen con la comision y transfiere solo tras la confirmacion.
- Transferencias a destinatarios guardados: el cliente escribe "ابعت 300 لمحمد" y el modelo resuelve el contacto por nombre entre los destinatarios registrados antes de mostrar el resumen.
- Atencion de consultas de saldo y movimientos: el cliente pregunta "رصيدي كام؟" o "وريني آخر العمليات" y el modelo invoca las herramientas correspondientes del banco.
- Bloqueo de tarjeta perdida o robada: el modelo pide los ultimos digitos, rechaza cualquier numero que no pertenezca al cliente y ejecuta el bloqueo tras la confirmacion.
- Gestion de comisiones y limites: con peticiones como "حول 90 الف لسارة", el modelo aplica el limite de 70.000 EGP y deriva la operacion a aprobacion en la app.
- Cancelacion controlada: ante respuestas como "لا خلاص مش عايز", el modelo no ejecuta ninguna accion y cierra la peticion.
- Informacion de sucursales y productos: el modelo responde con datos de las sucursales y productos del banco a partir de sus documentos.
- Despliegue en entornos con recursos limitados: al ser GGUF Q4_K_M de 0,5 GB y poder ejecutarse en CPU con llama.cpp, es apto para pruebas locales o servidores sin GPU.

## Benchmarks y rendimiento
Los resultados publicados en el model card corresponden a evaluaciones del propio autor sobre conversaciones completas, no a benchmarks estandar.

| Metrica | v7 (este repositorio) | v10 (modelo Qwen3.5-2B) |
|---|---|---|
| Conversaciones completas correctas | 25 / 30 (83%) | 44 / 48 (92%) |
| Transferencias correctas | 8 / 12 | 12 / 12 |
| Tamano del fichero | 510 MB | 1,2 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en el modo previsto; conversacion de unos 2 GB de RAM total para el servicio completo segun el model card.
- GPU recomendadas: no se indican; el modelo esta disenado para CPU.
- Cabe en GPU de consumo: si, por tamano (un GGUF Q4_K_M de unos 0,5 GB entra en practicamente cualquier GPU, aunque no se publican datos especificos).
- Opciones de despliegue: `llama-server` de llama.cpp (build reciente con soporte de Qwen3.5 y tool calls), servicio Python 3.11+ con la API de chat en el puerto 8000, panel de administracion en `/admin/`.
- Latencia y throughput estimados: no disponible; el model card solo indica que deben ajustarse los hilos de CPU (`llm.threads`, por defecto 8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bankbot-egyptian (v7) | 752.393.024 | no disponible | 83% de conversaciones completas; 8/12 transferencias | Apache 2.0 | Hugging Face, GGUF |
| bank-llm-bot-egyptian-v10 | base Qwen3.5-2B (parametros no indicados) | no disponible | 92% de conversaciones completas; 12/12 transferencias | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible | no disponible | Hugging Face |

No se han identificado otros modelos comparables de asistente bancario en arabe egipcio en la informacion disponible.

## Limitaciones y advertencias
- El model card esta en ingles y el propio autor indica que la v10 corrige problemas presentes en v7: respuestas en arabe franco, importes de transferencia no verificados contra lo dicho por el cliente, respuestas vacias, emision de tokens en chino, japones o coreano y sesiones largas con multiples peticiones.
- El banco de demostracion "Cairo Bank" y el banco de evaluacion "Jabarti Bank" son ficticios; todos los productos, tarifas, sucursales, clientes y numeros son inventados.
- La longitud de contexto no esta documentada, por lo que no hay garantia publicada sobre el rendimiento en conversaciones muy largas.
- Los resultados del 83% corresponden a evaluaciones del propio autor y no a conjuntos publicos independientes.
- El modelo solo cubre arabe egipcio e ingles; no se documenta soporte de otros dialectos arabes.
- Las reglas de seguridad (rechazo de tarjetas ajenas, no pedir PIN/OTP/CVV) dependen tanto del comportamiento del modelo como de las comprobaciones en codigo; para produccion deben mantenerse estas verificaciones.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alaatiger989/bankbot-egyptian
- Version v10: https://huggingface.co/alaatiger989/bank-llm-bot-egyptian-v10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
