# asukalangleysoryu/neo-124M

## Resumen

neo-124M es un modelo de lenguaje causal de tipo GPT-2, solo decodificador, entrenado desde cero por el autor asukalangleysoryu. Con 124,4 millones de parámetros (124.439.808 en el checkpoint publicado), resuelve la tarea de continuación de texto en inglés sin ajuste por instrucciones ni plantilla de chat: es un modelo base orientado a investigación y educación. El entrenamiento completo consumió 11.000.000.512 objetivos de predicción del siguiente token.

La arquitectura es un transformer estándar de 12 bloques con 12 cabezas de atención, anchura oculta de 768 y capa feed-forward de 3.072 unidades. La ventana de contexto es de 1.024 tokens con el tokenizador GPT-2. Es relevante porque demuestra un ciclo de entrenamiento reproducible en hardware modesto: dos Tesla T4 para las primeras fases y una NVIDIA B200 para la continuación final, con 32,63 horas transcurridas y 61,52 GPU-horas en total.

El checkpoint publicado está en FP32 en Safetensors, con pesos exportados que eliminan 47 filas de vocabulario sin uso (36.096 parámetros) respecto a los 124.475.904 parámetros de entrenamiento, manteniendo la equivalencia de argmax frente al original con una diferencia máxima de logit de 6,2e-6. El repositorio ocupa 0,5 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal GPT-2 (solo decodificador, 12 bloques, 12 cabezas, oculto 768, FFN 3.072, 64 características por cabeza) |
| Parametros totales | 124.439.808 (publicados); 124.475.904 en entrenamiento |
| Parametros activos | No aplica: modelo denso (no MoE) |
| Longitud de contexto | 1.024 tokens (tokenizador GPT-2) |
| Tipos de cuantizacion | No disponible (el repositorio solo publica FP32 en Safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP32); también configuración estándar de Transformers y tokenizador GPT-2 |
| Cabezal de salida | Atado con el embedding de tokens (sin parámetros adicionales) |
| Vocabulario | 50.304 filas durante el entrenamiento; 47 filas sin uso eliminadas en la exportación |

## Arquitectura y entrenamiento

El modelo es un transformer causa-densamente estándar de la familia GPT-2: 12 bloques, cada uno con 12 cabezas de atención de 64 características, anchura oculta de 768 y una capa feed-forward de 3.072 unidades. El cabezal de salida comparte los pesos con el embedding de tokens. La tabla de tokens se rellenó a 50.304 filas durante el entrenamiento y se recortó en la exportación, eliminando 47 filas sin uso (36.096 parámetros), para pasar de 124.475.904 a 124.439.808 parámetros. Una comprobación en CPU con FP32 confirmó que ambos cargadores coinciden con el argmax del siguiente token del original en cada posición, con una diferencia máxima absoluta de logit de 6,2e-6.

El entrenamiento se realizó en cinco fases principales sobre dos Tesla T4 con escalado de pérdida FP16 y paralelismo de datos NCCL, y una continuación sobre una NVIDIA B200 con BF16 y tokens residentes en GPU. Las cinco fases principales tardaron 32,63 horas transcurridas (61,52 GPU-horas). El tamaño de lote global fue de 524.288 objetivos: dos pasadas de acumulación de 256 secuencias cada una en B200 sustituyeron a 16 pasadas de 16 secuencias por T4. La primera fase uso FineWeb-Edu; las fases mixtas posteriores incluyeron texto web general, material educativo, artículos de referencia, relatos y libros. Los últimos 3.000 millones de objetivos usaron 45 % DCLM, 30 % FineWeb-Edu, 15 % FineWiki y 10 % ficción de Project Gutenberg. El checkpoint seleccionado vio 10.956.984.320 objetivos y corresponde a la actualización 5.640 de 5.723, elegida por minimizar la pérdida de la sonda de validación cumpliendo una comprobación de retención en FineWeb. No se realizaron RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto en inglés por continuación de pasaje, sin plantilla de chat ni ajuste por instrucciones.
- Capacidad de razonamiento y matemáticas muy limitada: los propios ejemplos de la model card muestran derivas y errores factuales en pasajes largos.
- Capacidad de código no evidenciada en la información disponible; no hay benchmarks ni ejemplos de codificación.
- No dispone de tool calling ni function calling: al ser un modelo base sin ajuste, no hay mecanismo documentado de invocación de herramientas.
- No es apto para agentes ni razonamiento multi-paso: el contexto de 1.024 tokens y la ausencia de ajuste lo descartan.
- Capacidades multilingües limitadas al inglés (etiqueta de idioma: en).
- Capacidad especial: cumple la interfaz opcional `PyTorchModelHubMixin` mediante el archivo `neo124m.py`, que permite cargar el modelo con `Neo124M.from_pretrained(..., strict=True)` sin código adicional obligatorio (la ruta nativa de Transformers funciona sin él).
- No dispone de modo de pensée ni de etiquetas de razonamiento.

## Casos de uso

