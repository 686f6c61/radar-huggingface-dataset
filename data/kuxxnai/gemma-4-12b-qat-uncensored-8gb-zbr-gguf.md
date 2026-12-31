# kuxxnai/Gemma-4-12B-QAT-Uncensored-8GB-ZBR-GGUF

## Resumen

Gemma-4-12B-QAT-Uncensored-8GB-ZBR-GGUF es una cuantización GGUF de precisión alta publicada por el usuario kuxxnai sobre el modelo oficial `google/gemma-4-12B-it`, en formato QAT y con la capa de alineamiento de seguridad eliminada mediante técnicas de abliteración. El objetivo es ejecutar un modelo denso de aproximadamente 11.900 millones de parámetros dentro de una GPU de 8 GB de VRAM sin renunciar a la precisión de un QAT de 4 bits, algo crítico para estaciones de trabajo modestas y portátiles gaming.

El artefacto principal es un GGUF único de 6,4745 GiB etiquetado como `ZBR-Q4_K_M`, acompañado de variantes Q3_K_M (5,6691 GiB), Q5_K_M (7,9603 GiB), Q6_K (9,1140 GiB) y Q8_0 (11,5725 GiB). Según el autor, el modelo mantiene 48 capas densas con `hidden = 3840` y `GeGLU = 15360`, y está pensado para generación de texto, código, matemáticas y llamadas a herramientas en inglés y japonés.

