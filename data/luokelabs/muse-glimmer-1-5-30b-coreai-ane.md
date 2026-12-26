# luokelabs/Muse-Glimmer-1.5-30B-CoreAI-ANE

## Resumen

Muse Glimmer 1.5 30B CoreAI ANE es una conversión experimental de la parte textual del modelo Muse Glimmer 1.5 30B (Meta) para ejecutarla sobre la Apple Neural Engine (ANE) mediante Core AI de macOS 27. La publica Luoke Labs como lanzamiento de investigación (no como producto) y no está afiliada ni respaldada por Meta. El modelo base es la cuantización INT4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-INT4`), de la que se toman los códigos de cuantización entrenados con QAT.

La conversión incluye las 52 capas densas y la cabeza de salida, empaquetadas como 13 chunks `.aimodel` de 4 capas cada uno (0,97 GB por chunk) más `head.aimodel` (0,67 GB). La ANE no puede ejecutar int4 por bloques, por lo que cada matriz de pesos se reajustó a una tabla de 16 entradas repetida cada 128 canales de salida (64 en la cabeza) con una escala fp16 por canal. El repositorio pesa 25,9 GB y **no es autosuficiente**: el runtime necesita además los pesos MLX INT4 (17,4 GB) y el drafter DFlash-2 (1,9 GB), que se descargan desde el repositorio de código.

Su relevancia es práctica: demuestra que un modelo de 30B puede decodificar enteramente en la ANE de un Mac de 32 GB con decodificación especulativa asistida por GPU, con ganancias de hasta el 60 % en velocidad de decodificación y aproximadamente la mitad de energía por token frente a ejecutarlo solo en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas densas + cabeza de salida); conversión Core AI `.aimodel` para Apple Neural Engine |
| Parametros totales | 30B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (la primera release solo admitía 4K, conservada en la etiqueta `4k-only`) |
| Tipos de cuantizacion | INT4 con tabla única de 16 entradas por matriz, repetida cada 128 canales de salida (64 en la cabeza) y escala fp16 por canal |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0, sujeta además a la política de uso de Meta (`USAGE_POLICY.md`) |
| Formato de pesos | Paquetes Core AI `.aimodel` (chunks de 4 capas y cabeza) + `final_norm.npy` y `manifest.json`; no carga en transformers, MLX ni llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30B parámetros con 52 capas, del que solo se convierte la torre textual y la cabeza de salida; el codificador de visión no está incluido. Cada chunk `.aimodel` expone entradas especializadas para 1, 16 y 32 tokens por llamada a 32K de contexto (16 y 64 a 4K), y las entradas de 16 tokens reciben como argumento la máscara interna del bloque, lo que habilita borradores en árbol para decodificación especulativa.

El entrenamiento corresponde íntegramente al modelo base de Meta: los pesos provienen de sus códigos INT4 entrenados con quantización *aware* (QAT), tomados de la conversión MLX byte-idéntica `Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX`. La conversión a ANE no implicó GPTQ, destilación ni entrenamiento adicional: únicamente el reajuste de cada matriz a una tabla de 16 entradas con escala fp16 por canal. Según el autor, frente al modelo INT4 en GPU la divergencia es KL 0,067 con el mismo token top en 222 de 256 posiciones; en 380 elementos emparejados (GSM8K, CMMLU, HumanEval+, IFEval) obtiene 339 aciertos frente a 340 (diferencia de −0,3 puntos, intervalo del 95 % de −2,0 a +1,4). En nueve prompts de 8K–30K: KL 0,036, mismo token top en 538 de 576 posiciones y recuperación de un código de acceso plantado en 9 de 9 casos. No se comparó con el modelo sin cuantizar.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento aritmético y de sentido común evaluado en GSM8K y CMMLU (en el conjunto de comparación frente al INT4 en GPU).
- Generación de código evaluada con HumanEval+.
- Seguimiento de instrucciones evaluado con IFEval.
- Recuperación de información dentro de contexto largo (hasta 32K tokens), verificada con códigos de acceso plantados.
- Decodificación especulativa con el drafter DFlash-2 en la GPU y borradores en árbol (la entrada de 16 tokens acepta máscara de bloque).
- Ejecución parcial en GPU: prefill y primeras 12 capas configurables (`GPU_LAYERS=12`), resto en ANE.
- Sin visión (el codificador de visión no se incluye).
- Sin modo chat ni servidor: solo decodificación greedy en el script de evaluación.

## Casos de uso

- Prototipado de inferencia local en Mac: ejecutar un modelo de 30B en un Mac de 32 GB con `scripts/setup.sh` y `scripts/download.sh`, usando `ane_spec.py` para medir velocidad y energía reales en hardware Apple.
- Investigación sobre partición ANE/GPU: el runtime permite fijar `GPU_LAYERS` y comparar cuántas capas conviene dejar en GPU frente a ANE, con datos de decode, prefill, TTFT y memoria pico por rango de longitud de prompt.
- Evaluación de decodificación especulativa: con el drafter DFlash-2 en GPU y borradores en árbol en ANE se pueden comparar cadenas simples frente a árboles sobre prompts de 170 a 30K tokens.
- Medición de eficiencia energética por token: la ficha reporta joules por token de la máquina completa (de 2,09 a 1,06 J/token con árbol), útil para estudios de consumo en inferencia de borde.
- Procesamiento de documentos largos en local (hasta 32K tokens): resumen o extracción sobre textos extensos en máquinas sin GPU dedicada, aceptando el coste de prefill (222–280 tok/s en el benchmark).
- Entorno de investigación reproducible: el repositorio incluye `eval/prompts/spec_prompts.json` y permite registrar salidas (`--out out.json`) para comparar versiones del modelo y del código.
- Evaluación de cuantización tras conversión: comparar KL y coincidencia de token top frente al INT4 en GPU, útil para decidir si el reajuste a tabla de 16 entradas es suficiente antes de producción.

## Benchmarks y rendimiento

Rendimiento medido en un Mac mini M6 de 32 GB con decodificación greedy. La tabla de la model card compara «solo GPU (MLX INT4 + DFlash-2) → este modelo con borradores en árbol y 12 capas de prefill en GPU»; entre paréntesis figura el número de prompts por rango:

| Metrica | Cortos (~170 tok, 16 prompts) | 553–1075 tok (6) | 2160–3365 tok (6) | 8K–30K tok (9) |
|---|---|---|---|---|
| Decode, tok/s | 18,2 → 29,0 | 17,5 → 29,0 | 17,0 → 30,5 | 13,2 → 22,8 |
| Energía de decode, J/token (máquina completa) | 2,09 → 1,06 | 2,28 → 1,04 | 2,26 → 0,95 | 3,06 → 1,28 |
| Prefill, tok/s | 261 → 222 | 273 → 267 | 289 → 280 | 284 → 224 |
| Tiempo medio al primer token, s | 0,65 → 0,76 | 2,92 → 2,98 | 9,5 → 9,8 | 63 → 80 |
| Memoria pico, GB (máquina completa) | 24,8 → 28,8 | 26,2 → 28,7 | 25,4 → 29,4 | 29,7 → 30,5 |

Con una sola cadena de decodificación especulativa en ambos lados, la ANE es aproximadamente un 32 % más rápida y consume un 41 % menos de energía. Frente al modelo INT4 en GPU: KL 0,067 y mismo token top en 222/256 posiciones; en 380 elementos emparejados (GSM8K, CMMLU, HumanEval+, IFEval), 339 aciertos frente a 340 (−0,3 puntos, IC del 95 % de −2,0 a +1,4); en nueve prompts de 8K–30K, KL 0,036, mismo token top en 538/576 posiciones y código de acceso recordado 9/9.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K con puntuaciones absolutas) en la información disponible.

## Requisitos de hardware

- Solo Apple silicon con 32 GB unificados; solo se ha probado en un M6.
- macOS 27 con Core AI, Xcode command line tools y Python 3.12 (o `uv`).
- Disco: ~32 GB para las tres descargas (modelo ANE, MLX INT4 de 17,4 GB y drafter DFlash-2 de 1,9 GB) y más de 20 GB libres para la caché de compilación.
- Memoria pico observada: 24,8 GB (solo GPU) a 30,5 GB (ANE con árbol, prompts de 8K–30K), con muy poco margen sobre los 32 GB.
- Despliegue: únicamente mediante el repositorio `github.com/luokelabs/glimmer1.5-30b-ane`; los paquetes `.aimodel` no cargan en transformers, MLX ni llama.cpp. El runtime se apoya en ANEMLL Forge (MIT) y mlx-vlm (MIT).
- Primera carga: compila el modelo para el Mac y tarda varios minutos; cargas posteriores, segundos.
- Throughput y latencia: ver tabla de benchmarks (22,8–30,5 tok/s en decode; 222–280 tok/s en prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento / inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B CoreAI ANE (este) | 30B | 32K | INT4, tabla de 16 entradas | ANE: 22,8–30,5 tok/s; GPU: 13,2–18,2 tok/s | Apache-2.0 + política de uso de Meta | Hugging Face + repo de código (research) |
| `meta-models/Muse-Glimmer-1.5-30B-INT4` (base) | 30B | no disponible en la ficha | INT4 (QAT) | Referencia de calidad: 340/380 en el conjunto de comparación | no disponible en la ficha | Hugging Face |
| `Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX` | 30B | no disponible en la ficha | INT4 (QAT), formato MLX | Convierte byte-idéntico al INT4 original; ejecuta en GPU MLX | no disponible en la ficha | Hugging Face |

No se dispone en la información proporcionada de alternativas de otra familia con datos verificables para una comparación cuantitativa.

## Limitaciones y advertencias

- Solo funciona en Macs de 32 GB, con muy poca memoria libre (pico de 30,5 GB en prompts largos).
- Contexto máximo de 32K tokens; la primera versión (`4k-only`) solo admitía 4K.
- No hay benchmark de tareas de contexto largo: la evidencia se limita a la recuperación de códigos de acceso plantados y a métricas de divergencia.
- Solo texto: no incluye el codificador de visión.
- Decodificación greedy únicamente; no hay interfaz de chat ni servidor.
- Velocidad y energía medidas en una sola máquina; no se ha probado en hardware distinto de un M6.
- La ANE solo gana en decodificación: en prefill es hasta un 20 % más lenta entre 8K y 30K tokens, y solo termina antes a 30K si la respuesta supera los ~770 tokens.
- No se ha comparado con el modelo sin cuantizar, por lo que el efecto real de la cuantización INT4 y del reajuste a tabla de 16 entradas sobre la calidad no está acotado.
- Versión de investigación: sin garantías de soporte ni actualizaciones. El código y el modelo cambiaron juntos; hay que usar versiones emparejadas.
- Licencia Apache-2.0 derivada del modelo de Meta, sujeta a la política de uso de Meta y no destinada a menores de 18 años.
- No afiliada ni respaldada por Meta; el modelo base puede heredar sesgos y riesgo de alucinación propios, no evaluados en esta ficha.
- Cobertura lingüística limitada a inglés y chino.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Muse-Glimmer-1.5-30B-CoreAI-ANE
- Repositorio de código: https://github.com/luokelabs/glimmer1.5-30b-ane
- Metodología y caveats: https://github.com/luokelabs/glimmer1.5-30b-ane/blob/main/docs/results.md
- Conversión MLX base: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- ANEMLL Forge: https://github.com/Anemll/anemll-forge
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
