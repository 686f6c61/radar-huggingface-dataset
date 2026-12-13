# DmitryDB/Kandinsky-6-Pro-Distill-5s-ComfyUI-Quants

## Resumen

Kandinsky 6 Pro Distill 5s ComfyUI Quants es un conjunto de conversiones comunitarias del checkpoint destilado Pro de Kandinsky 6.0, publicado originalmente por Kandinsky Lab en formato Diffusers. El modelo base es un sistema generativo de vídeo a partir de imagen (image-to-video) que combina un transformer de difusión, un text encoder Qwen2.5-VL de 7B y un VAE de vídeo derivado de HunyuanVideo. Esta ficha cubre exclusivamente las conversiones cuantizadas publicadas por el usuario DmitryDB, no el modelo original.

El interés de esta publicacion reside en que reduce el peso del transformer a 34,91 GB mediante cuantizacion INT8 con la tecnica ConvRot, manteniendo 2.743 tensores en BF16, y ofrece variantes del text encoder Qwen en BF16 e INT8. El autor documenta una ejecucion local en una RTX 4090 de 24 GB usando offload dinamico de CPU/RAM en ComfyUI, lo que abre la puerta a inferencia en hardware de consumo. No obstante, el propio autor califica el estado como experimental y limita explicitamente el alcance de la validacion realizada.

La relevancia es doble: por un lado, demuestra que un modelo de video de gran tamano puede ejecutarse en una GPU consumer con las tecnicas adecuadas de cuantizacion y offload; por otro, evidencia las limitaciones de estas conversiones comunitarias, que no constituyen un directorio Diffusers listo para `from_pretrained` ni incluyen todos los componentes del repositorio fuente (tokenizer, scheduler, audio-VAE, vocoder).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para video, con text encoder Qwen2.5-VL-7B y CLIP-L, y VAE de video HunyuanVideo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot (transformer y text encoder Qwen); BF16 (variante heretic); NVFP4 (variante trimmed, no verificada); FP32 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | Mixta MIT / Apache-2.0 (modelo base MIT; conversiones del text encoder heretic bajo Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Kandinsky 6.0 Pro Distill 5s es un sistema de generacion de video image-to-video construido sobre un transformer de difusion que procesa latentes de video, condicionado por un text encoder Qwen2.5-VL-7B (para condicionamiento de texto plano, sin torre visual) y un CLIP-L secundario. El VAE de video proviene de HunyuanVideo y se conserva en FP32 en esta conversion. La variante "Distill 5s" indica un checkpoint destilado orientado a generar clips de aproximadamente cinco segundos con un numero reducido de pasos de inferencia (la extension de ComfyUI recomienda 10 pasos con CFG 1 bajo la politica Pro-distilled PiFlow).

Sobre el entrenamiento del modelo original no se proporciona informacion en la documentacion disponible: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Esta publicacion no realiza entrenamiento ni fine-tuning; es exclusivamente una conversion de pesos. La innovacion tecnica destacable es el uso de cuantizacion INT8 ConvRot sobre 1.728 pesos lineales 2D elegibles del transformer, conservando 2.743 tensores en BF16, lo que reduce el peso del transformer a 34,91 GB. El text encoder Qwen2.5-VL se convierte a partir de los cinco shards originales, con 324 pesos en INT8 ConvRot (9,58 GB). Las variantes "heretic" derivan de un Qwen2.5-VL-7B-Instruct abliterado de terceros, con la torre visual y la cabeza del modelo de lenguaje eliminadas para condicionamiento de texto plano.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con resoluciones como 384x608 y duraciones de 49 a 121 frames a 24 fps.
- Generacion de video con pista de audio en las variantes que combinan el text encoder heretic INT8 con el transformer INT8 (49 frames con audio; 121 frames con audio usando el transformer INT8 completo).
- Condicionamiento por texto mediante Qwen2.5-VL-7B (texto plano) y CLIP-L.
- Inferencia en ComfyUI con offload dinamico de CPU/RAM, permitiendo ejecutar el transformer de 34,91 GB en una GPU de 24 GB.
- Soporte de la politica de muestreo Pro-distilled PiFlow (10 pasos, CFG 1).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingues para este pipeline.

## Casos de uso

- Prototipado de image-to-video en hardware de consumo: un desarrollador con una RTX 4090 puede generar clips de 49 frames a 384x608 en aproximadamente 81,90 segundos usando el transformer INT8 con offload, lo que permite iterar sobre prompts e imagenes sin acceso a GPUs de datacenter.
- Evaluacion de cuantizacion INT8 ConvRot: investigadores que estudien el impacto de la cuantizacion en modelos de difusion de video pueden comparar las variantes INT8, BF16 y NVFP4 (esta ultima no verificada) sobre el mismo checkpoint base.
- Integracion en flujos ComfyUI existentes: el modelo se instala en las carpetas estandar de ComfyUI (`models/diffusion_models/Kandinsky6/`, `models/text_encoders/`, `models/vae/Kandinsky6/`) y se usa con la extension oficial Kandinsky 6, lo que facilita incorporarlo a pipelines de generacion ya montados.
- Generacion de clips cortos con audio para pruebas de concepto: las variantes heretic INT8 con transformer INT8 completo han producido 121 frames con audio, util para validar pipelines de video con sonido antes de invertir en hardware mayor.
- Investigacion sobre text encoders alternativos: las variantes heretic (BF16 e INT8) permiten estudiar como un Qwen abliterado afecta al condicionamiento de un modelo de video, comparandolo con el Qwen original de Kandinsky.
- Despliegue con restricciones de VRAM: el offload dinamico CPU/RAM documentado en RTX 4090 sirve como referencia para configurar servidores con GPUs de 24 GB o menos en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench u otros) en la informacion disponible. El unico dato de rendimiento documentado es una prueba local de humo:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Image-to-video, 384x608, 49 frames, 24 fps, 10 pasos, CFG 1 | Transformer INT8 ConvRot + VAE + CLIP-L + Qwen2.5-VL 7B BF16 separado, RTX 4090 24 GB con offload | 81,90 s; 49 frames no en blanco (2,04 s de video) |
| Image-to-video, 49 frames con audio | Heretic INT8 + transformer INT8 trimmed | Completado |
| Image-to-video, 121 frames con audio | Heretic INT8 + transformer INT8 completo | Completado |
| Image-to-video, 49 frames | Heretic BF16 text encoder | Completado |

