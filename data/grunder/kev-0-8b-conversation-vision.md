# Grunder/kev-0.8b-conversation-vision

## Resumen

Kev-0.8B Conversation + Vision es una adaptación multimodal publicada por Grunder Labs (mantenida por StealthySalamander47) sobre el modelo base Qwen/Qwen3.5-0.8B-Base y el checkpoint comunitario jaredpalmer/kev-0.8b. Su propósito no es generar texto libre, sino tomar decisiones de conversación en local: clasificar intención conversacional (responder, redirigir, continuar, escuchar, callar, ausentarse, inacabado, reanudar), respetar el turno de palabra mediante un adaptador específico de pausa y clasificar contenido visual cuando se le suministra una imagen junto a un estado y una pregunta.

Técnicamente es un modelo de 0,8B parámetros con backbone de lenguaje congelado al que se le acoplan tres adaptadores LoRA pequeños (rango 16, alfa 32) más una cabeza de lectura tipo pointer y temperaturas calibradas por ruta. La ruta visual reconecta el codificador de visión original de Qwen3.5 y su merger/proyector al mismo backbone de texto, sin entrenamiento adicional de visión. El repositorio ocupa 0,2 GB y requiere descargar aparte el base Qwen (~1,75 GB) con verificación de hashes.

Es relevante porque cubre un nicho poco habitual: control de diálogo en tiempo real con salida probabilística calibrada y verificación de integridad de checkpoints, pensado para asistentes de voz locales. No es un modelo generativo ni un asistente completo: no produce las respuestas habladas, no transcribe audio ni sintetiza voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con backbone congelado, tres adaptadores LoRA + cabeza pointer y temperaturas por ruta; ruta visual con codificador Qwen y merger/proyector |
| Parametros totales | No disponible (base Qwen3.5-0.8B de ~0,8B; 10.822.656 parámetros LoRA entrenados localmente más la cabeza pointer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el runtime documentado usa PyTorch en CUDA; no se mencionan GGUF ni otras) |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería pytorch; requiere custom-code, no carga con un loader PEFT genérico) |

## Arquitectura y entrenamiento

El backbone de lenguaje Qwen3.5-0.8B permanece congelado. Sobre él conviven tres adaptadores LoRA con cabeza pointer y temperatura ajustada, enrutados según el tipo de pregunta: contrato exacto de pregunta conversacional (`models/kev-0.8b-conversation-candidate`, temperatura 4,4139146805), contrato exacto de pausa/turno (`models/kev-0.8b-conversation-local`, temperatura 4,3553471565) y el adaptador original sin modificar para el resto de preguntas, incluida la clasificación visual general (`models/kev-0.8b`, temperatura 2,3510958126). La salida son opciones seleccionadas entre las suministradas y distribuciones de probabilidad calibradas.

El entrenamiento local tuvo dos fases: adaptación conversacional con 872 registros de entrenamiento y 184 de calibración, 2 épocas, LR 2e-5, 1.927,94 s; y adaptación de pausa/turno con replay conversacional, 888 registros y 232 de calibración, 1 época, LR 1e-5, 516,59 s. Ajustes comunes: LoRA rango 16, alfa 32, dropout 0,05, AdamW. No se entrenó el head de salida del LM, ni el codificador de imágenes, ni el proyector; la ruta visual solo se reconecta, sin entrenamiento de visión adicional.

## Capacidades

- Clasificación de intención conversacional entre opciones suministradas: responder, redirigir, continuar, escuchar, callar, ausentarse, inacabado y reanudar, con distribución de probabilidad.
- Detección de interrupciones y respeto del turno de palabra mediante un adaptador de pausa separado.
- Clasificación visual a partir de hasta cuatro imágenes locales (PNG, JPEG, WebP, BMP) junto a estado textual y pregunta explícita.
- Decisiones condicionadas por imagen en contexto conversacional: primero intención textual, después evidencia visual para condiciones explícitas.
- Soporte multilingüe limitado a inglés y alemán.
- Salida calibrada (temperatura ajustada por ruta) apta para umbrales de decisión.
- Verificación de integridad SHA-256 de checkpoints (`validate_installation`).

## Casos de uso

