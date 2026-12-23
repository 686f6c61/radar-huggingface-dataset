# alaatiger989/bankbot-egyptian

## Resumen

BankBot Egyptian es un modelo de generación de texto afinado sobre Qwen/Qwen3.5-0.8B, publicado por alaatiger989 (Alaa Sayed Abdallah), orientado a atención al cliente bancaria en árabe egipcio e inglés. El modelo se distribuye en formato GGUF (cuantización Q4_K_M, por debajo de 1 GB) y está pensado para ejecutarse en CPU de un portátil convencional, lo que lo convierte en una opción de despliegue local de bajo coste para banca o servicios financieros con requisitos de privacidad.

El modelo no actúa de forma aislada: forma parte de un repositorio que incluye un motor de escenarios en Python, una API de chat, una página de administración, un banco de demostración ("Cairo Bank"), pruebas automatizadas y el pipeline de entrenamiento. El modelo responde únicamente a partir de los documentos del banco (RAG) y está entrenado para no solicitar nunca PIN, OTP ni CVV, además de incluir un "guardián" numérico que sustituye respuestas con cifras no presentes en los documentos.

Con 752 millones de parámetros de pesos y una ventana de contexto no especificada en la información disponible, el modelo se posiciona como una alternativa ligera y especializada frente a asistentes generalistas de mayor tamaño, sacrificando capacidades generales en favor de un dominio acotado y una ejecución en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 752.393.024 (aproximadamente 0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (incluida en el repositorio) |
| Idiomas soportados | árabe (árabe egipcio) e inglés |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Dataset de entrenamiento | oddadmix/arabic-rag-chat-30K |
| Tamaño del repositorio | 0,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 752 millones de parámetros. No se dispone de información detallada sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de atención) ni sobre el proceso de entrenamiento (número de tokens, composición exacta del dataset, uso de RLHF, DPO o SFT). El único dato disponible sobre los datos de entrenamiento es el dataset referenciado en los metadatos: oddadmix/arabic-rag-chat-30K, un conjunto de conversaciones RAG en árabe.

El modelo se integra en un sistema más amplio con un motor de escenarios escrito en Python que gestiona operaciones bancarias paso a paso (transferencias, bloqueo de tarjetas, cambio de PIN, préstamos, reclamaciones, búsqueda de sucursales). El modelo se encarga de la comprensión del lenguaje natural y de la generación de respuestas, mientras que el motor de escenarios controla el flujo de la conversación. Una innovación destacable es el "guardián" numérico: si la respuesta del modelo contiene una cifra que no aparece en los documentos del banco, la respuesta se sustituye por texto fijo del código. El modelo también está entrenado para no solicitar PIN, OTP ni CVV.

## Capacidades

- Generación de texto conversacional en árabe egipcio e inglés.
- Comprensión de lenguaje natural para operaciones bancarias: transferencias, bloqueo de tarjetas, cambio de PIN, cálculo de cuotas de préstamos, reclamaciones y búsqueda de sucursales.
- Respuestas fundamentadas en documentos (RAG): el modelo responde únicamente a partir de los documentos del banco.
- Integración con un motor de escenarios para operaciones multi-paso.
- Cumplimiento de políticas de seguridad: no solicita PIN, OTP ni CVV.
- Guardián numérico: sustituye respuestas con cifras no presentes en los documentos.
- Soporte de conversaciones multi-turno con contexto gestionado por el sistema.
- Capacidad de identificar al creador solo cuando se le pregunta explícitamente.
- No se dispone de información sobre soporte de tool calling, function calling, agentes autónomos, visión, audio o modo de razonamiento explícito.

## Casos de uso

- Atención al cliente bancaria automatizada: el modelo gestiona conversaciones multi-turno en árabe egipcio para operaciones como transferencias, bloqueo de tarjetas o consulta de límites, integrado con el motor de escenarios que controla el flujo de cada operación.
- Despliegue en CPU de bajo coste: al ejecutarse con llama.cpp en un portátil con unos 2 GB de RAM, es adecuado para entornos con recursos limitados o para pruebas locales sin GPU.
- Asistentes RAG sobre documentos bancarios: el modelo responde preguntas sobre productos, tarifas, comisiones y políticas únicamente a partir de los documentos del banco, reduciendo el riesgo de respuestas inventadas.
- Banca con requisitos de privacidad: al ejecutarse localmente, los datos de los clientes no salen del entorno, lo que facilita el cumplimiento de normativas de protección de datos.
- Prototipado y evaluación de flujos bancarios: el repositorio incluye un banco de demostración, pruebas automatizadas y evaluaciones que permiten validar el comportamiento del modelo antes de desplegarlo.
- Personalización por banco sin reentrenamiento: cada banco se define como una carpeta de archivos planos (bank.yaml, tools.yaml, servicios y escenarios), por lo que se puede añadir o modificar un banco sin volver a entrenar el modelo.
- Simulación de conversaciones: el comando `bankbot simulate` genera más de 40 conversaciones en árabe egipcio para evaluar el comportamiento del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones internas (`bankbot eval understanding` sobre 134 mensajes reservados y `bankbot simulate` con más de 40 conversaciones), pero no se proporcionan cifras concretas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cuantización Q4_K_M (el modelo pesa menos de 1 GB en disco).
- RAM recomendada: aproximadamente 2 GB para ejecutar el sistema completo.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier portátil convencional con CPU moderna; no requiere GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-server`) para el modelo, con una API Python en el puerto 8000 y una página de administración.
- Latencia y throughput estimados: no disponibles. La configuración por defecto usa 8 hilos de CPU (`llm.threads` en `configs/api.yaml`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| BankBot Egyptian | 752 M | no disponible | árabe egipcio, inglés | CC-BY-SA-4.0 | GGUF | Especializado en banca, ejecución en CPU |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | multilingüe | no disponible | safetensors | Modelo base generalista |
| No disponible | - | - | - | - | - | No se han identificado alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos evaluados; al estar entrenado con un dataset específico de conversaciones RAG en árabe, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: el sistema incluye un guardián numérico que sustituye cifras no presentes en los documentos, pero no se especifica si cubre otros tipos de alucinación (nombres, políticas, procedimientos).
- Limitaciones de contexto o idioma: el modelo está orientado al árabe egipcio y al inglés; no se garantiza un rendimiento equivalente en otros dialectos árabes o idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: CC-BY-SA-4.0 permite uso comercial con atribución y compartir bajo la misma licencia; es necesario revisar las obligaciones de atribución y copyleft.
- El banco de demostración ("Cairo Bank") y el banco de evaluación ("Jabarti Bank") son ficticios; todos los productos, tarifas, sucursales y clientes son inventados.
- El modelo no debe usarse como única fuente de verdad en producción sin validación humana y sin integrar el motor de escenarios y el guardián numérico.
- No se dispone de información sobre el proceso de entrenamiento, lo que dificulta evaluar la robustez ante entradas adversarias.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alaatiger989/bankbot-egyptian
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/arabic-rag-chat-30K
- llama.cpp: https://github.com/ggml-org/llama.cpp
