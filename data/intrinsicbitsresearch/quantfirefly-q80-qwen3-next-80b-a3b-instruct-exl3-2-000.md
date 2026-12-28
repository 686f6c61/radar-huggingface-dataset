# IntrinsicBitsResearch/QuantFirefly-Q80-Qwen3-Next-80B-A3B-Instruct-EXL3-2.000

## Resumen

QuantFirefly Q80 es una cuantización EXL3 de 2.000 bits por peso (bpw) del modelo Qwen3-Next-80B-A3B-Instruct, publicada por IntrinsicBitsResearch (proyecto QuantFirefly / 流萤) el 28 de diciembre de 2026. Se trata de un checkpoint derivado del modelo MoE de Qwen, orientado a ejecutar un modelo de 80.000 millones de parámetros totales con un presupuesto de VRAM de 24 GiB en una única GPU de consumo, en concreto una RTX 4090.

El problema que resuelve es de acceso: el modelo base exige decenas de GiB en precisión estándar, y esta versión lo comprime a 19,32 GiB de pesos manteniendo una ventana de contexto declarada de 851.968 tokens, con cuantización de KV a 2 bits y escalado YaRN de 3,25x. El autor reporta la recuperación de un objetivo único insertado en una entrada de 851.944 tokens sobre una RTX 4090 con límite de 24 GiB.

Es relevante ahora porque demuestra que un MoE de 80B con ventana de casi un millón de tokens puede caber en hardware de consumo mediante una combinación agresiva de cuantización de pesos EXL3 y de caché KV, un régimen que hasta hace poco requería varias GPU de centro de datos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3-Next-80B-A3B-Instruct; cuantizada en formato EXL3 |
| Parametros totales | 80.000 millones (base Qwen3-Next-80B-A3B) |
| Parametros activos | 3.000 millones (nomenclatura A3B del modelo base) |
| Longitud de contexto | 851.968 tokens (entrada + salida) con 2-bit KV y YaRN 3,25x |
| Tipos de cuantizacion | EXL3 2.000 bpw en expertos enrutados; KV cache a 2 bits; escalado YaRN 3,25x |
| Idiomas soportados | No disponible (la model card no los enumera; el modelo base es multilingüe según Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato EXL3 para ExLlamaV3); 19,32 GiB de pesos |
| Tamaño del repositorio | 121,3 GB |
| Runtime recomendado | ExLlamaV3 1.7.0 |
| Versión alterna | QuantFirefly-Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083 (2.083 bpw, variante Thinking) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3-Next-80B-A3B-Instruct de Qwen, un transformer con arquitectura de mezcla de expertos: 80.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. QuantFirefly no reentrena el modelo base; aplica una cuantización post-entrenamiento en formato EXL3 (ExLlamaV3) a 2.000 bits por peso en los expertos enrutados, lo que reduce el peso almacenado a 19,32 GiB. La model card indica que los bpw se refieren a los expertos enrutados.

El autor no publica composición del dataset, número de tokens, ni detalles de RLHF/DPO o post-entrenamiento más allá de lo que aporta el modelo base de Qwen; esa información está fuera del alcance de la ficha. La innovación práctica del checkpoint es la combinación de pesos EXL3 a 2 bpw, KV cache a 2 bits y escalado YaRN de 3,25x para sostener 851.968 tokens de ventana sobre una RTX 4090 con 24 GiB de VRAM. El repositorio incluye un archivo `SHA256SUMS` para verificación de integridad de los pesos y una plantilla de chat propia que debe usarse al cargar el modelo.

## Capacidades

- Generación de texto en un pipeline `text-generation`, con el modelo base orientado a instrucciones (Instruct).
- Razonamiento y procesamiento de contexto largo: ventana declarada de 851.968 tokens, con recuperación verificada de un objetivo insertado en 851.944 tokens.
- Soporte de tool calling y function calling, heredado del modelo base Qwen3-Next Instruct (según las capacidades del base; no detallado en la model card).
- Capacidades multilingües heredadas del base Qwen; la model card no enumera idiomas concretos.
- No se declaran capacidades de visión ni audio en la información disponible.
- El checkpoint se ofrece en dos variantes: una Instruct (este repositorio) y una Thinking (Q80T, 2.083 bpw).

## Casos de uso

- Análisis de repositorios y bases de código extensas: cargar un proyecto completo de cientos de miles de tokens en una sola ventana permite responder preguntas sobre arquitectura, dependencias y cambios sin segmentar en trozos; la ventana de ~852k tokens y el formato MoE de 3B activos hacen viable el coste por token.
- Atención al cliente con memoria de largo plazo: conversaciones multi-turno acumuladas durante días caben en un único contexto junto con políticas y catálogo, evitando recuperación externa compleja; el checkpoint está pensado para un servicio local en una RTX 4090.
- Extracción y resumen de documentos regulatorios o legales: un expediente completo de cientos de miles de tokens puede procesarse de una pasada para localizar cláusulas concretas, aprovechando la capacidad de recuperación de un objetivo plantado que el autor ha verificado.
- Asistentes de investigación sobre corpus exhaustivos: resumir y contrastar colecciones de papers, historiales de tickets o transcripciones de auditoría sin truncar, con el modelo Instruct y su plantilla de chat.
- Generación de código en entornos locales con privacidad: ejecutar un 80B en una sola GPU de consumo con 24 GiB permite asistencia de código sobre repositorios privados sin salida a la nube; requiere runtime ExLlamaV3 1.7.0.
- Prototipado de agentes multi-paso con historial largo: la ventana amplia ayuda a mantener memoria de acciones y observaciones entre pasos; conviene comprobar tool calling respecto al modelo base antes de desplegar.
- Evaluación de cuantizaciones para pipelines propios: el repositorio incluye SHA256SUMS y settings reproducibles que facilitan integrarlo en comparativas internas frente al base Qwen3-Next-80B-A3B-Instruct.

