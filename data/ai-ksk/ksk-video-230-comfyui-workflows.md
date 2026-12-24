# AI-KSK/ksk-video-230-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de grafos de ComfyUI (workflows en JSON) publicados por el creador AI-KSK dentro del episodio 230 de su serie. Los grafos orquestan la generacion de video con dialogo entre dos personajes sobre el stack LTX-2.3, un modelo de video de 19B-22B parametros acompanado de un codificador de texto Gemma-3 de 12B, junto con LoRAs de identidad, de transicion y de control de movimiento.

El aporte del repositorio es el cableado: la combinacion de un LoRA de doble personaje a peso 0.75 para mantener la identidad, un mecanismo de "Prompt Relay" para controlar el hablante por segmento, un LoRA de transicion para cortes, y un grafo de reparacion de subtitulos guiado por referencia. Ademas incluye una etapa de sincronizacion labial guiada por audio, reescalado espacial y ensamblado a MP4 mediante VideoHelperSuite.

Es relevante porque documenta una configuracion concreta y reproducible (los ficheros se mantienen tal como se ejecutaron, con sus ajustes incomodos incluidos) para un caso dificil como es el dialogo a dos voces en video generativo. El repositorio pesa 0.0 GB: no redistribuye pesos, solo los JSON y notas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: paquete de workflows de ComfyUI sobre el stack LTX-2.3 (transformer de video 19B-22B + codificador de texto Gemma-3 12B) |
| Parametros totales | No disponible (no aplica al repositorio; los modelos referenciados son de terceros, LTX-2.3 22B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al repo; los grafos referencian pesos bf16 y fp8_e4m3fn (p. ej. `gemma_3_12B_it_fp8_e4m3fn.safetensors`, `ltx-2.3-22b-distilled_transformer_only_fp8_input_scaled_v3.safetensors`) |
| Idiomas soportados | Ingles (etiqueta `en` del repositorio); los tutoriales estan en chino e ingles |
| Licencia | Grafos y notas: Apache-2.0 (segun la model card). El campo de licencia del repo aparece como `other`; los pesos referenciados son de terceros y no se redistribuyen |
| Formato de pesos | No aplica (el repo no incluye pesos); los modelos referenciados se cargan como `.safetensors` |
| Tamano del repositorio | 0.0 GB (solo JSON de workflows e imagenes de portada) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: es un conjunto de 4 grafos de ComfyUI (433 nodos en total, segun el recuento de la model card) mas 7 imagenes de portada extraidas de la ejecucion real. Los grafos se apoyan en el stack LTX-2.3 (video stack de 22B con codificador de texto Gemma-3 12B) y cargan adaptadores LoRA de terceros mediante 13 nodos `LoraLoaderModelOnly`.

La composicion de nodos incluye `GetNode` ×65, `SetNode` ×54, `SimpleMath+` ×14, `LoraLoaderModelOnly` ×13, `Note` ×12 y `KSamplerSelect` ×8. Los nombres de los ficheros referencian explicitamente los pesos usados: `LTX2.3-IC-LORA-Dual-Character.safetensors` (identidad de dos personajes), `ltx2.3-transition.safetensors` (cortes), `ltx-2.3-ic-lora-motion-track-control-ref0.5.safetensors` (control de movimiento), el upscaler espacial x2 (v1.0 y v1.1), los VAE de audio y video en bf16, el inpainting `ltx23_inpaint_masked_r2v_rank32_v1_3000steps.safetensors`, y el separador de audio `MelBandRoformer_fp16.safetensors`.

Las innovaciones destacables del flujo son el "Prompt Relay" (control por segmento del hablante) y el LoRA dual de identidad a peso 0.75. La model card queda explicita en que el autor no entreno los modelos ni reclama autoria sobre los pesos, solo sobre el cableado y las notas.

## Capacidades

- Generacion de video a partir de imagen o video con dialogo entre dos personajes sobre LTX-2.3.
- Sincronizacion labial guiada por audio (audio-driven lip sync).
- Control por segmento del hablante mediante Prompt Relay.
- Mantenimiento de identidad de dos personajes mediante LoRA dual a 0.75.
- Gestion de cortes entre planos mediante LoRA de transicion.
- Control de movimiento con LoRA de seguimiento de movimiento (`motion-track-control`).
- Reparacion de subtitulos guiada por referencia (grafo dedicado de doble version con y sin bucle).
- Reescalado espacial x2 y etapa de restauracion.
- Inpainting enmascarado (masked repaint) para retoque puntual.
- Ensamblado de MP4 con VideoHelperSuite (`VHS_VideoCombine`).
- Entradas: una o varias imagenes fijas, un video fuente, una pista de audio y prompts de texto.
- Salidas: MP4 y PNG.

## Casos de uso

- Produccion de video con dos personajes: los grafos `『最优实现』LTX 2.3 双人对话增强版` combinan el LoRA dual de identidad y el Prompt Relay para mantener a un personaje hablando por segmento sin cambiar de identidad a lo largo del plano.
- Doblaje y sincronizacion labial: la pista de audio entra como control y la etapa de lip sync ajusta la boca al fonema del audio, util para shorts de dos personajes con guion fijo.
- Cortes entre planos de un mismo episodio: el LoRA de transicion (`ltx2.3-transition.safetensors`) permite encadenar dos planos distintos del mismo rodaje generado sin salto visual.
- Limpieza de subtitulos incrustados en material de archivo: los grafos `视频去字幕（参考） 0.5版本` (149 y 156 nodos) ejecutan inpainting con mascara guiada por referencia para eliminar subtitulos fijos en video existente; util para reutilizar clips con subtitulos quemados.
- Restauracion y reescalado: la etapa de upscaler espacial x2 (v1.0/v1.1) permite regenerar clips en mayor resolucion tras el render principal, reduciendo el coste de render a baja resolucion.
- Automatizacion de re-render por etapa: al ser grafos encadenados, solo se re-ejecuta la etapa fallida (p. ej. el subnet de subtitulos o el upscaler) sin rehacer todo el render, algo relevante en iteracion creativa con ciclos largos.
- Prototipado de estilo o coreografia: el control de movimiento por LoRA permite cambiar la accion de un personaje con un adaptador distinto, reutilizando el cableado base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lo hace explicito: no hay medidas de wall-clock publicadas con este repositorio y cualquier cifra sin GPU, resolucion, pasos y offload seria inutil.

## Requisitos de hardware

- VRAM: no disponible; depende del stack LTX-2.3 (22B) y de los ajustes de offload. Como referencia orientativa, los pesos fp8 referenciados (`ltx-2.3-22b-distilled_transformer_only_fp8_input_scaled_v3.safetensors`) van en la linea de los modelos de video 22B con cuantizacion 8-bit.
- GPU recomendadas: no especificadas en la documentacion; por la escala del stack, se presuponen GPUs de centro de datos (A100/H100) para produccion y RTX con VRAM alta para experimentacion, aunque no hay afirmacion del autor.
- Compatibilidad con consumer GPU: no documentada por el autor.
- Opciones de despliegue: ComfyUI (build reciente) como entorno principal, con los nodos nativos LTX-2 y el ecosistema de extensiones listado: ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy y ComfyUI-LayerStyle.
- Latencia y throughput: no disponibles; la model card indica que dependen de GPU, resolucion, numero de pasos y offload.

## Comparativa con modelos similares

No disponible. La documentacion no ofrece comparativa cuantitativa con otros stacks de video o con otros paquetes de workflows.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto; renombrar o mover los safetensors rompe los loaders, en silencio o con error segun el nodo. Es la causa mas comun de fallo de un grafo correcto.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen de hardware y de version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambiar el JSON.
- La licencia no esta totalmente clarificada a nivel de repositorio: el campo aparece como `other` y la model card dice Apache-2.0 para grafos y notas. Los pesos de terceros tienen sus propias condiciones y no se redistribuyen.
- No hay benchmarks ni metricas publicadas; evaluar calidad visual exige ejecutar los grafos localmente.
- Los idiomas de trabajo son ingles; los tutoriales estan mayoritariamente en chino, lo que limita la documentacion disponible para lectores en castellano.
- Los subtitulos incrustados presentes en los tutoriales y portadas no deben interpretarse como contenido del modelo.
- Riesgo de alucinacion y sesgos: no disponible (no es un modelo generativo de texto propio; los sesgos dependeran de los modelos base LTX-2.3 y Gemma-3).

## Enlaces

- Repository en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-230-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1DT9zBbEZu/
- Tutorial en YouTube: https://www.youtube.com/watch?v=-HtqU11ydTo
- Paquete en Quark: https://pan.quark.cn/s/20c6f6f8d87b
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-230-comfyui-workflows
- Civitai — Video subtitle removal 0.5: https://civitai.com/models/3066076
- Civitai — LTX 2.3 dual dialogue enhanced: https://civitai.com/models/3066078
- Civitai — LTX 2.3 audio-driven dual dialogue: https://civitai.com/models/3066079
- Civitai — Video subtitle removal 0.5 loop: https://civitai.com/models/3066081
