# MIUProject/VNCCS_PoseStudio_Ideogram4.6

## Resumen

VNCCS_PoseStudio_Ideogram4.6 es un LoRA de control de pose desarrollado por MIUProject para el modelo de difusion Ideogram 4.6 en su variante para ComfyUI (ideogram-ai/Ideogram-4.6-dev-Comfy). El adaptador permite trasladar una pose y un encuadre definidos sobre un maniqui 3D en la herramienta VNCCS Pose Studio a una imagen generada, manteniendo reconocibles la cara, el vestuario y el estilo artistico del personaje de referencia. El pipeline declarado es image-to-image y el repositorio ocupa 0,4 GB.

El LoRA resuelve un problema concreto de los flujos de generacion de personajes consistentes: conseguir variaciones de pose controladas sin perder la identidad visual del personaje. Se integra en ComfyUI junto con el modelo base Ideogram 4.6 Dev en INT8, el codificador de texto Qwen3-VL 8B en INT8, el VAE de FLUX.2 y el LoRA Magic Prompt de Ideogram. La licencia declarada es MIT y no se especifican idiomas soportados.

Es relevante ahora porque la generacion de hojas de personaje y sets de poses consistentes es una de las tareas con mas demanda en pipelines de ilustracion y videojuegos, y este adaptador ofrece un flujo reproducible dentro de ComfyUI con un workflow JSON incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Ideogram 4.6 Dev; el flujo completo usa codificador de texto Qwen3-VL 8B y VAE de FLUX.2 |
| Parametros totales | no disponible (el repo ocupa 0,4 GB; el LoRA tiene un nombre de archivo que termina en `_000001300`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El LoRA se distribuye en safetensors; el modelo base recomendado se usa en INT8 (`ideogram_4.6_int8_convrot.safetensors`) y el codificador de texto en INT8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA pensado para inyectarse sobre el modelo de difusion Ideogram 4.6 Dev en ComfyUI. El flujo de inferencia completo combina cuatro componentes: el modelo de difusion Ideogram 4.6 en INT8, el codificador de texto Qwen3-VL 8B en INT8, el VAE de FLUX.2 y, de forma opcional, el LoRA Magic Prompt de Ideogram para la generacion de prompts. El adaptador VNCCS Pose Studio actua sobre la generacion condicionada por la imagen de referencia del personaje y por el maniqui 3D de Pose Studio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla la innovacion tecnica concreta del adaptador mas alla de su funcion: hacer que Ideogram respete la pose y el encuadre del maniqui mientras conserva la identidad del personaje. El nombre del archivo de pesos sugiere un entrenamiento de 1.300 pasos, aunque no se confirma en la documentacion.

## Capacidades

- Generacion image-to-image condicionada por una imagen de referencia de personaje y por una pose de maniqui 3D.
- Control de pose y encuadre mediante la manipulacion de articulaciones y la orbita de camara en VNCCS Pose Studio.
- Preservacion de la identidad del personaje: cara, vestuario y estilo artistico reconocibles entre distintas poses.
- Variaciones de expresion mediante el campo Prompt de Pose Studio (por ejemplo, guino y sonrisa torcida).
- Integracion nativa en ComfyUI mediante workflow JSON incluido en el repositorio.
- Compatibilidad con el LoRA Magic Prompt de Ideogram para la generacion de prompts.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Hojas de personaje para videojuegos e ilustracion: a partir de una unica imagen de referencia se generan multiples poses del mismo personaje con identidad consistente, lo que reduce el trabajo manual de correccion de cara y vestuario.
- Storyboards y comic: se define la pose y el encuadre de cada vineta con el maniqui 3D y el LoRA traslada esa composicion al personaje, manteniendo coherencia visual entre vinetas.
- Diseno de personajes para merchandising: generacion de sets de poses (de pie, sentado, saludando) a partir de una referencia aprobada, utiles para figuras, camisetas o pegatinas.
- Prototipado rapido de conceptos: iterar sobre angulos de camara y poses sin volver a redactar el prompt completo, cambiando solo el maniqui o la camara entre ejecuciones.
- Animacion y previsualizacion: generar poses clave de un personaje para usarlas como referencia en etapas posteriores de animacion 2D o 3D.
- Flujos de produccion en ComfyUI: el workflow JSON permite integrar la generacion de poses en pipelines automatizados de un estudio, con el modelo base y los componentes auxiliares fijados en carpetas concretas.
- Ilustracion editorial y publicitaria: ajustar la pose de un personaje de marca manteniendo el estilo y el vestuario aprobados por el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El flujo completo carga el modelo de difusion Ideogram 4.6 en INT8, el codificador Qwen3-VL 8B en INT8 y el VAE de FLUX.2, por lo que se requiere una GPU con memoria suficiente para esos tres componentes simultaneamente; el LoRA en si ocupa una fraccion del repositorio de 0,4 GB.
- GPU recomendadas: no disponible en la documentacion. Por el tamano del codificador de texto (8B en INT8) y del modelo de difusion, se recomienda una GPU de gama alta con al menos 24 GB de VRAM, aunque el autor no lo especifica.
- Cabe en GPU de consumo: no confirmado; el uso de cuantizacion INT8 en el modelo base y en el codificador de texto apunta a que puede ejecutarse en GPUs de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: ComfyUI con el paquete VNCCS Utils (incluye Pose Studio). No se documentan otros entornos de despliegue como vLLM, llama.cpp, Ollama o TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el adaptador se apoya en el modelo base Ideogram 4.6 Dev, cuyo acceso requiere aceptar los terminos de Ideogram en Hugging Face, mientras que el LoRA se publica bajo licencia MIT.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VNCCS_PoseStudio_Ideogram4.6 | LoRA de control de pose sobre Ideogram 4.6 | no disponible (repo de 0,4 GB) | no disponible | MIT | Hugging Face |
| Ideogram 4.6 Dev (modelo base) | Modelo de difusion | no disponible | no disponible | acceso restringido con terminos de Ideogram | Hugging Face |
| Alternativas de control de pose | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos del adaptador en la informacion disponible.
- Riesgo de alucinacion: al tratarse de un modelo de generacion de imagen, pueden aparecer artefactos visuales, deformaciones de manos o perdida de detalles del vestuario en poses complejas; el autor no publica tasas de fallo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el control de pose depende de la calidad de la imagen de referencia y de la correcta manipulacion del maniqui en Pose Studio.
- Restricciones de licencia: el LoRA se publica bajo MIT, pero el modelo base Ideogram 4.6 Dev requiere aceptar los terminos de acceso de Ideogram en Hugging Face, por lo que el uso comercial del flujo completo queda sujeto a esas condiciones.
- El flujo depende de ComfyUI actualizado y del paquete VNCCS Utils; sin ellos el adaptador no es utilizable.
- En la primera ejecucion hay que seleccionar el archivo `VNCCS_IG4_PoseStudioV1.safetensors` en el loader de Pose Studio y, si no se dispone del LoRA RGBA separado, omitir (bypass) su loader.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MIUProject/VNCCS_PoseStudio_Ideogram4.6
- Modelo base Ideogram 4.6 Dev para ComfyUI: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy
- Codificador de texto Qwen3-VL 8B en INT8: https://huggingface.co/Comfy-Org/Qwen3-VL/resolve/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- VAE de FLUX.2: https://huggingface.co/Comfy-Org/flux2-dev/resolve/main/split_files/vae/flux2-vae.safetensors
- LoRA Magic Prompt de Ideogram: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy/resolve/main/loras/qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors
- Paquete VNCCS Utils para ComfyUI: https://github.com/AHEKOT/ComfyUI_VNCCS_Utils
- Guia de uso de Pose Studio: https://github.com/AHEKOT/ComfyUI_VNCCS_Utils/blob/main/docs/VNCCS_POSE_STUDIO_USAGE.md
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
