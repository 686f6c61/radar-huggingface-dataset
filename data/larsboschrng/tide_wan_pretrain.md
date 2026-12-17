# larsboschrng/TIDE_wan_pretrain

## Resumen

TIDE_wan_pretrain es un repositorio de pesos (weights only) que contiene snapshots de preentrenamiento continuado del modelo de difusion de video Wan2.1-T2V-1.3B, realizados sobre videos de conduccion en primera persona (front-view driving videos). Lo desarrolla el autor larsboschrng como parte del proyecto TIDE, cuyo proposito es entrenar modelos de video que sirvan como base para cabezales de planificacion (planner heads, alojados en un repositorio separado).

El repositorio no incluye codigo de inferencia ni el paquete Python `tide` que entrena y usa estos pesos; solo contiene los state dicts en float32 de `WanTransformer3DModel` (1.419 B de parametros, 825 tensores), junto con ficheros de configuracion, manifiesto de integridad y requisitos de entorno. Se ofrecen 7 snapshots de preentrenamiento continuado (de 1.000 a 64.000 pasos) y 4 modelos adaptados de 3.000 pasos adicionales, cada uno de aproximadamente 5,29 GiB.

Es relevante porque documenta de forma exhaustiva una receta de ajuste de un difusor de video de 1.3B a un dominio especifico (conduccion) con hiperparametros concretos, y porque expone los checkpoints intermedios y los estados del optimizador en repositorios auxiliares, lo que facilita reproducir o ramificar el entrenamiento. No obstante, la ausencia de model card de uso general, licencia explicita y benchmarks publicados limita su evaluacion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D de difusion (WanTransformer3DModel de diffusers, base Wan2.1-T2V-1.3B) |
| Parametros totales | 1.419 B (825 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de video; ventana de 8 frames a 480 x 832 segun la receta) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (entrenado con prompt de texto vacio) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32 state dict) + state.json, manifest.json, transformer_config.json |

## Arquitectura y entrenamiento

La arquitectura es la del transformer 3D de Wan2.1-T2V-1.3B (`WanTransformer3DModel` de diffusers), sin modificaciones en la configuracion del transformer base (`transformer_config.json` es el del modelo original). El entrenamiento consiste en preentrenamiento continuado sobre ventanas de video de conduccion en primera persona, codificadas frame a frame con el VAE de Wan a 480 x 832, con prompt de texto vacio (embedding UMT5 del prompt vacio, rellenado con ceros hasta 512 tokens).

