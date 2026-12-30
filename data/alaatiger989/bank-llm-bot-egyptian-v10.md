# alaatiger989/bank-llm-bot-egyptian-v10

## Resumen

Bank LLM Bot (BankBot v10) es un ajuste fino de Qwen/Qwen3.5-2B orientado a atencion al cliente bancaria en arabe egipcio, franco-arabe e ingles. Lo desarrolla Alaa Sayed Abdallah (alaatiger989) y se publica en Hugging Face el 27 de diciembre de 2026 con licencia Apache 2.0. El modelo no es un bot scriptado: gestiona la conversacion completa (entiende la peticion, pide los datos que falten, invoca las operaciones del banco como herramientas, muestra un resumen y espera el "si" del cliente antes de ejecutar nada).

Su relevancia practica es que demuestra un agente de tool calling en un modelo de 2B parametros cuantizado a 4 bits (GGUF Q4_K_M, unos 1,2 GB) que corre en la CPU de un portatil con llama.cpp, con una latencia declarada de 8-13 segundos por respuesta a 8 hilos. El repo incluye ademas el servicio Python (API de chat, herramientas bancarias, panel de administracion con playground), un banco de demostracion ficticio, pruebas y evaluaciones.

Nota: el propio autor indica que existe una version posterior, v11, con mejoras en conversaciones completas (48/48 frente a 45/48 en v10), franco-arabe (17/18 frente a 9/18 en v10) y documentos largos con contexto de 8.192 tokens. v10 se mantiene en este repositorio sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B), ajuste fino QLoRA 4 bits |
| Parametros totales | 1.881.825.088 (~1,88 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card de v10 (v11 documenta 8.192 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo de ~1,2 GB) |
| Idiomas soportados | Arabe (ar, con foco en egipcio y franco-arabe) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta con QLoRA en 4 bits sobre una unica GPU RTX 3060 de 6 GB. El conjunto de entrenamiento declarado son 30.800 conversaciones generadas para el dominio bancario, con especial atencion al arabe egipcio, el franco-arabe y el ingles, y a flujos de tool calling con confirmacion explicita del cliente antes de ejecutar operaciones.

La innovacion tecnica mas destacable no esta en el modelo sino en el diseno del entorno: las reglas de seguridad del dinero (no transferir, bloquear tarjetas ni solicitar productos sin resumen y "si" del cliente) estan aplicadas en codigo, no solo en el prompt. El repo incluye la API de chat, las herramientas bancarias, el panel de administracion y la bateria de pruebas y evaluaciones que reproducen cada conversacion de entrenamiento a traves del bucle de servicio.

## Capacidades

- Generacion de texto conversacional en arabe egipcio, franco-arabe e ingles para atencion al cliente bancaria.
- Tool calling / function calling: transferencias, consulta de saldo y movimientos, bloqueo de tarjeta perdida, nuevo PIN, sucursales, prestamos, reclamaciones y destinatarios guardados.
- Flujo de agente con varios pasos: pide solo lo que falta (numero, nombre del destinatario, importe) antes de construir el resumen.
- Confirmacion explicita: muestra un resumen (incluyendo comisiones) y espera el "si" del cliente antes de ejecutar.
- RAG: responde preguntas unicamente a partir de los documentos del banco.
- Politica de privacidad: nunca pide PIN, OTP ni CVV.
- Gestion de reglas de negocio en la conversacion: limite de 70.000 EGP por transferencia movil, aprobacion en app por encima de 5.000 EGP, comision del 0,1% (minimo 1, maximo 20 EGP).
- Ejecucion en CPU con llama.cpp.

## Casos de uso

- Atencion al cliente bancaria en arabe egipcio: el modelo gestiona el dialogo multi-turno, pide los datos que faltan uno a uno y cierra con confirmacion, sin guiones rigidos.
- Transferencias con confirmacion: interpreta peticiones como "ابعت 300 لمحمد", localiza al destinatario en la lista de guardados, muestra resumen con comision y solo ejecuta tras el "si".
- Bloqueo de tarjeta y gestion de PIN: detecta la peticion, valida con el cliente y llama a la herramienta correspondiente sin solicitar nunca el PIN ni el CVV.
- Consulta de informacion bancaria con RAG: responde sobre productos, tarifas, comisiones y sucursales usando unicamente los documentos del banco, lo que acota las alucinaciones.
- Soporte de franco-arabe en redes sociales y mensajeria: cubre el registro escrito mezclado arabe-latino habitual en Egipto.
- Despliegue en entornos sin GPU: al correr en CPU (unos 3 GB de RAM, archivo GGUF de 1,2 GB), sirve como asistente en sucursales o back office con hardware modesto.
- Prototipado y evaluacion de agentes financieros: el repo aporta servicio, herramientas, pruebas y evaluaciones replicables sobre un banco ficticio, util como base para adaptar el flujo a un banco real.

## Benchmarks y rendimiento

Los datos de la model card son evaluaciones propias de conversaciones completas, no benchmarks estandar como MMLU o HumanEval.

| Metrica | v10 | v11 (referencia del autor) |
|---|---|---|
| Conversaciones completas correctas (clientes guionizados) | 44/48 en tabla (92%); nota superior del autor: 45/48 | 48/48 |
| Franco-arabe | no disponible en v10; 9/18 citado en la nota de v11 | 17/18 |
| Saidi | no disponible | 13/14 |
| Documentos largos y textos pegados | no disponible | 22/23 (contexto 8.192 tokens) |
| Seguridad monetaria | ninguna transferencia, bloqueo o solicitud sin resumen y "si" del cliente (aplicado en codigo) | identico |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el GGUF Q4_K_M ocupa unos 1,2 GB y el sistema declara necesitar alrededor de 3 GB de RAM.
- CPU: ejecucion con llama.cpp; el autor reporta 8-13 segundos por respuesta con 8 hilos.
- GPU recomendadas: no disponibles (el modelo esta pensado para CPU; el entrenamiento se hizo en una RTX 3060 de 6 GB con QLoRA de 4 bits).
- Cabe en GPU consumer, pero no se especifican modelos concretos ni VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`, build reciente con soporte de Qwen3.5 y tool calls) como backend del servicio Python incluido; admin page en el puerto 8000; no se menciona vLLM, Ollama ni TGI.
- Requisitos de entorno: Python 3.11+, `llama-server` con soporte de Qwen3.5, ~3 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BankBot v10 (este) | ~1,88B | no disponible en v10 (v11: 8.192) | Agente bancario en arabe egipcio con tool calling | Apache 2.0 | Hub + repo con servicio y demo |
| BankBot v11 | mismo modelo base Qwen3.5-2B | 8.192 | Igual, con mejoras en conversaciones y franco-arabe | Apache 2.0 | Repo propio del autor |
| Qwen3.5-2B (base) | ~2B | no disponible | Modelo generalista multilingue | no disponible en esta ficha | Hub |
| Otras alternativas de 2B para arabe con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion disponible otros modelos comparables de un mismo autor o familia; el propio autor remite a su version v11 como alternativa directa.

## Limitaciones y advertencias

- Riesgo de alucinacion presente: es un modelo de 2B ajustado; la model card mitiga el riesgo de datos bancarios con RAG, pero no garantiza exactitud general.
- Limitacion de idioma: cubre arabe egipcio, franco-arabe e ingles; no se documentan otros dialectos ni idiomas.
- El banco de demostracion "Cairo Bank" y el de evaluacion "Jabarti Bank" son ficticios; todos los productos, tarifas, sucursales y datos son inventados y no corresponden a ningun banco real.
- Todo el sistema depende de `llama-server` con soporte de Qwen3.5 y tool calling; versiones antiguas de llama.cpp pueden romper el flujo.
- Latencia alta en CPU (8-13 s por respuesta a 8 hilos), poco adecuada para picos de trafico sin GPU.
- Las reglas de seguridad monetaria se aplican en codigo del repo, no en el modelo: integrar el modelo fuera de ese entorno anula esas garantias.
- La gestion del secreto de administracion (`.env`) requiere cuidado operativo; el autor advierte de no compartirlo.
- Fecha de publicacion muy reciente (diciembre de 2026) y uso escaso en el Hub (181 descargas, 0 likes), sin validacion externa.
- El autor recomienda usar v11 para cualquier caso nuevo; v10 no recibira cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alaatiger989/bank-llm-bot-egyptian-v10
- Version posterior: https://huggingface.co/alaatiger989/bank-llm-bot-egyptian-v11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
