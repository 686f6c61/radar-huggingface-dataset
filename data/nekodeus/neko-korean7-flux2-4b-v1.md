# Nekodeus/neko-korean7-flux2-4b-v1

## Resumen

`Nekodeus/neko-korean7-flux2-4b-v1` es un LoRA de personaje para el modelo de difusion texto-a-imagen FLUX.2-klein-base-4B de Black Forest Labs. Lo desarrolla el usuario Nekodeus como parte de su conjunto "Korean Top-10", una serie de adaptadores de personaje entrenados sobre imagenes de figuras publicas coreanas. En este caso, el LoRA reproduce el rostro de la actriz Jun Ji-hyun mediante el token disparador `korean7`.

El modelo no es un modelo base autonomo: es un adaptador de bajo rango (rank 16) que debe cargarse junto con FLUX.2-klein-base-4B, un transformer de difusion de aproximadamente 4.000 millones de parametros que emplea un codificador de texto Qwen3-4B. El entrenamiento se realizo sobre 43 imagenes curadas y verificadas facialmente con OpenCV, con 2000 pasos y buckets de 512 y 768 pixeles.

Su relevancia es acotada: se trata de un artefacto de investigacion y experimentacion creativa publicado con licencia Apache 2.0, sin descargas ni validacion comunitaria en el momento de redactar esta ficha. Resulta util como ejemplo de pipeline de fine-tuning de personaje con ai-toolkit sobre hardware consumer (una unica T4) y como referencia para quien quiera replicar el flujo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion FLUX.2-klein-base-4B con codificador de texto Qwen3-4B |
| Parametros totales | No disponible (el LoRA tiene rank 16; el modelo base ronda los 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a difusion texto-a-imagen) |
| Tipos de cuantizacion | El entrenamiento uso base cuantizada a 8 bits y fp16; el LoRA se distribuye en el formato de ai-toolkit/diffusers |
| Idiomas soportados | No disponible (el prompt se procesa via el codificador Qwen3-4B del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Diffusers (compatible con pipelines FLUX.2-4B y ComfyUI) |

## Arquitectura y entrenamiento

El LoRA se entrena sobre FLUX.2-klein-base-4B, un modelo de difusion de tipo flow matching con un transformer de unos 4000 millones de parametros y un codificador de texto Qwen3-4B. El adaptador inserta matrices de bajo rango con dimension y alpha de 16 en las capas del transformer, de modo que solo se actualiza una fraccion minima de pesos y el resto del modelo permanece congelado.

El entrenamiento se ejecuto con ostris ai-toolkit (arquitectura `flux2_klein_4b`) en una GPU T4 de Kaggle, con 2000 pasos, batch 1, optimizador AdamW8bit, tasa de aprendizaje 1e-4, checkpointing de gradientes y base cuantizada a 8 bits en fp16. El dataset consta de 43 imagenes de Jun Ji-hyun verificadas con OpenCV, con leyendas uniformes del tipo "a photo of korean7 person", y buckets de resolucion 512 y 768. No se documenta uso de RLHF ni de DPO, algo esperable en un LoRA de personaje.

## Capacidades

- Generacion de imagenes fotorrealistas del rostro de Jun Ji-hyun al incluir el token `korean7` en el prompt.
- Control de estilo y composicion mediante el prompt de texto, heredado del modelo base FLUX.2-klein-base-4B.
- Compatibilidad con pipelines diffusers y ComfyUI para FLUX.2-4B.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingue limitada a lo que permita el codificador Qwen3-4B del modelo base; no documentada en la model card.
- No incluye modo thinking, vision de entrada ni audio.

## Casos de uso

- Prototipado de personajes en produccion audiovisual: generar variaciones de un rostro concreto para storyboards o previsualizacion, usando `korean7` junto con descripciones de escena y luz.
- Ilustracion editorial y fan art: crear retratos estilizados de la actriz para piezas divulgativas, respetando la licencia Apache 2.0 del adaptador.
- Investigacion en fine-tuning de personaje: servir de referencia reproducible del pipeline ai-toolkit sobre FLUX.2-4B con una sola T4, util para calibrar hiperparametros (rank, pasos, learning rate).
- Benchmarking de LoRAs de identidad: comparar la fidelidad facial de este adaptador frente a otros de la serie Korean Top-10 sobre el mismo modelo base.
- Generacion de datasets sinteticos: producir imagenes etiquetadas con un rostro consistente para tareas de reconocimiento facial o aumentacion de datos, siempre con las cautelas legales correspondientes.
- Demos creativas en ComfyUI: integrar el LoRA en flujos de trabajo con ControlNet o inpainting para composiciones controladas en entornos de exhibicion o docencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa unos pocos megabytes; el requisito real lo marca el modelo base FLUX.2-klein-base-4B.
- Para inferencia del base en fp16 se estiman del orden de 8-10 GB de VRAM; con cuantizacion a 8 bits o 4 bits puede reducirse a 5-7 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso comodo en fp16.
- Cabe en GPUs consumer de gama media-alta (RTX 4070 Ti, 4080) si se aplica cuantizacion; en T4 (16 GB) se entreno con base a 8 bits, por lo que la inferencia tambien es viable.
- Despliegue: diffusers (pipeline FLUX.2-4B), ComfyUI, o servidores tipo vLLM/TGI no aplican (no es un LLM). Para servir imagenes se usaria un wrapper HTTP sobre diffusers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean7-flux2-4b-v1 (este) | LoRA rank 16 sobre base de ~4B | No aplica | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Otros LoRAs de la serie Korean Top-10 (Nekodeus) | LoRA rank 16 sobre el mismo base | No aplica | No disponible | Apache 2.0 | Hugging Face |
| FLUX.2-klein-base-4B (modelo base) | ~4B | No aplica | No disponible en esta ficha | Segun Black Forest Labs | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dataset: solo 43 imagenes de una unica persona, lo que puede producir sobreajuste y escasa diversidad de poses, iluminacion y expresiones.
- Riesgo de alucinacion visual: el LoRA puede generar rasgos faciales inconsistentes o mezclar identidades cuando el prompt es ambiguo o la escena se aleja de los datos de entrenamiento.
- Uso de imagen de una persona real: la generacion de rostros de figuras publicas plantea riesgos de suplantacion, difamacion y derechos de imagen, aunque la licencia del adaptador sea Apache 2.0.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia y condiciones de uso del modelo base FLUX.2-klein-base-4B de Black Forest Labs.
- No hay validacion comunitaria (0 descargas, 0 likes) ni documentacion de calidad mas alla de la model card.
- El soporte de idiomas y la calidad del prompt dependen del codificador Qwen3-4B del base; no se documenta el comportamiento multilingue.
- No apto para tareas de lenguaje, codigo, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean7-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- Muestras de entrenamiento: https://huggingface.co/Nekodeus/neko-korean7-flux2-4b-v1/tree/main/samples
