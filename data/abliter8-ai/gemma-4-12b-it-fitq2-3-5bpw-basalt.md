# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT

## Resumen
`Gemma-4-12B-it-FITQ2-3.5bpw-BASALT` es un paquete de pesos cuantizados del modelo `google/gemma-4-12B-it` de Google, preparado por `abliter8-ai` para su motor de inferencia Basalt. Se trata de una cuantización FITQ 2.0 a 3,5 bits por peso (bpw) con asignación Trellis sobre 328 matrices, empaquetada en un único contenedor nativo `.basalt` de 8,03 GB (7,48 GiB) que incluye embeddings en BF16 mapeados y un drafter asistente de 4 capas en `F8_E4M3` para decodificación especulativa.

El modelo base tiene 11.960 millones de parámetros, acepta texto, imagen y audio como entrada y dispone de una ventana de contexto de 262.144 tokens. La versión cuantizada está orientada a ejecución en GPU de consumo y en sistemas unificados como GB10, con velocidades de decodificación registradas de 91,2 tok/s en una RTX 5070 Ti y de 51,3 tok/s en GB10.

Su relevancia radica en que permite ejecutar un modelo multimodal de 12B con contexto muy largo en 16 GB de VRAM, aunque el compromiso de compresión es notable: la perplejidad sube de 20,8800 (referencia BF16) a 22,5146 y el KLD medio es 0,3646, sensiblemente peor que el de la variante de 4,5 bpw (KLD 0,0703). La model card recomienda explícitamente esta última si hay VRAM para unos 8,6 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: `google/gemma-4-12B-it`); empaquetado con cuantización FITQ 2.0 Trellis y drafter especulativo de 4 capas en `F8_E4M3` |
| Parametros totales | 11.960 millones (modelo base) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); ejecuciones registradas con 8.192 y 16.384 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw; códigos por matriz: `fitq_fq2` (121), `fitq_q3k5` (72), `fitq_q4k6` (69); embeddings BF16 mapeados; drafter `F8_E4M3` |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | apache-2.0 en el repositorio; enlace a licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | contenedor nativo `.basalt` (un archivo de 8,03 GB / 7,48 GiB, LFS); librería `basalt` |
| Modalidades de entrada | texto, imagen y audio |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento
El checkpoint de partida es `google/gemma-4-12B-it`, un modelo de 11,96B parámetros que recibe texto, imagen y audio y mantiene una ventana de contexto de 262.144 tokens. Este repositorio no entrena un modelo nuevo: redistribuye los pesos del checkpoint en el formato nativo del motor Basalt con cuantización FITQ 2.0 a 3,5 bpw, aplicada mediante una asignación Trellis sobre 328 matrices con tres tipos de código distintos según la sensibilidad de cada matriz.

El paquete incluye además un drafter asistente de 4 capas cuantizado en `F8_E4M3` que habilita decodificación especulativa dentro del propio motor, lo que explica las tasas de decodificación registradas en GPU de consumo. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se documenta si la cuantización se calibró con un conjunto específico ni cómo se midió la matriz KLD.

## Capacidades
- Generación de texto con ventana de contexto de hasta 262.144 tokens en el modelo base.
- Comprensión de imágenes como entrada (pipeline `image-text-to-text`).
- Procesamiento de audio como entrada, según la model card del base.
- Decodificación especulativa con drafter asistente integrado en el contenedor.
- Razonamiento matemático y generación de código, con rendimiento degradado en el modelo base (MATH 3/10, LCB 3/10 en la evaluación uniforme de 4K descrita).
- Seguimiento de instrucciones (IFEval 7/10 en la evaluación uniforme de 4K).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles en la información proporcionada.
- Soporte de agentes: la model card remite a `AGENTS.md` para la configuración, pero no detalla capacidades de agentes.
- Modo thinking, visión avanzada o salidas de audio: no disponibles en la información proporcionada.

