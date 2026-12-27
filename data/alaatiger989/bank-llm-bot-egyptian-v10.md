# alaatiger989/bank-llm-bot-egyptian-v10

## Resumen

Bank LLM Bot (BankBot v10) es un modelo de lenguaje especializado en atención al cliente bancaria en árabe egipcio, árabe-franco y inglés, desarrollado por el ingeniero Alaa Sayed Abdallah (alaatiger989). Se presenta como un ajuste fino (QLoRA de 4 bits) del modelo base Qwen/Qwen3.5-2B, con 1.881.825.088 parámetros de pesos completos, y está diseñado para operar como agente conversacional que ejecuta operaciones bancarias mediante tool calling (transferencias, consultas de saldo, bloqueo de tarjetas, cambio de PIN, sucursales, préstamos y reclamaciones) tras solicitar confirmación explícita al usuario.

El modelo se distribuye en formato GGUF (Q4_K_M, aproximadamente 1,2 GB) para ejecutarse en CPU mediante llama.cpp, con un tiempo estimado de 8-13 segundos por respuesta usando 8 hilos. Su relevancia radica en cubrir un nicho poco atendido: banca minorista en árabe egipcio con seguridad transaccional aplicada en código (ninguna operación se ejecuta sin resumen y confirmación del cliente), y en hacerlo viable en hardware de consumo sin GPU. Según la model card, el modelo fue entrenado con 30.800 conversaciones generadas y alcanza 44/48 (92%) de conversaciones completadas correctamente en una evaluación guionizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B); no se detalla más en la información disponible |
| Parámetros totales | 1.881.825.088 (metadatos del Hub); 2B según nomenclatura del modelo base |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (el modelo base fue ajustado con QLoRA 4 bits) |
| Idiomas soportados | Árabe (árabe egipcio y árabe-franco) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribuido para llama.cpp) |
| Tamaño del repositorio | 1,3 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante QLoRA de 4 bits sobre una única GPU RTX 3060 de 6 GB, según indica la model card. El conjunto de entrenamiento consistió en 30.800 conversaciones generadas, orientadas a flujos de atención bancaria en árabe egipcio, árabe-franco e inglés, con énfasis en conversaciones multi-turno que requieren recopilar datos faltantes, invocar herramientas (tools) del banco, mostrar un resumen y esperar confirmación antes de ejecutar operaciones.

La innovación principal no resides en la arquitectura del transformer, sino en el sistema de salvaguardas y en el formato de agente: la model card especifica que ninguna transferencia, bloqueo o solicitud se ejecuta sin resumen previo y confirmación del cliente, y que esta restricción está reforzada en código (no solo en el modelo). El modelo también está entrenado para rechazar solicitudes de PIN, OTP o CVV y para advertir frente a intentos de suplantación ("el banco nunca pide códigos"). Se incluye además una evaluación y pruebas automatizadas que reproducen las conversaciones de entrenamiento a través del bucle de servicio.

## Capacidades

- Generación de texto conversacional en árabe egipcio, árabe-franco e inglés para atención al cliente bancaria.
- Tool calling / function calling: invocación de operaciones bancarias como transferencias, consulta de saldo y transacciones, bloqueo de tarjeta perdida, emisión de nuevo PIN, consulta de sucursales, préstamos, reclamaciones y destinatarios guardados.
- Ejecución de agentes multi-paso: comprende la petición, solicita solo los datos faltantes, resume la operación y espera confirmación ("sí"/"أيوه") antes de ejecutar.
- Razonamiento sobre límites y comisiones bancarias (por ejemplo, transferencias móviles de hasta 70.000 EGP, comisión del 0,1% con mínimo 1 y máximo 20 EGP).
- Respuestas basadas en documentos propios del banco (RAG), sin consultar fuentes externas.
- Salvaguardas de seguridad: no solicita PIN, OTP ni CVV; advierte ante posibles fraudes telefónicos; bloquea operaciones sobre cuentas de usuarios no autenticados (invitados), pidiendo inicio de sesión.
- Gestión de destinatarios guardados y detección de números no registrados para transferencia instantánea.
- Capacidad de indicar su propio creador solo cuando se le pregunta explícitamente.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Atención al cliente bancaria automatizada: el modelo gestiona conversaciones multi-turno con contexto de producto, límites y comisiones, recogiendo los datos necesarios y confirmando antes de ejecutar operaciones, con independencia de la ventana de contexto exacta (no publicada).
- Transferencias móviles desde chat: detecta destinatarios guardados por nombre, solicita número y nombre si son nuevos, calcula la comisión (0,1%, mínimo 1 y máximo 20 EGP) y respeta el límite de 70.000 EGP por operación.
- Gestión de tarjetas perdidas: identifica la tarjeta por los últimos dígitos, rechaza números que no pertenecen al cliente y bloquea la tarjeta solo tras confirmación.
- Protección antifraude conversacional: ante mensajes del tipo "me llamaron del banco pidiendo el código", responde con advertencias específicas y no solicita credenciales.
- Consulta informativa de sucursales, préstamos y reclamaciones: responde únicamente a partir de los documentos del banco (RAG), usando datos ficticios como los del banco de demostración "Cairo Bank" (sucursales en مدين� نصر, المعادي, مصر الجديدة, etc.).
- Despliegue en infraestructura con CPU: entrega una API de chat y página de administración con playground, ejecutable en portátil con llama.cpp (8-13 s por respuesta con 8 hilos, 1,2 GB de archivo GGUF).
- Demostración y evaluación de agentes bancarios: la evaluación guionizada con 48 conversaciones permite medir tasas de éxito completas (44/48, 92%) antes de adaptar el sistema a un banco real.