El autor advierte que la prueba de 81,90 s no valido audio ni inferencia completa de cinco segundos, y que las imagenes y clips de prueba no se han publicado.

## Requisitos de hardware

- VRAM estimada: el transformer INT8 ocupa 34,91 GB, pero con offload dinamico CPU/RAM se ejecuta en una RTX 4090 de 24 GB. El text encoder Qwen INT8 ocupa 9,58 GB; el CLIP-L, 0,49 GB; el VAE FP32, 0,99 GB.
- GPU recomendadas: RTX 4090 (24 GB) es la unica configuracion verificada por el autor con offload. GPUs con mas VRAM (A100 40/80 GB, H100) permitirian mantener mas pesos en GPU, aunque no se documentan pruebas.
- Cabe en GPU consumer: si, en RTX 4090 con offload dinamico; no se garantiza en GPUs con menos VRAM ni en otras configuraciones.
- Opciones de despliegue: ComfyUI 0.38.0 o superior con la extension Kandinsky 6. Los archivos no son un directorio Diffusers listo para `from_pretrained`.
- Latencia y throughput: 81,90 s para 49 frames a 384x608 en RTX 4090 con offload (prueba unica documentada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky 6 Pro Distill 5s (original, Diffusers) | no disponible | no disponible | Diffusers | MIT | Hugging Face (kandinskylab) |
| Esta conversion (INT8 ConvRot) | no disponible (transformer 34,91 GB) | no disponible | safetensors para ComfyUI | Mixta MIT/Apache-2.0 | Hugging Face (DmitryDB) |
| HunyuanVideo (VAE reutilizado) | no disponible | no disponible | safetensors | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor no realiza validacion amplia de calidad; las pruebas son ejecuciones locales puntuales.
- No es un drop-in de Diffusers: los archivos estan pensados para ComfyUI y requieren la extension Kandinsky 6 (version 0.38.0 o superior).
- Componentes ausentes: el repositorio fuente incluye tokenizer, scheduler, audio-VAE y vocoder que no se replican aqui; sin ellos no hay generacion ni decodificacion de audio.
- Carga fallida documentada: el Qwen INT8 completo fallo inicialmente al cargar en un flujo temprano; se subsano en pruebas posteriores, pero indica fragilidad del proceso.
- Variantes no verificadas: la combinacion heretic/NVFP4 y los lotes mas largos no se han probado.
- Licencia mixta: el modelo base es MIT, pero las conversiones heretic del text encoder derivan de Qwen (Apache-2.0); hay que revisar la atribucion por archivo antes de uso comercial.
- Sin datos de sesgos, alucinacion o cobertura idiomatica: no se documentan en la informacion disponible.
- Riesgo de calidad por cuantizacion: no se han publicado metricas que cuantifiquen la perdida de calidad del INT8 ConvRot frente al BF16 original.
- El modelo heretic es un derivado abliterado de terceros; el autor no afirma comportamiento de rechazo ni capacidades de dominio de contenido para el pipeline Kandinsky a partir de esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DmitryDB/Kandinsky-6-Pro-Distill-5s-ComfyUI-Quants
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-distill-5s-Diffusers
- Extension ComfyUI de Kandinsky 6: https://github.com/kandinskylab/kandinsky-6/tree/main/comfyui
- Variantes: https://huggingface.co/DmitryDB/Kandinsky-6-Pro-Distill-5s-ComfyUI-Quants/blob/main/variants/README.md
- Variantes heretic: https://huggingface.co/DmitryDB/Kandinsky-6-Pro-Distill-5s-ComfyUI-Quants/blob/main/variants/heretic/README.md
- Qwen heretic de origen: https://huggingface.co/saidutta69/Qwen2.5-VL-7B-Instruct-heretic
