# conanWinner/vku-schedule-vit5-base

## Resumen

VKU Schedule – ViT5-base es un modelo de generación texto-a-texto especializado en convertir peticiones de horario académico escritas en vietnamita por estudiantes de la Universidad de Danang (VKU) en objetos JSON estructurados que alimentan un motor de planificación automática. Lo desarrolla el usuario independiente conanWinner como un fine-tune completo del modelo base VietAI/vit5-base, un encoder-decoder T5 adaptado al vietnamita con 225,95 millones de parámetros.

El modelo resuelve un problema muy concreto de ingeniería de producto: transformar lenguaje natural ambiguo ("quiero clases por la mañana, no los sábados") en un contrato de restricciones legible por máquina (versión 2.0 del esquema JSON del proyecto), con campos como `prefer`, `avoid`, `limit`, `relation`, `scope` y `unsupported`. No es un modelo conversacional ni generalista: es un componente de extracción de información con salida determinista y validable contra esquema.

Su relevancia práctica reside en que demuestra que un modelo de 226 millones de parámetros, entrenado con datos sintéticos y ajustado en fp32 durante 5 épocas, puede resolver una tarea de estructuración semántica de dominio estrecho con una latencia de 1,4 segundos en una GPU de consumo (GTX 1650). El autor publica además otros cuatro modelos comparables (Qwen3-0.6B, Qwen2.5-0.5B, Qwen2.5-1.5B y Qwen3.5-0.8B) entrenados con el mismo corpus y receta, lo que permite evaluar la tarea como un benchmark de destilación de conocimiento estructurado en modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), fine-tune completo de VietAI/vit5-base |
| Parámetros totales | 225.952.512 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el modelo base ViT5-base emplea posiciones relativas T5 y el autor limita la generación a 800 tokens nuevos |
| Tipos de cuantización | no disponible en la información proporcionada; al ser safetensors fp32/fp16 es convertible a GGUF y cuantizaciones de llama.cpp, pero no se documenta |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | text-generation (la model card indica text2text-generation) |
| Tamaño del repositorio | 1,8 GB |
| Fecha de creación | 2026-11-29 |
| Descargas | 418 |

## Arquitectura y entrenamiento

El modelo parte de VietAI/vit5-base, un T5-base adaptado al vietnamita con vocabulario específico y entrenamiento previo sobre corpus vietnamitas. Sobre esa base se aplica un fine-tune completo (no LoRA ni adaptadores) con tasa de aprendizaje 0,0002, 5 épocas y precisión fp32. La tarea es de secuencia a secuencia: la entrada es la frase original del estudiante, sin prompt ni plantilla, y la salida es un JSON v2.0. La decodificación recomendada es beam search con 4 haces, valor elegido sobre el conjunto de validación, y un límite de 800 tokens nuevos.

El corpus de entrenamiento es sintético: cubre 38 tipos de restricciones generadas por script en lenguaje natural, complementadas con reescrituras producidas por un LLM. La versión `main` (ronda R4) añade frases reescritas por LLM, teencode, abreviaturas de asignaturas y nombres sin diacríticos. El conjunto de test gold (50 frases escritas a mano y anotadas con cuidado) no se usó para generar datos de entrenamiento. No se documenta el número total de tokens de entrenamiento ni la composición exacta del dataset, que no es público. No hay evidencia de RLHF ni DPO; el ajuste es supervisado puro sobre pares entrada-JSON.

Una decisión de diseño destacable es la normalización de entidades: a partir de la ronda R4, los nombres de asignaturas y profesores se copian literalmente tal como los escribe el estudiante ("Triết", "thầy Trương", "Le Viet Truong"), y la resolución a nombres canónicos del catálogo se delega a la aplicación consumidora. Esto separa la extracción lingüística de la normalización de datos maestros y reduce el espacio de salida del modelo.

## Capacidades

