# kcimc/blind-self-portrait-qwen-image-edit-2511-lora

## Resumen

Blind Self Portrait Line-Art LoRA es un adaptador LoRA para el modelo de edicion de imagen `Qwen/Qwen-Image-Edit-2511`, desarrollado por el usuario kcimc. Su funcion es convertir retratos fotograficos en dibujos de linea limpios, con trazo negro solido sobre fondo blanco, aptos para vectorizacion de linea continua y ploteado. No es un modelo generativo autonomo: requiere el transformer base de Qwen-Image-Edit-2511 y, en la configuracion validada, el adaptador de aceleracion Lightning del mismo ecosistema.

El adaptador resuelve un problema muy concreto de un proyecto artistico de instalacion (Blind Self Portrait): sustituir un adaptador anterior de mayo de 2026 (`step-1428.safetensors`) que obtenia resultados notablemente peores en la metrica interna del proyecto. La version actual, denominada Sunburst v4, se entreno sobre 944 pares de recortes de rostro y dibujos generados, con rango 32 y 2832 pasos.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino de bajo rango sobre un modelo de edicion de imagen moderno, con evaluacion cuantitativa publicada (F-score de esqueleto a 3 px y error de landmarks faciales) y pesos verificables por hash SHA-256. El repositorio ocupa 0,9 GB e incluye tanto el adaptador nuevo como el anterior por motivos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion Qwen-Image-Edit-2511 |
| Parametros totales | no disponible (adaptador LoRA de rango 32; no se indica el numero exacto de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolucion de trabajo 1024x1024) |
| Tipos de cuantizacion | no disponible (el transformer base se congela en FP8 durante el entrenamiento; pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible (la tarea es portrait-to-line-art, sin componente textual multilingue declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`sunburst-v4-step-2832.safetensors`, `step-1428.safetensors`) |
| Rango LoRA | 32 |
| Modulos objetivo | `to_q, to_k, to_v, add_q_proj, add_k_proj, add_v_proj, to_out.0, to_add_out, img_mlp.net.2, img_mod.1, txt_mlp.net.2, txt_mod.1` |
| Modelo base | Qwen/Qwen-Image-Edit-2511 |
| Adaptador de aceleracion | lightx2v/Qwen-Image-Edit-2511-Lightning (4 pasos) |
| Resolucion de trabajo | 1024x1024 |
| Pasos de inferencia validados | 4 |
| Escala del adaptador | 1.0 |
| Tamano del repositorio | 0.9 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen-Image-Edit-2511, un modelo de edicion de imagen basado en transformer de difusion. La LoRA de rango 32 se inyecta en las proyecciones de atencion (query, key, value y sus equivalentes adicionales para imagen y texto), en las salidas de atencion (`to_out.0`, `to_add_out`) y en las capas MLP y de modulacion tanto de la rama de imagen como de la rama de texto (`img_mlp.net.2`, `img_mod.1`, `txt_mlp.net.2`, `txt_mod.1`). El transformer base permanece congelado en FP8 durante el entrenamiento y se emplea el flag `zero_cond_t`.

El conjunto de entrenamiento consta de 944 pares formados por recortes de rostro de produccion de los archivos de Cinekid (2021) y Vibecon (2026), cada uno emparejado con un dibujo generado por `gpt-image-2.6-sunburst` en calidad alta usando el prompt v4 del proyecto. Ese prompt excluye fondos, arrugas, marcas cutaneas y barba corta, y representa las barbas solo como contorno exterior. Se reservaron 50 fotos adicionales para evaluacion. El entrenamiento se realizo con DiffSynth-Studio LoRA, learning rate 1e-4, 3 epocas, 2832 pasos con batch 1 y resolucion de 1024 px. No se documenta uso de RLHF ni DPO, algo esperable en un adaptador de estilo visual.

## Capacidades

- Conversion de retrato a dibujo de linea: genera contornos negros solidos sobre fondo blanco a partir de un recorte de rostro centrado.
- Salida apta para vectorizacion de linea continua y ploteado fisico, segun la descripcion del autor.
- Supresion selectiva de detalles no deseados (arrugas, marcas de piel, barba corta) gracias al prompt de entrenamiento especifico.
- Inferencia acelerada a 4 pasos en combinacion con el adaptador Lightning, lo que reduce el coste por imagen.
- Integracion en pipelines de `diffusers` mediante carga multiple de adaptadores y `set_adapters`.
- Compatibilidad con el adaptador anterior `step-1428.safetensors` para comparacion y reproducibilidad.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o video.

## Casos de uso

- Instalaciones artisticas interactivas: el adaptador convierte en tiempo casi real el retrato de un visitante en un dibujo de linea, que puede enviarse a un plotter o a un sistema de dibujo por coordenadas. Los 4 pasos de inferencia con Lightning lo hacen viable en una cabina.
- Vectorizacion automatica de retratos: la salida de trazo negro solido sobre blanco simplifica el paso posterior de trazado de contornos y reduce la limpieza manual antes de generar SVG.
- Generacion de arte de linea para serigrafia o grabado: al eliminar texturas y sombreados, el resultado se presta a procesos de impresion de uno o dos tintas sin retoques.
- Prototipado de retratos estilizados en aplicaciones creativas: un estudio puede ofrecer un filtro de "retrato a linea" coherente con un estilo definido, en lugar de depender de un prompt generico.
- Investigacion en adaptacion de modelos de edicion: sirve como ejemplo documentado de entrenamiento LoRA con evaluacion cuantitativa y hashes de integridad, util para replicar metodologia.
- Evaluacion comparativa de adaptadores: el repositorio conserva dos versiones del adaptador sobre la misma base, lo que permite medir el impacto de cambios en datos y prompt con una metrica comun.
- Pipeline de produccion con control de calidad: el error medio de landmarks faciales (7,3 px) permite fijar umbrales automaticos de rechazo de imagenes mal generadas antes de enviarlas a impresion.

## Benchmarks y rendimiento

Evaluacion sobre 50 fotos reservadas, dibujadas con Lightning a 4 pasos. F-score de esqueleto a 3 px sobre imagenes de 512 px, comparado contra dos muestras independientes de Sunburst:

| Adaptador | F@3 vs Sunburst a / b |
|---|---|
| Sunburst contra si mismo (techo) | 0.762 |
| Este adaptador (Sunburst v4, step 2832) | 0.729 / 0.737 |
| Adaptador anterior `step-1428` | 0.580 / 0.584 |

Error medio de landmarks faciales de MediaPipe sobre los dibujos respecto a la foto original:

| Fuente | Error medio (px) |
|---|---|
| Este adaptador | 7.3 |
| Sunburst | 14.3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni serian aplicables a un adaptador de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio del adaptador ocupa 0,9 GB; el consumo dominante corresponde al transformer base Qwen-Image-Edit-2511, cuyo peso en precision completa o FP8 condiciona el requisito total.
- GPU recomendadas: no especificadas por el autor. Por el tamano del modelo base de edicion de imagen y la resolucion de 1024x1024, son razonables GPU de datacenter como A100 o H100 para produccion, y GPU de consumo de gama alta para pruebas.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la cuantizacion del modelo base, no del adaptador.
- Opciones de despliegue: `diffusers` con carga multiple de LoRA (flujo validado por el autor), junto con el adaptador Lightning de 4 pasos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras. La configuracion validada de 4 pasos a 1024x1024 con Lightning esta pensada para minimizar el coste por imagen, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Blind Self Portrait Line-Art LoRA (este) | LoRA sobre Qwen-Image-Edit-2511 | rango 32, total no disponible | 1024x1024 | F@3 0.729 / 0.737 en su evaluacion interna | Apache 2.0 | Hugging Face, 76 descargas |
| Adaptador anterior `step-1428` | LoRA sobre la misma base | rango no disponible | 1024x1024 | F@3 0.580 / 0.584 | Apache 2.0 | Incluido en el mismo repositorio |
| Qwen/Qwen-Image-Edit-2511 (base, sin adaptador) | Transformer de difusion para edicion de imagen | no disponible | no disponible | No evaluado con la metrica del proyecto | no disponible en esta ficha | Hugging Face (modelo base referenciado) |
| lightx2v/Qwen-Image-Edit-2511-Lightning | LoRA de aceleracion | no disponible | 4 pasos | No comparable: cambia el regimen de inferencia, no el estilo | no disponible en esta ficha | Hugging Face |

No se dispone de datos para comparar con adaptadores de line-art de otros autores ni con modelos especializados de retrato a linea, por lo que esa comparacion se considera no disponible.

## Limitaciones y advertencias

- Uso previsto restringido: el autor indica explicitamente que el adaptador esta pensado para su pipeline de prompt y recorte, sobre retratos centrados de 1024 px; fuera de esa configuracion los resultados pueden variar.
- Dependencia del prompt: parte del comportamiento (eliminacion de arrugas, marcas y barba corta) esta codificado en el prompt v4 de entrenamiento, no solo en los pesos; usar otro prompt puede degradar el estilo.
- Dependencia de dos adaptadores: la configuracion validada requiere cargar simultaneamente el LoRA Lightning; usarlo solo no esta evaluado en la model card.
- Sesgo de datos: el entrenamiento usa archivos de dos eventos concretos (Cinekid 2021 y Vibecon 2026), por lo que la distribucion demografica de los rostros puede ser limitada y el rendimiento puede caer en otros grupos de edad, iluminacion o encuadre.
- Riesgo de alucinacion visual: como modelo de difusion, puede inventar o eliminar rasgos faciales; el error medio de landmarks de 7,3 px indica desviaciones no triviales en la geometria del rostro.
- Ausencia de datos multilingues: no se declaran idiomas soportados; no hay componente de texto libre validado.
- Sin garantias de produccion: no se publican latencias, requisitos de VRAM ni pruebas de robustez fuera del conjunto reservado de 50 imagenes.
- Licencia: Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base Qwen-Image-Edit-2511 queda sujeto a su propia licencia, que debe verificarse por separado.
- Repositorio con muy poca traccion (0 likes, 76 descargas): no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kcimc/blind-self-portrait-qwen-image-edit-2511-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Adaptador de aceleracion Lightning: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- DiffSynth-Studio (framework de entrenamiento citado): https://github.com/modelscope/DiffSynth-Studio
- Documentacion de `diffusers` para carga de LoRA: https://huggingface.co/docs/diffusers
