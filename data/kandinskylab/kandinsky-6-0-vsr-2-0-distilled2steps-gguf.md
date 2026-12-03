# kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-GGUF

## Resumen

Kandinsky 6.0 VSR 2.0 es un modelo de superresolución de vídeo (video super-resolution, VSR) desarrollado por KandinskyLab. Concretamente, esta ficha corresponde a la variante cuantizada en GGUF Q8_0 del transformer de superresolución del modelo base `Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers`. El modelo toma un vídeo de baja calidad y genera una versión de mayor resolución aplicando un factor de escala configurable (×2, ×2.25 o ×4), operando sobre secuencias de fotogramas a 24 fps.

La arquitectura es un transformer de difusión con formulación π-Flow destilada a 2 pasos de inferencia, con 1.414 millones de parámetros (aproximadamente 1,4 mil millones). El paquete incluye además el codificador KVAE y los upscalers latentes ×2 y ×4 necesarios para el pipeline completo. La cuantización GGUF Q8_0 reduce el transformer de 3,19 GB a 1,52 GB almacenando los pesos `nn.Linear` de los 32 bloques en 8 bits y dequantizándolos a bf16 en tiempo de ejecución, mientras que el resto de tensores se conserva sin pérdida.

Su relevancia práctica radica en que permite ejecutar superresolución de vídeo de alta calidad con solo 2 pasos de inferencia y un consumo de VRAM notablemente inferior al del modelo en bf16 (31,29 GiB frente a 35,16 GiB en una H100 para escala ×2), lo que facilita su despliegue en entornos con recursos limitados. La licencia MIT y la disponibilidad de integraciones en Diffusers, vLLM-Omni, SGLang, FastVideo y ComfyUI lo convierten en una opción accesible para pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con formulacion pi-Flow destilada a 2 pasos (arquitectura GGUF `kandinsky-vsr`) |
| Parametros totales | 1.414.263.936 (aprox. 1,4 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de video; ejemplo documentado de 121 fotogramas a 24 fps) |
| Tipos de cuantizacion | GGUF Q8_0 (pesos `nn.Linear` de los 32 bloques del transformer en 8 bits, dequantizados a bf16 en tiempo de ejecucion); KVAE en bf16 |
| Idiomas soportados | no disponible (modelo de video, no linguistico) |
| Licencia | MIT |
| Formato de pesos | GGUF (transformer) y safetensors (configs, KVAE y upscalers latentes ×2/×4) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para superresolucion de video con formulacion π-Flow, destilado para funcionar en solo 2 pasos de inferencia. El transformer consta de 32 bloques, cuyos pesos `nn.Linear` se almacenan en 8 bits en la variante GGUF Q8_0 y se dequantizan a bf16 en tiempo de ejecucion. El pipeline completo integra un codificador KVAE (almacenado en bf16, 3,48 GB frente a 6,96 GB en fp32) y upscalers latentes ×2 y ×4. El modelo base es `Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers`, del que esta variante es una cuantizacion.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada. La innovacion tecnica destacable es la destilacion π-Flow a 2 pasos, que reduce drasticamente el coste de inferencia frente a los 4 pasos por defecto del pipeline de flow-matching. Ademas, el modelo soporta atencion `flex` con compilacion de bloques repetidos (`compile_repeated_blocks(fullgraph=True)`), lo que permite optimizar el rendimiento en GPU.

## Capacidades

- Superresolucion de video: genera versiones de mayor resolucion a partir de clips de baja calidad con factores de escala ×2, ×2.25 y ×4.
- Procesamiento de secuencias de video: opera sobre clips a 24 fps con un numero de fotogramas de la forma 1 + 4k (por ejemplo, 121 fotogramas para 5 segundos).
- Inferencia en 2 pasos: gracias a la destilacion π-Flow, requiere solo `num_inference_steps=2`.
- Integracion con Diffusers mediante `Kandinsky6SRPipeline`.
- Carga de pesos GGUF mediante el loader `kandinsky_sr.gguf.load_gguf_pipeline` del repositorio `kandinsky-6-sr`.
- Soporte de atencion `flex` y compilacion con `torch.compile` para acelerar la inferencia.
- Compatibilidad con vLLM-Omni, SGLang, FastVideo y ComfyUI.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al tratarse de un modelo de video.

## Casos de uso

