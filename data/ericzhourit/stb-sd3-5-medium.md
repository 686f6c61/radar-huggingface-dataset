# Ericzhourit/STB-SD3.5-Medium

## Resumen

STB-SD3.5-Medium es un conjunto de pesos LoRA para Stable Diffusion 3.5 Medium, desarrollado por Ericzhourit, que aplica un ajuste fino mediante aprendizaje por refuerzo multiobjetivo sobre modelos de difusion. El adaptador se entrena de forma simultanea con cinco recompensas: GenEval, precision OCR, PickScore, CLIPScore y HPSv2.1, lo que permite mejorar la alineacion con instrucciones, la fidelidad del texto renderizado y la calidad estetica en una sola pasada de optimizacion.

El modelo esta vinculado al articulo "Smooth Then Balance: Gradient Smoothing and Preference Anchoring for Multi-Objective Diffusion RL" (Zhou et al., ICLR 2027), cuyo codigo se publica por separado bajo licencia Apache-2.0. Al tratarse de un adaptador LoRA sobre el transformer de SD 3.5 Medium, el repositorio ocupa solo unos 0,1 GB y requiere descargar el modelo base (con acceso restringido) para su uso.

Su relevancia radica en que demuestra una metodologia de RL multiobjetivo aplicada a difusion, un area donde la mayoria de los ajustes se centran en una unica recompensa. Las condiciones de muestreo recomendadas son sin classifier-free guidance (`guidance_scale=1.0`), 40 pasos y resolucion 512 x 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer de Stable Diffusion 3.5 Medium (modelo de difusion) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Stability AI Community License (derivada del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA cargado con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer de Stable Diffusion 3.5 Medium, un modelo de difusion de tipo MMDiT (transformer multimodal) que procesa conjuntamente tokens de texto e imagen. El ajuste se realiza mediante LoRA, lo que mantiene congelados los pesos del modelo base y entrena unicamente matrices de bajo rango.

El entrenamiento emplea aprendizaje por refuerzo multiobjetivo sobre difusion, optimizando de forma simultanea cinco recompensas: GenEval (alineacion con la instruccion), precision OCR (legibilidad del texto generado), PickScore (preferencia humana), CLIPScore (similitud texto-imagen) y HPSv2.1 (calidad estetica). La innovacion tecnica principal es el metodo "Smooth Then Balance", que combina suavizado de gradientes y anclaje de preferencias para equilibrar objetivos que pueden entrar en conflicto. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF clasico.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en ingles.
- Mejora de la alineacion con la instruccion gracias a la recompensa GenEval.
- Renderizado de texto legible en imagenes (precision OCR), util para carteles, rotulos y escaparates.
- Calidad estetica y preferencia humana optimizadas mediante PickScore y HPSv2.1.
- Similitud semantica texto-imagen optimizada con CLIPScore.
- Muestreo sin classifier-free guidance (`guidance_scale=1.0`) a 40 pasos y 512 x 512, configuracion con la que fue entrenado y evaluado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Generacion de carteles y rotulos con texto legible: la recompensa de precision OCR permite producir imagenes con texto renderizado correctamente, como escaparates o letreros, usando la configuracion recomendada de 40 pasos y `guidance_scale=1.0`.
- Prototipado de material grafico alineado con instrucciones: la recompensa GenEval mejora el cumplimiento de instrucciones complejas, adecuado para bocetos de ilustraciones o portadas que deben respetar varios elementos descriptivos.
- Generacion de imagenes de producto con calidad estetica controlada: las recompensas PickScore y HPSv2.1 favorecen resultados agradables visualmente, util en catalogos o mockups.
- Investigacion en RL para modelos de difusion: el adaptador sirve como referencia reproducible del metodo STB para experimentar con optimizacion multiobjetivo sobre SD 3.5 Medium.
- Ajuste de pipelines de difusion en produccion: al ser un LoRA de 0,1 GB, puede cargarse sobre el transformer base con PEFT y diffusers sin duplicar el modelo completo, facilitando el despliegue en infraestructura existente.
- Evaluacion comparativa de recompensas: permite analizar el equilibrio entre alineacion, OCR y estetica frente al modelo base en tareas de generacion controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base SD 3.5 Medium se ejecuta tipicamente en GPU con al menos 8-12 GB de VRAM en float16, pero este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: diffusers con PEFT (`StableDiffusion3Pipeline` + `PeftModel.from_pretrained`), tal como muestra el ejemplo de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STB-SD3.5-Medium | LoRA de 0,1 GB sobre SD 3.5 Medium | No aplica | Sin benchmarks publicados | Stability AI Community License | Hugging Face (requiere acceso al base) |
| Stable Diffusion 3.5 Medium (base) | No disponible en la informacion | No aplica | No disponible | Stability AI Community License | Hugging Face (gated) |
| Alternativas LoRA de RL multiobjetivo para difusion | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de SD 3.5 Medium hereda los sesgos del modelo base.
- Riesgo de alucinacion: como modelo generativo de imagenes, puede producir contenido incoherente o inexacto respecto a la instruccion, aunque las recompensas de alineacion reducen este riesgo.
- Limitaciones de contexto o idioma: solo soporta ingles; no hay ventana de contexto textual.
- Restricciones de licencia: los pesos se distribuyen bajo Stability AI Community License, con condiciones de uso comercial definidas por Stability AI; es necesario revisar el texto completo de la licencia antes de un uso comercial.
- Requiere acceso al modelo base restringido `stabilityai/stable-diffusion-3.5-medium`; sin ese acceso el adaptador no es utilizable.
- El adaptador esta entrenado y evaluado con `guidance_scale=1.0`, 40 pasos y 512 x 512; usarlo con otros valores puede degradar la calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion independiente.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX) para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Ericzhourit/STB-SD3.5-Medium
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Licencia del modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md
- Codigo de entrenamiento (Apache-2.0): https://github.com/zzzqzhou/STB
