# 314rock/lilstressor-uk-prk

## Resumen

LilStressor-uk PRK es una exportación cuantizada tras entrenamiento (PTQ) del modelo `skypro1111/lilstressor-uk` (`v22_pure`, denso de 8 capas y 22,59 M de parámetros de inferencia), original de Serhii Kravchenko. Resuelve la asignación automática de acento léxico en ucraniano mediante clasificación de tokens: dado un texto en ucraniano, predice la posición del acento en cada palabra, incluyendo homógrafos y heterónimos que cambian de significado según la sílaba acentuada. Es el tipo de componente que necesita un sistema TTS para pronunciar correctamente palabras ambiguas.

La relevancia de esta variante está en el formato y el tamaño: frente a los 86,71 MiB del ONNX FP32 oficial, el contenedor PRK v1 ocupa entre 12,39 y 23,11 MiB según la variante, con una huella de memoria máxima de 22,27-22,77 MiB y latencias de 4,34-4,42 ms por frase en un hilo de CPU. Está pensada para ejecutarse en local, sin red, y también compilada a WebAssembly (módulo de 235,2 KiB), lo que la hace adecuada para pipelines TTS y aplicaciones de escritorio o web.

El modelo solo soporta ucraniano y solo realiza etiquetado de tokens sobre estrés silábico; no es un modelo generativo ni multilingüe. La conversión no reentrena ni ajusta pesos: las escalas de activación SmoothQuant se calibraron sobre validación reservada y se verificaron una sola vez sobre benchmarks públicos congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denso de 8 capas con codificador `CharWordEncoder` por palabra (sin relleno); ID de arquitectura PRK v1 `ARCH_LILSTRESSOR_V1 = 4` |
| Parametros totales | 22,59 M (parámetros de inferencia del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks reportan frases y pares entre frases, sin ventana declarada) |
| Tipos de cuantizacion | W4A8 con SmoothQuant (compact: Q4/Q8 SQ0.5), All-Q4 con SmoothQuant (small), Q8 (quality) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | PRK v1 (archivo `.prk` autocontenido); también módulo WASM de 235,2 KiB con relaxed-simd |
| Variantes y tamano | Compact 12,92 MiB; Small 12,39 MiB; Quality 23,11 MiB |
| Pipeline | token-classification |
| Libreria | p-run |

## Arquitectura y entrenamiento

El modelo base `skypro1111/lilstressor-uk` es una red densa de 8 capas con 22,59 M de parámetros, orientada a etiquetar la sílaba acentuada de cada palabra ucraniana. Esta versión no cambia la arquitectura ni reentrena: aplica cuantización posterior al entrenamiento sobre los pesos del modelo base, con escalas de activación SmoothQuant calibradas exclusivamente en frases de validación reservadas. Las etiquetas `model-index` de la model card usan el nombre `lilstressor-uk-v22-prk-compact`, así que el autor presenta las variantes como exportaciones del mismo modelo upstream con distintas configuraciones de bits.

La innovación técnica declarada está en la ejecución, no en el entrenamiento. El `CharWordEncoder` procesa cada palabra empaquetada sin relleno y los kernels enteros AVX2 (W4A8 y W8A7) sustituyen a las operaciones en coma flotante. El resultado son tres variantes de compromiso entre exactitud y tamaño: Quality (Q8) reproduce el FP32 con un delta Float de 0,00 pp, mientras que Compact y Small (Q4/Q8 y All-Q4, ambas con SmoothQuant) quedan entre 0,15 y 0,17 pp por debajo en UK-StressBench v1.0.2. El modelo se distribuye para el runtime P-Run, que en la versión `v0.1.0-alpha` no carga todavía `lilstressor-v1`; hace falta una actualización pendiente del runtime.

## Capacidades