Su relevancia radica en la combinación de tres factores poco habituales: soporte QAT oficial de Google como base, una ventana de contexto de 16K viable en 8 GB de VRAM con caché KV en `q8_0` y un pipeline de abliteración documentado que preserva los subespacios de tokens estructurales de Gemma 4. La licencia es la Gemma License, no permisiva al estilo Apache o MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 48 capas, `hidden = 3840`, `GeGLU = 15360` |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens verificados en RTX 4060 8 GB con caché KV `q8_0` (nativo del base: no disponible) |
| Tipos de cuantizacion | GGUF: Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; embeddings atados protegidos en Q6_K |
| Idiomas soportados | Inglés, japonés |
| Licencia | Gemma License (base `google/gemma-4-12B-it`) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |
| Tamano del repo | 43,8 GB (todas las variantes) |
| Requisitos de memoria | 8 GB de VRAM para la variante Q4_K_M con `-ub 64` en Linux |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it-qat-q4_0-unquantized`, es decir, la base oficial de Google que se ha sometido a Quantization-Aware Training. Sobre esa base, el autor aplica dos procesos propios: una Etapa 1 de abliteración con proyección de similitud oblicua regularizada por Tikhonov, descrita como capaz de manejar la ganancia aprendida posterior a RMSNorm sin el crosstalk ortogonal de `diag(g^2)` que produce la proyección simétrica. Esta técnica preserva los subespacios de tokens estructurales de Gemma 4: etiquetas think de canal mental, `<turn|>` y `<|tool_call>`.

La cuantización final se realiza con una estrategia de cuantización por sensibilidad medida (`--dkl-probe`) y `--target-size 6630M`, con `STAGE4_MODE=none`, es decir, sin reajuste posterior de escalas. Los embeddings `token_embd.weight` se mantienen atados al bloque y protegidos a Q6_K para evitar la hinchazón de unos 580 MiB que implicaría desatarlos. El GGUF principal contiene únicamente los pesos del decodificador de texto, sin codificadores de visión ni audio.

El autor indica que `per_layer_*` (embeddings por capa) solo existen en las variantes Gemma-4-E2B y E4B, no en el 12B, y que el pipeline, scripts y JSONs de benchmark están publicados en el repositorio `KURENAI-beat/gemma4-8gb-zbr`. No se indica el número de tokens de entrenamiento del base ni la composición del dataset, datos heredados de la model card de Google.

## Capacidades

- Generación de texto conversacional y razonamiento en varios turnos.
- Generación de código verificada con HumanEval (79,3% en el conjunto completo de 164 problemas).
- Razonamiento matemático de tipo escolar con GSM8K (91,0% en modo Direct, 90,0% en Think512).
- Llamadas a herramientas: el autor valida la sintaxis formateada de `<|tool_call>` sobre 8 comprobaciones, sin medir todavía la precisión end-to-end.
- Capacidades multilingües en inglés y japonés, con prosa japonesa mencionada explícitamente.
- Modo de razonamiento visible mediante etiquetas think de canal mental, preservado tras la abliteración.
- Filtros de contenido reducidos mediante abliteración, orientado a escenarios donde los rechazos fijos son indeseables.
- Ejecución en `llama.cpp`, Ollama y LM Studio sin modificar el runtime.

## Casos de uso

- Asistente de programación local en portátil con GPU de 8 GB: el modelo se ejecuta con la variante Q4_K_M en 7.712 MiB de VRAM con `-ub 64`, ofreciendo HumanEval 79,3% y permitiendo autocompletado y generación de código sin salir del equipo.
- Tutor de matemáticas de primaria y secundaria offline: con GSM8K en el 91,0% Direct, es adecuado para explicar problemas razonados con visible thinking y sin depender de servicios en la nube.
- Generación de texto en japonés para creadores de contenido: es uno de los pocos modelos abliterados de 12B con soporte declarado de japonés y prosa nativa, útil para borradores literarios y artículos que requieran menos restricciones de contenido.
- Procesamiento por lotes con ventana de 16K: la caché KV en `q8_0` cabe en 8 GB, lo que permite analizar documentos largos (contratos, papers, entradas de blog) en un único pase sin reventar la VRAM.
- Integración en un pipeline de agentes con tool calling: aunque la precisión end-to-end no está medida, la sintaxis `<|tool_call>` se conserva y el modelo puede actuar como primer nivel de un agente en local, con un segundo modelo de mayor tamaño validando decisiones.
- Fine-tuning y experimentación de alineamiento: al estar la abliteración documentada y el formato GGUF disponible en varias precisiones (Q3_K_M a Q8_0), sirve como base cuantizada para comparar el efecto de la abliteración en tareas sensibles.
- Inferencia en LM Studio o Ollama en equipos Windows con 8 GB: el autor propone 8K `q8_0` o 16K `q4_0` como punto de partida en Windows, útil para prototipado de asistentes de escritorio.

## Benchmarks y rendimiento

| Modelo | Tamano | Velocidad RTX 4060 8 GB | GSM8K Direct (N=100) | GSM8K Think512 (N=100) | HumanEval FULL (N=164) |
|---|---|---|---|---|---|
| 12B-QAT Ablit Q4_K_M (este modelo) | 6,47 GiB | 31,5 tok/s | 91,0% (IC 95%: 83,8-95,2) | 90,0% (IC 95%: 82,6-94,5) | 79,3% (IC 95%: 72,4-84,8) |
| 26B-A4B Ablit ThinkA-6600M (repo asociado) | 6,44 GiB | 94,1 tok/s | 87,0% (79,0-92,2) | 89,0% (81,4-93,8) | 74,4% (67,2-80,5) |
| 26B-A4B Ablit Q4_K_M (referencia 16-24 GB) | 15,64 GiB | no aplica (>8 GB) | 92,0% (85,0-95,9) | 92,0% (85,0-95,9) | 89,6% (84,0-93,4) |

| Metrica de runtime | Colab L4 (`-ub 512`) | Dell G15 RTX 4060 8 GB (`-ub 64`) |
|---|---|---|
| Pico de VRAM (16k `q8_0` KV, GPU-wide) | 7.800,0 MiB | 7.712 MiB |
| Velocidad de generación | no disponible de forma desagregada | 31,5 tok/s `tg128` |
| Base de consumo del sistema | no aplica | 554 MiB en Bazzite Linux; 1,0-1,5 GiB en Windows 11 |

El autor advierte que las pruebas de `<|tool_call>` (N=8) solo comprueban sintaxis y que la prueba de rechazo (N=20) es una comprobación somera, no una demostración de abliteración efectiva. No se han publicado benchmarks adicionales como MMLU, ARC, HellaSwag o MT-Bench.

## Requisitos de hardware

- VRAM estimada: 6,5 GiB para los pesos Q4_K_M más aproximadamente 0,8-1,2 GiB de caché KV y búferes a 16K con `q8_0`.
- GPU verificadas: Dell G15 con RTX 4060 Laptop de 8.188 MiB con Bazzite Linux, alcanzando 7.712 MiB de pico; referencia medida también en NVIDIA L4 con `-ub 512`.
- Cabe en GPU de consumo de 8 GB: RTX 4060, RTX 3070, RTX 3060 Ti, RTX 2070; el autor indica que en Windows 11 con 1,0-1,5 GiB de base WDDM conviene usar 8K `q8_0` o 16K `q4_0`.
- No cabe en RTX 3060 de 6 GB con la variante Q4_K_M; la Q3_K_M de 5,67 GiB está pensada para ese tramo.
- Despliegue: llama.cpp, Ollama (etiqueta por defecto Q4_K_M), LM Studio; disponible también un repositorio con scripts.
- Ajustes recomandados: `-ub 64` y `num_batch 64` para evitar OOM a 16K en Linux 8 GB.
- Rendimiento: 31,5 tok/s `tg128` en RTX 4060 Laptop; no hay cifras de throughput en servidor ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Ejecutable en 8 GB |
|---|---|---|---|---|---|---|
| Este modelo (12B-QAT Ablit Q4_K_M) | 11,9B denso | 16K verificado en 8 GB | 91,0% | 79,3% | Gemma License | Sí (7.712 MiB pico) |
| 26B-A4B Ablit ThinkA-6600M (repo asociado) | 26B MoE, ~4B activos | no disponible | 87,0% | 74,4% | no disponible | Sí (6,44 GiB) |
| 26B-A4B Ablit Q4_K_M (referencia) | 26B MoE, ~4B activos | no disponible | 92,0% | 89,6% | no disponible | No (15,64 GiB) |
| `google/gemma-4-12B-it` (base oficial) | ~12B denso | no disponible | no disponible | no disponible | Gemma License | Depende de la cuantización |

Los datos del 26B provienen del propio repositorio del autor; no hay comparaciones independientes con otros 12B abliterados de la comunidad.

## Limitaciones y advertencias

- La licencia Gemma impone restricciones específicas de uso comercial y de redistribución derivadas del modelo base; hay que revisar los términos antes de usar este GGUF en producción.
- La abliteración reduce los rechazos de contenido, pero el autor no demuestra eficacia y advierte que los filtros pueden aparecer de forma imprevisible; el modelo no es apto para aplicaciones donde se exija cumplimiento estricto de políticas.
- Riesgo de alucinación: como cualquier 12B en cuantización de 4 bits con abliteración, puede inventar referencias y datos; los benchmarks son de tarea y no cubren fidelidad factual.
- Los benchmarks se limitan a GSM8K (N=100) y HumanEval (N=164) con intervalos de confianza Wilson; el resto de tareas no está medido.
- `HumanEval` en 79,3% con 95% CI 72,4-84,8 indica incertidumbre amplia; no debe extrapolarse a tareas de programación reales.
- El contexto de 16K solo se ha verificado con `q8_0` en Linux 8 GB; en Windows 11 el autor advierte de posible spill a RAM compartida.
- El modelo solo habla inglés y japonés; no está declarado soporte de español, por lo que su rendimiento en castellano no está verificado.
- No incluye codificadores de visión ni audio, y los embeddings `per_layer_*` no existen en el 12B.
- El repositorio tiene 2 descargas y 0 likes, sin validación de la comunidad ni recall rate público; se recomienda evaluar antes de usar en producción.
- Las variantes Q8_0 (11,57 GiB) y Q6_K (9,11 GiB) requieren más VRAM de la que ofrece luego una GPU de 8 GB.

## Enlaces

- [Hugging Face: kuxxnai/Gemma-4-12B-QAT-Uncensored-8GB-ZBR-GGUF](https://huggingface.co/kuxxnai/Gemma-4-12B-QAT-Uncensored-8GB-ZBR-GGUF)
- [Repositorio del pipeline y benchmarks: KURENAI-beat/gemma4-8gb-zbr](https://github.com/KURENAI-beat/gemma4-8gb-zbr)
- [Script de benchmarks externos](https://github.com/KURENAI-beat/gemma4-8gb-zbr/blob/main/scripts/run_external_benchmarks.py)
- Modelo base: `google/gemma-4-12B-it` (enlace no disponible en la información proporcionada)
- Paper técnico de Gemma 4: no disponible en la información proporcionada
