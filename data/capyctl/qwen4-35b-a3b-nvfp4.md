# capyctl/Qwen4-35B-A3B-NVFP4

## Resumen

capyctl/Qwen4-35B-A3B-NVFP4 es un reempaquetado de compatibilidad del modelo RadixArk/Qwen4-35B-A3B-NVFP4, una variante cuantizada en NVFP4 (formato de 4 bits de NVIDIA, gestionado mediante ModelOpt) de un modelo Qwen4 de arquitectura MoE con 35B de parametros totales y 3B activos. El autor del reempaquetado, capyctl, no modifica los pesos: los 11 shards safetensors son una copia byte a byte del original, y los cambios se limitan a renombrar los tipos de modelo en el config para que coincidan con el registro nativo de vLLM 0.35.0 y SGLang 1.0.0, y a promover los ficheros de tokenizer a la raiz para evitar ejecucion de codigo remoto.

El objetivo del reempaquetado es permitir el despliegue con `trust_remote_code=False` en versiones estandar de los motores de inferencia, algo relevante en entornos de produccion donde no se permite cargar codigo Python arbitrario desde el repositorio. La licencia es Apache 2.0 y el repositorio ocupa 46,9 GB.

No se dispone de informacion detallada sobre el entrenamiento, los idiomas soportados ni los benchmarks del modelo original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con torre de vision (vision_config presente en config.json) |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt); el repo se etiqueta como 8-bit en los tags de Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards) con model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 35B de parametros totales y 3B activos por token, segun la nomenclatura del identificador. El config.json incluye tanto `text_config` como `vision_config`, lo que indica que el modelo original es multimodal (texto y vision), aunque no se detalla la arquitectura concreta de la torre de vision ni del encoder de texto. El reempaquetado renombra los tipos de modelo de `qwen4_moe` a `qwen4_exp` (y sus variantes `_text` y `_vision`) para alinearse con el registro nativo de vLLM 0.35.0 y SGLang 1.0.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La cuantizacion NVFP4 se realizo con ModelOpt (NVIDIA) sobre el modelo base, y los pesos resultantes son identicos byte a byte a los del repositorio RadixArk.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidades multimodales (texto y vision) inferidas de la presencia de `vision_config` en el config, aunque no se detallan las tareas concretas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en produccion con vLLM 0.35.0 sin codigo remoto: el reempaquetado permite cargar el modelo con `trust_remote_code=False` en versiones estandar de vLLM, lo que simplifica la integracion en pipelines de inferencia con politicas de seguridad estrictas.
- Despliegue en SGLang 1.0.0: la compatibilidad con el registro nativo de SGLang permite servir el modelo con su servidor de inferencia sin parches adicionales.
- Servicio de inferencia multimodal: la presencia de vision_config sugiere que el modelo puede atender tareas de comprension de imagen y texto, aunque las capacidades concretas no estan documentadas.
- Evaluacion de modelos MoE cuantizados en NVFP4: util para investigadores que quieran medir el impacto de la cuantizacion NVFP4 frente a los pesos originales en tareas de razonamiento y generacion.
- Integracion en entornos con GPU Blackwell: NVFP4 es un formato nativo de las GPU NVIDIA Blackwell, por lo que el modelo esta orientado a despliegues sobre esa generacion de hardware.
- Base para fine-tuning o destilacion: al estar bajo Apache 2.0 y en safetensors, el modelo puede servir como punto de partida para adaptaciones, aunque la cuantizacion NVFP4 limita el fine-tuning directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 46,9 GB, pero no se debe inferir VRAM a partir de ese dato ni del recuento de parametros sin verificar.
- GPU recomendadas: no disponible en la informacion proporcionada. NVFP4 es un formato de NVIDIA orientado a GPU Blackwell (serie B200/GB200), pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.0 con `trust_remote_code=False`, segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| capyctl/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos Qwen4 MoE | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el repositorio upstream RadixArk/Qwen4-35B-A3B-NVFP4, del que este es una copia byte a byte de pesos con cambios en config y tokenizer para compatibilidad con motores estandar.

## Limitaciones y advertencias

- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y no ha sido verificado; no se deben inferir requisitos de VRAM a partir de el.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La cuantizacion NVFP4 es un formato de 4 bits con soporte limitado fuera de GPU NVIDIA Blackwell; puede no funcionar en hardware anterior.
- Los tags de Hugging Face indican 8-bit mientras que el nombre y la model card indican NVFP4 (4 bits); esta discrepancia no esta resuelta en la documentacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni contexto maximo.
- Aunque la licencia es Apache 2.0, el modelo base y la cuantizacion pueden estar sujetos a terminos adicionales de NVIDIA ModelOpt o de Qwen, no detallados en la informacion proporcionada.
- El modelo depende de versiones concretas de vLLM (0.35.0) y SGLang (1.0.0); otras versiones pueden no reconocer los tipos de modelo renombrados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/capyctl/Qwen4-35B-A3B-NVFP4
- Repositorio upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Revision fijada del upstream: b5e5f103d0413640b83981af5b9cb932fd0e6d53
