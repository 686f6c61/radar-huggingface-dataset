# haruuuuu-1256/sweet-zenz-v1-small

## Resumen

sweet-zenz-v1-small es un modelo de conversión de kana a kanji (かな漢字変換) derivado por fine-tuning de Miwa-Keita/zenz-v3.1-small. Lo desarrolla el usuario haruuuuu-1256 y está pensado para integrarse en Zenzai, el motor de conversión de la aplicación de teclado japonesa AzooKey. Con aproximadamente 90,45 millones de parámetros, es un modelo pequeño y especializado, no un LLM de propósito general: su única tarea es recibir una lectura en katakana junto con contexto por la izquierda y producir la cadena en japonés correcta.

La relevancia del modelo está en el ajuste fino selectivo sobre el modelo base. Mantiene la precisión general de zenz-v3.1-small (87,0 en AJIMEE-Bench, idéntico al original) pero mejora de forma medible en áreas concretas: desambiguación de homófonos (64,7 frente a 61,3), terminología de VRChat y modificación de avatares (94,3 frente a 84,8), jerga de internet (95,0 frente a 92,5) y cadenas alfanuméricas como RTX 5090 o Q4_K_M (56,7 frente a 50,0). Es, por tanto, un modelo de nicho orientado a usuarios japoneses con vocabulario técnico y de comunidad.

La arquitectura es GPT-2 (transformer decoder-only) con 90,45 M de parámetros, licencia CC BY-SA 4.0 y pesos en safetensors (bf16) más una variante GGUF con cuantizaciones Q8_0 y Q5_K_M. El repo ocupa 0,2 GB y el modelo se distribuye también en una versión destilada xsmall de 22,5 M de parámetros, además de las revisiones v1.1 y v1.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 90.450.432 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (contexto izquierdo de hasta 40 caracteres en el formato de prompt) |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 y Q5_K_M (GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bf16), GGUF (ggml-model-Q8_0.gguf, ggml-model-Q5_K_M.gguf) |
| Modelo base | Miwa-Keita/zenz-v3.1-small |
| Tamano del repositorio | 0,2 GB |
| Pre-tokenizer GGUF | gpt2-small-japanese-char |

## Arquitectura y entrenamiento

El modelo es un GPT-2 de 90,45 M de parámetros afinado sobre zenz-v3.1-small, que a su vez es un modelo de conversión kana-kanji. El formato de prompt es el de zenz-v3: corchete de apertura, contexto izquierdo de hasta 40 caracteres, corchete de cierre, entrada en katakana, separador y resultado de conversión, terminado en el token de fin de secuencia. El tokenizador GGUF emplea el pre-tokenizer gpt2-small-japanese-char, el mismo que los GGUF oficiales de zenz-v3.1, y el modelo está pensado para ejecutarse con llama.cpp a través de Zenzai, no con el llama.cpp upstream.

El entrenamiento se hizo en dos fases. Primero, SFT sobre aproximadamente 420.000 pares de conversión construidos a partir de datos públicos con licencia explícita (Wikipedia japonesa, Wiktionary, SudachiDict, RealPersonaChat, documentación de MDN, Python, Kubernetes, Transformers y otros), mezclados con 155.000 ejemplos de auto-destilación generados por el propio modelo base para preservar sus convenciones de escritura. En esta fase se desactivó el dropout (0,1 en la configuración de zenz-v3.x) porque su activación disparaba la pérdida sobre las salidas propias. Después, GRPO con 8 muestras por prompt, recompensa por coincidencia con la referencia (tolerando variantes de escritura y con bonus por coincidencia exacta), penalización por salidas degeneradas (sin EOS o UTF-8 inválido) y regularización KL hacia el modelo base con β=0,1 durante 500 pasos. Las lecturas de entrada se asignaron con SudachiPy y SudachiDict full (2026-10-15), con fijación manual de lectura para algunos términos.

## Capacidades

- Conversión de kana a kanji: transforma lecturas en katakana en texto japonés con la ortografía kanji correcta.
- Desambiguación de homófonos: distingue pares como 務める/勤める, 伯父/叔父 y 開放/解放.
- Terminología de VRChat y modificación de avatares.
- Vocabulario de LLM locales y términos de IA.
- Jerga de internet y coloquialismos japoneses (それな, ｗ).
- Nombres propios y cadenas alfanuméricas mixtas (RTX 5090, Q4_K_M).
- Términos de diccionario poco frecuentes y nombres propios.
- Uso con contexto izquierdo de hasta 40 caracteres para desambiguar según el texto previo.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un modelo de una sola tarea.

## Casos de uso

- Motor de entrada japonés en escritorio y móvil: integrado en Zenzai dentro de AzooKey, convierte lecturas en tiempo real con latencia baja gracias a sus 90 M de parámetros y a la cuantización Q8_0.
- Desambiguación en textos técnicos: al procesar documentación de Python, Kubernetes o MDN en japonés, el modelo elige la grafía correcta de términos técnicos y homófonos frecuentes en ese dominio (92,2 frente a 90,2 del base).
- Comunidades de VRChat y creadores de avatares: convierte correctamente nombres de worlds, prefijos de assets y terminología de modificación de avatares, con una mejora de 9,5 puntos sobre el modelo base en el conjunto de evaluación del autor.
- Chats y foros con jerga: al escribir en registros coloquiales, mantiene la fidelidad de expresiones como それな o ｗ sin degradar la conversión estándar.
- Nombres de productos y hardware: convierte cadenas como RTX 5090 o Q4_K_M con coincidencia exacta superior a la del modelo base, útil en foros de hardware y guías de cuantización.
- Corrección de texto japonés en pipelines de preprocesado: como paso de normalización de lecturas a kanji antes de alimentar otros modelos o índices de búsqueda.
- Aplicaciones de accesibilidad: entrada por voz o romaji convertida a japonés escrito en dispositivos de gama baja, gracias al reducido consumo de memoria del modelo cuantizado.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy. La métrica es coincidencia tolerando variantes de escritura (kana/kanji, letras latinas/katakana, cifras, espacios), salvo en la fila de alfanuméricos, que exige coincidencia exacta con espacios.