## Casos de uso
- **Asistencia multimodal en local con GPU de consumo**: en una RTX 5070 Ti de 16 GB se pueden procesar entradas de imagen y texto con un modelo de 12B a 91,2 tok/s, suficiente para prototipado de aplicaciones de descripción de imagen o extracción de información de capturas.
- **Procesamiento de documentos largos sin recortar**: la ventana de 262.144 tokens del base permite ingerir informes, contratos o transcripciones completas; en las ejecuciones registradas se usaron 8.192 y 16.384 tokens de contexto, así que el usuario debe validar el coste de memoria a contextos mayores.
- **Despliegue en DGX Spark / GB10**: con 128 GB de memoria unificada el modelo corre a 51,3 tok/s en decodificación y 1.615 pp/s en prefill (contexto C12, 146,6 en modo plano), adecuado para servidores de desarrollo en nodo único.
- **Router o filtro previo a modelos mayores**: al ocupar 7,48 GiB en disco y operar a 91+ tok/s, funciona como clasificador o resumidor de bajo coste en pipelines que solo escalan al modelo grande los casos complejos.
- **Generación de código con validación posterior**: la model card advierte que el ruido por debajo de 4,5 bpw degrada matemáticas y código, por lo que este tier debe combinarse con tests automáticos antes de aceptar salidas en pipelines de CI/CD.
- **Evaluación y benchmarking de cuantizaciones**: su PPL y KLD publicados (22,5146 y 0,3646) lo convierten en un punto de comparación útil frente a los tiers de 4,5 bpw y frente a otros motores.
- **Investigación sobre decodificación especulativa**: el contenedor expone la combinación de pesos a 3,5 bpw con un drafter `F8_E4M3`, útil para medir cuánto de la aceleración proviene del drafter frente al motor.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia / nota |
|---|---|---|
| Perplejidad (cuantizado 3,5 bpw) | 22,5146 | BF16 ref: 20,8800 |
| KLD medio | 0,3646 | Mediana 0,1779; p90 0,8523 |
| KLD medio a 4,5 bpw | 0,0703 | Tier superior, ~8,6 GiB |
| Evaluación uniforme 4K | 55,0% (22/40) | MMLU 9/10, IFEval 7/10, MATH 3/10, LCB 3/10 |
| Decodificación RTX 5070 Ti | 91,2 / 140,2 tok/s | Basalt, `spec=8` |
| Decodificación RTX 5060 Ti | 54,9 / 84,4 tok/s | Basalt, `spec=8` |
| Decodificación GB10 | 51,3 / 59,9 tok/s | `C12 146,6`, prefill 1.615 pp/s |
| Variante Heretic 4,5 bpw | 82,5% | Mejora sobre el 80,0% del tier 4,5 bpw |

## Requisitos de hardware
- Tamaño del repositorio: 7,48 GiB (8,03 GB) en 14 archivos; el archivo de pesos único es `Gemma-4-12B-it-FITQ2-3.5bpw-BASALT.basalt`.
- El tamaño descargado no es el requisito de memoria: hay que sumar la caché de contexto y los búferes del motor.
- GPU validadas: RTX 5070 Ti de 16 GB (91,2/140,2 tok/s a 8.192 tokens de contexto), RTX 5060 Ti de 16 GB (54,9/84,4 tok/s), GB10 Grace Blackwell de 128 GB de memoria unificada (51,3/59,9 tok/s a 16.384 tokens).
- Cabe en GPU de consumo de 16 GB; hardware no listado en la matriz está sin probar, no declarado incompatible.
- Motor soportado: Basalt nativo, build `basalt-fitq2-7096f58500`. No se han documentado despliegues en vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: los valores registrados corresponden al motor Basalt en Linux x86_64 y DGX OS 7 (Ubuntu 24.04.4 LTS aarch64, kernel 6.17.0-1031-nvidia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compromiso calidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw-BASALT (este) | 11,96B | 262.144 | KLD 0,3646, eval 4K 55,0%, 91,2 tok/s | apache-2.0 (repo) / licencia Gemma 4 | `.basalt` |
| Gemma-4-12B-it-FITQ2-4.5bpw | 11,96B | 262.144 | KLD 0,0703, eval 4K 80,0%, ~8,6 GiB | apache-2.0 (repo) | FITQ 2.0, motor Basalt |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96B | 262.144 | eval 4K 82,5%, variante abliterated | apache-2.0 (repo) | FITQ 2.0, motor Basalt |
| Gemma-4-12B-it-FITQ2-2.5bpw | 11,96B | 262.144 | Tier inferior, 91,0/112,1 tok/s en 5070 Ti | apache-2.0 (repo) | FITQ 2.0, motor Basalt |
| `google/gemma-4-12B-it` (BF16) | 11,96B | 262.144 | PPL 20,8800 (referencia) | licencia Gemma 4 | safetensors (no disponible en la info) |

No hay datos de otros modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias
- El KLD medio de 0,3646 y el p90 de 0,8523 indican una divergencia alta respecto al modelo original; la propia model card advierte de "elevated KLD" a 3,5 bpw.
- Degradación documentada en matemáticas y código por debajo de 4,5 bpw: MATH 3/10 y LCB 3/10 frente a 9/10 en MMLU y 7/10 en IFEval.
- La model card recomienda usar el tier de 4,5 bpw si hay VRAM para unos 8,6 GiB, y señala la variante Heretic 4,5 bpw como mejor opción de calidad.
- El repositorio declara `apache-2.0`, pero enlaza a la licencia propia de Gemma 4; conviene revisar los términos de uso comercial de esa licencia antes de desplegar.
- Los idiomas soportados no están documentados en la información disponible.
- Los pesos no son estándar (`.basalt`) y dependen del motor Basalt; la portabilidad a vLLM, llama.cpp u Ollama no está verificada.
- Solo hay dos ejecuciones registradas (RTX 5070 Ti y GB10); el resto de hardware está sin probar.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- En contextos muy largos, el tamaño descargado no incluye la caché de contexto ni los búferes, por lo que el consumo real de VRAM puede superar los 16 GB de la GPU de consumo.

## Enlaces
- Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT
- Archivo de pesos: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT/blob/a120045ad1001d6f4a0f844dc97044b2f57ae38d/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT.basalt
- Árbol de archivos de la revisión: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT/tree/a120045ad1001d6f4a0f844dc97044b2f57ae38d
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-12B-it
- Modelo base (revisión): https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b2
- Modelo padre cuantizado: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Variante 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Colección FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guía de configuración de agentes: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT/blob/main/AGENTS.md
