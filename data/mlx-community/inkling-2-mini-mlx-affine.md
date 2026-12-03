# mlx-community/Inkling-2-Mini-MLX-Affine

## Resumen

Inkling 2 Mini MLX Affine es una conversión experimental del checkpoint Inkling 2 Mini de Thinking Machines al formato nativo de MLX, publicada por la comunidad mlx-community. El modelo original es un transformer de tipo mixture-of-experts (MoE) con arquitectura interna denominada `inkling2_loop`, y esta conversión reempaqueta sus 48 proyecciones de expertos en cuantización afín de MLX con una mezcla de precisiones de 4 y 8 bits, manteniendo el resto de tensores en BF16 o FP32.

El checkpoint tiene 26.388.641.280 parámetros totales y ocupa 24,3 GB en disco, un 20,57 % más que los ficheros de pesos originales (20,16 GB) debido a la conversión de layout y al ensanchamiento de algunos tensores. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la model card advierte de que se trata de un artefacto experimental orientado a investigación en cuantización y fine-tuning sobre MLX, no a producción.

Su relevancia actual radica en que permite ejecutar un MoE de ~26 mil millones de parámetros en Apple Silicon mediante MLX, con tasas de decodificación observadas de unas 43 tokens/s en una máquina de prueba. No obstante, la validación es limitada: no se han ejecutado benchmarks formales de tool calling ni de código, y la paridad con la implementación CUDA del proveedor original no está verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts, variante `inkling2_loop`, implementación nativa oMLX Inkling 2 |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en afín MLX: 8-bit grupo 64 (capas 0–5, 18–19), 4-bit grupo 128 (capas 6–17), 8-bit grupo 32 (capas 20–23); tensores no-expertos en BF16 o FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout nativo MLX), 13 shards principales más un fichero MTP separado |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 48 proyecciones de expertos enrutados, sobre una base transformer identificada internamente como `inkling2_loop`. La conversión no altera la topología: los pesos de expertos originales, cuantizados en NVFP4/MXFP8, se decodifican a FP32 y se re-cuantizan con cuantización afín de MLX, aplicando distintos ajustes por capa física (8-bit grupo 64 en las capas iniciales y finales del tramo 0–19, 4-bit grupo 128 en el núcleo 6–17, y 8-bit grupo 32 en las capas 20–23). Los tensores no-expertos conservan su precisión BF16 o FP32 original y se reorganizan a layouts compatibles con MLX.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF, DPO u otras técnicas de alineamiento. La model card del checkpoint convertido tampoco detalla innovaciones de decodificación especulativa ni mecanismos de atención lineal. El fichero MTP (multi-token prediction) se conserva en disco, lo que sugiere soporte de predicción multi-token en el modelo original, aunque su funcionamiento no se ha validado en esta conversión.

## Capacidades

- Generación de texto y razonamiento: pruebas manuales con el modelo convertido reportaron razonamiento exitoso, aunque sin benchmarks formales.
- Generación de código: validada de forma manual según la model card, sin métricas publicadas.
- Tool calling / function calling: uso manual exitoso reportado; no se ejecutaron benchmarks formales de tool calling.
- Razonamiento multi-paso y agentes: no validado formalmente.
- Modo thinking: el modelo original activa thinking incluso cuando se solicita lo contrario (20 de 20 peticiones en la prueba del autor); este comportamiento persiste en la conversión.
- Capacidades multilingües: no disponibles.
- Visión: los tensores de visión permanecen en disco, pero la funcionalidad no se ha validado.
- Contexto largo: no validado.

## Casos de uso

- Investigación en cuantización sobre Apple Silicon: el checkpoint sirve como base para experimentar con cuantización afín de MLX y comparar precisiones (4-bit frente a 8-bit) sobre un MoE de 26 mil millones de parámetros.
- Fine-tuning experimental en MLX: la model card lo presenta explícitamente como base para investigación en fine-tuning, aunque la compatibilidad de entrenamiento no se ha evaluado.
- Prototipado de asistentes conversacionales en local: permite probar conversaciones multi-turno en un Mac con Apple Silicon sin depender de servicios en la nube, con la salvedad de que el modo thinking no es desactivable de forma fiable.
- Evaluación de razonamiento y código en entornos de desarrollo: útil para comparar cualitativamente las respuestas del modelo convertido frente al original en tareas de programación, sin garantías de rendimiento.
- Pruebas de tool calling en pipelines de agentes: aunque no hay benchmarks formales, el uso manual reportado permite integrarlo en prototipos de agentes que invoquen funciones, validando el flujo extremo a extremo.
- Benchmarking de latencia en MLX: con tasas observadas de ~43 tokens/s en decodificación y un incremento de prefill del 2,2–2,8 % respecto al formato original, sirve para medir el impacto de la conversión de layout en el rendimiento.
- Diagnóstico de perplejidad: la conversión muestra una perplejidad de 6,33031 frente a 6,31557 del original en WikiText-2 (+0,23 %), útil como referencia para estudiar la degradación introducida por la re-cuantización.

