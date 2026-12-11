# BennyDaBall/Hy-Nomas-x-LTX-2.5-Audio-Workflows

## Resumen

Hy-Nomas x LTX-2.5 Audio Workflows no es un modelo de pesos, sino un repositorio de dos flujos de trabajo (workflows) para ComfyUI que combinan dos sistemas generativos distintos para producir video con audio sincronizado. Por un lado, Hy-Nomas, el modelo de mundo en video de 8B desarrollado por Tencent Hunyuan, que renderiza escenas por segmentos a partir de una descripcion textual y que carece por completo de pista sonora. Por otro, LTX-2.5 en su variante distilled de Lightricks, un modelo conjunto de audio y video que aqui se emplea unicamente para generar la parte sonora.

La aportacion tecnica del repositorio es un truco de congelacion de latentes: los fotogramas generados por Hy-Nomas se codifican con el VAE de video de LTX-2.5 y se congelan en el espacio latente (mediante el nodo `LTXV Freeze Latent` con mascara de ruido a cero), de modo que LTX no puede alterar ni un solo pixel. A continuacion se une ese latente de video con un latente de audio vacio y se muestrea solo el audio, que al atender al video congelado queda sincronizado con la accion de la imagen.

El resultado es relevante para quienes trabajan con modelos de mundo y pipelines de generacion audiovisual en ComfyUI: permite anadir banda sonora a clips de Hy-Nomas sin entrenar ningun modelo nuevo, reutilizando pesos existentes y con un coste de computo moderado. El repositorio no incluye pesos (0.0 GB) y su licencia MIT cubre solo los ficheros de workflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; workflows de ComfyUI que orquestan dos modelos (Hy-Nomas DiT y LTX-2.5 transformer conjunto audio-video) |
| Parametros totales | No aplica al repositorio; los modelos subyacentes son Hy-Nomas 8B y LTX-2.5 22B (distilled) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos referenciados en int8 (transformer LTX-2.5 y text encoder Gemma4-12B), fp8 (PixelUMM VAE, Qwen2.5-VL-7B) y bf16 (VAEs de video y audio de LTX) |
| Idiomas soportados | No disponible |
| Licencia | MIT para los ficheros de workflow; los modelos conservan sus licencias (LTX-2.x Community License, Hy-Nomas DiT Apache-2.0, PixelUMM One-Way Noncommercial) |
| Formato de pesos | No aplica; el repositorio contiene ficheros JSON de workflow. Los modelos referenciados usan safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su funcionamiento se apoya en dos arquitecturas ajenas. Hy-Nomas es un modelo de mundo en video de 8B con backbone DiT (diffusion transformer) que genera escenas por segmentos y permite extenderlas o controlarlas con entradas tipo WASD. LTX-2.5 es un transformer de 22B en variante distilled que modela conjuntamente audio y video: dispone de un VAE de video y otro de audio independientes, y su entrenamiento le permite generar ambas modalidades de forma acoplada.

La innovacion del workflow consiste en desacoplar esa generacion conjunta. El pipeline sigue cinco pasos: primero rellena el clip hasta la rejilla de fotogramas de LTX (8n+1) manteniendo el ultimo fotograma; despues codifica los fotogramas con el VAE de video de LTX a media resolucion; congela ese latente de video para que LTX no pueda modificarlo; lo une con un latente de audio vacio y muestrea con los sigmas distilled estandar (euler ancestral, CFG 1); y por ultimo decodifica el audio con el VAE de audio y lo mezcla sobre los fotogramas originales a resolucion completa. El muestreo de Hy-Nomas usa los ajustes T8 de serie (8 pasos, euler, simple, CFG 1).

## Capacidades

- Generacion de banda sonora sincronizada con el contenido visual de un clip de video, incluyendo efectos puntuales ligados a acciones concretas (galope, explosion, llama).
- Conversion de texto a mundo con audio en una sola ejecucion: escribe un mundo de dos segmentos con Hy-Nomas y lo puntua con LTX-2.5.
- Adicion de audio a cualquier clip, ya sea un mundo de Hy-Nomas, una grabacion de Hy-Nomas Drive explorada con WASD o un video arbitrario.
- Preservacion intacta del video original: los fotogramas no se regeneran ni se alteran.
- Generacion de audio condicionada al video, verificable porque en modo solo audio (sin video) el resultado pierde la sincronizacion con la accion.
- Control de la pista musical mediante el prompt de sonido (instruccion "with no music" para omitir banda sonora).
- No incluye tool calling, function calling, agentes ni capacidades multilingues propias, al no ser un modelo de lenguaje.

## Casos de uso

