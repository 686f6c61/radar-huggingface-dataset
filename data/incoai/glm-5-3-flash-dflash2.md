# incoai/GLM-5.3-Flash-DFlash2

## Resumen

GLM-5.3-Flash-DFlash2 es un modelo borrador (draft model) de decodificación especulativa desarrollado por Inco AI para acelerar la inferencia de `zai-org/GLM-5.3-Flash`. No es un modelo de lenguaje autonomo: se ejecuta dentro de un servidor de decodificación especulativa (SGLang) y genera bloques de tokens candidatos que el modelo objetivo verifica despues. Su mecanismo, denominado DFlash 2, combina difusion por bloques (block diffusion) con un selector de rutas candidatas para predecir un bloque completo de tokens en una sola pasada.

El checkpoint tiene unos 1.171 millones de parametros en pesos completos (7,0 GB en el repositorio del Hub, en formato safetensors) y se publica bajo licencia Apache 2.0. Su relevancia practica radica en que la decodificacion es sin perdida (lossless): con estrategia greedy la salida coincide exactamente con la del modelo objetivo, y con muestreo se preserva su distribucion, por lo que puede desplegarse como acelerador sin comprometer la calidad de generacion.

Los resultados de benchmarks de este checkpoint estan pendientes de re-medicion segun la propia model card, de modo que su rendimiento cuantitativo no se puede evaluar todavia con datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de difusion por bloques con backbone de convoluciones dinamicas de dos tomas y selector de ruta candidata (etiquetas: qwen3, dflash, dflash2, block-diffusion) |
| Parametros totales | 1.171.080.448 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo objetivo recomendado se sirve en NVFP4: `nvidia/GLM-5.3-Flash-NVFP4`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlash 2 es un borrador de difusion por bloques para decodificacion especulativa. En lugar de generar tokens uno a uno, predice un bloque completo en una sola pasada y conserva los mejores candidatos en cada posicion; a continuacion, un selector ligero traza una unica ruta coherente a traves de esos candidatos. El backbone incorpora convoluciones dinamicas de dos tomas (two-tap dynamic convolutions) para evitar que la calidad del borrador decaiga hacia el final del bloque. Las etiquetas del repositorio incluyen `qwen3`, lo que sugiere que el backbone se construye sobre componentes de la familia Qwen 3, aunque la arquitectura exacta no esta detallada en la informacion disponible.

La model card indica que la decodificacion es sin perdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribucion. No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO. El modelo se clasifica con `inference: false` en el Hub, es decir, no esta destinado a invocarse como modelo generativo independiente sino como borrador dentro de SGLang con el algoritmo especulativo `DFLASH`.

## Capacidades

