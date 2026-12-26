# alaatiger989/bankbot-egyptian

## Resumen

BankBot Egyptian es un modelo de lenguaje de 0,8B parámetros afinado por Eng. Alaa Sayed Abdallah (المهندس علاء سيد عبدالله) a partir de Qwen/Qwen3.5-0.8B, orientado a atención al cliente bancaria en árabe egipcio e inglés. El modelo no se limita a generar respuestas: lidera la conversación, identifica qué datos faltan, invoca las operaciones del banco como herramientas (transferencias, saldos, bloqueo de tarjetas, PIN nuevo, sucursales, préstamos, reclamaciones, destinatarios guardados), presenta un resumen y espera confirmación explícita del cliente antes de ejecutar. Resuelve un problema concreto: asistentes bancarios conversacionales que funcionen en hardware muy modesto.

Su relevancia radica en la combinación de tamaño reducido (752.393.024 parámetros), distribución en GGUF cuantizado Q4_K_M (~0,5 GB) y ejecución sobre CPU de portátil con llama.cpp más un servicio Python, sin necesidad de GPU. El repositorio incluye el modelo, la API de chat, las herramientas del banco, una página de administración con playground, un banco de demostración funcional, pruebas y evaluaciones, y el pipeline de entrenamiento. El contexto y la arquitectura interna no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-0.8B (detalle no disponible) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (distribucion principal); otras cuantizaciones no disponibles |
| Idiomas soportados | Árabe (árabe egipcio) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Otros metadatos: pipeline text-generation, etiquetas gguf, llama.cpp, tool-calling, agent, rag, cpu, region:us, endpoints_compatible; tamaño del repositorio 1,1 GB; 526 descargas y 0 likes en el momento de la consulta; creado el 2026-12-23 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo es un afinado (fine-tuning) sobre Qwen/Qwen3.5-0.8B, según el campo `base_model` de la model card, y se distribuye en formato GGUF para su ejecución con `llama-server` de llama.cpp (se requiere una versión reciente con soporte de Qwen3.5 y de tool calling). La arquitectura interna concreta, el número de tokens de entrenamiento, la composición del dataset y si se aplicaron RLHF/DPO no están documentados en la información disponible.

Lo que sí se detalla es el enfoque de entrenamiento: el repositorio incluye el pipeline utilizado para entrenar el modelo, conversaciones de entrenamiento que se reproducen a través del bucle de servicio (cada una debe producir los mismos resultados de herramientas y respuestas) y un conjunto de evaluación con 30 clientes guionizados. El comportamiento buscado está orientado a agentes: invocar herramientas, pedir solo los datos que faltan, mostrar un resumen y esperar confirmación antes de ejecutar cualquier operación.

## Capacidades

- Generación de texto conversacional en árabe egipcio e inglés.
- Razonamiento multi-turno con gestión de estado de la conversación (qué datos faltan, qué operación está pendiente).
- Tool calling / function calling para operaciones bancarias: transferencias, consulta de saldo, listado de transacciones, bloqueo de tarjetas, generación de PIN, consulta de sucursales, préstamos, reclamaciones y destinatarios guardados.
- Comportamiento de agente con confirmación explícita antes de ejecutar operaciones.
- Recuperación y respuesta basada en documentos del banco (RAG): solo responde con información de los documentos propios de la entidad.
- Reglas de seguridad incorporadas: nunca solicita PIN, OTP ni CVV; rechaza dígitos de tarjeta que no pertenecen al cliente.
- Detección de ingeniería social: advierte si alguien pide un código en nombre del banco.
- Distinción entre cliente autenticado y invitado (exige inicio de sesión antes de operar sobre cuentas).
- Reconocimiento de límites y comisiones (por ejemplo, límite de 70.000 EGP por transferencia móvil, comisión 0,1% con mínimo 1 y máximo 20 EGP en el banco de demostración).
- Atribución de autoría solo cuando se pregunta explícitamente.

## Casos de uso

