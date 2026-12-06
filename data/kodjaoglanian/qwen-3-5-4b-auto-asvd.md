# Kodjaoglanian/Qwen-3.5-4B-Auto-ASVD

## Resumen

Qwen-3.5-4B-Auto-ASVD es una variante del modelo Qwen/Qwen3.5-4B publicada por el usuario Kodjaoglanian en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado mediante un pipeline de poda estructural automatizada que combina perfilado de sensibilidad de segundo orden (aproximacion de la matriz Hessiana mediante informacion de Fisher), descomposicion en valores singulares consciente de activaciones (ASVD) y una etapa posterior de recuperacion mediante LoRA. El resultado es un modelo causal de generacion de texto con 4.157.929.984 parametros totales y pesos en bfloat16.

La relevancia de esta publicacion es metodologica: documenta de forma detallada como asignar presupuestos de varianza por capa en funcion de la curvatura de la superficie de perdida, en lugar de aplicar truncamientos de rango uniformes. El autor reporta la eliminacion de 47.821.312 parametros (un 6,86 % de reduccion estructural sobre las matrices objetivo) y una perdida de cross-entropy final de 2,0432 tras el reajuste con LoRA sobre Wikitext-2.

El modelo hereda la arquitectura hibrida de Qwen 3.5, que combina atencion estandar con capas Gated DeltaNet, y esta pensado como sustituto directo en pipelines que ya consumen modelos causales estandar mediante la libreria transformers. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion estandar + capas Gated DeltaNet), derivado de Qwen/Qwen3.5-4B |
| Parametros totales | 4.157.929.984 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la calibracion uso fragmentos de 1024 tokens, no el maximo del modelo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, arquitectura qwen3_5_text) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B, cuya arquitectura hibrida alterna mecanismos de atencion estandar con capas Gated DeltaNet. Sobre esa base, el autor aplica un pipeline en tres fases. Primero, un perfilado de curvatura de segundo orden: la diagonal de la Hessiana se aproxima como el valor esperado del cuadrado del gradiente respecto a los pesos, muestreado sobre secuencias de 1024 tokens con gradient checkpointing. Las puntuaciones de sensibilidad se normalizan con un suavizado logaritmico y se mapean a presupuestos de varianza entre el 82 % y el 95 %, de modo que modulos criticos como `down_proj` reciben hasta un 95,00 % de retencion y otros pueden truncarse hasta el 91,60 %.

Segundo, se aplica una cirugia SVD escalada: cada operador lineal objetivo se reescala con los valores RMS de activacion recogidos en pasadas forward, se le practica una SVD truncada en dispositivo y los factores resultantes se reorganizan como cuellos de botella secuenciales (`Linear(in, k)` seguido de `Linear(k, out)`) convertidos a bfloat16. Se factorizan 64 matrices de proyeccion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `down_proj`) y se eliminan 47.821.312 parametros. Tercero, una fase de recuperacion con LoRA de rango 32 y alpha 64 en todas las capas lineales, optimizador AdamW con tasa de aprendizaje 2e-4, recorte de gradiente 1.0, tamano de lote efectivo 16 y decaimiento coseno con un 10 % de warmup durante 2 epocas sobre Wikitext-2; la perdida bajo de 2,2911 a 2,0432. Los adaptadores se fusionan permanentemente con `merge_and_unload`, por lo que no hay sobrecarga en inferencia ni dependencia de kernels personalizados. Todo el proceso se ejecuto en una NVIDIA A40 de 48 GB de VRAM.

## Capacidades

- Generacion de texto causal en ingles, como sustituto directo de cualquier pipeline compatible con modelos causales de transformers.
- Razonamiento y generacion de codigo heredados del modelo base Qwen 3.5, aunque sin evaluacion especifica publicada para este checkpoint.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible; depende de las capacidades del modelo base, no verificadas aqui.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma declarada.
- Modo de pensamiento (thinking) o etiquetas think: no documentado en la informacion disponible.
- Vision y audio: no disponibles; la pipeline declarada es text-generation.
- Compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).

## Casos de uso

