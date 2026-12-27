# benANONYMOUS/Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX

## Resumen

Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX es una distribucion del codificador de texto (text encoder) Qwen3-VL-8B-Instruct modificado mediante tecnicas de abliteration (eliminacion de la direccion de rechazo) y publicado por el usuario benANONYMOUS, con cuantizacion a cargo de AtomicChat. No es un modelo generador de imagenes autonomo: es el componente `--llm` de un pipeline de texto-a-imagen que se usa junto al denoiser Qwen-Image-2.1-Turbo y el VAE de Qwen-Image-2.1, ambos distribuidos por separado.

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un VLM de la familia Qwen3-VL con aproximadamente 8.190.735.360 parametros, y anade modificaciones orientadas a reducir los rechazos del codificador ante prompts considerados sensibles. Se distribuye en dos formatos: GGUF (pensado para stable-diffusion.cpp y flujos compatibles) y MLX (pensado para Apple Silicon). El repositorio ocupa 104,8 GB e incluye varias cuantizaciones.

Es relevante para desarrolladores que montan pipelines locales de generacion de imagenes y necesitan sustituir el codificador de texto de Qwen-Image por una variante sin filtros de rechazo, manteniendo compatibilidad con el resto de componentes del pipeline. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal con torre de vision) |
| Parametros totales | 8.190.735.360 (aproximadamente 8,19 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16, MLX3, MLX5 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y MLX; el repositorio tambien incluye safetensors (tag declarado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-VL, un modelo de lenguaje multimodal de 8 B de parametros con torre de vision, segun la model card del autor. El rol dentro del pipeline es el de codificador de texto: convierte el prompt en representaciones que consume el denoiser, que genera los latentes de imagen y los pasa al VAE para su decodificacion. Los ficheros MLX incluyen el VLM completo (torre de vision y embeddings/lm_head en F16), mientras que los GGUF se orientan al codificador de texto.

La modificacion principal es la abliteration mediante eliminacion de la direccion de rechazo (refusal-direction). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se aplico RLHF o DPO. Tampoco se detalla el procedimiento tecnico completo de abliteration ni el conjunto de evaluacion usado para medir la reduccion de rechazos.

## Capacidades

- Codificacion de prompts de texto a representaciones para pipelines de texto-a-imagen basados en Qwen-Image-2.1-Turbo.
- Uso como VLM en los artefactos MLX (incluyen torre de vision), aunque la documentacion se centra en su rol como text encoder.
- Conversacion con etiquetas think, segun los tags del repositorio (conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Reduccion de rechazos ante prompts sensibles mediante abliteration.
- No se documentan capacidades de tool calling, agentes o vision aplicada mas alla de lo indicado.

## Casos de uso

- Generacion local de imagenes con prompts sin restricciones: se usa como `--llm` en `sd-cli` junto a un denoiser Qwen-Image-2.1-Turbo y el VAE correspondiente, con 8 pasos y CFG 1.0 en el ejemplo publicado.
- Sustitucion del codificador por defecto en un pipeline Qwen-Image-2.1 existente: al compartir arquitectura Qwen3-VL, sirve como reemplazo directo del codificador de texto en flujos GGUF.
- Inferencia en Apple Silicon: los artefactos MLX permiten ejecutar el modelo en Macs con 16 GB de RAM unificada o superior.
- Despliegue en GPU consumer de 8 GB: las cuantizaciones IQ1_M (3,0 GB) e IQ3_M (4,1 GB) caben en GPUs de 8 GB para el codificador.
- Investigacion sobre abliteration: sirve como caso de estudio de eliminacion de direccion de rechazo en un VLM de 8 B.
- Prototipado de interfaces creativas en local: permite integraciones con stable-diffusion.cpp para generar imagenes 1024x1024 en equipos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el codificador de texto (solo este componente):
  - IQ1_M GGUF: 3,0 GB, 8 GB de VRAM.
  - IQ3_M GGUF: 4,1 GB, 8 GB de VRAM.
  - Q3_K_XL GGUF: 4,3 GB, 8 GB de VRAM.
  - Q5_K_XL GGUF: 5,9 GB, 8 GB de VRAM.
  - MLX3: 6,7 GB, 16 GB de RAM en Mac.
  - MLX5: 8,4 GB, 16 GB de RAM en Mac.
- El denoiser y el VAE se descargan aparte y necesitan memoria adicional sobre las cifras anteriores.
- GPUs recomendadas: no especificadas; el autor indica tier de 8 GB de VRAM para las cuantizaciones GGUF.
- Cabe en GPU consumer si se usa una cuantizacion GGUF IQ3/Q3/Q5 con 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama serve` y `llama cli` con `-hf`), stable-diffusion.cpp (`sd-cli` con `--llm`) y cargadores MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-8B-Turbo-Uncensored (este) | 8,19 B | no disponible | abliteration / refusal-direction | Apache 2.0 | GGUF y MLX en HF |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8 B | no disponible | sin modificar | Apache 2.0 | HF oficial |
| AtomicChat/Qwen-Image-2.1-Turbo-GGUF (denoiser) | no disponible | no disponible | denoiser del pipeline | no disponible en la info | HF |

## Limitaciones y advertencias

- La abliteration modifica el comportamiento del modelo de forma no controlada; puede degradar la coherencia del prompt y la calidad de la generacion respecto al codificador original.
- No es un modelo autonomo de generacion de imagenes: requiere denoiser y VAE adicionales con el mismo pipeline.
- El repo ocupa 104,8 GB; hay que seleccionar el artefacto concreto en la pestana Files.
- Los ficheros MLX incluyen torre de vision y embeddings en F16, por lo que su BPW efectivo es mayor que el de los GGUF.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones; el contenido "uncensored" puede generar salidas no filtradas en entornos de produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion de abliteration conviene revisarla legalmente en contextos regulados.
- El ejemplo de `sd-cli` usa nombres de fichero de ejemplo que pueden no coincidir con los publicados.
- No se detallan idiomas soportados ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Denoiser Qwen-Image-2.1-Turbo-GGUF: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Comunidad Discord (enlace del autor): https://discord.gg/nW6XkHmd3W
- Canal de YouTube (enlace del autor): https://www.youtube.com/@frozennorthproductions