- Atención al cliente bancaria en árabe egipcio: el modelo gestiona conversaciones multi-turno de forma autónoma, pregunta solo lo imprescindible y confirma antes de actuar; encaja en un centro de contacto con volumen alto y presupuesto de cómputo limitado al ejecutarse en CPU.
- Transferencias asistidas por chat: el cliente escribe «كنت بفكر ابعت فلوس» y el modelo solicita número, nombre y importe una sola vez, muestra un resumen con la comisión calculada y ejecuta tras el «أيوه».
- Gestión de destinatarios guardados: con mensajes como «ابعت 300 لمحمد», el modelo resuelve el destinatario entre los contactos del cliente antes de proponer la operación.
- Bloqueo de tarjeta perdida o robada: el flujo pide la tarjeta y aplica la regla de rechazo de números ajenos al cliente; adecuado para escenarios sensibles donde la fricción debe ser mínima y la seguridad máxima.
- Detección y aviso de fraude: ante «حد كلمني من البنك وعايز الكود», el modelo responde con una advertencia de que el banco nunca pide códigos, útil como primera línea antiphishing.
- Información de producto basada en documentos (RAG): consultas de tarifas, sucursales o préstamos respondidas exclusivamente desde la documentación del banco, lo que reduce la exposición a información inventada.
- Despliegue en entornos con hardware escaso: al ejecutarse en CPU con llama.cpp y ~2 GB de RAM, permite ofrecer el asistente en sucursales, quioscos o servidores sin GPU.
- Iteración y pruebas de calidad: el repositorio trae pruebas automatizadas y una evaluación con 30 clientes guionizados que miden por categoría el éxito de la conversación y las violaciones de seguridad detectadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La evaluación descrita es interna del repositorio (`bankbot eval agent`) y mide la proporción de conversaciones correctas por categoría, así como casos de ejecución antes del resumen, mención no solicitada del creador o petición de PIN/OTP; no ofrece cifras públicas comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- RAM: aproximadamente 2 GB (el repositorio indica «about 2 GB of RAM» para ejecutar el sistema completo).
- Tamaño del modelo: GGUF Q4_K_M de unos 0,5 GB; repositorio completo de 1,1 GB.
- GPU: no requiere GPU; está diseñado para CPU. Los datos de VRAM para despliegue en GPU no están disponibles.
- GPU de consumo: cabe en cualquier equipo con ~2 GB de RAM libre; no se documentan pruebas en GPU concretas (RTX 4090, A100, etc.).
- Despliegue: llama.cpp `llama-server` (build reciente con soporte de Qwen3.5 y tool calls) junto a la API de chat del repositorio en Python 3.11+.
- Configuración: `llm.threads` en `configs/api.yaml` debe ajustarse al número de núcleos de la máquina (valor por defecto 8).
- Latencia y throughput: no disponibles.
- Otros requisitos: Python 3.11+, `huggingface_hub` para descargar el repositorio y una clave de administrador generada con `bankbot admin key cairo --new`.

## Comparativa con modelos similares

No se dispone de datos comparativos de modelos de la misma categoría (asistentes bancarios en árabe egipcio con tool calling y ejecución en CPU) en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| bankbot-egyptian | 752.393.024 | No disponible | Apache 2.0 | GGUF | Evaluación interna sin cifras públicas |
| Qwen/Qwen3.5-0.8B (base) | 0,8B aprox. | No disponible | No disponible en esta ficha | No disponible | No disponible |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El banco de demostración «Cairo Bank» («بنك القاهرة») y el banco de evaluación «Jabarti Bank» son ficticios: todos los productos, tarifas, comisiones, sucursales, clientes y números son inventados y no corresponden a ninguna entidad real.
- Al estar construido sobre un modelo de 0,8B parámetros, su capacidad de razonamiento general y de conocimiento del mundo es limitada en comparación con modelos de mayor tamaño; su uso previsto es tareas de servicio al cliente acotadas y con herramientas externas.
- El alcance idiomático se restringe a árabe egipcio e inglés; otros dialectos o idiomas no están cubiertos.
- La longitud de contexto no está documentada, lo que dificulta dimensionar conversaciones largas o ventanas de RAG extensas.
- Riesgo de alucinación inherente a cualquier LLM; aunque el diseño fuerza respuestas basadas en documentos del banco, no se publican tasas de error medidas.
- El repositorio pide que no se comprometa ni comparta el archivo `.env` con la clave de administrador; en producción debe gestionarse como secreto.
- Depende de una versión reciente de `llama-server` con soporte de Qwen3.5 y de tool calls; versiones antiguas pueden no ejecutar los flujos correctamente.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la model card y respetar la atribución al autor cuando proceda.
- No se publican resultados de benchmarks estandarizados ni mediciones de latencia/throughput, por lo que las estimaciones de producción deben validarse localmente.

## Enlaces

- Hugging Face: https://huggingface.co/alaatiger989/bankbot-egyptian
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentación de `huggingface_hub` (usada en las instrucciones de descarga): https://huggingface.co/docs/huggingface_hub
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
