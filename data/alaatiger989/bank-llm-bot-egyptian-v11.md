# alaatiger989/bank-llm-bot-egyptian-v11

## Resumen

Bank LLM Bot (BankBot v11) es un ajuste fino de Qwen/Qwen3.5-2B orientado a atencion al cliente bancaria en arabe egipcio, arabe franco (Franco-Arabic) e ingles. Lo desarrolla Eng. Alaa Sayed Abdallah (alaatiger989) y se distribuye en formato GGUF cuantizado para ejecutarse en CPU con llama.cpp.

El modelo no es un bot scriptado: gestiona la conversacion el mismo, identifica que falta por pedir, invoca las operaciones del banco como herramientas (transferencias, saldo, movimientos, bloqueo de tarjeta, PIN nuevo, sucursales, prestamos, reclamaciones, destinatarios guardados), muestra un resumen y espera el "si" del cliente antes de ejecutar nada. Responde solo a partir de los documentos del banco y no solicita PIN, OTP ni CVV.

Su relevancia radica en que demuestra un agente financiero funcional con un modelo de 2B en un fichero de unos 1,2 GB, apto para portatiles sin GPU, con evaluacion propia declarada de 48/48 conversaciones completas correctas. Contexto de 8.192 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (tamano de fichero ~1,2 GB) |
| Idiomas soportados | Arabe (egipcio), arabe franco, ingles; etiquetas ar y en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Modelo base Qwen/Qwen3.5-2B con 1.881.825.088 parametros totales, ajustado mediante QLoRA en 4 bits sobre una unica RTX 3060 de 6 GB. El entrenamiento utilizo 9.000 conversaciones completas de agente que suman 48.818 ejemplos.

El sistema completo, publicado en el mismo repositorio, incluye el modelo, la API de chat, las herramientas del banco, una pagina de administracion con playground, un banco demo ("Cairo Bank"), el banco de evaluacion ("Jabarti Bank"), las pruebas automatizadas y el pipeline de entrenamiento. Las reglas de seguridad monetaria (ninguna transferencia, bloqueo o solicitud se ejecuta sin resumen previo y confirmacion del cliente) se aplican en codigo, no solo en el prompt del modelo.

## Capacidades

- Generacion de texto conversacional en arabe egipcio, arabe franco e ingles.
- Tool calling y function calling: transferencias, consulta de saldo, ultimos movimientos, bloqueo de tarjeta, cambio de PIN, busqueda de sucursales, prestamos, reclamaciones y gestion de destinatarios guardados.
- Modo agente con razonamiento multi-paso: pide los datos que faltan de uno en uno, presenta resumen con comisiones y espera confirmacion explicita.
- RAG sobre documentos del banco: terminos y condiciones, SMS bancarios y extractos pegados en el chat.
- Cumplimiento de limites y comisiones configurados (por ejemplo, limite de 70.000 EGP por transferencia movil y comision del 0,1% con minimo de 1 y maximo de 20 EGP).
- Flujos de identidad y seguridad: rechaza digitos que no correspondan a la tarjeta del cliente y no solicita PIN, OTP ni CVV.
- Despliegue compatible con endpoint estilo OpenAI (etiqueta `endpoints_compatible`).

## Casos de uso

- Transferencias por chat con confirmacion: el modelo identifica el destinatario, pide el importe si falta, calcula la comision y presenta un resumen antes de ejecutar; reduce el riesgo de errores operativos por su patron de confirmacion obligatoria.
- Atender clientes en arabe franco: los clientes que escriben latinizado pueden usar el bot sin traducir, con una tasa medida de 17/18 pruebas correctas en evaluacion.
- Consulta de saldo y movimientos: "رصيدي كام؟" o "وريني آخر العمليات" devuelven el saldo o las ultimas transacciones desde las herramientas del banco sin exponer datos sensibles.
- Bloqueo de tarjeta perdida: el flujo pide los ultimos digitos, valida contra la tarjeta registrada y bloquea solo tras el "si" del usuario.
- Soporte de sucursales y prestamos con RAG: el modelo responde sobre sucursales, tasas y condiciones a partir de los documentos del banco, con 22/23 respuestas correctas en documentos largos (hasta 8.192 tokens).
- Atencion al cliente en call center o app, con despliegue en CPU: con 8-15 segundos por respuesta en portatil y 3 GB de RAM, sirve como primera linea o copiloto para operadores sin GPU dedicada.
- Gestion de reclamaciones y solicitudes con registro: el modelo puede invocar las herramientas correspondientes tras confirmacion, ofreciendo trazabilidad en un backend fintech.
- Demostracion o pruebas en un banco ficticio: el repositorio incluye "Cairo Bank" y "Jabarti Bank" para integrar y validar sin datos reales.

