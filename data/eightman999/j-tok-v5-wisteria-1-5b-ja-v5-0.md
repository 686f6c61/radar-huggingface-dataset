# eightman999/j-tok-v5-wisteria-1.5b-ja-v5.0

## Resumen

J-Tok v5 Wisteria v5.0 es un modelo de lenguaje de 1.462.546.208 parámetros (aproximadamente 1,46B) desarrollado por el usuario eightman999, especializado en japonés y orientado a chat y llamadas a herramientas estructuradas. Se trata de un ajuste fino de tipo SFT (Stage 3) sobre el modelo base eightman999/j-tok-v5-wisteria-1.5b-ja, entrenado durante una época (21.839 pasos) con un paquete de datos corregido que combina un 15% de CPT y sustituciones parciales con ClimbLab-Ja. El checkpoint publicado corresponde al paso 21.839.

La relevancia de este modelo radica en su arquitectura personalizada: parte de la familia Qwen3Next, pero incorpora un bloque de bucle propietario (R=2) que duplica las capas 12 a 15, dando lugar a una aplicación efectiva de 32 capas con parámetros propios de 28 capas. Además, combina atención lineal Gated DeltaNet con atención completa en proporción 3:1 y una capa MoE con 8 expertos y top-2. Esto lo convierte en un caso de estudio interesante para investigadores, aunque implica que no puede cargarse con el `AutoModelForCausalLM` estándar de `transformers`.

El modelo está pensado como modelo de investigación: no ofrece API pública ni inferencia alojada, y el repositorio incluye un script de carga específico (`load_v5.py`) para PyTorch y transformers. Su contexto de entrenamiento y provisión es de 4.096 tokens, con un límite de incrustación posicional de 8.192.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3Next con bloque de bucle personalizado: Gated DeltaNet (atención lineal) 3:1 con atención completa, más MoE de 8 expertos top-2 con experto compartido |
| Parámetros totales | 1.462.546.208 (aproximadamente 1,46B) |
| Parámetros activos | No disponible (MoE con 8 expertos y top-2; el número exacto de parámetros activos no se indica) |
| Longitud de contexto | 4.096 tokens de entrenamiento y provisión; límite de incrustación posicional de 8.192 |
| Tipos de cuantización | No disponible (los pesos se publican en BF16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 444 tensores; 2.925.144.904 bytes) y tokenizador SentencePiece `.model` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3Next, con 24 capas, dimensión oculta de 1.024, 16 cabezas de atención y 4 cabezas KV con `head_dim` de 256. La atención alterna Gated DeltaNet (8 cabezas de clave, 16 de valor, `head_dim` de 128 por cabeza) con atención completa en relación 3:1, y añade una capa MoE con 8 expertos, top-2 y un experto compartido. La innovación principal es el bloque de bucle personalizado: las capas 12 a 15 se duplican y se aplican dos veces, con un orden de capas 0-11 → [copia de 12-15] ×2 → 12-23, lo que supone 32 aplicaciones efectivas de capa frente a 28 capas con parámetros propios. El vocabulario es de 61.184 tokens con SentencePiece Unigram y 46 tokens especiales.

El entrenamiento de esta versión es un SFT de Stage 3 sobre el modelo base, de una época y 21.839 pasos, con un paquete de datos corregido que incluye un 15% de CPT y sustituciones parciales con ClimbLab-Ja. No se indica si hubo RLHF o DPO, y los datos de entrenamiento no se distribuyen en el repositorio. El modelo base tiene una base de conocimiento de novela y literatura japonesa, y v5.0 añade formato de chat y llamadas a herramientas estructuradas. El tokenizador `tokenizer.json` no se incluye deliberadamente porque su conversión fragmenta el japonés a nivel de bytes; se debe usar el `.model` de SentencePiece.

## Capacidades

- Generación de texto en japonés con formato de chat multi-turno (role tokens `system`, `user`, `assistant` y cierre con `turn_end`).
- Conocimiento de literatura y novela japonesa, heredado del modelo base.
- Llamadas a herramientas estructuradas: genera bloques `tool_call` con `tool` y `arguments`, cerrados con `block_end`.
- Salida estructurada en formato propio, no equivalente al `tool_calls` de la API de OpenAI; requiere conversión en el servidor.
- Capacidad de razonamiento multi-paso: no disponible como capacidad documentada.
- Soporte de agentes: no disponible como capacidad documentada.
- Capacidades multilingües: únicamente japonés.
- Capacidades especiales: no disponible (no se documentan modo de pensamiento, visión ni audio).

## Casos de uso