- Conversión de frases en vietnamita a JSON v2.0 con restricciones de horario académico.
- Extracción de preferencias y aversiones sobre sesión (mañana/tarde), día, profesor, zona y hora, con niveles `must` y `high`.
- Extracción de límites cuantitativos: número de días, asignaturas por día, periodos consecutivos.
- Extracción de relaciones de orden entre asignaturas (`before`) y de ámbitos (`scope`) que restringen una restricción a un día o asignatura concreta.
- Gestión explícita de contenido no representable: las ideas fuera del esquema se copian literalmente en el campo `unsupported`.
- Robustez ante teencode, abreviaturas de asignaturas y nombres sin diacríticos (mejora introducida en R4).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito. No es multilingüe fuera del vietnamita.

## Casos de uso

- **Planificador de matrículas universitarias**: el modelo actúa como primer eslabón de un pipeline que recibe la petición del estudiante en lenguaje natural y entrega el JSON de restricciones al solver de horarios. Su ventana de salida de 800 tokens cubre con holgura los JSON de 38 tipos de restricción documentados.
- **Formulario conversacional con validación de esquema**: en lugar de obligar al estudiante a rellenar campos, la aplicación acepta texto libre y valida la salida con JSON Schema; si el JSON falla, se pide reformulación. El autor recomienda explícitamente este patrón de validación y plan de contingencia.
- **Preprocesado por lotes de solicitudes históricas**: con 418 descargas y un throughput no documentado, el modelo puede procesar miles de peticiones registradas en texto para reconstruir restricciones y analizar patrones de demanda de asignaturas y franjas horarias.
- **Asistente de autoservicio en mostrador o chat de la universidad**: con 1,4 s de latencia en una GTX 1650, encaja en un servicio interactivo de bajo coste donde el estudiante describe su disponibilidad y el sistema devuelve una propuesta de horario.
- **Generación de datos de entrenamiento para otros modelos**: al ser un modelo pequeño y determinista, puede usarse como etiquetador de frases sintéticas para ampliar corpus de extracción de restricciones en otros dominios administrativos (becas, aulas, exámenes) con el mismo esquema.
- **Prueba de concepto de estructuración semántica en dominio estrecho**: sirve como referencia para equipos que quieran evaluar si un T5-base ajustado supera a LLMs de 0,5–1,5 mil millones de parámetros en una tarea de extracción cerrada; el autor publica los cuatro modelos comparables con la misma receta.
- **Integración en sistemas de gestión académica legacy**: el JSON de salida es un contrato estable y versionado, lo que permite conectar el modelo con planificadores existentes sin reescribir su lógica interna.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (ronda R4). La métrica "exacto" exige que todo el JSON coincida; los datos gold pasan por un postprocesado que corta tras el primer JSON y normaliza valores.

| Conjunto | Métrica | Resultado |
|---|---|---|
| Gold dev (30 frases) | Exacto | 90 % |
| Gold test (50 frases) | Exacto | 64 % (IC 95 %: 50–76 %) |
| Gold test, frases largas | Exacto | 10 de 19 |
| Gold test | Atom F1 | 0,925 |
| Test sintético (2.867 frases) | Set-exact | 0,935 |
| Conjunto propio teencode/abreviaturas (40 frases) | Exacto, frase original | 80 % |
| Conjunto propio teencode/abreviaturas (40 frases) | Exacto, tras normalizar teencode | 85 % |
| Latencia (GTX 1650, medida en R2) | Por petición | 1,4 s |

Advertencias del propio autor: el conjunto de 50 frases es pequeño y el intervalo de confianza es amplio; el conjunto de teencode es reducido y parte de sus errores se revisaron antes de construir los datos de R4, por lo que las cifras del 80 % y 85 % son optimistas. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- **VRAM estimada**: con 225,95 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,9 GB de pesos más activaciones y caché; en fp16 baja a unos 0,45 GB. Cabe holgadamente en cualquier GPU de consumo con 4 GB o más.
- **GPU recomendadas**: el autor midió 1,4 s por petición en una GTX 1650. Una RTX 3060, RTX 4060 o superior reduce la latencia de forma notable; para servicio concurrente, una T4 o L4 son suficientes. No requiere A100 ni H100.
- **Consumer GPU**: sí, cabe en GTX 1650, RTX 2060, RTX 3050 y cualquier modelo superior. También es viable en CPU, aunque la latencia aumenta.
- **Opciones de despliegue**: transformers con `AutoModelForSeq2SeqLM` y `generate(num_beams=4, max_new_tokens=800)` es la vía documentada. Al ser un T5 estándar, es compatible con TGI, vLLM (soporte de encoder-decoder limitado, verificar versión), Optimum y exportación a ONNX. La conversión a GGUF para llama.cpp es posible pero no está documentada ni validada por el autor.
- **Latencia y throughput**: 1,4 s por petición en GTX 1650 con beam 4; no se publican cifras de throughput por lote ni de latencia en otras GPU.