La receta compartida por todos los snapshots es: batch global de 128 ventanas, AdamW (betas 0.9/0.999, sin weight decay), gradient clipping 1.0, warmup de 300 pasos, flow shift 3.0 y un manifiesto de entrenamiento con 8.193.706 ventanas. La ejecucion principal mantiene una tasa de aprendizaje constante de 3e-5; los snapshots ramifican al 80% de su longitud y decaen a 0 con una raiz cuadrada. Los modelos adaptados se entrenan 3.000 pasos adicionales con tasa 2e-5, batch global 128 y 480 x 832, con hiperparametros registrados `sigma_probs` 0.3, 0.2, 0.5 y `bank_prob` 0.5, sobre un manifiesto de datos mixtos no incluido. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de video condicionada por difusion a partir de los pesos base de Wan2.1-T2V-1.3B (la model card no detalla capacidades de generacion de texto ni de imagen).
- Preentrenamiento continuado especifico de dominio sobre video de conduccion en primera persona.
- Extraccion de caracteristicas para cabezales de planificacion (los planner heads del proyecto TIDE se entrenan sobre las features de los modelos adaptados).
- Uso con prompt de texto vacio: los modelos estan entrenados y se usan con el embedding UMT5 del prompt vacio, no con prompts de texto libres.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Investigacion en difusion de video para conduccion: usar los snapshots intermedios (1.000 a 64.000 pasos) para estudiar la evolucion del ajuste de dominio y comparar curvas de entrenamiento con la tasa constante frente al decaimiento en raiz cuadrada.
- Entrenamiento de cabezales de planificacion: cargar los modelos adaptados (`S0a`, `S1a`, `S3a`, `wana`) y extraer sus features para entrenar los planner heads del repositorio `larsboschrng/TIDE_planner_heads`, que dependen explicitamente de estos pesos.
- Reproduccion de la receta de preentrenamiento continuado: reanudar o ramificar una ejecucion desde un checkpoint del trunk usando los estados del optimizador publicados en `larsbackup/TIDE_wan_optim_states_part1`, `_part2` y `_part3`.
- Barrido de hiperparametros: los 40 snapshots adicionales de `larsbackup/TIDE_wan_snapshots_extra` (barrido de learning rate, hitos del trunk con tasa constante, controles de schedule y semilla) permiten analizar sensibilidad al schedule y a la semilla sin repetir el entrenamiento.
- Generacion de video sintetico de escenas de conduccion: cargar un modelo adaptado en diffusers con carga estricta y generar ventanas de 8 frames a 480 x 832 usando el VAE y el text encoder de Wan2.1-T2V-1.3B-Diffusers.
- Verificacion de integridad en despliegue: el `manifest.json` con tamano y sha256 de cada fichero de pesos permite validar la descarga de los aproximadamente 62 GB antes de cargar el modelo en un servidor nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos se publican en float32 (1.419 B de parametros, aproximadamente 5,3 GiB por snapshot), por lo que la carga en float32 requiere del orden de 5,7 GB solo para pesos, mas el VAE, el text encoder UMT5 y las activaciones del transformer 3D.
- GPU recomendadas: no disponible en la model card; el entorno fijado usa torch 2.9.1 para CUDA 13.0, lo que implica GPU NVIDIA con driver compatible con CUDA 13.0.
- Cabe en GPU de consumo: no disponible; la model card no confirma que quepa en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: carga directa con diffusers (`WanTransformer3DModel.from_pretrained` + `load_file` con `strict=True`), que es exactamente lo que hacen los loaders del paquete `tide`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un difusor de video).
- Latencia y throughput estimados: no disponible.
- Espacio en disco: aproximadamente 62,4 GB para el repositorio completo; 5,29 GiB por snapshot individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIDE_wan_pretrain (este) | 1.419 B | ventanas de 8 frames a 480 x 832 | no disponible | no disponible | Hugging Face, 62,4 GB, 0 descargas |
| Wan2.1-T2V-1.3B (base) | 1.3 B | texto a video, resolucion 480p | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (`Wan-AI/Wan2.1-T2V-1.3B-Diffusers`) |
| TIDE_planner_heads | no disponible | no disponible | no disponible | no disponible | Hugging Face (`larsboschrng/TIDE_planner_heads`) |
| CUE_text_context_models | no disponible | no disponible | no disponible | no disponible | Hugging Face (`larsboschrng/CUE_text_context_models`) |

La comparativa se limita a los modelos del mismo proyecto y al modelo base, ya que la informacion disponible no incluye benchmarks ni especificaciones de alternativas de otros autores.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se indica licencia en los metadatos ni en la model card, lo que impide determinar si el uso comercial esta permitido.
- Solo pesos: no se distribuye el codigo `tide` necesario para entrenar o usar los modelos; sin ese paquete no hay pipeline de inferencia completo.
- Prompt de texto vacio obligatorio: los modelos se entrenaron y se usan con el embedding UMT5 del prompt vacio; no estan condicionados por prompts de texto libres.
- Dominio muy restringido: preentrenamiento continuado solo sobre video de conduccion en primera persona; el rendimiento fuera de ese dominio no esta documentado.
- Manifiesto de datos mixtos no incluido para los modelos adaptados, lo que impide reproducir exactamente su entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base Wan2.1-T2V-1.3B.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- El contenido de la model card es material de referencia del autor; no debe interpretarse como instrucciones de ejecucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsboschrng/TIDE_wan_pretrain
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Planner heads: https://huggingface.co/larsboschrng/TIDE_planner_heads
- Modelos de contexto de texto CUE: https://huggingface.co/larsboschrng/CUE_text_context_models
- Snapshots adicionales: https://huggingface.co/larsbackup/TIDE_wan_snapshots_extra
- Estados del optimizador (parte 1): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part1
- Estados del optimizador (parte 2): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part2
- Estados del optimizador (parte 3): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part3