- Postproduccion de clips de modelo de mundo: cargar un mp4 guardado desde Hy-Nomas Drive (en `output/hy_nomas/`) en el workflow 1 para dotarlo de banda sonora sin volver a renderizar el video.
- Prototipado rapido de escenas audiovisuales: escribir un mundo de dos segmentos y obtener video y audio en una sola pasada de 103 s a 1280x704 y 10 s, util para previsualizar ideas antes de una produccion mayor.
- Generacion de efectos de sonido sincronizados: describir en el prompt de sonido cada evento y su momento (por ejemplo, el rugido del quemador cuando la vista se inclina hacia la llama) para obtener SFX alineados con la accion.
- Creacion de demos y material promocional: producir clips cortos con audio integrado para presentaciones tecnicas de modelos de mundo, sin necesidad de edicion manual de audio.
- Investigacion sobre condicionamiento audiovisual: comparar el resultado con video congelado frente al modo solo audio de LTX para estudiar como los fotogramas guian la generacion sonora.
- Anadir audio a metraje ajeno: el workflow 1 acepta cualquier clip, por lo que sirve para sonorizar material rodado o generado por otras herramientas, siempre que se respeten las licencias de los modelos implicados.
- Iteracion de prompts de sonido: ajustar la descripcion textual del audio y reejecutar solo la fase de LTX reutilizando el latente de video congelado, lo que abarata la experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad y memoria del autor en una RTX 5090 (32 GB, ComfyUI 0.44.0):

| Tarea | Tiempo | VRAM maxima |
|---|---:|---:|
| Anadir audio a clip de 10 s a 1280x704 | ~20 s en caliente, 41 s con primera carga de modelo | ~31 GiB |
| Text to World con audio, 10 s a 1280x704 | 103 s (132 s con primeras cargas) | ~31 GiB |

En la ejecucion de Text to World se cargan Hy-Nomas y LTX-2.5 a la vez y el consumo de RAM del sistema alcanzo unos 62 GB en una maquina de 64 GB, sin offload en ningun caso.

## Requisitos de hardware

- VRAM estimada: aproximadamente 31 GiB en pico para ambos workflows, sin offload.
- GPU recomendadas: el autor lo ha probado en una RTX 5090 de 32 GB. Cualquier GPU con 32 GB o mas de VRAM deberia ser suficiente; con menos memoria sera necesario recurrir a offload o a reducir resolucion y duracion.
- RAM del sistema: unos 62 GB en pico para el workflow 2 (Text to World con audio). Con 64 GB conviene cerrar otras aplicaciones o separar el render del mundo y la sonorizacion en dos ejecuciones.
- Cabe en GPU de consumo: si, en tarjetas de gama alta con 32 GB (RTX 5090). No se garantiza en GPUs con 24 GB o menos sin offload.
- Opciones de despliegue: ComfyUI 0.43 o superior (probado en 0.44.0), con el node pack Comfyui-HY-Nomas-T8 (disponible en ComfyUI-Manager como "Hy-Nomas T8") para el workflow 2. El workflow 1 usa solo nodos core de ComfyUI.
- Latencia y throughput: ver la tabla de la seccion anterior; aproximadamente 20 s para sonorizar 10 s de video en caliente.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con alternativas de la misma categoria; es un conjunto de workflows que combina dos modelos concretos (Hy-Nomas y LTX-2.5). Como referencia de las piezas que integra:

| Componente | Rol | Parametros | Licencia |
|---|---|---:|---|
| Hy-Nomas (Tencent Hunyuan) | Generacion de video de mundo | 8B | Apache-2.0 (DiT) |
| LTX-2.5 distilled (Lightricks) | Generacion conjunta audio-video | 22B | LTX-2.x Community License |
| PixelUMM (decoder de Hy-Nomas) | Decodificacion de pixeles | No disponible | NVIDIA One-Way Noncommercial |

## Limitaciones y advertencias

- El repositorio no contiene pesos (0.0 GB); requiere descargar LTX-2.5 (gated, hay que aceptar la licencia) y, para el workflow 2, los tres ficheros de Hy-Nomas desde t8star/HY-Nomas-Comfy.
- El decoder PixelUMM de Hy-Nomas esta bajo la licencia One-Way Noncommercial de NVIDIA: solo investigacion y evaluacion, no uso comercial.
- LTX-2.5 se rige por la LTX-2.x Community License, con posibles restricciones de uso comercial que deben revisarse antes de produccion.
- El audio sin procesar sale con un nivel muy alto (en torno a -9 LUFS); es necesario normalizarlo en el editor para niveles de emision.
- El workflow 2 consume unos 62 GB de RAM en una maquina de 64 GB, al limite de lo viable; conviene separar las fases o ampliar memoria.
- El workflow 1 preserva el video intacto por diseno, pero cualquier cambio en la duracion o resolucion exige reajustar el relleno a la rejilla 8n+1.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica del audio generado; al no ser un modelo de lenguaje, estas categorias no aplican directamente, pero la fidelidad del audio depende de la calidad del prompt de sonido.
- La sincronizacion se apoya en el condicionamiento al video congelado; en modo solo audio el resultado pierde esa correspondencia, por lo que no debe usarse como sustituto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BennyDaBall/Hy-Nomas-x-LTX-2.5-Audio-Workflows
- LTX-2.5 (Lightricks): https://huggingface.co/Lightricks/LTX-2.5
- Hy-Nomas (Tencent Hunyuan): https://github.com/Tencent-Hunyuan/Hy-Nomas
- Node pack Comfyui-HY-Nomas-T8: https://github.com/T8mars/Comfyui-HY-Nomas-T8
- Ficheros de Hy-Nomas para ComfyUI: https://huggingface.co/t8star/HY-Nomas-Comfy
- ComfyUI-Hy-Nomas de PedroMarinhoDev: https://github.com/PedroMarinhoDev/ComfyUI-Hy-Nomas
- Perfil del autor en X: https://x.com/BennyDaBall_OG
- Apoyo al autor (Ko-fi): https://ko-fi.com/bennydaball
