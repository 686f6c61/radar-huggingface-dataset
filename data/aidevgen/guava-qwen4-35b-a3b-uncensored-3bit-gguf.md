# aidevgen/Guava-Qwen4-35B-A3B-Uncensored-3bit-GGUF

## Resumen
Guava-Qwen4-35B-A3B-Uncensored-3bit-GGUF es una cuantización GGUF de precisión mixta en 3 bits publicada por aidevgen, construida a partir de los pesos abliterated de `mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF`. El modelo deriva de la familia Qwen4-35B-A3B, una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Está pensado para inferencia local en CPU con llama.cpp y el motor propietario aidevgen engine v1.2.7.

La versión Guava mantiene los expertos enrutados sin cambios (excepto la cuantización de sus pesos) y almacena los pesos de lectura obligatoria en los mismos niveles que Mango, lo que reduce los bytes leídos por token respecto al archivo original. El autor reporta un tamaño de descarga de 27,70 GB y un consumo de memoria de 18,0 GB tras una sesión corta. El modelo está desalineado de seguridad: la abliteración elimina los rechazos incorporados, lo que implica que su contenido es responsabilidad de quien lo ejecuta.

Guava forma parte de un conjunto de tres variantes (Papaya en 4 bits, Guava en 3 bits y Lychee en 2 bits) y está optimizado para decodificación especulativa mediante cabeza MTP y decodificación draft. Su relevancia radica en permitir ejecutar un modelo MoE de ~35B en un PC sin GPU dedicada, sacrificando calidad (perplejidad de 4,56 en el texto de prueba del autor) frente a la variante de 4 bits (3,86).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B; cuantización GGUF de precisión mixta (expertos en IQ3_S) |
| Parámetros totales | Aproximadamente 35B (según el nombre del modelo; cifra no verificada por el autor) |
| Parámetros activos | Aproximadamente 3B (según el nombre del modelo; cifra no verificada por el autor) |
| Longitud de contexto | No especificada en la model card; la configuración de ejemplo usa `-c 8192` (ampliable a 16384, 32768, etc.) |
| Tipos de cuantización | GGUF de precisión mixta; expertos enrutados en IQ3_S, pesos de lectura obligatoria en los niveles de Mango; caché KV en q4_0; cabeza MTP en Q5_K |
| Idiomas soportados | Inglés (en) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF en dos partes (`Guava-Qwen4-35B-A3B-00001-of-00002.gguf` y `00002-of-00002`) |

## Arquitectura y entrenamiento
El modelo tiene una arquitectura Mixture of Experts con enrutado de expertos, heredada de la familia Qwen4-35B-A3B: de los ~35B parámetros totales, solo ~3B están activos por token. La cuantización de aidevgen es de precisión mixta: los expertos enrutados (que representan la mayor parte del peso) se almacenan en IQ3_S y los pesos de lectura obligatoria (embeddings, capas de atención compartida, etc.) se mantienen en un nivel superior, igual que en la variante estándar Mango. El paquete GGUF incluye además un archivo `mtphead-Qwen4-35B-A3B-Q5_K.gguf` (cabeza de predicción mult-token) y un vocabulario de draft (`draft_vocab_65536.txt`), empleados para decodificación especulativa con `--spec-type draft-mtp`.

El autor no detalla la composición del entrenamiento, el número de tokens, ni si hubo RLHF o DPO. Lo que sí documenta es el proceso de cuantización: los expertos enrutados se recalcularon desde los pesos abliterated de `mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF`, manteniéndolos sin cambios respecto del original salvo la cuantización. La abliteración pertenece al autor upstream y se propaga a esta cuantización.

## Capacidades
- Generación de texto en inglés (el único idioma declarado en la model card).
- Razonamiento y uso conversacional compatibles con `llama.cpp` y con el formato de chat Jinja (`--jinja`).
- Decodificación especulativa mediante cabeza MTP y draft token prediction, activada en la configuración recomendada.
- Ejecución en CPU sin GPU (`-ngl 0`, `-dev none`).
- Capacidades multilingües: no declaradas más allá del inglés.
- Tool calling / function calling: no documentado en la model card.
- Modo "thinking": no documentado.
- Visión / audio / otras modalidades: no disponibles.

## Casos de uso
- Inferencia local sin GPU: el modelo está optimizado para ejecutarse con `llama-server` en CPU (12 hilos en la máquina de prueba del autor), lo que permite desplegar un MoE de ~35B en un PC sin acelerador dedicado usando los 18 GB de memoria reportados.
- Asistentes de línea de comandos en estaciones de trabajo sin GPU: el paquete GGUF y el script de inicio de aidevgen se descargan y ejecutan localmente, lo que lo hace apto para entornos con restricciones de red o de privacidad.
- Experimentación en investigación lingüística: al ser una variante abliterated, sirve para estudiar cómo la eliminación de rechazos afecta a distribución de respuestas, calibración y tasa de alucinación frente a la versión estándar Mango.
- Evaluación de cuantizaciones en pipelines de la familia aidevgen: el autor compara Papaya (4-bit), Guava (3-bit) y Lychee (2-bit) sobre el mismo conjunto de pesos, lo que permite usar el trío para analizar el compromiso entre calidad (perplejidad 3,86 / 4,56 / 5,22) y memoria (23,7 / 18,0 / 14,6 GB).
- Prototipado de chats locales mult-turno: la configuración de ejemplo fija `-c 8192` con caché KV cuantizada en q4_0; con `--cache-ram 8192` se resuelve un contexto conversacional moderado, ampliable a 16k/32k aumentando memoria.
- Benchmarks internos de cuantización: el autor incluye una prueba de 20 preguntas (19/20 en Guava) que el desarrollador puede reproduir para validar el binario o el hardware antes de desplegar.

