# mlboydaisuke/qwen3-1.7b-CoreAI-official

## Resumen

`mlboydaisuke/qwen3-1.7b-CoreAI-official` es una exportación preconvertida de `Qwen/Qwen3-1.7B` al formato Core AI de Apple (`.aimodelc`), el runtime de inferencia en dispositivo introducido en iOS 27 y macOS 27 como sucesor de Core ML. El modelo no es un entrenamiento nuevo: se trata del checkpoint Qwen3-1.7B original cuantizado en INT4 dinámico y compilado AOT para la GPU del iPhone 17 Pro (objetivo `h18p`), con el tokenizador embebido.

Su relevancia radica en dos factores. Primero, ocupa el hueco de 1,7B en la línea densa de Qwen3 para Core AI (ya existían 0,6B, 4B y 8B) y es el mayor Qwen3 denso que aún se puede invocar en LiteRT-LM sobre iOS. Segundo, el autor publica métricas verificables en dispositivo: 44,7 tok/s en frío y ~66 tok/s en régimen estable, con 248 MB de RAM pico, lo que lo convierte en una referencia reproducible para despliegue local en iPhone.

La decisión técnica más destacable es la omisión deliberada del bundle para Neural Engine: el export estático para ANE carga pero falla al invocarse en iOS 27 a partir de 1,7B, por lo que solo se distribuye la variante GPU, que sí decodifica correctamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B), decodificador con atención completa; exportado como bundle Core AI con motor `coreai-pipelined` |
| Parámetros totales | 1,7B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (máximo del bundle con tokenizador embebido) |
| Tipos de cuantización | INT4 dinámico (lineal) en la ruta GPU; no se publica variante ANE ni paletizada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Bundle Core AI `.aimodelc` (AOT-compilado, target iPhone 17 Pro), directorio `ios-gpu/`, 939 MB en disco |
| Librería / runtime | `coreai` (Core AI, iOS 27 / macOS 27) |
| Modelo base | `Qwen/Qwen3-1.7B` |
| Tamaño del repositorio | 2,1 GB |
| Productor de la conversión | `coreai-build-3600.67.5.8.1` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1,7 mil millones de parámetros y ventana de contexto nativa de 40.960 tokens. La exportación aplica cuantización INT4 dinámica sobre las capas lineales y compila el grafo de forma anticipada (AOT) para la GPU del iPhone 17 Pro, empleando el motor `coreai-pipelined` de Core AI. El tokenizador de Qwen3-1.7B va embebido en el bundle, de modo que no requiere recursos externos en tiempo de ejecución.

No se ha realizado ningún entrenamiento adicional ni ajuste fino por parte del autor de la exportación: el artifact es una conversión directa del checkpoint original, presentado sin modificaciones y con hashes embebidos para garantizar reproducibilidad. Dado que el bundle se limita a la ruta GPU, el export estático con formas fijas para Neural Engine se excluye explícitamente porque, según las mediciones del autor, carga pero no llega a invocarse en iOS 27 (el mismo techo de invocación ANE que afecta al export estático de 4B).

Para el detalle de composición del dataset de preentrenamiento, uso de RLHF/DPO y datos de entrenamiento del modelo base, debe consultarse la model card de `Qwen/Qwen3-1.7B`; esta ficha no dispone de esa información.

## Capacidades

- Generación de texto en modo chat y completado, con soporte de etiquetas think para modo de razonamiento, heredado del modelo base Qwen3.
- Decodificación en dispositivo sobre GPU de iPhone mediante Core AI, con caché de kernel persistente entre lanzamientos.
- Inferencia de baja latencia en contexto corto: TTFT en caliente de ~29 ms y prefill de ~750 tok/s.
- Ejecución completamente offline: sin conexión de red ni llamadas a servicios externos.
- Integración en aplicaciones iOS nativas mediante side-loading del bundle en el contenedor de la app.
- Capacidades de código, matemáticas o tool calling: no verificadas ni documentadas en la información disponible para este export concreto.

## Casos de uso

- Asistentes conversacionales offline en apps de iPhone: el bundle decodifica a ~66 tok/s en régimen estable con ~29 ms de TTFT en caliente, suficiente para chat de baja latencia sin salida a red.
- Autocompletado y reescritura de texto en aplicaciones de notas o correo: 1,7B con INT4 y 248 MB de RAM pico permite integrar sugerencias de escritura sin comprometer la memoria de la app.
- Procesamiento de documentos locales con contexto largo: la ventana de 40.960 tokens admite resumir o extraer información de documentos extensos generados o almacenados en el dispositivo.
- Clasificación y etiquetado de texto en el dispositivo: inferencia local para moderación de contenido o categorización de mensajes, evitando enviar datos del usuario a servidores.
- Prototipado de funciones de IA generativa en iOS: sirve como referencia reproducible (hashes embebidos) para validar el pipeline de exportación `coreai.llm.export` y el rendimiento de Core AI antes de migrar a un modelo mayor.
- Evaluación comparativa entre runtimes en iOS: el autor lo emplea como rung intermedio frente a MLX y LiteRT-LM para medir tok/s y consumo de memoria a tamaño 1,7B.
- Aplicaciones de accesibilidad o asistencia en tiempo real con requisito de privacidad estricta, donde la inferencia debe permanecer íntegramente en el dispositivo.

## Benchmarks y rendimiento

Métricas medidas por el autor en iPhone 17 Pro (iPhone18,1, iOS 27.0), decodificación greedy, presupuesto de 128 tokens para chat corto (n=3, iso-cold) y 256 tokens para calidad:

