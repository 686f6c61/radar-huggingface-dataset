# aikexue170/jev-novel-3-27b-fp8

## Resumen

JEVnovel 3 27B FP8 es un modelo de clasificación de texto en chino desarrollado por el usuario aikexue170 (repositorio original de beileng), especializado en evaluar la calidad de frases en novelas web chinas para la tarea de «eliminar el tono de IA» en procesos de edición. Se trata de un fine-tuning de Qwen/Qwen3.8-27B que, en lugar de generar texto de forma autorregresiva, realiza una única pasada hacia delante para emitir un juicio binario (conservar o modificar) junto con una puntuación de calidad en cinco niveles.

El modelo actúa como «profesor» (teacher) en un esquema de destilación: su salida se utiliza para entrenar modelos estudiantes más pequeños (0,8B y 4B) que replican la curva de percepción por fragmentos. Con 27,48B de parámetros (incluyendo una cabeza de puntuación de 0,13B), ventana de 4096 tokens y cuantización FP8 W8A8, es relevante ahora porque ofrece una alternativa de inspección de calidad textual de alta precisión sin coste de generación, con pérdida de cuantización mínima respecto a la versión BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5` (hidden 5120, 64 capas) con cabeza de puntuación `JointSchemaHead` (width 1024, 4 capas, 16 cabezas, FP32 sin cuantizar) |
| Parametros totales | 27,48B (27.356.728.560 según metadatos del Hub; incluye 0,13B de la cabeza de puntuación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (incluye el prompt fijo; no hay truncado automático) |
| Tipos de cuantizacion | FP8 W8A8 (e4m3); versión BF16 original disponible por separado |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8 fragmentos FP8 + `head.safetensors`, adaptadores fusionados; ~29 GiB) |

## Arquitectura y entrenamiento

El modelo parte del backbone `qwen3_5` de Qwen/Qwen3.8-27B, con dimensión oculta de 5120 y 64 capas, y le añade una cabeza de clasificación denominada `JointSchemaHead` (ancho 1024, 4 capas, 16 cabezas de atención) que se mantiene en FP32 sin cuantizar. La inferencia no es autorregresiva: una sola pasada hacia delante produce simultáneamente la probabilidad `p_bad` de que la frase requiera modificación y, opcionalmente, una distribución de cinco niveles de calidad con su puntuación esperada entre 1 y 5. El umbral de decisión por defecto es `p_bad >= 0,31`, ajustable mediante `--threshold`.

El fine-tuning se orienta a la detección de «八股» (fórmulas estereotipadas) y marcas de estilo generado por IA en narrativa web china. La cuantización a FP8 W8A8 (e4m3) se realizó con ModelOpt y produce una degradación muy pequeña: en el conjunto principal, la Macro-F1 pasa de 0,8185 (BF16) a 0,8151 (FP8), con una desviación media de `p_bad` de 0,011 y p95 de 0,046, y solo 10 de 538 decisiones invertidas (1,9%). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de frases: salida `p_bad` y etiqueta `bad` / `not_bad` según umbral configurable.
- Puntuación ordinal de calidad en cinco niveles con valor esperado de 1 a 5 (activando `--ordinal`).
- Evaluación de estilo narrativo en chino, orientada a detectar fórmulas repetitivas y rasgos de texto generado por IA.
- Procesamiento por lotes mediante ficheros JSONL (campos `sentence` e `id` opcional).
- Uso como modelo profesor para destilación de curvas de percepción hacia estudiantes de 0,8B y 4B.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al chino (etiqueta de idioma `zh`).

## Casos de uso

- Edición automatizada de novelas web: el modelo evalúa cada frase de un capítulo y marca como `bad` aquellas con `p_bad >= 0,31`, permitiendo a un editor humano priorizar las reescrituras sobre miles de frases sin coste generativo.
- Filtrado de datos sintéticos: en pipelines de creación de corpus narrativos con LLM, se emplea como discriminador para descartar fragmentos con estilo artificial antes de incorporarlos al dataset de entrenamiento.
- Destilación de modelos ligeros: su salida de cinco niveles y `p_bad` sirve como etiqueta blanda para entrenar estudiantes de 0,8B y 4B que puedan desplegarse en entornos con recursos limitados.
- Control de calidad en plataformas editoriales: integrado como servicio de inferencia por lotes (JSONL) para auditar manuscritos enviados por autores y señalar zonas de estilo formulaico.
- Evaluación comparativa de reescrituras: dado un par original/reescritura, se comparan las puntuaciones ordinales para verificar que la edición reduce efectivamente las marcas de IA.
- Investigación en estilometría china: como referencia de alta precisión para estudiar qué rasgos léxicos y sintácticos correlacionan con la percepción de texto generado.
- Detección de «八股» en contenido generado: uso independiente como clasificador de alta precisión para auditar textos producidos por otros modelos en chino.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan dos versiones del modelo sobre el conjunto principal:

| Modelo | Macro-F1 | Recuperación `bad` | Precisión `bad` | Falsos positivos en frases normales |
|---|---|---|---|---|
| `jev-novel-2-27b-bf16` (generación anterior) | 0,7661 | 0,6162 | 0,8978 | 0,0712 |
| `jev-novel-3-27b-bf16` (mejor punto de operación) | 0,8223 | 0,7417 | 0,8894 | 0,0936 |

Con el umbral congelado de 0,31, la Macro-F1 es de 0,8185 en BF16 y 0,8151 en FP8 (diferencia de -0,003). La desviación media de `p_bad` por frase es 0,011 y la p95 es 0,046; solo 10 de 538 decisiones se invierten (1,9%).

## Requisitos de hardware

- VRAM estimada: aproximadamente 29 GiB para los pesos FP8 más la cabeza en FP32; con activaciones y buffers de inferencia, se recomienda al menos 32 GB.
- GPU recomendadas: NVIDIA con soporte BF16 (obligatorio según la model card); las GPU con FP8 nativo (H100, H200, L40S, RTX 4090 Ada) activan núcleos acelerados y el resto hace fallback automático.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 3090/4090) en FP8 completo; requeriría cuantización adicional no soportada oficialmente.
- Despliegue: el modelo no se carga con `AutoModel` por su cabeza personalizada; se usa el script `infer.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Entorno: Linux, Python 3.12, PyTorch 2.13.0 con CUDA 13.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (conjunto principal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jev-novel-3-27b-fp8` (este) | 27,48B | 4096 | 0,8151 (umbral 0,31) | Apache-2.0 | Hugging Face |
| `jev-novel-3-27b-bf16` | 27,48B | 4096 | 0,8185 (umbral 0,31) | Apache-2.0 | Hugging Face |
| `jev-novel-2-27b-bf16` | no disponible | no disponible | 0,7661 | no disponible | Hugging Face |

No se dispone de datos sobre otros clasificadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre chino (`zh`); no se ha validado su comportamiento en otros idiomas.
- No es un modelo generativo: no puede reescribir ni corregir texto, solo clasificarlo.
- Entrada máxima estricta de 4096 tokens con el prompt fijo incluido; superarla provoca error sin truncado automático, por lo que el pipeline debe fragmentar las frases previamente.
- El umbral de 0,31 está calibrado para el conjunto principal; en dominios distintos puede requerir reajuste y la tasa de falsos positivos en frases normales es del 9,36 % en el mejor punto de operación, lo que implica revisión humana en producción.
- Riesgo de sesgo hacia el estilo de las novelas web chinas usadas en el entrenamiento; textos de otros géneros o registros pueden recibir puntuaciones poco fiables.
- No se documenta el proceso de entrenamiento (datos, RLHF/DPO), lo que dificulta auditar sesgos o alucinaciones del clasificador.
- Aunque la licencia es Apache-2.0, la model card indica que se heredan los términos del modelo base Qwen/Qwen3.8-27B; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- No se soporta carga con `AutoModel`; la integración requiere el script `infer.py` del repositorio, lo que limita su uso en frameworks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aikexue170/jev-novel-3-27b-fp8
- Versión BF16 original: https://huggingface.co/beileng/jev-novel-3-27b-bf16
- Informe técnico (en el repositorio): https://huggingface.co/beileng/jev-novel-3-27b-fp8/blob/main/JEVnovel3%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.md
- Colección JEVnovel 3: https://huggingface.co/collections/beileng/jevnovel-3-6acb1ba8e431a8f2d595b4a3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