- Investigación en entrenamiento de modelos pequeños: el repositorio documenta los datos, el bucle de entrenamiento (T4 + B200), el número exacto de objetivos y las actualizaciones, lo que lo convierte en referencia reproducible para estudiar escalado de tamaño y contexto con presupuesto de GPU-horas bajo.
- Metodología de presupuesto de entrenamiento: con 11.000 millones de objetivos para 124,4 millones de parámetros, sirve como punto de comparación empírico para analizar la relación tokens-por-parámetro en modelos GPT-2 pequeños sobre mezclas de FineWeb-Edu, DCLM y FineWiki.
- Análisis de selección de checkpoints: el proceso documentado de elegir la actualización 5.640 mediante pérdida de validación y retención en FineWeb es un caso práctico para estudio de criterios de parada en runs largos.
- Pruebas de inferencia y cuantización en CPU: al caber en menos de 0,5 GB en FP32, es adecuado para validar pipelines de pesos Safetensors, tokenizadores GPT-2 y comparaciones de calidad tras cuantizarse con herramientas externas.
- Educación y demostraciones de generación de texto: los ejemplos de la model card (suspense, misterio, diálogo, ficción infantil, consejo personal, biología, informática, geografía) sirven como material didáctico de continuación de pasaje con prompts breves.
- Reproducción de entornos de inferencia: al ser compatible con `text-generation-inference` y con los endpoints del Hub (etiquetas `endpoints_compatible`), puede desplegarse como prueba de carga o para validar integraciones de la API de inferencia con un modelo mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye MMLU, HumanEval, GSM8K, HELLASwag ni métricas comparables; solo presenta ejemplos cualitativos de finalizaciones de texto y datos de pérdida de validación y perplejidad del entrenamiento sin tabla numérica de referencia. Para el rendimiento en entrenamiento sí figure el throughput relativo a la etapa (el propio autor advierte que la perplejidad a 3.000 millones de objetivos no es comparable entre fases porque cada etapa usó una mezcla de test distinta).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 0,5 GB solo para los pesos; con caché KV y sobreasignación de memoria, el consumo real es del orden de 1 GB, cómodo en cualquier GPU con al menos 2 GB.
- GPU recomendadas: no hay requisitos mínimos publicados para inferencia. Para entrenamiento se usaron dos Tesla T4 (FP16, NCCL) y una NVIDIA B200 (BF16), con 32,63 horas transcurridas en las cinco fases principales; no se dispone de datos de rendimiento para H100, A100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí; con 124,4 millones de parámetros en FP32 y contexto de 1.024 tokens, cabe en cualquier GPU de consumo (RTX 3090, RTX 4090, e incluso GPUs de gama baja), y su funcionamiento en CPU es viable y está documentado (la verificación de equivalencia de logits se hizo en CPU FP32).
- Opciones de despliegue: Transformers de Hugging Face (ejemplo nativo en la model card), `PyTorchModelHubMixin` mediante `neo124m.py`, y la etiqueta `text-generation-inference` indica compatibilidad con TGI y con los endpoints de inferencia del Hub. No hay documentación de despliegue con llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el repo no publica cifras de inferencia.

## Comparativa con modelos similares

No hay comparación directa publicada en la información disponible. Como orientación estructural dentro de la misma familia, la información proporcionada no contiene datos de rendimiento de modelos comparables; por lo tanto, no se pueden contrastar parámetros, contexto, rendimiento ni licencia frente a alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neo-124M (este modelo) | 124.439.808 | 1.024 tokens | No disponible | MIT | Hugging Face (asukalangleysoryu/neo-124M) |
| Alternativa comparable 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa comparable 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los modelos citados en las etiquetas (`arxiv:2406.11794`, `arxiv:2406.17557`) se refieren a los dataset/papers asociados a la mezcla de datos; no se proporcionan tablas comparativas de rendimiento en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación y deriva: los propios autores detienen las finalizaciones en límites de frase porque los pasajes largos a menudo derivan o introducen errores factuales; los ejemplos de la model card incluyen afirmaciones no verificadas.
- Sesgos: el entrenamiento usa datos web, educativos y de ficción de fuentes como FineWeb-Edu, DCLM, FineWiki y Project Gutenberg; no hay estudio de sesgos publicado en la información disponible.
- Limitación de idioma: solo inglés (etiqueta en), sin capacidades multilingües documentadas.
- Limitación de contexto: 1.024 tokens; la model card exige mantener prompt y continuación dentro de ese límite. No hay soporte de contexto extenso.
- Restricciones de licencia: MIT permite uso comercial, copia, modificación y redistribución con la inclusión del aviso de copyright; no hay cláusulas adicionales conocidas para uso comercial.
- Caveat para producción: es un modelo base sin instrucciones ni plantilla de chat; no debe desplegarse como asistente ni como sistema con invocación de herramientas. Tampoco hay benchmarks que avalen calidad en tareas de razonamiento o código.
- Los archivos `neo124m.py` y las imágenes de la model card no forman parte del modelo propiamente dicho; la model card advierte de revisar `neo124m.py` antes de ejecutarlo si se opta por la ruta `PyTorchModelHubMixin`.
- Parámetros del Hub frente al entrenamiento: el modelo publicado elimina 47 filas de vocabulario (36.096 parámetros); la diferencia de logits máximos frente al original es de 6,2e-6 en comprobación CPU FP32, pero no se documentan evaluaciones de impacto de ese recorte en generación larga.
- Sin información sobre cuantizaciones orientadas a producción (GGUF, AWQ, GPTQ) ni sobre despliegue con vLLM, llama.cpp o Ollama.

## Enlaces

- [Modelo en Hugging Face: asukalangleysoryu/neo-124M](https://huggingface.co/asukalangleysoryu/neo-124M)
- [Dataset HuggingFaceFW/fineweb-edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)
- [Dataset mlfoundations/dclm-baseline-1.0-parquet](https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet)
- [Dataset HuggingFaceFW/finewiki](https://huggingface.co/datasets/HuggingFaceFW/finewiki)
- [Paper arxiv:2406.11794](https://arxiv.org/abs/2406.11794)
- [Paper arxiv:2406.17557](https://arxiv.org/abs/2406.17557)
- [Archivo opcional neo124m.py en el repositorio](https://huggingface.co/asukalangleysoryu/neo-124M/blob/main/neo124m.py)