| Métrica | Valor |
|---|---|
| Decodificación | 44,7 tok/s en frío → ~66 tok/s en caliente |
| TTFT (en caliente) | ~29 ms |
| Prefill | ~750 tok/s |
| RAM pico | 248 MB |
| Calidad (8 preguntas verificables) | 8 / 8, no degenerado |
| Tamaño en disco | 939 MB (`ios-gpu/`) |

Comparación en el mismo protocolo:

| Runtime / cuantización | Decodificación | Memoria |
|---|---|---|
| Core AI (este bundle, INT4 dinámico) | ~66 tok/s en caliente | 248 MB |
| MLX Q4 | ~66 tok/s | 1.095 MB |
| LiteRT-LM int8 | ~30 tok/s | 512 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La referencia del README a Qwen3-8B 4-bit a 94 tok/s en GPU de M4 Max corresponde a otra ejecución y otro tamaño, no a este bundle.

## Requisitos de hardware

- RAM pico medida en dispositivo: 248 MB, lo que deja margen amplio en cualquier iPhone moderno.
- Tamaño del bundle: 939 MB en disco para el directorio `ios-gpu/`.
- Hardware objetivo del bundle publicado: iPhone 17 Pro (target `h18p`), con GPU mediante `coreai-pipelined`.
- Neural Engine: la ruta ANE no es viable a este tamaño; el export estático carga pero falla al invocarse en iOS 27.
- Requiere iOS 27 (o macOS 27 para harness de escritorio); el modelo no arranca en versiones anteriores del sistema.
- Despliegue: side-loading del bundle AOT en el contenedor de la aplicación; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que operan sobre formatos de pesos distintos.
- Throughput y latencia de referencia en el dispositivo objetivo: ~66 tok/s en caliente, ~750 tok/s de prefill y ~29 ms de TTFT en caliente.
- La caché de kernel persiste entre lanzamientos; solo el primer arranque tras una instalación limpia es en frío (44,7 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dispositivo (iPhone 17 Pro) | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B Core AI (este bundle) | 1,7B denso | 40.960 | ~66 tok/s en caliente; 8/8 en calidad | 248 MB | Apache-2.0 | Bundle `.aimodelc` para GPU iOS |
| Qwen3-1.7B en MLX Q4 | 1,7B denso | 40.960 | ~66 tok/s | 1.095 MB | Apache-2.0 | Runtime MLX en Apple Silicon |
| Qwen3-1.7B en LiteRT-LM int8 | 1,7B denso | 40.960 | ~30 tok/s | 512 MB | Apache-2.0 | Runtime LiteRT-LM en iOS |
| Qwen3-8B Core AI 4-bit | 8B denso | No disponible | 94 tok/s en GPU de M4 Max (no iPhone) | No disponible en iPhone | Apache-2.0 | Bundle Core AI para Mac |

El diferencial de este bundle no es la calidad del modelo base (idéntica en las tres primeras filas), sino la eficiencia: matching en tok/s con MLX a un cuarto de la memoria (248 MB frente a 1.095 MB) y el doble de velocidad que LiteRT-LM int8, a costa de un artefacto específico para iOS 27 y GPU de iPhone 17 Pro.

## Limitaciones y advertencias

- El bundle está compilado AOT para un target concreto (iPhone 17 Pro, `h18p`); no es portable a otros dispositivos ni a versiones de iOS anteriores a 27.
- No existe variante para Neural Engine: en iPhone sin GPU compatible o con la ruta ANE como única opción, este artefacto no es utilizable.
- La cuantización INT4 dinámica introduce pérdida de precisión respecto al Qwen3-1.7B en BF16; no se han publicado evaluaciones de calidad más allá de 8 preguntas verificables.
- Riesgo de alucinación inherente a un modelo de 1,7B parámetros, acrecentado por la cuantización a 4 bits; no debe usarse en dominios de alta exigencia factual sin verificación.
- Idiomas soportados no documentados en esta exportación: debe verificarse contra la model card de Qwen3-1.7B antes de asumir cobertura multilingüe.
- Rendimiento medido con decodificación greedy y presupuestos de 128 y 256 tokens; no se han publicado cifras para decodificación especulativa, sampling ni generaciones largas.
- El modo de razonamiento (etiquetas think) consume tokens adicionales y puede degradar la latencia percibida en un presupuesto de 128 tokens.
- Licencia Apache-2.0 del modelo base: permite uso comercial, pero conviene conservar avisos de atribución y revisar las condiciones de uso de Core AI como runtime propietario de Apple.
- El repositorio tiene 86 descargas y 1 like en el momento de la consulta: es un artefacto reciente (actualizado el 23 de diciembre de 2026) sin validación amplia de la comunidad.
- Los números publicados provienen de un único entorno de medición (un iPhone 17 Pro concreto, build beta 26A5353q de macOS 27 en la referencia cruzada); pueden variar con la versión final de iOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/qwen3-1.7b-CoreAI-official
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Core AI Model Zoo (colección del autor): https://huggingface.co/collections/mlboydaisuke/core-ai-model-zoo-6a7ff330f753e8dcae04671a
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Solicitudes de exportación on-device: https://github.com/john-rocky/on-device-requests
- Leaderboard on-device DeviceMark: https://devicemark.github.io/
- Repositorio `coreai-models` (receta de exportación): el README enlaza `https://github.com/` sin ruta completa; no disponible en la información proporcionada.