| Evaluacion | zenz-v3.1-small | sweet-zenz-v1-small | Q8_0 | Q5_K_M |
|---|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacta) | 87,0 | 87,0 | 87,0 | 85,5 |
| zenz-v2.5-dataset Wikipedia (2.000) | 84,6 | 84,6 | 84,7 | 84,5 |
| JWTD homófonos (1.000) | 61,3 | 64,7 | 65,2 | 63,4 |
| JWTD homófonos, texto largo (300) | 52,0 | 56,3 | 55,7 | 56,3 |
| VRChat (105 frases, autor) | 84,8 | 94,3 | 92,4 | 94,3 |
| Jerga de internet (40 frases, autor) | 92,5 | 95,0 | 95,0 | 95,0 |
| Alfanuméricos (30 frases, autor, exacta) | 50,0 | 56,7 | 56,7 | 53,3 |
| Wiktionary | 81,6 | 83,8 | 83,8 | 84,4 |
| Wikipedia subcultura | 82,4 | 84,8 | 84,4 | 84,4 |
| Wikipedia artículos nuevos (2024+) | 76,6 | 79,0 | 78,8 | 78,4 |
| Documentación técnica (MDN / Python docs) | 90,2 | 92,2 | 92,2 | 91,8 |
| Nombres propios | 64,6 | 65,2 | 65,2 | 65,0 |
| Terminología de LLM locales (46 frases, autor) | 84,8 | 82,6 | 82,6 | 84,8 |

El autor advierte que los conjuntos propios son pequeños (en terminología de LLM locales, una sola frase mueve unos 2 puntos) y que, aunque las frases de evaluación se escribieron por separado de las de entrenamiento, el vocabulario se solapa parcialmente.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en bf16 para los 90,45 M de parámetros; en torno a 0,1 GB con Q8_0 y algo menos con Q5_K_M.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: llama.cpp a través de Zenzai (vía prevista por el autor), con los GGUF Q8_0 (recomendado) o Q5_K_M. Los pesos safetensors son compatibles con Transformers. El GGUF no se abre con el llama.cpp upstream por el pre-tokenizer personalizado.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por conversión en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE-Bench | Homofonos JWTD | VRChat | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| sweet-zenz-v1-small | 90,45 M | contexto izq. 40 caracteres | 87,0 | 64,7 | 94,3 | CC BY-SA 4.0 | HF (safetensors + GGUF) |
| zenz-v3.1-small (base) | aprox. 90 M | contexto izq. 40 caracteres | 87,0 | 61,3 | 84,8 | CC BY-SA 4.0 (según modelo base) | HF |
| sweet-zenz-v1-xsmall | aprox. 22,5 M | contexto izq. 40 caracteres | no disponible | no disponible | no disponible | CC BY-SA 4.0 | HF (safetensors + GGUF) |
| sweet-zenz-v1.2-small | aprox. 90 M | contexto izq. 40 caracteres | no disponible | no disponible | no disponible | CC BY-SA 4.0 | HF (safetensors + GGUF) |

La comparación con modelos de conversión kana-kanji de otros desarrolladores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no es un LLM conversacional ni sirve para generación libre, código, matemáticas o razonamiento general.
- Solo japonés: no hay soporte multilingüe; las entradas deben estar en katakana y el contexto en japonés.
- Contexto izquierdo limitado a 40 caracteres, lo que restringe la desambiguación en textos muy largos.
- Riesgo de conversiones erróneas en términos poco frecuentes o nombres propios: la puntuación en nombres propios es de 65,2, solo 0,6 puntos por encima del base.
- La terminología de LLM locales empeora ligeramente respecto al base (82,6 frente a 84,8), lo que sugiere un cierto olvido catastrófico en ese dominio.
- Sesgos: el ajuste prioriza vocabulario de comunidades concretas (VRChat, jerga de internet); puede favorecer grafías coloquiales en contextos formales.
- Riesgo de alucinación de grafías: el modelo puede producir kanji plausibles pero incorrectos en lecturas ambiguas no cubiertas por el entrenamiento.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir bajo la misma licencia las obras derivadas; conviene revisar la compatibilidad en productos comerciales cerrados.
- El GGUF requiere el llama.cpp modificado de Zenzai; no funciona con el llama.cpp upstream.
- El autor no publica cifras de latencia ni throughput, ni una evaluación independiente fuera de sus propios conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small
- Variante GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small-gguf
- Version v1.1: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.1-small
- Version v1.2 (ultima): https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- Version xsmall destilada: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
- Dataset del modelo base: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Zenzai (AzooKey): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
- Dataset de errores de entrada de Wikipedia japonesa v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
