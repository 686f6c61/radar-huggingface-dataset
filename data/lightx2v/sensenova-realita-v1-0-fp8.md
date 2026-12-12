# lightx2v/SenseNova-Realita-V1.0-FP8

## Resumen

SenseNova-Realita-V1.0-FP8 es una distribucion cuantizada en FP8 del modelo de generacion de video a partir de imagen y texto SenseNova-Realita-V1.0, publicada por el perfil lightx2v. No se trata de un modelo entrenado desde cero, sino de un paquete de tres checkpoints de pesos FP8 pensados para el runner `minimax_h3_causal` de LightX2V, que lee el tokenizer, el processor, los pesos de vision, el VAE de audio y la configuracion del directorio del modelo base.

El repositorio contiene tres ficheros safetensors: el diffusion transformer de Realita (350 tensores de peso FP8), el text encoder basado en Qwen3-VL (capas de decoder 0-49, tambien 350 tensores FP8) y el VAE de video (217 tensores FP8 en el decoder). Cada checkpoint incluye sus propias escalas por fila y conserva los parametros no cuantizados junto a los tensores FP8.

Su relevancia es practica: reduce el coste de memoria y de ancho de banda de un modelo de video que, en su version base, ocupa un repositorio de 63,1 GB, manteniendo la posibilidad de ejecutarlo con el runner de LightX2V. La ficha se limita a lo que declara la model card; los datos de arquitectura interna, entrenamiento y benchmarks no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | diffusion transformer (DiT) con text encoder Qwen3-VL y VAE de video; runner `minimax_h3_causal` de LightX2V |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con escalas por fila; los parametros no cuantizados se almacenan sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tres checkpoints: DiT, text encoder y VAE de video) |
| Tamano del repositorio | 63,1 GB |
| Pipeline | image-text-to-video |
| Modelo base | lightx2v/SenseNova-Realita-V1.0 |

## Arquitectura y entrenamiento

La model card describe tres componentes. El primero es `realita_dit_fp8.safetensors`, el diffusion transformer de Realita con 350 tensores de peso FP8, que se carga en el campo `dit_quantized_ckpt`. El segundo es `realita_text_encoder_fp8.safetensors`, que contiene los embeddings de texto y las capas de decoder 0-49 de un text encoder Qwen3-VL, con 350 tensores FP8, y se carga en `text_encoder_quantized_ckpt`; el modelo consume el hidden state tras la capa 49. El tercero es `realita_video_vae_fp8.safetensors`, con el encoder y el decoder del VAE de video y 217 tensores FP8 en el decoder, cargado en `video_vae_quantized_ckpt`.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se detalla la innovacion de atencion implicita en el nombre `minimax_h3_causal`, mas alla de que el runner de LightX2V es el encargado de interpretar estos pesos. La cuantizacion FP8 por fila es la innovacion documentada: reduce el peso de los tensores manteniendo escalas independientes por fila para preservar rango dinamico.

## Capacidades

- Generacion de video condicionada por imagen y texto (image-text-to-video) mediante el pipeline declarado.
- Carga modular de pesos: el runner toma tokenizer, processor, pesos de vision, VAE de audio y configuracion del directorio del modelo base.
- Integracion con el ecosistema LightX2V a traves de los campos de configuracion `dit_quantized_ckpt`, `text_encoder_quantized_ckpt` y `video_vae_quantized_ckpt`.
- Ejecucion con pesos FP8 y escalas por fila, lo que permite reducir el footprint de memoria frente a la version base.
- Soporte de audio declarado de forma indirecta: el runner lee un VAE de audio del directorio base, aunque este repositorio no incluye ese componente cuantizado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni thinking mode; no aplica a un modelo de difusion de video.

## Casos de uso

- Prototipado de generacion de video a partir de imagen y texto en entornos con VRAM limitada: la version FP8 reduce el peso de los tensores del DiT, del text encoder y del VAE, lo que facilita probar el pipeline en una sola GPU de gama alta.
- Integracion en pipelines LightX2V existentes: al usar los mismos campos de configuracion que el modelo base, se puede sustituir el checkpoint cuantizado sin reescribir la logica de carga.
- Generacion de clips para previsualizacion de contenido creativo: a partir de una imagen de referencia y un prompt de texto se obtienen videos candidatos que un equipo de diseno puede revisar antes de producir en alta calidad.
- Anonimizacion o transformacion de material audiovisual: el VAE de video cuantizado permite codificar y decodificar fotogramas dentro de un flujo de postproduccion.
- Investigacion sobre cuantizacion FP8 en modelos de difusion de video: el repositorio publica escalas por fila y tensores no cuantizados, lo que permite medir la perdida de calidad frente al modelo base.
- Despliegue en servidores con memoria ajustada: al repartir la carga entre DiT, text encoder y VAE, se puede planificar el offload por etapas y mantener el modelo en produccion con menos GPUs que la version completa.
- Evaluacion comparativa de text encoders multimodales: el checkpoint incluye las capas 0-49 de Qwen3-VL, util para estudiar como afecta la cuantizacion a la representacion de texto en tareas de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio pesa 63,1 GB, por lo que se necesita al menos esa cantidad de memoria si se cargan todos los componentes en FP8, mas el overhead del runner y del VAE de audio del directorio base.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repositorio, se requiere una GPU de centro de datos con 80 GB o varias GPUs consumer de gama alta con offload.
- Cabe en GPU consumer: no se puede confirmar; con 63,1 GB de pesos FP8, no cabe en una GPU consumer de 24 GB sin offload a CPU o a disco.
- Opciones de despliegue: runner `minimax_h3_causal` de LightX2V, que lee el modelo base y los tres checkpoints FP8. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Realita-V1.0-FP8 | no disponible | no disponible | no disponible | safetensors FP8 | Hugging Face, 197 descargas |
| SenseNova-Realita-V1.0 (base) | no disponible | no disponible | no disponible | safetensors | Hugging Face |
| Otros modelos image-text-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no se puede confirmar el uso comercial sin consultar el repositorio del modelo base.
- Los idiomas soportados no estan documentados.
- Al ser una cuantizacion FP8, puede haber perdida de calidad frente al modelo base; no se publican metricas de degradacion.
- Requiere el directorio del modelo base para tokenizer, processor, pesos de vision, VAE de audio y configuracion; no es autocontenido.
- El repositorio no incluye un VAE de audio cuantizado, solo el de video; el audio depende del modelo base.
- Riesgo de alucinacion visual y de artefactos temporales inherente a los modelos de difusion de video; no se documentan sesgos conocidos.
- No se documentan limitaciones de contexto ni de resolucion de video.
- El runner `minimax_h3_causal` es especifico de LightX2V; no se garantiza compatibilidad con otros frameworks de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-FP8
- Modelo base: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0
- Perfil del autor: https://huggingface.co/lightx2v
