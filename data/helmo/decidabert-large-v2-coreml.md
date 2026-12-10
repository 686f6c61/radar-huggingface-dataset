# helmo/DecidaBERT-large-v2-coreml

## Resumen

DecidaBERT-large-v2-coreml es la conversión a Core ML de DecidaBERT-large-v2, un modelo de clasificación de texto desarrollado por el usuario helmo que implementa un denominado "modelo de decisión" o "system-one": en lugar de generar texto libre, recibe un estado (un texto de contexto) y un conjunto de preguntas tipadas (sí/no, elección entre opciones y puntuación) y devuelve, en un único forward pass, una distribución de probabilidad y una confianza calibrada para cada pregunta. El modelo base está construido sobre una arquitectura ModernBERT, un encoder transformer con capas de atención completa y capas de ventana deslizante.

Esta versión Core ML está pensada para ejecución completamente local en iPhone, iPad y Mac, sin enviar datos fuera del dispositivo. El paquete contiene un único ML Program multifunción en float16 con cinco funciones de longitud fija (512, 1024, 2048, 4096 y 8192 tokens), compartiendo un único juego de pesos de 810 MB. Requiere iOS 18 o macOS 15 o superior y está disponible bajo licencia Apache-2.0.

Su relevancia radica en el enfoque: sustituye la generación autoregresiva por clasificación tipada calibrada, lo que permite latencias de decenas de milisegundos en hardware de consumo y despliegue on-device con garantías de privacidad. El modelo tiene 19 descargas y ningún "like" en Hugging Face, lo que indica un proyecto de nicho y reciente (creado en noviembre de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención completa y ventana deslizante ±64), con tres cabezas de clasificación (sí/no, elección, puntuación) |
| Parámetros totales | no disponible (pesos float16 de 810 MB para todas las longitudes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8192 tokens (funciones fijas de 512, 1024, 2048, 4096 y 8192) |
| Tipos de cuantización | float16 (publicado); float8 probado internamente (405 MB) y descartado por pérdida de precisión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ML Program de Core ML (`.mlpackage`), float16; incluye `tokenizer.json`, `decida.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT con tres cabezas de clasificación que se evalúan en las posiciones marcadas con `[MASK]` del layout de entrada. La conversión a Core ML reutiliza el encoder y las cabezas sin cambios, plegando las tres cabezas en el modelo. Las capas de atención completa usan `scaled_dot_product_attention` nativo de Core ML con máscara de padding de claves; las capas de ventana deslizante (ventana ±64) atienden por bloques de 128 tokens, donde cada bloque ve el bloque anterior, el propio y el siguiente, lo que es exacto y evita una máscara de banda L × L.

El dataset de entrenamiento es `LocalLLaMA/typed-decisions`, orientado a decisiones tipadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal es el paradigma de "decisión tipada": en un solo forward pass se obtienen distribuciones de probabilidad y confianza calibrada para múltiples preguntas, con temperaturas de calibración definidas en `decida.json` (longitud máxima 8192, `head_max_tokens` 256, `option_max_tokens` 96). La conversión se realizó con PyTorch 2.7.0, transformers 5.24 y coremltools 9.0.

## Capacidades

- Clasificación de texto con preguntas tipadas: sí/no, elección entre opciones y puntuación (score).
- Salida de distribuciones de probabilidad y confianza calibrada por pregunta en un único forward pass.
- Procesamiento de contextos largos de hasta 8192 tokens con funciones de longitud fija.
- Ejecución completamente on-device en iPhone, iPad y Mac, sin envío de datos a servidores.
- Multitud de preguntas por estado: el modelo evalúa todas las preguntas del layout en una sola pasada.
- No genera texto libre; no se documentan capacidades de tool calling, agentes, visión ni audio.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Moderación y triaje de contenido on-device: clasificar textos de usuario con preguntas sí/no calibradas (por ejemplo, "¿es tóxico?", "¿requiere revisión humana?") sin salir del dispositivo, aprovechando la latencia de 25 ms a 512 tokens en M3 Ultra.
- Asistentes de decisión en aplicaciones móviles: responder preguntas de elección y puntuación sobre el estado de una conversación o formulario, con confianza calibrada para decidir cuándo escalar a un humano.
- Análisis de logs de incidentes: el modelo procesa logs de hasta 7684 tokens con respuestas idénticas a PyTorch, adecuado para clasificar incidentes y priorizar alertas en herramientas de operaciones.
- Enrutamiento de tickets de soporte: usar preguntas de elección para asignar categoría y preguntas de puntuación para estimar urgencia, con una sola pasada por ticket y sin coste de API.
- Extracción de señales en pipelines de datos: clasificar grandes volúmenes de documentos con preguntas tipadas y umbrales de confianza calibrada, ejecutando en Mac con Core ML a 392 ms por petición de 8192 tokens.
- Aplicaciones de privacidad estricta: cualquier escenario regulado (salud, finanzas, menores) donde no se permite enviar texto a la nube, al ejecutarse íntegramente en el dispositivo con iOS 18 o macOS 15.
- Evaluación de calidad de respuestas en asistentes: puntuar respuestas generadas por otros modelos con la cabeza de score, como filtro previo a la entrega al usuario.

## Benchmarks y rendimiento

Resultados del split `test` de Typed Decisions (400 casos, 2000 preguntas), cada caso a la menor longitud que le encaja, en Apple M3 Ultra con CPU + GPU:

| Métrica | PyTorch (float32) | Core ML (float16) |
|---|---|---|
| Precisión frente a etiqueta gold | 0.7880 | 0.7885 |
| Respuesta top idéntica a PyTorch | — | 1997 / 2000 (99,85 %) |
| Mayor diferencia de probabilidad | — | 0.0025 |

En iPhone 17 Pro Max (iOS 27.2, CPU + GPU, app Decida): precisión 0.788 (elección 0.748, puntuación 0.759, sí/no 0.867), respuesta top idéntica a PyTorch en 1998 / 2000 (99,90 %), mayor diferencia de probabilidad 0.0027. En entradas largas (hasta 7684 tokens): 52 de 52 respuestas idénticas a PyTorch, mayor diferencia 0.0011.

Rendimiento y memoria en M3 Ultra (CPU + GPU):

| Longitud | Tiempo por petición | Memoria pico |
|---|---|---|
| 512 | 25 ms | 0.69 GB |
| 1024 | 43 ms | 0.81 GB |
| 2048 | 83 ms | 1.17 GB |
| 4096 | 169 ms | 1.73 GB |
| 8192 | 392 ms | 2.84 GB |

Rendimiento y memoria en iPhone 17 Pro Max (CPU + GPU, mediana de 5 pasadas):

| Longitud | Tiempo por petición | Primer uso | Memoria tras uso |
|---|---|---|---|
| 512 | 62 ms | 1.9 s | 0.14 GB |
| 1024 | 133 ms | 1.9 s | 0.26 GB |
| 2048 | 282 ms | 2.2 s | 0.26 GB |
| 4096 | 629 ms | 2.2 s | 0.39 GB |
| 8192 | 1532 ms | 3.2 s | 0.66 GB |

## Requisitos de hardware

- VRAM/memoria: 810 MB de pesos float16; memoria pico de 0.69 GB a 512 tokens y 2.84 GB a 8192 tokens en M3 Ultra; en iPhone 17 Pro Max, huella de la app de 0.14 GB a 0.66 GB según longitud.
- GPU recomendadas: Apple M3 Ultra (referencia de rendimiento); cualquier iPhone o iPad compatible con iOS 18 o superior y Mac con macOS 15 o superior.
- No cabe en GPU de consumo NVIDIA: el paquete es exclusivamente Core ML y no se distribuyen pesos en safetensors ni GGUF para ese ecosistema.
- Despliegue: Core ML con compute units `.cpuAndGPU` obligatorio; `.cpuAndNeuralEngine` falla al cargar todas las funciones y `.all` falla en `len_4096` y `len_8192`. El Neural Engine resulta además más lento (69 ms a 512 tokens frente a 25 ms en GPU en el mismo Mac).
- Latencia: 25 ms (512 tokens) a 392 ms (8192 tokens) por petición en M3 Ultra; 62 ms a 1532 ms en iPhone 17 Pro Max.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Precisión (Typed Decisions test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DecidaBERT-large-v2-coreml | Encoder ModernBERT + cabezas tipadas, Core ML float16 | 8192 | 0.7885 (Core ML) | Apache-2.0 | Hugging Face, on-device Apple |
| DecidaBERT-large-v2 (base) | Encoder ModernBERT + cabezas tipadas, PyTorch float32 | 8192 | 0.7880 | Apache-2.0 | Hugging Face |
| Modelos de clasificación BERT estándar | Encoder + cabeza única | típicamente 512 | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de decisión tipada en la información proporcionada; la comparativa se limita al modelo base y a la categoría genérica de clasificadores BERT.

## Limitaciones y advertencias

- No genera texto: solo produce distribuciones de probabilidad sobre preguntas predefinidas; no sirve para tareas generativas.
- Precisión global de 0.788 en el split de test; la cabeza de elección baja a 0.748, lo que limita su uso en decisiones de alta exigencia sin revisión humana.
- La cuantización a 8 bits (405 MB) se descartó por dar solo 99,40 % de respuestas top idénticas y una diferencia máxima de 0.023, por lo que no está publicada.
- Restricción de plataforma: requiere iOS 18 o macOS 15 o superior y compute units `.cpuAndGPU`; el Neural Engine no es compatible con el paquete multifunción.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de calibración incorrecta fuera de la distribución de entrenamiento; las confianzas deben validarse en el dominio de despliegue.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento pueden tener condiciones adicionales no detalladas.
- Proyecto de nicho con 19 descargas y 0 "like"; sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helmo/DecidaBERT-large-v2-coreml
- Modelo base: https://huggingface.co/helmo/DecidaBERT-large-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