- Chat conversacional en japonés: el formato de turnos con tokens de rol y `turn_end` permite mantener conversaciones multi-turno de hasta 4.096 tokens, adecuado para asistentes en japonés dentro de un dominio controlado.
- Enrutamiento de llamadas a herramientas: el modelo dispara llamadas estructuradas en un 88,3% de los casos en la prueba interna (53/60), lo que permite usarlo como planificador de herramientas en pipelines internos donde la validación de argumentos se hace fuera del modelo.
- Investigación sobre arquitecturas híbridas: el bloque de bucle y la mezcla Gated DeltaNet/atención completa lo convierten en un objeto de estudio para experimentos de eficiencia en contexto largo.
- Generación de texto literario en japonés: su base de conocimiento de novela y literatura sirve para tareas de continuación y redacción creativa en japonés, siempre dentro del formato de chat.
- Integración en servidores de inferencia personalizados: el autor lo ejecuta en un servidor Rust + candle en su tailnet, y el script `load_v5.py` permite reproducir la inferencia en PyTorch + transformers para pruebas locales.
- Evaluación comparativa de ajustes SFT: disponer del checkpoint base y del ajuste permite medir el efecto del Stage 3 en pérdida agregada (4,8287 frente a 4,8727) y en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son mediciones internas de held-out y probe del autor, no comparables con benchmarks públicos:

| Métrica | v5.0 | Base |
|---|---:|---:|
| agg128 loss (agregado de 8 bins) | 4,8287 | 4,8727 |
| Tasa de disparo de tool call estructurado (probe greedy) | 88,3% (53/60) | No aplica (anterior a Stage 3) |
| Tasa de disparo erróneo en control | 0,0% | No aplica (anterior a Stage 3) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,46B parámetros en BF16, los pesos ocupan aproximadamente 2,9 GB, por lo que se necesita al menos esa cantidad más el overhead de activaciones y caché KV.
- GPU recomendadas: no disponibles; el autor ejecuta el modelo en un entorno propio (6f-llm) con Rust y candle.
- ¿Cabe en GPU de consumo? No se documenta, pero por tamaño de pesos (2,9 GB en BF16) sería viable en GPUs de consumo con suficiente VRAM; no se indica cuáles.
- Opciones de despliegue: servidor propio en Rust + candle del autor; para PyTorch + transformers se debe usar el script incluido `load_v5.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que la generación con `load_v5.py` es lenta por ser full-forward sin caché.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen modelos comparables de la misma categoría (mismo tamaño, misma tarea o misma arquitectura) con datos de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Continuación sin formato de chat: el modelo tiende a no detenerse y a repetir frases hasta alcanzar el límite de generación; se recomienda usar siempre el formato de turnos.
- Regresión en dominios concretos: en un panel de 24 bins por dominio, 9 bins empeoraron más de 0,05 respecto al base, concentrados en diálogo y documentos formales (dialogue +0,299, kanripo +0,257, kokkai_new +0,161, warp_pdf +0,130, dialogue_open2ch_rp +0,095, ndl +0,092, kokkai +0,091, wikipedia +0,081, patent +0,069).
- Argumentos de tool call sin verificar: la estructura de la llamada se genera con alta tasa, pero los valores de los argumentos no están garantizados; el ejemplo publicado muestra 917 convertido en 9717.
- Seguimiento débil de instrucciones de longitud: con peticiones de longitud extensa, el modelo puede terminar con salidas mucho más cortas.
- Abstención no medida: no hay datos sobre si el modelo se niega correctamente cuando no sabe responder.
- Riesgo de alucinación y repetición: pueden aparecer errores factuales, contenido no presente en el contexto y bucles de repetición; se debe validar la salida en usos críticos.
- Contenido adulto: los datos de entrenamiento pueden incluir material para adultos y el modelo puede generar texto de ese tipo según el contexto.
- Carga no estándar: no funciona con `AutoModelForCausalLM` de `transformers` por el bloque de bucle personalizado; requiere el loader propio.
- Tokenizador: no se incluye `tokenizer.json`; usar el `.model` de SentencePiece para evitar fragmentación a nivel de bytes del japonés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se declara de investigación y el repositorio no ofrece API pública ni inferencia alojada.

## Enlaces

- Hugging Face: https://huggingface.co/eightman999/j-tok-v5-wisteria-1.5b-ja-v5.0
- Modelo base: https://huggingface.co/eightman999/j-tok-v5-wisteria-1.5b-ja
- Demo Space del modelo base: https://huggingface.co/spaces/eightman999/j-tok-v5-wisteria-demo
