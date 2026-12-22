# fjotur/Qwen4-35B-A3B-integer-4bit

## Resumen

Qwen4-35B-A3B-integer-4bit es una conversión a representación entera de Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, publicado por el desarrollador fjotur. El modelo está pensado para ejecutarse con Fjotur, un motor que agrupa varias máquinas propias para servir un mismo modelo de forma distribuida y que calcula exclusivamente con números enteros, lo que garantiza resultados deterministas entre distintos tipos de dispositivo.

La conversión no parte de los pesos originales en punto flotante, sino del archivo Qwen4-35B-A3B-Q4_K_M.gguf de bartowski, del que se conservan los bloques ya cuantizados y se convierten a enteros el resto de tensores mediante la conversión de referencia de Fjotur. El resultado es un archivo NumPy `.npz` de 35,5 GiB con valores de 8 bits escalados por bloques de 32 columnas, sin contenido ejecutable.

El interés de esta ficha radica en que documenta un caso poco habitual: una cuantización reproducible, verificable por sha256 y orientada a inferencia determinista en hardware heterogéneo, con una ventana de contexto declarada de 131.072 posiciones y licencia Apache 2.0 heredada del modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según el nombre del modelo base; detalles de capas no disponibles |
| Parametros totales | 35B (según el identificador del modelo base) |
| Parametros activos | 3B (según el identificador del modelo base) |
| Longitud de contexto | 131.072 posiciones (tabla de posiciones del modelo) |
| Tipos de cuantizacion | Enteros de 8 bits escalados por bloques de 32 columnas en las sumas grandes; tabla de palabras por capa a 5 bits por peso, heredada del GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (archivo `Qwen--Qwen4-35B-A3B.npz`, 38.162.705.234 bytes / 35,5 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parámetros totales y 3B activos, según la nomenclatura del identificador. No se dispone de información en la model card sobre el número de capas, dimensión de atención, número de expertos, datos de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica de esta variante es el proceso de conversión a enteros: los bloques que el GGUF Q4_K_M de bartowski mantiene cuantizados se trasladan tal cual, con sus escalas convertidas a enteros, sin recuantizar; el resto de tensores (los que el GGUF guarda en punto flotante y el resto del modelo) se convierten mediante la conversión de referencia del repositorio Fjotur. Los valores que entran en las sumas grandes del modelo son de 8 bits, escalados por tramos de 32 columnas (`values.run`), y el ajuste queda registrado en el archivo. La tabla de palabras por capa se conserva a 5 bits por peso, igual que en el GGUF de origen.

La fidelidad respecto al modelo original se midió sobre 8 conversaciones en el formato de chat del modelo: en 1.613 de 1.802 posiciones (89,5 %) ambos modelos eligieron el mismo token más probable, y en 1.217 de 1.316 posiciones de la última respuesta (92,5 %). La distancia media entre distribuciones de siguiente token fue de 0,0672 nats. Estas conversaciones tenían menos de 300 tokens cada una; se verificó además la lectura y respuesta de un prompt de 123.209 tokens en una sola máquina.

## Capacidades

- Generación de texto autoregresiva en el formato de chat del modelo base.
- Razonamiento y respuesta multi-turno, con ventana de contexto declarada de 131.072 posiciones.
- Ejecución determinista entre dispositivos: los motores de Fjotur calculan solo con enteros y producen el mismo texto para la misma petición en los dispositivos medidos hasta la fecha.
- Capacidades de código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada (dependen del modelo base, cuya model card no se incluye).
- Soporte multilingüe: no disponible.

## Casos de uso

- Inferencia distribuida en clúster casero: Fjotur agrupa varias máquinas propias para servir un único modelo de 35B parámetros; esta variante entera es el artefacto que el motor descarga automáticamente, fijado a un commit y a un sha256, lo que simplifica el despliegue reproducible.
- Auditoría de reproducibilidad: al ser un `.npz` sin contenido ejecutable y con hash verificado, encaja en pipelines que exigen trazabilidad del binario de pesos antes de ejecutarlo en producción.
- Procesamiento de documentos largos: con 131.072 posiciones de contexto y una prueba documentada de 123.209 tokens en una sola máquina, es adecuado para resumir o consultar contratos, informes o bases de código extensas.
- Evaluación comparativa de cuantizaciones: la model card publica métricas de coincidencia de token (89,5 % global, 92,5 % en la última respuesta) y divergencia de 0,0672 nats, útiles para decidir si la pérdida de fidelidad es aceptable frente al ahorro de memoria.
- Servicio de chat en entornos con hardware heterogéneo: si el parque mezcla GPUs y CPUs de distintas generaciones, el cálculo entero evita discrepancias entre nodos y facilita validar respuestas en tests de regresión.
- Integración en motores de terceros: al derivar de un GGUF Q4_K_M de bartowski, los bloques cuantizados son compatibles conceptualmente con el ecosistema llama.cpp, aunque el archivo entregado es `.npz` y requiere el motor de Fjotur o una conversión adicional.
- Base para ajuste fino o destilación sobre pesos enteros: los valores de 8 bits con escala por bloques de 32 columnas son un punto de partida documentado para experimentos de entrenamiento de baja precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento publicada es la fidelidad respecto al modelo original en 8 conversaciones de menos de 300 tokens:

| Metrica | Valor |
|---|---|
| Coincidencia de token más probable (global) | 1.613 / 1.802 (89,5 %) |
| Coincidencia en posiciones de última respuesta | 1.217 / 1.316 (92,5 %) |
| Distancia media entre distribuciones (nats) | 0,0672 |
| Prompt largo verificado | 123.209 tokens en una sola máquina |

## Requisitos de hardware

- Tamaño del archivo de pesos: 35,5 GiB (38.162.705.234 bytes), por lo que la VRAM o RAM necesaria para cargarlo completo ronda ese valor más el espacio de trabajo de KV cache y buffers.
- Con 131.072 posiciones de contexto, la KV cache puede dominar el consumo de memoria; no se dispone de cifras publicadas de VRAM por token de contexto.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo requiere GPUs de 40-80 GB (A100 80 GB, H100, o varias RTX 4090/A6000 repartidas), pero es una estimación, no un dato del autor.
- No cabe en una GPU de consumo individual de 24 GB sin reparto entre dispositivos; Fjotur está diseñado precisamente para repartir el modelo entre varias máquinas.
- Opciones de despliegue: motor Fjotur (el destino previsto, que descarga el archivo automáticamente). El GGUF de origen (bartowski/Qwen4-35B-A3B-GGUF, Q4_K_M) puede ejecutarse con llama.cpp u Ollama, pero no es el archivo de este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fjotur/Qwen4-35B-A3B-integer-4bit | 35B totales / 3B activos | 131.072 | `.npz` entero (8 bits, bloques de 32) | Apache 2.0 | Conversión determinista para Fjotur; 89,5 % de coincidencia con el original |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 131.072 | safetensors (33 shards) | Apache 2.0 | Modelo original en punto flotante |
| bartowski/Qwen4-35B-A3B-GGUF (Q4_K_M) | 35B totales / 3B activos | 131.072 | GGUF Q4_K_M | Apache 2.0 | Origen de la conversión; ejecutable con llama.cpp |

Los tres comparten arquitectura, tamaño y licencia; difieren en el formato de pesos y en el motor de ejecución. No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantización entera no reproduce exactamente al modelo original: en la medición publicada, el 10,5 % de las posiciones no coincidió en el token más probable, y la fidelidad se evaluó solo en conversaciones de menos de 300 tokens, no en contextos largos.
- El comportamiento más allá de 300 tokens no está caracterizado por el autor; la única evidencia es que un prompt de 123.209 tokens se leyó y respondió en una máquina, sin métricas de calidad.
- El formato `.npz` no es estándar en el ecosistema (safetensors, GGUF); requiere el motor Fjotur o una conversión adicional, lo que limita su uso con vLLM, TGI, Ollama o llama.cpp directamente.
- La tabla de palabras por capa se mantiene a 5 bits por peso; motores anteriores al que soporta ese formato avisan al leerla.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada; dependen del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el archivo `LICENSE` es el de Qwen copiado sin cambios; conviene revisar las condiciones del modelo base antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fjotur/Qwen4-35B-A3B-integer-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (commit `849378c8db0d4537b7c6731738147378729d8920`)
- GGUF de origen: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF (commit `beca70cfdea28322e3ed11e224848936fb0ccfc6`)
- Motor Fjotur: https://github.com/fjotur/fjotur