- Control de turnos en asistentes de voz local: el modelo decide si el asistente debe responder, continuar escuchando o callar ante una interrupción, con salida probabilística para aplicar umbrales en tiempo real.
- Detección de barge-in en pipelines de audio: al recibir el estado "speaking" y la transcripción parcial del usuario, clasifica si es una interrupción real o ruido de fondo, permitiendo barge-in selectivo.
- Enrutado de conversaciones multi-intención: clasificar si el usuario quiere redirigir el tema, reanudar una tarea previa o abandonar la sesión, sin invocar un LLM generativo.
- Clasificación visual de apoyo en atención al cliente: ante una foto del usuario (por ejemplo, un producto), el modelo elige entre opciones predefinidas si la imagen cumple una condición explícita.
- Moderación o triaje de contenido visual: con un conjunto cerrado de etiquetas (por ejemplo, "cat/dog/car/other"), decidir la categoría principal de una imagen local sin enviar datos a la nube.
- Filtro previo en agentes por voz: mantener un `KevClient` residente en un host de larga duración y consultar al modelo en cada turno antes de invocar el modelo generador de respuestas, reduciendo coste y latencia.
- Evaluación offline de diseño conversacional: usar las distribuciones calibradas para medir cuándo un flujo de voz viola el turno de palabra o produce falsas interrupciones.

## Benchmarks y rendimiento

Métricas locales declaradas por el autor (no son benchmarks generales):

| Evaluación | Resultado |
|---|---|
| Escenarios conversacionales held-out | 97/120 |
| Escenarios authored de retención de pausa | 64/64 |
| Decisiones visuales sintéticas (color/forma) | 12/12 |
| Preguntas sobre cinco fotografías | 13/13 |
| Condiciones visuales explícitas en replay final | 14/14 |
| Soak de integración histórica (texto) | 7.500 s, 806 entradas, 996/1.028 comprobaciones |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros estándares.

## Requisitos de hardware

- El runtime documentado exige CUDA (NVIDIA); no se ha implementado fallback a CPU en esta versión.
- Memoria requerida no indicada; con un backbone de 0,8B en precisión PyTorch estándar se espera que quepa en GPUs consumer recientes, aunque el dato exacto es no disponible.
- Se requiere descargar el base Qwen3.5-0.8B (~1,75 GB) con `Scripts/prepare-base.py` y verificar sus hashes; el repositorio del adaptador ocupa 0,2 GB.
- Stack probado: Python 3.12, torch 2.8.0 con índice cu128.
- Sin soporte documentado para vLLM, llama.cpp, Ollama o TGI; la integración se hace vía `KevClient` y `examples/classify.py`.
- Latencia y throughput no disponibles. El autor advierte de que no debe reiniciarse el worker en cada turno: conviene mantener un `KevClient` vivo.
- El vision tower se carga en la primera petición con imagen explícita.

## Comparativa con modelos similares

No disponibles datos de modelos comparables en la información proporcionada. Las alternativas naturales serían el propio base Qwen/Qwen3.5-0.8B-Base (generativo, sin cabezas de decisión) o jaredpalmer/kev-0.8b (sin adaptadores de conversación/pausa ni ruta visual reconectada), pero no hay cifras públicas de rendimiento para confrontar.

## Limitaciones y advertencias

- El modelo no genera las respuestas habladas, no transcribe audio, no sintetiza voz ni constituye por sí solo una aplicación completa de llamada de voz.
- La ruta visual no ha recibido entrenamiento adicional: la evidencia visual se limita a clasificación entre opciones suministradas y condiciones explícitas; no es comprensión visual general.
- Los conjuntos de evaluación visual se revisaron durante el desarrollo y las pruebas held-out de conversación y el soak conservan fallos conocidos; no deben interpretarse como precisión de producción.
- Se requiere cargar el runtime completo: hay que mantener los tres directorios de checkpoint y `vendor/kev/`; cargar solo el último adaptador con un loader PEFT genérico no reproduce el comportamiento.
- Dependencia estricta de CUDA y de la versión de torch documentada; sin fallback a CPU.
- Idiomas soportados solo inglés y alemán.
- Riesgo de alucinación bajo en decisiones de selección entre opciones, pero las distribuciones calibradas pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Uso comercial permitido por licencia Apache-2.0; conviene revisar también la licencia del base Qwen y los avisos del modelo original de jaredpalmer/kev-0.8b antes de producción.
- Repositorio con código personalizado (`custom-code`), lo que incrementa la superficie de auditoría para despliegues en producción.
- Descargas y likes del repositorio en el momento de la consulta: 0, lo que sugiere validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Grunder/kev-0.8b-conversation-vision
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo base comunitario Kev: https://huggingface.co/jaredpalmer/kev-0.8b
