# DICPlay/RusMind-Zernyshko-2.0-GGUF

## Resumen

RusMind Зёрнышко 2.0 es un modelo de lenguaje compacto de 342 millones de parámetros desarrollado por DICPlay dentro de la familia RusMind, entrenado desde cero sobre texto en ruso. Se distribuye en formato GGUF para su uso con llama.cpp, LM Studio y Ollama, y está pensado para ejecución completamente offline en portátiles e incluso teléfonos móviles gracias a su reducido tamaño (219 MB en cuantización Q4_K_M). El modelo cubre tareas básicas de aritmética, generación de código, salida estructurada en JSON, llamada de herramientas y respuesta conversacional en ruso.

La arquitectura es un transformer decoder con RMSNorm, RoPE, SwiGLU y atención GQA con proporción 16/4, organizado en 26 capas de anchura 1024. Emplea un tokenizador propio de 48 000 tokens entrenado específicamente sobre ruso, y una ventana de contexto de 4096 tokens. El entrenamiento se realizó íntegramente con pesos aleatorios iniciales sobre 4500 millones de tokens (Wikipedia rusa, web en ruso, diálogos, código y problemas), seguido de un ajuste fino orientado a habilidades prácticas.

Su relevancia actual radica en ser una de las pocas iniciativas de modelos "from scratch" en ruso de tamaño muy reducido y con licencia propia restrictiva para uso comercial, lo que lo hace útil para investigación, evaluación de modelos pequeños en lenguas no inglesas y despliegue en entornos con recursos mínimos o sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (RMSNorm, RoPE, SwiGLU, GQA 16/4) |
| Parametros totales | 342.283.264 (26 capas × 1024) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | F16 (688 MB), Q8_0 (367 MB), Q4_K_M (219 MB); pesos originales bf16 (685 MB) |
| Idiomas soportados | ruso (modelo monoidioma) |
| Licencia | RusMind License (DICPlay), licencia propia tipo "other" |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio base DICPlay/RusMind-Zernyshko-2.0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 26 capas con anchura 1024, normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y atención con query grouping (GQA) en proporción 16/4. El tokenizador es propio, con un vocabulario de 48 000 tokens entrenado sobre texto ruso. La implementación en PyTorch (`modeling_rusmind_ai.py`) es original del autor y no reutiliza clases de otros modelos; la versión GGUF usa la disposición estándar de llama.cpp para compatibilidad con las herramientas habituales.