## Comparativa con modelos similares

El autor publica cuatro modelos entrenados con el mismo corpus y receta, lo que constituye la comparativa más directa. No se dispone de resultados por modelo en la información proporcionada, solo la lista de repositorios.

| Modelo | Parámetros | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| VKU Schedule ViT5-base (este) | 225,95 M | T5 encoder-decoder | MIT | Hugging Face |
| VKU Schedule Qwen3-0.6B | ~0,6 B | Decoder-only | no disponible en la información | Hugging Face |
| VKU Schedule Qwen2.5-0.5B | ~0,5 B | Decoder-only | no disponible en la información | Hugging Face |
| VKU Schedule Qwen2.5-1.5B | ~1,5 B | Decoder-only | no disponible en la información | Hugging Face |
| VKU Schedule Qwen3.5-0.8B | ~0,8 B | Decoder-only | no disponible en la información | Hugging Face |

Frente a los modelos Qwen, la ventaja de ViT5-base es su menor tamaño (unas 2 a 6 veces menos parámetros) y su naturaleza encoder-decoder, adecuada para mapear una frase a una estructura sin generación autoregresiva larga. La desventaja es que no aprovecha conocimiento general previo tan amplio como los modelos Qwen y depende por completo del corpus sintético de dominio. No se han publicado comparaciones de rendimiento entre los cinco modelos en la información disponible.

## Limitaciones y advertencias

- **Dominio cerrado**: solo cubre el contexto de horarios de VKU (asignaturas, zonas, sesiones, periodos). Frases fuera de ese ámbito pueden producir JSON incorrecto sin señal de error.
- **Errores conocidos**: el fallo más frecuente es omitir restricciones por asignatura en frases largas y delimitar mal el campo `unsupported`.
- **Riesgo de JSON inválido**: el autor advierte de que, aunque es raro, la salida puede no ser JSON parseable; es obligatorio validar con esquema y definir un plan de contingencia.
- **Sesgo de datos sintéticos**: el entrenamiento usa frases generadas por script y reescritas por LLM, no un corpus real de estudiantes; el vocabulario y las construcciones pueden no reflejar la variedad real del lenguaje.
- **Evaluación limitada**: el conjunto gold de test tiene 50 frases, con un intervalo de confianza del 50–76 % en exactitud; las cifras de teencode son optimistas según el propio autor.
- **Monolingüe**: solo vietnamita; no hay soporte para otros idiomas ni para mezcla de idiomas.
- **Licencia**: MIT permite uso comercial sin restricciones, pero el modelo base VietAI/vit5-base debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- **Sin garantías de mantenimiento**: proyecto individual con 0 likes y 418 descargas; no hay evidencia de soporte continuado ni de versiones posteriores a R4.
- **Pipeline declarado inconsistente**: la plataforma indica `text-generation` mientras la model card y los tags indican `text2text-generation`; conviene usar la clase `AutoModelForSeq2SeqLM` y no asumir un modelo causal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-vit5-base
- Modelo base: https://huggingface.co/VietAI/vit5-base
- Versión anterior (tag r2): https://huggingface.co/conanWinner/vku-schedule-vit5-base/tree/r2
- Modelo comparable Qwen3-0.6B: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Modelo comparable Qwen2.5-0.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Modelo comparable Qwen2.5-1.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Modelo comparable Qwen3.5-0.8B: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