## Benchmarks y rendimiento

La model card solo reporta una prueba de recuperación de contexto largo: un objetivo único insertado en 851.944 tokens fue recuperado sobre una RTX 4090 con límite de 24 GiB, usando 2-bit KV y YaRN 3,25x. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Prueba | Resultado | Configuración |
|---|---|---|
| Recuperación de objetivo único en contexto largo | Éxito sobre 851.944 tokens de entrada | RTX 4090, 24 GiB, KV 2 bits, YaRN 3,25x, EXL3 2.000 bpw |

## Requisitos de hardware

- VRAM de pesos: 19,32 GiB en EXL3 2.000 bpw (expertos enrutados).
- Ventana completa: requiere KV cache a 2 bits y YaRN 3,25x; el autor recomienda dejar margen adicional y reducir entrada cuando se generen respuestas largas.
- GPU verificada: RTX 4090 con límite de 24 GiB de memoria, en una sola tarjeta.
- Compatibilidad con GPU de consumo: sí, dentro de la clase de 24 GiB (el autor solo ha probado RTX 4090).
- Opciones de despliegue: ExLlamaV3 1.7.0 con el loader EXL3; el autor recomienda QuantAll Runtime para una API de chat local (para este checkpoint indica usar ExLlamaV3 1.7.0). No se menciona soporte GGUF, vLLM ni Ollama.
- Tamaño del repositorio: 121,3 GB, aunque el subconjunto a descargar indicado es `long-context/Q80/*` más `long-context/SHA256SUMS`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly Q80 (este) | 80B totales / 3B activos | 851.968 tokens | EXL3 2.000 bpw, KV 2 bits | Apache 2.0 | Hugging Face, ExLlamaV3 1.7.0 |
| Qwen3-Next-80B-A3B-Instruct (base) | 80B totales / 3B activos | No disponible en la información proporcionada | Sin cuantizar | Apache 2.0 | Hugging Face |
| QuantFirefly Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083 | 80B totales / 3B activos | No disponible en la información proporcionada | EXL3 2.083 bpw | Apache 2.0 | Hugging Face |
| QuantFirefly Q30S (Muse Glimmer 1.5 30B, EXL3 4.00) | 30B | No disponible | EXL3 4.00 bpw | No disponible | Hugging Face |

La comparación de rendimiento frente a alternativas no puede establecerse: no hay benchmarks publicados más allá de la prueba de recuperación de contexto del autor.

## Limitaciones y advertencias

- Cuantización agresiva: 2.000 bpw en expertos enrutados y KV a 2 bits pueden degradar calidad frente al base en tareas sensibles; la model card no cuantifica esa pérdida.
- Una única prueba de contexto largo (recuperación de un objetivo plantado) no garantiza rendimiento fiable en tareas de razonamiento prolongado sobre el mismo contexto.
- El autor advierte que hay que reservar margen de VRAM para la salida y reducir la entrada en respuestas largas; la ventana máxima es conjunta de entrada y salida.
- El modelo no ha sido entrenado para seguridad por el autor de la cuantización; los sesgos y riesgos de alucinación son los del base Qwen, cuyos detalles no se detallan aquí.
- Idiomas soportados no declarados explícitamente; debe verificarse frente al base antes de uso multilingüe crítico.
- La model card está redactada en inglés y chino; la variante Thinking es un checkpoint distinto (2.083 bpw) y no se debe asumir equivalencia con esta.
- Documentación y artefactos se apoyan en sitios externos (kelvinfkr.github.io) cuyo mantenimiento no está garantizado; conviene fijar versiones y verificar con SHA256SUMS.
- Licencia Apache 2.0 en el base y en este repositorio: permite uso comercial con atribución, pero deben cumplirse las condiciones de la licencia y atenerse a la exactitud de la atribución al modelo base Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80-Qwen3-Next-80B-A3B-Instruct-EXL3-2.000
- Pesos (subconjunto long-context/Q80): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80-Qwen3-Next-80B-A3B-Instruct-EXL3-2.000/tree/main/long-context/Q80
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct/blob/main/LICENSE
- Sitio del proyecto QuantFirefly: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/
- Informe técnico: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- QuantAll Runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/
- Versión alterna 80B Thinking: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083
- Checkpoint Q30S: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Todos los releases QuantFirefly: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