El entrenamiento partió de pesos aleatorios y consumió 4500 millones de tokens procedentes de Wikipedia rusa, web en ruso, diálogos, código y problemas. Posteriormente se aplicó un ajuste fino orientado a habilidades prácticas: cálculo, código, JSON, traducción, llamada de herramientas, cortesía y calibración de la honestidad ("decir que no sabe"). La model card documenta la curva de pérdida desde el paso 50 (pérdida 9,13 frente a ~10,8 de una inicialización aleatoria con vocabulario de 48 000) como evidencia del entrenamiento desde cero. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en ruso con formato ChatML y sin necesidad de system prompt.
- Aritmética básica y problemas verbales sencillos (por ejemplo, suma y cálculo de velocidad).
- Generación de código y salida estructurada en JSON a partir de instrucciones en lenguaje natural.
- Llamada de herramientas / function calling con salida JSON (por ejemplo, `{"tool": "weather", "args": {"city": "..."}}`).
- Respuestas de conocimiento factual básico sobre temas comunes (por ejemplo, el escudo de Rusia).
- Calibración explícita para admitir desconocimiento ("no sé") en lugar de inventar.
- Capacidad multilingüe: no disponible (modelo monoidioma en ruso).
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional offline en ruso: el modelo puede mantener diálogos multi-turno breves (3-5 réplicas recomendadas) en un portátil o teléfono sin conexión, gracias a su tamaño de 219 MB en Q4_K_M y su ventana de 4096 tokens.
- Extracción de datos estructurados: convertir texto libre en ruso (por ejemplo, descripciones de productos con precios) en JSON con campos definidos, útil para pipelines de ingesta y normalización de datos.
- Automatización de tareas aritméticas simples: cálculo de totales, medias o conversiones en asistentes de finanzas personales o herramientas educativas donde no se requiere precisión de nivel profesional.
- Enrutamiento de intenciones con function calling: generar llamadas JSON a herramientas (clima, búsqueda, calendario) en asistentes de voz o chatbots de bajo consumo.
- Evaluación e investigación de modelos pequeños en ruso: servir como referencia "from scratch" para estudiar el comportamiento de modelos de 300M parámetros en una lengua no inglesa, con pesos y tokenizador propios.
- Despliegue en dispositivos con recursos mínimos: aplicaciones móviles (PocketPal, LM Studio) o entornos embebidos donde no cabe un modelo mayor, usando Q4_K_M o Q8_0.
- Prototipado educativo: demostrar el ciclo completo de entrenamiento desde cero (tokenizador, arquitectura, ajuste fino) en un modelo que cabe en un portátil.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Prueba interna práctica (120 preguntas) | 74 puntos | Frente a 53,5 de la misma modelo antes del ajuste fino |
| MERA 2.0 (puntuación global) | 0,054 | Mejor resultado de la línea Зёрнышко según el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la model card del autor y no son comparables directamente con evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones (219 MB en Q4_K_M, 367 MB en Q8_0, 688 MB en F16), más overhead del runtime.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1050, RTX 3050, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU consumer y en dispositivos móviles (teléfonos, tablets) mediante aplicaciones como PocketPal.
- Opciones de despliegue: llama.cpp (`llama-cli -hf DICPlay/RusMind-Zernyshko-2.0-GGUF -cnv`), LM Studio (búsqueda "RusMind Zernyshko"), Ollama (`ollama run hf.co/DICPlay/RusMind-Zernyshko-2.0-GGUF`), y Transformers con los safetensors del repositorio base.
- Latencia y throughput: no disponible en la información proporcionada; por el tamaño del modelo se espera alta velocidad en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Зёрнышко 2.0 | 342 M | 4096 | Ruso | RusMind License (uso comercial solo con contrato) | GGUF y safetensors en Hugging Face |
| RusMind Зёрнышко 2.0.1 | no disponible | no disponible | Ruso | RusMind License | Hugging Face (versión posterior de la misma línea) |
| RusMind Малыш 4.7 | no disponible | no disponible | Ruso | RusMind License | Hugging Face (modelo mayor de la línea) |
| Alternativas de 300M-500M en ruso | no disponible | no disponible | Ruso | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con modelos de otras familias en la información proporcionada. La comparación con los modelos de la propia línea RusMind se limita a los enlaces de la model card, sin cifras de rendimiento cruzadas.

## Limitaciones y advertencias

- Modelo monoidioma: solo responde con fiabilidad en ruso; escribir en otro idioma degrada la calidad.
- Tamaño muy reducido (342 M): capacidad limitada para razonamiento complejo, matemáticas avanzadas, código extenso o conocimiento factual profundo; el propio autor limita la generación a 400 tokens.
- Riesgo de alucinación: aunque se ha ajustado para admitir desconocimiento, en preguntas factuales fuera de su distribución puede inventar respuestas.
- Contexto corto (4096 tokens) y recomendación de usar solo 3-5 réplicas recientes en diálogos largos.
- Licencia restrictiva: uso comercial, reventa, distribución de versiones modificadas e integración en productos requieren contrato escrito con DICPlay; la licencia no es open source en sentido estricto.
- Sin system prompt: la model card indica que no es necesario y que el modelo fue entrenado sin él, lo que limita el control por instrucciones de sistema.
- Sin datos publicados de sesgos, evaluaciones de seguridad ni benchmarks estándar; la validación en producción es responsabilidad del integrador.
- La puntuación MERA 2.0 de 0,054 es muy baja en términos absolutos y debe interpretarse solo dentro de la línea Зёрнышко.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0-GGUF
- Repositorio base con safetensors: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0
- Versión 2.0.1 de la línea: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Малыш 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Моментум: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Вспышка: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Сокол 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Знание: https://huggingface.co/DICPlay/RusMind-Znanie
- Registro de entrenamiento: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0/blob/main/training/train_300m.log
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
