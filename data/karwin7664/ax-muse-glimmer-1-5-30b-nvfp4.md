# karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4

## Resumen

AX-Muse-Glimmer-1.5-30B-NVFP4 es un reempaquetado GGUF, declarado por su autor como 100 % sin pérdida (bit-exact) respecto al checkpoint QAT oficial de Meta `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. Lo publica el usuario `karwin7664` dentro del ecosistema de motores de inferencia Xceed (CUDAXceed, AdaXceed-Dense, BlackwellXceed-Dense) y está orientado a GPUs NVIDIA Ada Lovelace (RTX 4090, RTX 4080, RTX 6000 Ada, L40S, `sm_89`) y Blackwell (`sm_120`).

El checkpoint conserva el formato NVFP4 puro de 4 bits por peso (4,50 bits por peso, archivo de ~14,61 GiB y ~13,89 GiB de VRAM activa si las embeddings residen en RAM del host), sin la re-cuantización VTQ que el propio autor aplica en su variante alternativa para Windows de 16 GB. La relevancia ahora es de tipo práctico: permite ejecutar un modelo de ~27,85 mil millones de parámetros en GPUs de consumo de 24 GB con prefill a velocidad completa de Tensor Cores Ada, con soporte de decodificación especulativa DFlash-2 y de un proyector de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el autor únicamente indica densa, sin detalle de capas ni de atención) |
| Parámetros totales | 27.854.794.814 (~27,85 mil millones) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible de forma oficial; los ejemplos de la model card usan `--ctx 32768` |
| Tipos de cuantización | NVFP4 (4,50 bpw), empaquetado en GGUF; el modelo base es QAT NVFP4 y existe un proyector de visión QAT MXFP8 / NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (NVFP4 con escalas `weight_scale` y `weight_scale_2`); repo de 15,7 GB |
| Tamaño de archivo | ~14,61 GiB (checkpoint principal) |
| VRAM activa estimada | ~13,89 GiB con embeddings en RAM del host |
| Motores compatibles | CUDAXceed, AdaXceed-Dense (`adx`), BlackwellXceed-Dense, AdaXceed y BlackwellXceed |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (número de capas, configuración de atención, norma o tokenizador); lo único que se indica es que es un modelo denso, con 27.854.794.814 parámetros totales según los metadatos del Hub. No hay detalles sobre volúmenes de tokens de entrenamiento, composición del conjunto de datos, ni uso de RLHF o DPO.

El punto técnicamente relevante de este repositorio es el proceso de cuantización: se trata de un empaquetado GGUF realizado sobre los pesos y escalas del checkpoint QAT NVFP4 de Meta, y el autor afirma que es bit-exact y sin pérdida (sin re-cuantizar con VTQ las capas FFN, a diferencia de la variante Win16G). El ecosistema de ejecución incorpora prefill FP8 `F16Block128` a tasa completa (660,6 TFLOPS en Ada) y decodificación especulativa con un borrador DFlash-2 opcional de 1,42 GiB, declarada sin pérdida a T=0,0 y T=0,7.

## Capacidades

- Generación de texto autorregresiva con ventana de contexto configurable (los ejemplos usan 32 768 tokens).
- Razonamiento y generación de código: el ejemplo de la model card es la escritura de una búsqueda binaria en C++20.
- Capacidad multimodal de visión mediante un proyector de visión externo (`muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf`, 1,61 GiB), que no se incluye en este repo y debe descargarse del repositorio hermano.
- Decodificación especulativa opcional con modelo borrador DFlash-2, también como archivo aparte.
- Soporte multilingüe: no disponible.
- Tool calling, function calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en estación de trabajo: ejecutando el GGUF con AdaXceed-Dense sobre una RTX 4090 de 24 GB cabe completo en VRAM (~13,89 GiB con embeddings en host) con contexto de 32 768 tokens, lo que permite completado y refactorización de código sin enviar propietario de código a la nube.
- Búsqueda binaria, ordenación y algoritmos de estructura de datos en entrevistas técnicas o pruebas de evaluación: el propio autor propone este escenario como ejemplo mínimo de arranque.
- Generación acelerada en producción con decodificación especulativa: activando el borrador DFlash-2 se pueden alinear varias predicciones por iteración, lo que reduce la latencia por token en tareas de salida larga a temperatura baja o moderada.
- Análisis de documentos con imágenes: combinando el checkpoint con el proyector de visión de 1,61 GiB se habilita lectura de capturas, diagramas y páginas escaneadas, útil para extracción de información en procesos internos.
- Servicio de inferencia multi-cliente en GPU Blackwell: el autor declara compatibilidad con BlackwellXceed-Dense (`sm_120`), lo que permite desplegar el mismo GGUF en RTX 50, RTX PRO 6000 o DGX Spark sin reconvertir pesos.
- Prototipado de investigación en cuantización de 4 bits: al conservar los pesos y escalas QAT originales sin re-cuantización, sirve como referencia fiable para comparar con variantes re-cuantizadas (por ejemplo, la versión Win16G con VTQ) y medir la degradación real que introduce el reempaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de rendimiento declarado es el prefill FP8 `F16Block128` a 660,6 TFLOPS en Ada Lovelace, que es una especificación de la GPU, no un resultado medido del modelo. No se proporcionan datos de MMLU, HumanEval, GSM8K ni de latencia por token.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,89 GiB de VRAM activa con las embeddings en RAM del host; el archivo principal ocupa ~14,61 GiB en disco y el repositorio completo 15,7 GB.
- GPU objetivo principal (Ada Lovelace, `sm_89`): RTX 4090 24 GB, RTX 6000 Ada, L40S; y RTX 4080 16 GB en Linux según el autor.
- GPU compatibles (Blackwell, `sm_120`): RTX 5090, RTX PRO 6000, RTX 50 y DGX Spark mediante BlackwellXceed-Dense o CUDAXceed.
- ¿Cabe en GPU de consumo? Sí: en 24 GB (RTX 4090, RTX 5090) de forma holgada; en 16 GB, solo en Linux según la información del autor.
- Modelos auxiliares: borrador DFlash-2 de 1,42 GiB y proyector de visión de 1,61 GiB, ambos descargables del repositorio `karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ`.
- Opciones de despliegue: motores Xceed (CUDAXceed como hub unificado, AdaXceed-Dense `adx` para `sm_89`, BlackwellXceed-Dense para `sm_120`, y los forks MoE/dense AdaXceed y BlackwellXceed). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI: el repositorio está marcado como `endpoints_compatible`, pero no se detalla con qué servidor.
- Latencia y throughput: no disponible, salvo la indicación genérica de prefill a 660,6 TFLOPS en Ada con FP8 y la mejora esperada por decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4 (este) | 27,85 B (denso) | no disponible (ejemplos a 32 768) | GGUF NVFP4, 4,50 bpw | other | Hugging Face, 570 descargas |
| karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | ~30 B (mismo base) | no disponible | NVFP4 + VTQ_T3P5, 12,50 GiB | other | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | ~30 B (mismo base) | no disponible | NVFP4 QAT oficial (checkpoint base) | other | modelo base referenciado por este repo |

No se dispone en la información proporcionada de modelos de otros fabricantes con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgo, seguridad ni evaluación de alucinación del checkpoint base.
- Riesgo de alucinación: sin datos de evaluación, por lo que debe asumirse el riesgo habitual de un modelo de 30 B y contrastar salidas en usos críticos.
- Idiomas: no se indica la lista de idiomas soportados, así que no se garantiza calidad en castellano ni en otros idiomas distintos de los entrenados por el modelo base.
- Licencia: aparece como `other`, sin texto de licencia en el repositorio. Antes de uso comercial habría que revisar la licencia del modelo base de Meta, que no se detalla aquí.
- Dependencia de motores propietarios: la ejecución se documenta exclusivamente para el ecosistema Xceed (CUDAXceed y sus forks). No hay constancia de que el GGUF NVFP4 cargue en llama.cpp, vLLM u Ollama, por lo que el despliegue queda atado a esos repositorios concretos.
- Dependencia de GPUs NVIDIA recientes: la aceleración descrita exige Ada Lovelace (`sm_89`) o Blackwell (`sm_120`); en arquitecturas anteriores solo se menciona una ruta portable no documentada en detalle.
- Archivos auxiliares externos: la decodificación especulativa y la visión requieren descargar dos GGUF adicionales de otro repositorio del mismo autor.
- Integridad del empaquetado: la afirmación de que el GGUF es bit-exact frente al checkpoint QAT es responsabilidad del autor; no se aportan sumas de comprobación ni verificación independiente en la información disponible.
- Estado del repositorio: 0 likes y fecha de creación en diciembre de 2026; es un artefacto muy reciente, sin comunidad ni validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4
- Repositorio hermano (borrador DFlash-2 y proyector de visión): https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- CUDAXceed (hub unificado de motores): https://github.com/wjsghk7664/CUDAXceed
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del autor de los motores: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
