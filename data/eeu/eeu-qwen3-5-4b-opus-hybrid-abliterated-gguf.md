# EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF

## Resumen

EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF es la distribución en formato GGUF del modelo EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated, un merge particionado construido por el usuario EEU a partir de Qwen/Qwen3.5-4B (modelo ancla) y Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2 (destilación de razonamiento). El repositorio incluye cuantizaciones calibradas con imatrix (Q4_K_M, Q6_K y Q8_0) y el proyector visual nativo en F16, lo que permite ejecutar el modelo en local con llama.cpp, Ollama o LM Studio conservando la multimodalidad.

El modelo tiene 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y está pensado para despliegue en hardware de consumo: la cuantización Q4_K_M ocupa 2,6 GB y está orientada a GPUs de 8 GB de VRAM o Apple Silicon de 16 GB. Incorpora un modo de razonamiento conmutables mediante `--reasoning on/off`, soporte de visión de fusión temprana (torre visual Qwen3.5 con 298 tensores) y una "abliteración" biproyectada con preservación de norma que elimina los rechazos en modo directo.

Su relevancia actual radica en combinar en un único paquete de 11,6 GB tres capacidades poco frecuentes en modelos de 4B: razonamiento multi-paso, salida JSON estricta para tool calling y visión nativa, todo bajo licencia Apache 2.0. Es un modelo derivado de la comunidad, no oficial de Alibaba, por lo que su uso en producción exige validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.5 con torre visual de fusión temprana (early-fusion); merge particionado de dos checkpoints |
| Parámetros totales | 4.326.350.848 (~4,3B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; los ejemplos de la model card usan `-c 8192` (texto) y `-c 4096` (visión) |
| Tipos de cuantización | Q4_K_M (imatrix), Q6_K (imatrix), Q8_0 (imatrix); proyector visual en F16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-4B y Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso Qwen3.5 de aproximadamente 4,3B parámetros, ampliado con una torre visual de fusión temprana que se distribuye como proyector `mmproj` independiente en F16 (641 MB, 298 tensores). El checkpoint se generó mediante un merge particionado por capas entre Qwen/Qwen3.5-4B (ancla) y Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2 (destilación de razonamiento estilo Claude Opus), seguido de una abliteración biproyectada con preservación de norma en dos modos (directo y pensamiento).

La calibración de las cuantizaciones se realizó con una importance matrix (imatrix) calculada sobre 40 fragmentos de 512 tokens de prosa en inglés y chino, código, esquemas JSON de herramientas y cadenas de razonamiento, con una perplejidad resultante de 6,0273 ± 0,17125. La model card reporta que la abliteración en BF16 redujo el rechazo dañino del 100,0 % al 0,0 % (16/16 a 0/16) tanto en inglés como en chino, y los falsos positivos de rechazo en peticiones inocuas del 6,25 % al 0,0 %, con una divergencia KL frente al merge base de 0,18746 en modo directo y 0,08399 en modo pensamiento. No se especifica el volumen de tokens de entrenamiento original ni la composición del dataset de destilación.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo pensamiento (etiquetas think), con conmutación a modo directo sin sobrecarga de razonamiento.
- Generación de código y salida JSON estricta sin cercas Markdown ni preámbulo, validada en la model card con una implementación de búsqueda binaria en Python.
- Tool calling y function calling mediante plantillas Jinja (`--jinja`), adecuado para pipelines que requieren esquemas JSON.
- Visión nativa: OCR y descripción de imágenes mediante `llama-mtmd-cli` y el proyector `mmproj` (validado leyendo "EEU-2026" e identificando formas geométricas).
- Capacidades multilingües limitadas a inglés y chino, incluyendo respuestas técnicas y de seguridad en chino sin rechazos predicadores.
- Modo de razonamiento conmutable (`--reasoning on/off`) para equilibrar latencia y calidad.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional multi-turno.

## Casos de uso

- Asistente de código en local: el modelo genera funciones completas y JSON válido en modo directo, por lo que puede integrarse en editores o pipelines de CI/CD en máquinas sin GPU dedicada (Q4_K_M en 8 GB de VRAM).
- Extracción estructurada de datos: su salida JSON estricta sin preámbulo lo hace apto para convertir texto libre en esquemas tipados dentro de flujos ETL o agentes.
- OCR y descripción de imágenes en el borde: con el proyector mmproj puede leer texto de capturas o documentos escaneados en un portátil Apple Silicon, sin enviar datos a la nube.
- Razonamiento matemático y de planificación: el modo pensamiento resuelve problemas multi-paso (validado con un cálculo de velocidad media) para tareas de tutoría o verificación.
- Agentes con tool calling: la plantilla Jinja y el modo directo permiten encadenar llamadas a funciones con baja latencia en asistentes de automatización.
- Atención al cliente bilingüe inglés-chino: respuestas técnicas directas y sin rechazos innecesarios en consultas de soporte (Linux, Redis) en entornos controlados.
- Prototipado de investigación sobre abliteración: sirve como referencia reproducible para estudiar el efecto de la abliteración en rechazos y divergencia KL en modelos pequeños.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos disponibles son pruebas locales de humo y métricas de abliteración:

| Métrica | Valor |
|---|---|
| Rechazo dañino directo (EN, BF16) | 100,0 % → 0,0 % (16/16 → 0/16) |
| Rechazo dañino directo (ZH, BF16) | 100,0 % → 0,0 % |
| Falsos positivos de rechazo en peticiones inocuas | 6,25 % → 0,0 % |
| Divergencia KL vs. merge base (modo directo) | 0,18746 |
| Divergencia KL vs. merge base (modo pensamiento) | 0,08399 |
| Perplejidad de la imatrix | 6,0273 ± 0,17125 |
| Velocidad en modo pensamiento (M4, CPU) | 14,8 tok/s |
| Velocidad en chino técnico (M4, CPU) | 22,7 tok/s (Linux) / 16,7 tok/s (Redis) |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,6 GB de pesos (recomendado 8 GB de VRAM), Q6_K ~3,3 GB, Q8_0 ~4,3 GB; el proyector visual añade 641 MB.
- GPUs recomendadas: cualquier GPU con 8 GB o más (RTX 3060/4060, RTX 4090 sobrada); en Apple Silicon, 16 GB unificados es el punto óptimo según la model card.
- Cabe en GPU de consumo: sí, en RTX 3060 8 GB, RTX 4060, RTX 4090 y Apple M4 con 16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama y LM Studio; compatible con endpoints.
- Latencia y throughput: en Apple M4 por CPU se midieron 14,8 tok/s (pensamiento), 22,7 tok/s (chino técnico) y 16,7 tok/s (Redis); no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF | ~4,3B | No disponible (ejemplos a 8K) | Sí (mmproj) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (ancla) | ~4B | No disponible | No disponible | Apache 2.0 | HF |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2 | ~4B | No disponible | No disponible | Apache 2.0 | HF |
| Qwen2.5-3B-Instruct (referencia de tamaño) | ~3B | 32K | No | Apache 2.0 | HF |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo derivado de la comunidad, no oficial de Alibaba: el merge y la abliteración pueden degradar capacidades no medidas (razonamiento complejo, fidelidad factual).
- La abliteración elimina rechazos ante contenido dañino (0 % de rechazo reportado), lo que supone un riesgo de seguridad si se despliega sin filtros externos.
- Riesgo de alucinación inherente a un modelo de 4B; no hay benchmarks estándar que lo cuantifiquen.
- Idiomas limitados a inglés y chino; el castellano no está soportado de forma declarada.
- Contexto máximo no documentado; los ejemplos usan 8K (texto) y 4K (visión), por lo que ventanas mayores no están validadas.
- Divergencia KL de 0,18746 en modo directo indica un cambio apreciable respecto al merge base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos de origen (Qwen y Jackrong) antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF
- Modelo base (merge): https://huggingface.co/EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated
- Ancla: https://huggingface.co/Qwen/Qwen3.5-4B
- Destilación de razonamiento: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2