- Predicción de la Sílabo acentuada en palabras ucranianas individuales y en frases cortas (99,38% de exactitud en frases cortas según la model card).
- Resolución de homógrafos y heterónimos, la parte difícil del problema: Macro-F1 de 99,29 en homógrafos de cabeza y 97,29 en cola larga.
- Generalización a palabras fuera de vocabulario y nombres propios (99,77% de exactitud, 439/440 exactos según el autor).
- Robustez ante ruido en la entrada (99,58% de exactitud).
- Razonamiento discursivo limitado entre frases: 81,82% en pares estrictos de discurso entre oraciones, claramente por debajo del resto de métricas.
- Ejecución offline: binario Rust sin dependencias, sin llamadas a red y sin `config.json` externo del modelo.
- Empaquetado a WebAssembly con módulo de 235,2 KiB y 256/256 de paridad con nativo.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio. Es exclusivamente un modelo de etiquetado de tokens.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo marca el acento de cada palabra antes de enviar el texto al sintetizador, lo que corrige la pronunciación de homógrafos que un diccionario estático no puede desambiguar por contexto. Encaja por su latencia de 4,34-4,42 ms por frase en un hilo.
- Aplicaciones de escritorio offline: al ser un binario Rust sin dependencias con 22,27-22,77 MiB de memoria máxima, se puede añadir como componente de un editor de texto o lector de documentos que resalte la sílaba tónica sin conexión.
- Extensiones y aplicaciones web en el navegador: el módulo WASM de 235,2 KiB con 19,1-30,0 MiB de memoria lineal permite acentuar texto en cliente sin servidor, con 11,97-12,28 ms de mediana.
- Material didáctico de ucraniano: generar automáticamente versiones acentuadas de textos para estudiantes, aprovechando el 99,84% de exactitud en palabras no ambiguas y el 99,77% en nombres propios y OOV.
- Normalización previa en pipelines de conversión texto-a-voz embebidos: integrar la cuantización Compact (12,92 MiB) en dispositivos con poca RAM donde el ONNX FP32 de 86,71 MiB no cabe con holgura.
- Penalización de vocabulario en conjunto: el modelo se complementa con `lilnormalizer-uk-prk` del mismo autor, que se encarga de normalizar el texto antes de acentuar.
- Evaluación comparativa de cuantización: el repositorio sirve como referencia reproducible de PTQ con SmoothQuant, con métricas antes y después sobre benchmarks congelados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el modelo `lilstressor-uk-v22-prk-compact`:

| Benchmark | Metrica | Valor |
|---|---|---|
| UK-StressBench v1.0.2 | Composite Score (P-Run Compact Q4/Q8 SQ0.5) | 96,20 |
| UK-StressBench v1.0.2 | Head Homographs Macro-F1 | 99,29 |
| UK-StressBench v1.0.2 | Longtail Homographs Macro-F1 | 97,29 |
| UK-StressBench v1.0.2 | Short Phrases Accuracy | 99,38 |
| UK-StressBench v1.0.2 | Discourse Cross-Sentence Strict Pair | 81,82 |
| UK-StressBench v1.0.2 | Unambiguous Word Accuracy | 99,84 |
| UK-StressBench v1.0.2 | OOV & Names Accuracy | 99,77 |
| UK-StressBench v1.0.2 | Robustness (Noise) Accuracy | 99,58 |
| UNLP 2025 Ukrainian Word Stress | Official Macro-F1 (Heteronyms) | 81,57 |
| UNLP 2025 Ukrainian Word Stress | PR#3 Macro-F1 (Doublet-Aware) | 87,67 |
| UNLP 2025 Ukrainian Word Stress | Heteronym Accuracy | 93,35 |

Rendimiento de ejecución declarado por el autor frente al ONNX FP32 oficial (AMD Ryzen 9 5950X, solo CPU, ONNX Runtime 1.32.0):

| Magnitud | P-Run PRK | ONNX FP32 |
|---|---|---|
| Tamano en disco | 12,39-12,92 MiB (Compact/Small), 23,11 MiB (Quality) | 86,71 MiB |
| Memoria maxima (Peak Working Set) | 22,27-22,77 MiB | 165,43 MiB |
| Inferencia (1 hilo) | 4,34-4,42 ms | 13,94 ms |
| Inferencia (4 hilos) | 2,46-2,50 ms | 10,98 ms |
| Carga en frio | 3,8-4,7 ms | 510-544 ms |

## Requisitos de hardware

