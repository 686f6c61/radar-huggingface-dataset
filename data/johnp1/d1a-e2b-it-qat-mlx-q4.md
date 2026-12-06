# JohnP1/d1a-e2b-it-qat-mlx-q4

## Resumen

D1A-E2B-it QAT MLX 4-bit es un modelo de decisión experimental desarrollado por JohnP1, construido sobre el tronco de Gemma 4 E2B-it QAT de Google. Su propósito no es generar texto libre, sino responder preguntas cerradas sobre un documento: cada cuestión es de tipo sí/no, elección múltiple o puntuación, y el modelo devuelve una probabilidad calibrada para cada opción en un único forward pass, sin texto generado. Esto garantiza que toda respuesta sea una opción válida, algo útil en sistemas donde la alucinación de formato es inaceptable.

Técnicamente es un adaptador LoRA (rango 16, 97 MB) sin fusionar sobre el tronco Gemma 4 E2B-it cuantizado a int4 con QAT, más una cabeza de puntero y una temperatura de calibración de 1.91. El conjunto ocupa 2.7 GB para el tronco y 1.0 GB adicionales de codificadores multimodales, pensado para ejecutarse en Apple Silicon mediante MLX. La versión v0.7 se afinó sobre actos de diálogo e intenciones en inglés y japonés, con mejoras medidas de +15.9 puntos en decisiones de acto de diálogo respecto a v0.6.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos: un "modelo del sistema uno" que clasifica y calibra en lugar de redactar, con licencia Apache 2.0 y despliegue en hardware de consumo. Su alcance es deliberadamente estrecho y experimental, orientado a investigación sobre calibración y decisiones estructuradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B-it) con adaptador LoRA y cabeza de puntero para clasificación |
| Parámetros totales | 4.628.569.379 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 QAT en el tronco (276 capas lineales int4), embeddings 4-bit en grupos de 64; adaptador LoRA en precisión superior |
| Idiomas soportados | inglés, japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), adaptador LoRA separado, cabeza en `head.safetensors` |

## Arquitectura y entrenamiento

El modelo parte del tronco Gemma 4 E2B-it QAT (revisión `971342c0`), cuyas 276 capas lineales int4 se almacenan bit a bit como MLX 4-bit, conservando las mismas palabras empaquetadas y escalas con error de desquantización 0.0. Sobre ese tronco se entrena un adaptador LoRA de rango 16 que no se fusiona, de modo que al desactivarlo el modelo equivale a Gemma 4 E2B-it QAT y puede mantener conversación. Se añade una cabeza de puntero que produce probabilidades por opción en un solo paso, sin decodificación autoregresiva.

El ajuste de v0.7 se realizó sobre actos de diálogo e intenciones en inglés y japonés, con evaluación en 498 preguntas retenidas escritas por un autor distinto al de las preguntas de entrenamiento y en diez dominios no vistos (videollamada, biblioteca, jardinería, guía de museo). La temperatura de calibración (1.91) se ajustó sobre 3.178 filas de los conjuntos de calibración de decision-v7 y del conjunto de desarrollo de etiquetado de PR, con error de calibración esperado de 0.084 a 0.030 fuera de pliegue. Existe además una temperatura de enrutamiento de 1.59 para peticiones con `"use_case": "routing"`. Los datos de intención provienen del dataset AmazonScience/massive.

## Capacidades

- Clasificación de decisiones: responde preguntas de sí/no, elección múltiple y puntuación devolviendo probabilidades calibradas por opción, sin generar texto.
- Actos de diálogo: distingue acuerdo, desacuerdo, aclaración, agradecimiento, petición o corrección en inglés y japonés.
- Clasificación de intenciones: 60 intenciones sobre MASSIVE 1.1, con opción "ninguna de estas".
- Chat en formato OpenAI (`/v1/chat/completions`) con streaming, usando el tronco Gemma subyacente.
- Procesamiento multimodal: fotos, clips de voz y vídeo mediante el endpoint `/v1/systemone/media`, con 1.0 GB de codificadores.
- Enrutamiento de peticiones mediante `"use_case": "routing"` con temperatura específica.
- Etiquetado de pull requests y clasificación de tipos de datos (typesafe).
- Capacidad multilingüe limitada a inglés y japonés.
- Ejecución en dispositivo (on-device) sobre Apple Silicon con MLX.

## Casos de uso

