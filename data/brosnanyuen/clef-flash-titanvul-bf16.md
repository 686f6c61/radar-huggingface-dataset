# brosnanyuen/clef-flash-titanvul-bf16

## Resumen

`clef-flash-titanvul-bf16` es un clasificador binario de vulnerabilidades en código (etiquetas vulnerable/fixed) para funciones individuales, publicado por el usuario `brosnanyuen`. Se obtiene al fusionar el adaptador LoRA `clef-flash-titanvul-lora` (r=16, α=32) sobre el modelo base `Cloudflare/clef-flash`, que a su vez se construye a partir de Qwen3.5-9B con una cabeza adicional llamada JointSchemaHead. El resultado se distribuye como pesos completos en formato bf16, con 9.409.813.744 parámetros y un repositorio de 19,1 GB.

El modelo está especializado en detección de vulnerabilidades y seguridad de código (tags `vulnerability-detection`, `code-security`, `titanvul`, `benchvul`), entrenado con el split completo de TitanVul (65.802 pares) durante una época y evaluado sobre BenchVul (2.099 muestras). Su relevancia radica en que ofrece un clasificador de código abierto con licencia Apache 2.0, con métricas publicadas (MCC 0,6356 en PyTorch bf16) y una receta de entrenamiento reproducible en una única GPU AMD Radeon AI PRO R9700 (gfx1201) con cuantización FP8 E4M3.