- Sustitucion directa en pipelines existentes de transformers: al mantener la misma arquitectura `qwen3_5_text` y pesos en safetensors, puede reemplazar al modelo base cambiando solo el identificador del repositorio, sin modificar el codigo de carga ni los kernels.
- Generacion de texto en ingles con requisitos moderados de memoria: los 4,16 mil millones de parametros en bfloat16 permiten desplegarlo en GPUs de gama alta de consumo con suficiente VRAM, util para prototipado y entornos de desarrollo.
- Investigacion sobre poda estructural: sirve como referencia reproducible de un pipeline ASVD con perfilado Hessiano y LoRA de recuperacion, util para equipos que evaluen tecnicas de compresion sobre modelos Qwen.
- Experimentos de ablacion y comparacion: al ser un derivado del modelo base con un 6,86 % menos de parametros en las matrices objetivo, permite medir el impacto de la factorizacion en tareas de lenguaje general.
- Generacion aumentada por recuperacion en dominios generales: con contexto suficiente segun el modelo base, puede integrarse en sistemas RAG en ingles, aunque el autor recomienda ajuste fino adicional para dominios especializados.
- Fine-tuning posterior sobre tareas concretas: el checkpoint es un punto de partida valido para ajuste supervisado en tareas de codigo, redaccion o clasificacion, dado que la recuperacion con LoRA solo uso Wikitext-2 y el autor aconseja especializacion para produccion.
- Evaluacion de deriva de dominio: util para estudiar como afecta una calibracion de solo 1024 tokens de lenguaje natural general a tareas de sintaxis estricta o generacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas del proceso de compresion: perdida de cross-entropy de 2,0432 tras la segunda epoca de recuperacion, 47.821.312 parametros eliminados y presupuestos de varianza retenida entre el 91,60 % y el 95,00 %.

| Metrica del pipeline | Valor |
|---|---|
| Precision de ejecucion y almacenamiento | bfloat16 nativo |
| Hardware de ejecucion | NVIDIA A40 (48 GB) |
| Longitud de calibracion | 1024 tokens |
| Matrices factorizadas | 64 (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `down_proj`) |
| Parametros eliminados | 47.821.312 (6,86 % sobre matrices objetivo) |
| Varianza retenida (min / max) | 91,60 % – 95,00 % |
| Perdida final de recuperacion (epoca 2) | 2,0432 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,3 GB solo para pesos (4,16 mil millones de parametros a 2 bytes), mas cache KV y activaciones; en la practica se recomienda reservar entre 10 y 12 GB para contextos moderados.
- GPU recomendadas: NVIDIA A40, A100 o H100 para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bfloat16 con margen amplio.
- GPU de consumo: cabe en tarjetas con 12 GB o mas en bfloat16 o float16; en GPUs con menos VRAM seria necesario recurrir a cuantizacion, que no esta documentada para este checkpoint.
- Opciones de despliegue: transformers con `device_map="auto"` es la via documentada; vLLM, TGI, llama.cpp y Ollama no estan verificados en la informacion disponible, y el autor advierte de posibles avisos por ausencia de `causal_conv1d` y `flash-linear-attention` en entornos PyTorch estandar, con retroceso seguro a operaciones de referencia.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen-3.5-4B-Auto-ASVD | 4.157.929.984 | no disponible | apache-2.0 | Variante podada y recuperada con LoRA del modelo base |
| Qwen/Qwen3.5-4B | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base sin poda; referencia directa de comparacion |
| Otras variantes podadas de Qwen 3.5 | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion proporcionada |

La unica comparacion fundamentada es con el modelo base Qwen/Qwen3.5-4B, del que este checkpoint elimina 47.821.312 parametros en las matrices objetivo. No hay datos publicados que permitan comparar rendimiento en tareas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Deriva de dominio: la recuperacion con LoRA se hizo sobre un flujo de calibracion de 1024 tokens de Wikitext-2, lenguaje natural general; el autor recomienda ajuste fino especifico para dominios como diagnostico medico, generacion de codigo con sintaxis estricta o redaccion legal.
- Dependencias de kernels: en entornos PyTorch estandar pueden aparecer avisos por falta de `causal_conv1d` y `flash-linear-attention`; el modelo recurre a operaciones de referencia sin perdida de precision declarada, pero el rendimiento puede resentirse.
- Idiomas: solo se declara ingles; el uso en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad ni de tasas de alucinacion para esta variante.
- Sesgos: no se publica informacion sobre sesgos conocidos del checkpoint ni del corpus de recuperacion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B, ya que esta variante es un finetune derivado.
- Madurez: el repositorio tiene 81 descargas y 1 like, con actualizacion el 1 de octubre de 2026; no hay evidencia de validacion independiente ni de uso en produccion.
- Contexto maximo: no se especifica la longitud de contexto soportada por esta variante; la cifra de 1024 tokens corresponde solo a la calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kodjaoglanian/Qwen-3.5-4B-Auto-ASVD
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper o blog del pipeline ASVD: no disponible
- Repositorio de codigo: no disponible
- Demos: no disponible