- Restauracion y mejora de archivo audiovisual: el modelo puede reescalar metraje historico o de baja resolucion a ×2 o ×4, preservando la coherencia temporal entre fotogramas gracias a su procesamiento de secuencias completas a 24 fps.
- Postproduccion de video: integrable en pipelines de edicion para reescalar material rodado a baja resolucion antes de la masterizacion, con la ventaja de los 2 pasos de inferencia que reducen el tiempo por clip.
- Mejora de contenido generado por IA: los videos sintetizados a baja resolucion pueden reescalarse con este modelo para obtener salidas de mayor calidad, aprovechando la integracion con ComfyUI.
- Optimizacion de ancho de banda en streaming: un servicio podria transmitir video en baja resolucion y reescalarlo en el servidor o en el cliente con el modelo, reduciendo el consumo de red.
- Analisis forense y vigilancia: mejora de grabaciones de camaras de baja calidad para facilitar la identificacion de detalles, usando la escala ×4 cuando se requiera maxima resolucion.
- Investigacion en vision por computador: generacion de pares de video baja/alta resolucion para entrenar o evaluar otros modelos de VSR, aprovechando la licencia MIT y la disponibilidad del codigo.
- Despliegue en produccion con recursos limitados: la variante GGUF Q8_0 reduce el uso de VRAM (31,29 GiB frente a 35,16 GiB en H100 para ×2), lo que permite ejecutar el modelo en GPUs con menos memoria que la necesaria para el modelo en bf16.

## Benchmarks y rendimiento

La model card incluye mediciones en H100 con un clip de entrada de 5 segundos a 864 × 480 y 24 fps (121 fotogramas), 2 pasos, atencion `flex` con bloques repetidos compilados, Diffusers 0.42.0 y PyTorch 2.11.0. Cada tiempo corresponde a una ejecucion tras una llamada de calentamiento que cubre la compilacion. La VRAM es el pico de asignacion de PyTorch durante la llamada completa.

| Modo | Escala | Salida | Tiempo BF16 | Tiempo GGUF Q8_0 | VRAM BF16 | VRAM GGUF Q8_0 |
|---|---|---:|---:|---:|---:|---:|
| En GPU | ×2 | 1728 × 960 | 53,3 s | 53,3 s | 35,16 GiB | 31,29 GiB |
| En GPU | ×4 | 3456 × 1920 | no disponible (dato truncado en la informacion) | no disponible (dato truncado en la informacion) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (PSNR, SSIM, LPIPS, MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: 31,29 GiB en H100 para escala ×2 con GGUF Q8_0 (35,16 GiB en bf16). Para escala ×4 no se dispone del dato completo en la informacion proporcionada.
- GPU recomendadas: H100 (mediciones documentadas). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no disponible; los requisitos de VRAM documentados (superiores a 31 GiB) superan la memoria de las GPU de consumo habituales (RTX 4090 con 24 GB), por lo que no se confirma su viabilidad en estas.
- Opciones de despliegue: Diffusers (`Kandinsky6SRPipeline`), vLLM-Omni, SGLang, FastVideo, ComfyUI, y el loader `kandinsky-6-sr` para GGUF.
- Latencia y throughput: 53,3 s por clip de 5 segundos (121 fotogramas) a escala ×2 en H100, tanto en bf16 como en GGUF Q8_0.
- El modelo permite `enable_model_cpu_offload()` para reducir el uso de VRAM a costa de velocidad.
- El loader libera 2,7 GiB de pesos del upscaler latente que la inferencia no utiliza.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de superresolucion de video (parametros, contexto, rendimiento, licencia o disponibilidad). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Es obligatorio pasar `num_inference_steps=2`; el pipeline `Kandinsky6SRPipeline` usa 4 pasos por defecto (configuracion de flow-matching), lo que produciria resultados incorrectos o no optimos.
- El archivo GGUF requiere el loader especifico de `kandinsky-6-sr`; no es cargable con loaders GGUF genericos.
- El modelo esta disenado exclusivamente para superresolucion de video; no soporta generacion de texto, codigo ni otras tareas.
- Los requisitos de VRAM documentados (superiores a 31 GiB) limitan su uso en GPU de consumo.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual, limitaciones de idioma ni caveats adicionales de produccion en la informacion proporcionada.
- La licencia es MIT, lo que permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los componentes incluidos.
- El rendimiento en escala ×4 no esta completamente documentado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Pagina de modelos de superresolucion de KandinskyLab: https://kandinskylab.ai/models/super-resolution/
- Repositorio GitHub kandinsky-6-sr: https://github.com/kandinskylab/kandinsky-6-sr
- Informe tecnico (arXiv): https://arxiv.org/pdf/2610.05608
- Repositorio GitHub Kandinsky 6: https://github.com/kandinskylab/kandinsky-6
- Repositorio GitHub Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Coleccion Hugging Face Kandinsky 6.0 VSR: https://huggingface.co/collections/kandinskylab/kandinsky-60-vsr
- Documentacion Diffusers (video super-resolution): https://huggingface.co/docs/diffusers/main/en/api/pipelines/kandinsky6#video-super-resolution
- Documentacion vLLM-Omni: https://docs.vllm.ai/projects/vllm-omni/en/latest/api/vllm_omni/diffusion/models/kandinsky6_sr/
- Documentacion SGLang: https://docs.sglang.io/cookbook/diffusion/Kandinsky/Kandinsky6-SR
- FastVideo: https://haoailab.com/FastVideo/inference/kandinsky6_sr/
- ComfyUI: https://registry.comfy.org/nodes/kandinsky6-sr