## Benchmarks y rendimiento

| Metrica | Modelo original | Conversion MLX Affine | Diferencia |
|---|---|---|---|
| Perplejidad WikiText-2 (8 prefijos, 8.192 tokens) | 6,31557 | 6,33031 | +0,23346 % |
| Decodificacion (tokens/s, prompt 2.048, greedy 128) | ~43 | ~43 | similar |
| Prefill (tasa relativa) | referencia | +2,2–2,8 % | superior en la conversion |
| Diagnostico post-hoc de respuesta final (chat) | 12/16 (12/13 en objetivos completados) | 12/16 (12/13) | igual |

No se han publicado resultados de benchmarks formales (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son observaciones acotadas del autor en un único equipo con MLX 0.32.4, oMLX 0.8.3 y una revisión fijada de mlx-lm, y no constituyen garantías de calidad o rendimiento generales.

## Requisitos de hardware

- VRAM/espacio estimado: el repositorio ocupa 24,3 GB en disco; en memoria unificada de Apple Silicon se requiere un espacio comparable, ya que los tensores no-expertos se mantienen en BF16/FP32.
- GPU recomendadas: Apple Silicon (serie M) con memoria unificada suficiente; no se ha validado en GPU NVIDIA ni en CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada holgada; no hay datos de ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: MLX 0.32.4 con oMLX 0.8.3 (código nativo Inkling 2) y una revisión fijada de mlx-lm; la model card advierte de que `mlx-lm` estándar por sí solo no se ha establecido como suficiente y que la receta de instalación desde fuente no se ha verificado recientemente.
- Latencia y throughput: ~43 tokens/s en decodificación y prefill entre 2,2 y 2,8 % más rápido que el formato original en las pruebas del autor, con un prompt de 2.048 tokens y límite greedy de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini MLX Affine (esta ficha) | 26.388.641.280 | no disponible | Apache 2.0 | safetensors MLX | Hugging Face, 173 descargas |
| Inkling 2 Mini (original, Thinking Machines) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Artefacto experimental: la model card lo describe como base para investigación en cuantización y fine-tuning, no como checkpoint listo para producción.
- Validación incompleta: visión, MTP, contexto largo, paridad con el proveedor y fine-tuning no se han validado.
- Instalación no verificada: la receta de instalación desde fuente, el procesador y la ruta de servidor no se han comprobado recientemente; `mlx-lm` estándar no se considera suficiente por sí solo.
- Modo thinking no desactivable: en 20 de 20 peticiones el modelo produjo thinking pese a solicitar lo contrario, lo que puede incrementar latencia y coste en producción.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de fidelidad ni de tool calling formal.
- Sesgos: no documentados en la información disponible.
- Idiomas: no especificados, por lo que el soporte multilingüe es desconocido.
- Licencia: Apache 2.0 permite uso comercial, pero la licencia y el solapamiento de los datos de entrenamiento del modelo original no se establecieron, lo que introduce incertidumbre legal.
- Precisión mixta: el checkpoint no es uniformemente 8-bit ni full precision; la conversión no preserva todos los dtypes ni la representación en bytes del original.
- Solo Apple Silicon: todo el desarrollo y las evaluaciones se realizaron en MLX sobre Apple Silicon; el rendimiento en otras plataformas es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Inkling-2-Mini-MLX-Affine
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- INSTALL.md (incluido en el repositorio): https://huggingface.co/mlx-community/Inkling-2-Mini-MLX-Affine/blob/main/INSTALL.md
- METHODS.md (incluido en el repositorio): https://huggingface.co/mlx-community/Inkling-2-Mini-MLX-Affine/blob/main/METHODS.md
- NOTICES.md (incluido en el repositorio): https://huggingface.co/mlx-community/Inkling-2-Mini-MLX-Affine/blob/main/NOTICES.md