- VRAM: no aplica, funciona íntegramente en CPU. La memoria maxima declarada es de 22,27-22,77 MiB (Compact/Small).
- GPU: no se publican requisitos ni pruebas en GPU; el autor declara ejecución exclusivamente en CPU.
- GPU de consumo: innecesaria; cabe en la memoria de cualquier máquina de escritorio o portátil actual.
- Despliegue: runtime P-Run (binario Rust sin dependencias) para nativo, y módulo WASM con relaxed-simd para navegador; el formato no está soportado por vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,34-4,42 ms por frase en un hilo y 2,46-2,50 ms en cuatro hilos; 11,97-12,28 ms de mediana en WebAssembly, un orden de magnitud más rápido que el ONNX FP32 en un hilo.
- Carga: 3,8-4,7 ms en frío, unas 120 veces menor que la inicialización de una sesión de ONNX Runtime (510-544 ms).
- Compatibilidad del runtime: requiere la próxima actualización de P-Run que añade soporte a `lilstressor-v1`; los binarios `p-run v0.1.0-alpha` anteriores solo cargan modelos TTS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LilStressor-uk PRK (esta ficha) | 22,59 M | no disponible | UK-StressBench 96,20; UNLP 2025 Macro-F1 81,57 (declarado, no verificado) | Apache 2.0 | Hugging Face, formato PRK v1, runtime pendiente |
| `skypro1111/lilstressor-uk` (ONNX FP32, upstream) | 22,59 M | no disponible | Línea base del anterior; Quality iguala FP32 con 0,00 pp de delta Float | Apache 2.0 | Hugging Face, ritmo ONNX Runtime |
| `314rock/lilnormalizer-uk-prk` | no disponible | no disponible | no disponible | Apache 2.0 (según tags del autor) | Hugging Face, formato PRK; tarea distinta (normalización de texto) |
| `314rock/holostts-prk` | no disponible | no disponible | no disponible | Apache 2.0 (según tags del autor) | Hugging Face, formato PRK; tarea TTS |

El único comparable directo con datos de rendimiento es el propio modelo upstream en ONNX FP32: misma precisión (en el Quality) con 6,7-7,0 veces menos tamaño y 3,2-4,5 veces menos latencia en CPU. No se dispone de resultados de modelos competidores de acentuación ucraniana en la información de esta ficha.

## Limitaciones y advertencias

- Cobertura limitada a un único idioma: ucraniano. No debe usarse para otros idiomas eslavos aunque compartan alfabeto.
- Tarea restringida: solo etiquetado de estrés silábico; no es un modelo generativo ni soporta conversación, tool calling ni agentes.
- Rendimiento claramente inferior en dependencias entre frases: 81,82% en pares estrictos de discurso frente a más del 96% en el resto de métricas de UK-StressBench.
- Macro-F1 oficial de 81,57 en heterónimos del UNLP 2025: la desambiguación de palabras ambiguas sigue siendo el cuello de botella para aplicaciones críticas.
- Todos los benchmarks de la model card están marcados como `verified: false`; son resultados declarados por el autor, no validados de forma independiente.
- La cuantización Q4 puede introducir degradación adicional en dominios no cubiertos por la validación (por ejemplo, texto literario o nombres muy poco frecuentes); el autor solo verificó sobre benchmarks congelados.
- Requiere una versión de P-Run aún no publicada (`lilstressor-v1`); los binarios `v0.1.0-alpha` solo cargan modelos TTS.
- Licencia Apache 2.0 compatible con uso comercial, pero conviene conservar la atribución a los autores del modelo base y de la conversión.
- El repositorio registra 0 descargas y 0 likes en el momento de redactar la ficha: el soporte de la comunidad es inexistente y la madurez del formato PRK v1 aún está por demostrar.
- No se han publicado detalles sobre composición del dataset de entrenamiento, volumen de tokens ni técnica de calibración más allá de "validación reservada".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/314rock/lilstressor-uk-prk
- Modelo base: https://huggingface.co/skypro1111/lilstressor-uk
- Repositorio GitHub del modelo base: https://github.com/skypro1111/lilstressor-uk
- Repositorio GitHub de P-Run: https://github.com/314rock/P-Run
- LilNormalizer v11 PRK: https://huggingface.co/314rock/lilnormalizer-uk-prk
- HolosTTS PRK: https://huggingface.co/314rock/holostts-prk
- Dataset de entrenamiento del modelo base: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Benchmark UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