- Generacion de bloques de tokens candidatos para un modelo objetivo determinado (`zai-org/GLM-5.3-Flash`), con prediccion paralela en una sola pasada.
- Seleccion de una ruta coherente entre los mejores candidatos por posicion mediante un selector ligero.
- Decodificacion especulativa sin perdida: salida greedy identica al modelo objetivo y preservacion de la distribucion en muestreo.
- Backbone con convoluciones dinamicas de dos tomas para mantener la calidad del borrador al final del bloque.
- Integracion nativa con SGLang (`--speculative-algorithm DFLASH`) y backend de atencion `fa4`.
- No es un modelo de proposito general: no genera texto de forma autonoma ni dispone de tool calling, capacidades de agente, vision, audio o modo de razonamiento propios. Cualquier capacidad de ese tipo la aporta el modelo objetivo que acelera.
- Idiomas y capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion de GLM-5.3-Flash: servir el modelo objetivo con `--speculative-algorithm DFLASH` y este borrador reduce la latencia por token al verificar bloques candidatos en paralelo, sin alterar la salida del modelo objetivo.
- Despliegue en un unico NVIDIA B300: la configuracion de referencia de la model card (GLM-5.3-Flash-NVFP4 en NVFP4 mas el borrador DFlash 2) esta pensada para servirse en una sola GPU Blackwell de gama alta, simplificando la topologia de inferencia.
- Aplicaciones sensibles a la exactitud de la salida: al ser la decodificacion sin perdida, el borrador es adecuado para entornos donde no se acepta degradacion de calidad, como generacion de codigo con verificacion exacta o pipelines de evaluacion reproducibles.
- Reduccion de coste por token en cargas de texto de alta concurrencia: al disminuir el numero de pasadas del modelo objetivo por token generado, se amortiza el coste de GPU por peticion en tareas de generacion de texto masiva.
- Servicio de agentes y tool calling sobre GLM-5.3-Flash: las capacidades de funcion llamada y multi-paso las aporta el modelo objetivo; el borrador acelera cada turno generado dentro de esos bucles.
- Investigacion en decodificacion especulativa: el repositorio sirve como referencia reproducible para experimentar con borradores de difusion por bloques, selectores de ruta y backend de atencion fa4 en SGLang.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de este checkpoint se estan re-midiendo y se publicaran cuando sean definitivas.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,3 GB en FP16/BF16 (1.171 millones de parametros en safetensors de 7,0 GB en el repositorio, que incluye pesos y ficheros auxiliares) mas la memoria de la cache KV asociada al bloque borrador; la model card no publica cifras exactas.
- GPU recomendadas: NVIDIA B300 para la configuracion de referencia de la model card (servidor SGLang con GLM-5.3-Flash-NVFP4). No se documentan otras GPU.
- GPU de consumo: no hay datos publicados sobre ejecucion en RTX 4090 u otras GPU de consumo; el modelo depende de un servidor de decodificacion especulativa y de la GPU donde se sirva el modelo objetivo, por lo que la viabilidad en GPU de consumo no esta confirmada.
- Opciones de despliegue: SGLang 1.0.1 como unico servidor documentado, con los parametros `--speculative-algorithm DFLASH`, `--speculative-draft-model-path incoai/GLM-5.3-Flash-DFlash2` y `--speculative-draft-attention-backend fa4`. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles (benchmarks pendientes de re-medicion).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| incoai/GLM-5.3-Flash-DFlash2 | Draft model de difusion por bloques | 1.171 millones | no disponible | Apache 2.0 | Disponible en el Hub; benchmarks pendientes |
| DFLash original (Chen et al., ICML 2026) | Draft model de difusion por bloques (version previa) | no disponible | no disponible | no disponible | Publicado como paper |
| Borradores especulativos estandar de tipo EAGLE/Medusa | Draft model autorregresivo por token | no disponible | no disponible | no disponible | En la informacion disponible no hay comparativa cuantitativa |

No hay datos de rendimiento publicados para este checkpoint, por lo que la comparativa cuantitativa con alternativas no esta disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: la model card indica `inference: false` y requiere un servidor de decodificacion especulativa (SGLang) junto al modelo objetivo `zai-org/GLM-5.3-Flash`. No puede usarse como generador de texto independiente.
- La model card no detalla sesgos conocidos, idiomas ni composicion del entrenamiento; las posibles limitaciones derivadas de sesgos son no disponibles.
- Riesgo de alucinacion: al ser un borrador verificado por el modelo objetivo y con decodificacion sin perdida, no introduce alucinaciones propias; la calidad final depende del modelo objetivo.
- Restricciones de licencia: Apache 2.0 en el borrador; las condiciones de uso del modelo objetivo GLM-5.3-Flash deben consultarse en su propio repositorio.
- Ecosistema muy restringido: solo se documenta SGLang 1.0.1 y el backend de atencion fa4, con la configuracion de referencia sobre una NVIDIA B300; no se conocen cifras de rendimiento ni soporte en otros frameworks.
- Longitud de contexto e idiomas soportados: no disponibles.
- Benchmarks: las cifras del checkpoint estan pendientes de re-medicion, por lo que no conviene basar decisiones de despliegue en estimaciones de aceleracion no publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
- Modelo objetivo: https://huggingface.co/zai-org/GLM-5.3-Flash
- Modelo objetivo en NVFP4 (recomendado en la model card): https://huggingface.co/nvidia/GLM-5.3-Flash-NVFP4
- Servidor SGLang: https://github.com/sgl-project/sglang
- Paper original citado (DFlash: Block Diffusion for Flash Speculative Decoding, ICML 2026): no disponible enlace directo en la informacion facilitada.