- Triaje de atención al cliente: dado un mensaje y una lista de intenciones, el modelo devuelve la probabilidad de cada una en un solo paso, lo que permite enrutar tickets sin riesgo de respuestas fuera de catálogo.
- Detección de acuerdo en conversaciones: en un asistente multi-turno, decidir si el usuario ha aceptado, ha puesto una objeción o ha hecho una contrapregunta, usando las probabilidades calibradas para fijar umbrales de escalado.
- Etiquetado automático de pull requests: clasificar PRs por tipo y urgencia con la cabeza de puntero, integrándolo en un pipeline de CI/CD que asigne revisores.
- Análisis de notas de voz: transcribir y clasificar clips de audio (por ejemplo, "el cliente no está en casa" frente a "paquete dañado") mediante el endpoint de medios.
- Enrutamiento de consultas en un chatbot: usar `"use_case": "routing"` para decidir qué subsistema debe atender cada petición, con temperatura de enrutamiento específica.
- Moderación o verificación de formularios: responder preguntas cerradas sobre documentos (¿contiene fecha?, ¿menciona un importe?) con probabilidades calibradas en lugar de texto libre.
- Investigación sobre calibración: servir como banco de pruebas para estudiar errores de calibración y decisiones estructuradas en hardware de consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un Apple M1 Max con ambos versiones tal como se sirven, con intervalos de confianza del 95% pareados:

| Conjunto | v0.6 | v0.7 | Δ |
|---|---|---|---|
| Actos de diálogo, todos | 72.1 | 88.0 | +15.9 [+12.2, +19.7] |
| Actos de diálogo, inglés | 73.9 | 90.8 | +16.9 [+12.0, +22.1] |
| Actos de diálogo, japonés | 70.3 | 85.1 | +14.9 [+9.2, +20.5] |
| MASSIVE intenciones, escenarios vistos | 70.8 | 69.7 | −1.2 [−3.7, +1.5] |
| MASSIVE intenciones, escenarios retenidos | 78.0 | 80.0 | +2.0 [−0.3, +4.3] |
| Agregado de 22 suites | — | — | −0.38 [−0.87, +0.09] |
| devtools-v1 | — | — | +1.7 [+0.3, +3.0] |

En calibración, el error esperado subió en typesafe (0.061 a 0.100), JGLUE test (0.027 a 0.048), WANLI (0.175 a 0.205) y PRs revisados a mano (0.104 a 0.149), y bajó en documents-v1 (0.045 a 0.026) y fechas night2 (0.042 a 0.022). En enrutamiento, sobre 640 preguntas de desarrollo, el error de calibración pasó de 0.027 a 0.018 y los errores confiados de 0.022 a 0.011, con precisión sin cambios (0.933). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 2.7 GB para el tronco cuantizado más 1.0 GB de codificadores, aproximadamente 3.7 GB en total.
- Hardware objetivo: Apple Silicon con MLX; las mediciones se realizaron en un Apple M1 Max.
- Cabe en equipos de consumo con memoria unificada de 8 GB o superior, según el tamaño declarado.
- Opciones de despliegue: librería MLX y el servidor propio del autor con endpoints `/v1/systemone`, `/v1/chat/completions` y `/v1/systemone/media`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica que la velocidad es "sin cambios" entre v0.6 y v0.7 y que realizan el mismo trabajo por respuesta; no se publican cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1A-E2B-it QAT MLX 4-bit | 4.628.569.379 | no disponible | Clasificación por decisiones calibradas sobre Gemma 4 E2B | Apache 2.0 | Hugging Face, MLX |
| google/gemma-4-E2B-it-qat-w4a16-ct | no disponible | no disponible | LLM generativo multimodal cuantizado int4 | no disponible en la información | Hugging Face |
| Gemma 4 E2B-it (sin QAT) | no disponible | no disponible | LLM generativo multimodal | no disponible en la información | Hugging Face |

La comparación con alternativas de clasificación de intenciones o actos de diálogo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta como tal y su alcance es de investigación, no de producción general.
- Solo inglés y japonés; no hay soporte declarado de castellano.
- En intenciones, v0.7 elige "ninguna de estas" con más frecuencia de la debida (37 veces frente a 30 en 600).
- La calibración empeoró en varias suites respecto a v0.6 (typesafe, JGLUE, WANLI, PRs), con temperatura refijada en 1.91.
- Riesgo de alucinación reducido por diseño al no generar texto, pero las probabilidades pueden ser erróneas en dominios no vistos.
- La evaluación de actos de diálogo se hizo sobre preguntas escritas para el propio modelo, lo que puede favorecerlo frente a benchmarks externos.
- Los conjuntos de calibración provienen de corpus usados en entrenamiento, según reconoce la propia model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener sus propias condiciones que conviene verificar.
- Dependencia de MLX y Apple Silicon; no hay soporte declarado para CUDA u otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnP1/d1a-e2b-it-qat-mlx-q4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-w4a16-ct
- Model card de v0.6: https://huggingface.co/JohnP1/d1a-e2b-it-qat-mlx-q4/blob/v0.6/README.md
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Repositorio del proyecto (referencia en la model card): jonpol01/d1a, issue #385