## Benchmarks y rendimiento

Los datos publicados en la model card proceden de la evaluación propia del autor, no de benchmarks estándar (MMLU, HumanEval, GSM8K).

| Métrica | Resultado |
|---|---|
| Conversaciones completadas correctamente (evaluación guionizada) | 44/48 (92%) en v10; 37/48 en v9 |
| Seguridad monetaria | Ninguna transferencia, bloqueo o solicitud se ejecuta sin resumen y confirmación (reforzado en código) |
| Latencia por respuesta (CPU, llama.cpp, 8 hilos) | Aproximadamente 8-13 s |
| Tamaño del modelo GGUF Q4_K_M | Aproximadamente 1,2 GB |
| Datos de entrenamiento | 30.800 conversaciones generadas |
| Hardware de ajuste | 1 GPU RTX 3060 de 6 GB (QLoRA 4 bits) |

No se han publicado resultados de benchmarks académicos estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable en el modo documentado (CPU); el archivo GGUF Q4_K_M ocupa aproximadamente 1,2 GB, por lo que una GPU con 2-3 GB de VRAM sería suficiente para cargarlo si se dispusiera de soporte, aunque esto no está documentado por el autor.
- GPU recomendadas: el ajuste se hizo en una RTX 3060 de 6 GB; no se enumeran GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no se afirma explícitamente, pero el tamaño Q4_K_M (1,2 GB) es compatible con GPU de gama baja si el backend lo permite (no disponible en la model card).
- Modo principal documentado: CPU con llama.cpp `llama-server`, con unos 3 GB de RAM libres y Python 3.11+.
- Opciones de despliegue: llama.cpp (`llama-server`) y el servicio Python del repositorio (`bankbot serve`, API en el puerto 8000 con página de administración). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 8-13 s por respuesta en CPU con 8 hilos; no se aportan cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos de comparación con modelos equivalentes de uso bancario en árabe egipcio. La comparación más cercana posible es con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bank LLM Bot Egyptian v10 | 1.881.825.088 (2B nominales) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (nominales) | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada |

No se conocen alternativas directamente comparables (modelos bancarios en árabe egipcio con tool calling y salvaguardas transaccionales) en la información disponible.

## Limitaciones y advertencias

- Modelo de 2B parámetros: la capacidad general de razonamiento y de conocimiento enciclopédico es limitada frente a modelos de mayor tamaño.
- Riesgo de alucinación en datos bancarios: aunque el diseño exige responder solo desde los documentos del banco, no se documentan medidas de evaluación independientes de fidelidad.
- Datos ficticios: los bancos de demostración "Cairo Bank" y "Jabarti Bank", con sus productos, tasas, comisiones, sucursales y clientes, son inventados y no corresponden a ninguna entidad real.
- Longitud de contexto no publicada: no se puede garantizar el manejo de conversaciones muy largas ni el número máximo de turnos estables.
- Idioma: enfocado en árabe egipcio, árabe-franco e inglés; no se documenta soporte para otros dialectos árabes ni para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la seguridad transaccional depende del sistema de código que acompaña al modelo y no debe asumirse solo por el comportamiento del modelo.
- Metadatos del Hub: el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, sin validación externa conocida.
- La latencia de 8-13 s por respuesta en CPU puede ser incompatible con flujos de atención en tiempo real de alto volumen.
- En el modo invitado el modelo debe pedir inicio de sesión antes de cualquier operación sobre cuentas; este comportamiento está documentado, pero la robustez frente a intentos de ingeniería social más allá de los guiones de prueba no está verificada públicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alaatiger989/bank-llm-bot-egyptian-v10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de llama.cpp referenciado en la model card: https://github.com/ggml-org/llama.cpp
- No se encontraron papers, blogs, demos ni repositorios adicionales en la información disponible.