Es importante señalar que el modelo base es un modelo de decisión, no de generación libre de texto, y que la evaluación se realiza mediante probabilidad de finalización de un único token (`Yes`/`No`), lo que el propio autor describe como un uso fuera de la especificación original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con JointSchemaHead; pipeline `image-text-to-text` en metadatos |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (max-len de entrenamiento); no se especifica contexto nativo del base |
| Tipos de cuantizacion | bf16 (repo principal); FP8 E4M3 usado en entrenamiento; IQ8R evaluado en contenedor Radiance |
| Idiomas soportados | `code`, `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye `joint_head.safetensors` y `joint_schema_model.py` |
| Modelo base | Cloudflare/clef-flash |
| Libreria | transformers |
| Tamano del repo | 19,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `Cloudflare/clef-flash`, descrito por el autor como Qwen3.5-9B más una JointSchemaHead. Sobre ese tronco se entrenó un adaptador LoRA con rango 16, α=32 y dropout 0,05 aplicado a nueve proyecciones de atención, lo que supone 18,11 millones de parámetros entrenables (0,192 % del total). El adaptador se fusionó posteriormente en pesos completos bf16, que es lo que contiene este repositorio.

El entrenamiento se realizó en una sola AMD Radeon AI PRO R9700 (gfx1201) con el tronco en FP8 E4M3, copia única de pesos, escala dinámica por tensor en potencias de dos y LM head también en FP8 (248/248 lineales del tronco, 6,44 GiB). Se usó el split de entrenamiento completo de TitanVul (`tv_train.jsonl`, 65.802 pares), una época, semilla 42, optimizador con lr 5e-5, scheduler coseno, warmup del 3 %, clipping 1,0, acumulación de gradiente 8 y batch size 1. La longitud máxima fue de 1.024 tokens con un máximo de código de 900. El entrenamiento duró 708,9 minutos a 793 tok/s, con un pico de 12,5 GB de memoria, procesando 33,7 millones de tokens y sin muestras omitidas. La pérdida evolucionó de 2,348 a 0,363 y finalmente 0,3247.

## Capacidades

- Clasificación binaria de vulnerabilidad de una función de código (vulnerable/fixed) mediante probabilidad de finalización del token `Yes` o `No`.
- Detección de seguridad de código orientada a análisis estático a nivel de función.
- Soporte multilingüe limitado a código y a instrucciones en inglés (`code`, `en`).
- Integración con la API de decisión de Clef (`joint_schema_model.load_release_model`) gracias a los ficheros `joint_head.safetensors`, `joint_head_config.json` y `joint_schema_model.py` incluidos en el repo.
- Compatibilidad con `AutoModelForImageTextToText` y `AutoTokenizer` de transformers con `trust_remote_code=True`.
- No es un modelo de generación libre de texto; el propio autor indica que el modelo base es de decisión ("no free-form text generation").
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Revisión de pull requests en CI/CD: el modelo puede puntuar cada función modificada en un diff y marcar como sospechosas aquellas con probabilidad de vulnerabilidad por encima de un umbral configurable, integrándose como paso previo a la fusión. Su ventana de 1.024 tokens cubre la mayoría de funciones individuales.
- Triaje de hallazgos de SAST: dado un informe de análisis estático con cientos de alertas, el modelo puede priorizar las funciones con mayor probabilidad de ser realmente vulnerables, reduciendo el trabajo manual del equipo de seguridad.
- Filtrado de candidatos en datasets de seguridad: al ser un clasificador rápido, puede usarse para etiquetar automáticamente grandes corpus de funciones extraídas de repositorios y construir conjuntos de entrenamiento o evaluación.
- Auditoría de dependencias vendorizadas: en proyectos que incluyen código de terceros copiado en el repositorio, el modelo permite pasar función a función el código y obtener una señal de riesgo sin depender de escáneres basados en firmas.
- Educación y formación en seguridad: como herramienta de apoyo para señalar funciones con patrones propensos a vulnerabilidades en ejercicios y katas de código, siempre con revisión humana posterior.
- Monitorización de regresiones de seguridad: ejecutando el clasificador sobre el histórico de commits de un repositorio se pueden detectar funciones que pasaron de "fixed" a "vulnerable" en refactorizaciones, gracias a la naturaleza binaria de la salida.
- Prefiltrado en pipelines de bug bounty: para priorizar reportes o parches candidatos antes de la revisión manual, usando la probabilidad continua como puntuación de ordenación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre BenchVul (n = 2.099):

| Motor / precision | n | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| PyTorch bf16 (este repo) | 2.099 | 0,6356 | 0,8151 | 0,8022 | 0,8859 |
| Radiance bf16 container | 2.099 | 0,6629 | 0,8313 | 0,8293 | 0,8855 |
| Radiance IQ8R container | 2.099 | 0,6605 | 0,8299 | 0,8334 | 0,8850 |

Sonda adicional (n = 244): MCC 0,6133, Accuracy 0,8033, F1 0,8168, ROC-AUC 0,8481.

Referencia del autor: `brosnanyuen/gemma-4-12B-titanvul-bf16` obtiene MCC 0,7065 sobre las mismas 2.099 muestras con el mismo scorer de PyTorch (0,7181 con Radiance).

Diferencias entre filas según el autor: la brecha PyTorch frente a Radiance (0,6356 → 0,6629) se debe al motor de evaluación (Radiance puntúa logprobs de finalización de un token; PyTorch suma logprobs de la secuencia `Yes`/`No`). La diferencia entre Radiance bf16 e IQ8R (0,6629 → 0,6605) corresponde a un coste de cuantización de ΔMCC −0,0024, sin pérdida medible.

Protocolo de puntuación: `p(vulnerable) = softmax([lp_Yes, lp_No])[0]` a partir de una finalización de un único token en el prefijo del asistente generado por `prompts.render(tokenizer, code, lang)`. Los prompts usan la plantilla de chat del tokenizador de Clef (`<|im_start|>system …`), no la de Gemma. `Yes` y `No` son tokens únicos (9175 y 2665).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9,41 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda una GPU con 24 GB o más.
- En FP8 E4M3 (como en entrenamiento, 6,44 GiB solo de lineales del tronco) el requisito baja sustancialmente, pero requiere hardware con soporte FP8.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201) es la plataforma usada por el autor; en el ecosistema NVIDIA, A100 40/80 GB, H100 o RTX 4090 24 GB son opciones razonables para bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con bf16 y secuencias cortas (el modelo está entrenado para max-len 1.024).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método documentado); vLLM, llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: el autor reporta 793 tok/s durante entrenamiento en una sola R9700 con FP8; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BenchVul MCC (PyTorch) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-flash-titanvul-bf16 | 9,41 B | 1.024 (entrenamiento) | 0,6356 | Apache 2.0 | Hugging Face (`brosnanyuen/clef-flash-titanvul-bf16`) |
| gemma-4-12B-titanvul-bf16 | no disponible | no disponible | 0,7065 | no disponible | Hugging Face (`brosnanyuen/gemma-4-12B-titanvul-bf16`) |
| Cloudflare/clef-flash (base sin LoRA) | ~9 B | no disponible | no disponible | no disponible | Hugging Face (`Cloudflare/clef-flash`) |

El modelo de referencia Gemma 4 12B TitanVul del mismo autor supera a este en MCC sobre BenchVul (0,7065 frente a 0,6356), diferencia que el autor atribuye en parte a que puntuar clef-flash por probabilidad de `Yes`/`No` es un uso fuera de su especificación original. No se dispone de comparativas con otros clasificadores de vulnerabilidad de código open source en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con una única semilla (42); la variabilidad entre semillas no está caracterizada.
- El umbral usado en los JSON de evaluación se ajusta sobre el propio conjunto de evaluación, por lo que Accuracy y F1 son optimistas por construcción; MCC y ROC-AUC son independientes de umbral.
- `clef-flash` es un modelo de decisión, no de generación libre de texto; puntuar mediante probabilidad de `Yes`/`No` está fuera de su especificación original, lo que el autor señala como la principal causa de que quede por detrás de gemma-4-12B.
- La longitud máxima de 1.024 tokens trunca el 27 % de las muestras (p95 = 976 tokens), lo que puede degradar la detección en funciones largas.
- El modelo está orientado a funciones individuales; no está diseñado para analizar ficheros completos ni flujos entre funciones.
- Idiomas soportados limitados a código y a inglés; no se garantiza el rendimiento con comentarios o instrucciones en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `Cloudflare/clef-flash` tiene condiciones no detalladas en la información disponible; conviene revisar la licencia del base antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni tasas de falsos positivos/negativos más allá de las métricas agregadas de BenchVul.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del repositorio; debe auditarse antes de usarlo en entornos sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/brosnanyuen/clef-flash-titanvul-bf16
- Repositorio de código, parches y evaluador: https://github.com/BrosnanYuen/pytorch_clef_flash_fp8
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Adaptador LoRA original (referenciado en la model card): https://huggingface.co/brosnanyuen/clef-flash-titanvul-lora
- Modelo de referencia Gemma 4 12B TitanVul: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-bf16