## Benchmarks y rendimiento
Según los datos que el autor publica en la model card (no se han publicado benchmarks estándar como MMLU, HumanEval o GSM8K):

| Métrica | Papaya (4-bit) | Guava (3-bit) | Lychee (2-bit) |
|---|---|---|---|
| Tamaño de descarga | 33,36 GB | 27,70 GB | 24,26 GB |
| Memoria tras sesión corta | 23,7 GB | 18,0 GB | 14,6 GB |
| Bytes leídos por token | 2,05 GB | 1,88 GB | 1,77 GB |
| Perplejidad en texto de prueba | 3,86 | 4,56 | 5,22 |
| Prueba de 20 preguntas | 20/20 | 19/20 | 19/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no aplica en la configuración recomendada, que ejecuta en CPU (`-ngl 0`, `-dev none`). Memoria del sistema estimada: 18 GB tras sesión corta; se recomienda espacio libre suficiente para los ~29 GB totales de descarga (incluye драfter head y archivos auxiliares).
- GPU recomendadas: no se especifican; el autor no documenta uso con GPU. Al tratarse de una cuantización de expertos IQ3_S y `-ngl 0`, el paquete está pensado para CPU.
- Compatibilidad con GPU de consumo: no documentada por el autor.
- Opciones de despliegue: `llama-server` del motor aidevgen engine v1.2.7 (Windows/Linux, un único descarga); no se documentan vLLM, TGI ni Ollama. El formato GGUF permite, en general, su uso con llama.cpp, pero el autor solo verificó aidevgen engine v1.2.7.
- Latencia y throughput: el autor no publica tiempos por token ni tokens por segundo; solo reporta los "bytes leídos por token" indicados arriba (2,05 / 1,88 / 1,77 GB para Papaya / Guava / Lychee) y aclara que se trata de una cuenta, no de una velocidad.

## Comparativa con modelos similares

| Modelo | Bits expertos | Descarga | Memoria tras sesión | Perplejidad | Licencia |
|---|---|---|---|---|---|
| Papaya-Qwen4-35B-A3B-Uncensored-GGUF | 4-bit (Q4_K) | 33,36 GB | 23,7 GB | 3,86 | aidevgen-community-license-1.0 |
| Guava-Qwen4-35B-A3B-Uncensored-3bit-GGUF | 3-bit (IQ3_S) | 27,70 GB | 18,0 GB | 4,56 | aidevgen-community-license-1.0 |
| Lychee-Qwen4-35B-A3B-Uncensored-2bit-GGUF | 2-bit (IQ2_S) | 24,26 GB | 14,6 GB | 5,22 | aidevgen-community-license-1.0 |
| Mango-Qwen4-35B-A3B-GGUF (versión estándar) | no disponible | no disponible | no disponible | no disponible | no disponible |

Las tres variantes comparten los pesos de lectura obligatoria, la cabeza draft y la tabla de n-gramas; solo cambian los expertos enrutados. No se dispone de comparación frente a cuantizaciones de terceros en la información proporcionada.

## Limitaciones y advertencias
- Contenido sensible: la abliteración elimina los rechazos incorporados del modelo. No está alineado con criterios de seguridad y lo que genera es responsabilidad del usuario.
- Idiomas: soporte declarado únicamente en inglés.
- Licencia: aidevgen-community-license-1.0 (etiquetada como `other` en Hugging Face). Es una licencia específica del autor, no una licencia estándar de código abierto; el uso comercial puede estar sujeto a restricciones no detalladas en la información disponible.
- Calidad reducida por cuantización: la perplejidad de Guava (4,56) es notablemente peor que la de Papaya (3,86) según el autor, y la prueba de 20 preguntas arroja 19/20 frente a 20/20 de la variante de 4 bits.
- Alucinación: no documentado; no hay datos específicos sobre tasa de alucinación.
- Compatibilidad: el autor solo verificó el paquete con aidevgen engine v1.2.7 sobre `llama-server`; otras herramientas (vLLM, TGI, Ollama) no se han probado.
- Configuración: los valores de `-t 12` y `--dld-profile balanced` son los de la máquina de prueba; deben adaptarse a cada equipo.
- El número de parámetros (35B totales / 3B activos) proviene del nombre del modelo y no está verificado por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/aidevgen/Guava-Qwen4-35B-A3B-Uncensored-3bit-GGUF
- Modelo base: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF
- Variante 4-bit (Papaya): https://huggingface.co/aidevgen/Papaya-Qwen4-35B-A3B-Uncensored-GGUF
- Variante 2-bit (Lychee): https://huggingface.co/aidevgen/Lychee-Qwen4-35B-A3B-Uncensored-2bit-GGUF
- Versión estándar (Mango): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Web del autor: https://aidevgen.org
- Motor aidevgen engine (GitHub): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