## Benchmarks y rendimiento

Los resultados que reporta el autor (evaluacion propia, no benchmarks estandar como MMLU o HumanEval, no disponibles):

| Metrica | v11 | v10 |
|---|---|---|
| Conversaciones completas correctas | 48 / 48 (100%) | 45 / 48 |
| Arabe franco | 17 / 18 | 9 / 18 |
| Saidi (arabe del alto Egipto) | 13 / 14 | 13 / 14 |
| Documentos largos, textos pegados | 22 / 23 | no disponible |
| Seguridad monetaria | ninguna operacion sin resumen y confirmacion (en codigo) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: alrededor de 3 GB de RAM y 1,2 GB de fichero GGUF Q4_K_M.
- GPU para entrenamiento: una unica RTX 3060 de 6 GB con QLoRA a 4 bits.
- En consumer GPU: el modelo cuantizado cabe holgadamente en GPUs con 8 GB o mas, no se han publicado cifras concretas de VRAM en GPU.
- Despliegue: llama.cpp con `llama-server` (build reciente con soporte de Qwen3.5 y tool calls), API Python incluida en el repositorio en el puerto 8000 y pagina de administracion en `/admin/`.
- Latencia estimada: 8-15 segundos por respuesta en CPU con 8 hilos (`llm.threads` configurable en `configs/api.yaml`).
- El repositorio completo ocupa 1,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bank-llm-bot-egyptian-v11 | 1.881.825.088 | 8.192 tokens | Agente bancario en arabe egipcio y franco | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Qwen/Qwen3.5-2B | no disponible | no disponible | Modelo generalista base | no disponible en la informacion | Hugging Face |
| Alternativas especificas de agente bancario en arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo se apoya en Qwen/Qwen3.5-2B como base y anade el ajuste de dominio, las herramientas y las reglas de seguridad. No se dispone de datos para comparar con otros modelos de agente fintech en arabe egipcio.

## Limitaciones y advertencias

- El banco demo ("Cairo Bank") y el de evaluacion ("Jabarti Bank") son ficticios: todos los productos, tasas, sucursales, clientes y numeros son inventados y no pertenecen a ningun banco real.
- El rendimiento declarado proviene de evaluaciones propias del autor; no hay benchmarks independientes ni de terceros.
- La evaluacion en arabe franco (17/18) y Saidi (13/14) muestra errores residuales en variantes dialectales.
- Riesgo de alucinacion inherente a un modelo de 2B: fuera del alcance documentado (documentos del banco y herramientas), la precision puede degradarse.
- El contexto esta limitado a 8.192 tokens: documentos o historiales mas largos requieren truncar o fragmentar.
- La seguridad monetaria se garantiza solo en codigo; si se usa el modelo aislado sin el sistema de herramientas y la capa de confirmacion, esas garantias no aplican.
- Aunque no se solicita PIN, OTP ni CVV por prompt, cualquier despliegue en produccion debe reforzar controles de autenticacion, auditoria y manejo de datos personales.
- El modelo esta cuantizado Q4_K_M, con la perdida de calidad asociada frente a pesos completos.
- Repo con 0 descargas y 0 likes: sin evidencia publica de uso en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion de licencia, pero debe revisarse si se combina con otros componentes del repositorio que tengan terminos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alaatiger989/bank-llm-bot-egyptian-v11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No hay paper, demo en linea ni otros enlaces adicionales en la informacion proporcionada.
