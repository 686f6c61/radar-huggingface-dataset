# hmdlsk/Kandinsky-ImageSR-2.0-ComfyUI

## Resumen

Kandinsky ImageSR 2.0 ComfyUI es un empaquetado no oficial del transformer de [kandinskylab/Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0), un modelo de superresolucion de imagenes basado en difusion. Lo publica el usuario hmdlsk y su unico proposito es facilitar el uso del modelo original en ComfyUI mediante el nodo personalizado [ComfyUI-KSR-Unofficial](https://github.com/the-aSak/ComfyUI-KSR-Unofficial). No es un finetune: los pesos son identicos byte a byte a los de la publicacion original.

El modelo resuelve el problema de reescalado de imagenes con detalle generativo (superresolucion x4, segun los ejemplos del repositorio), tarea en la que los metodos clasicos como bicubica o nearest pierden definicion. La relevancia practica de este repositorio es de integracion: condensa los tres shards del transformer original en un unico archivo safetensors de aproximadamente 10,3 GB con la configuracion embebida como metadatos, lo que simplifica su carga en ComfyUI.

La informacion disponible no incluye datos de arquitectura interna, numero de parametros, contexto ni idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos principales) con capas de modulacion y tablas de timestep en fp32; conversion a fp8 en carga mediante el parametro `weight_dtype` del nodo cargador |
| Idiomas soportados | no disponible (modelo de imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (`kandinsky_imagesr_2.0.safetensors`, ~10,3 GB, SHA256 `56e2a496735be188faf8750a21e5221281e0ddf639ae15bf9947d6942c84fc3c`) |

## Arquitectura y entrenamiento

El repositorio contiene unicamente el transformer del modelo original Kandinsky ImageSR 2.0, empaquetado como un solo archivo. Segun la model card, los cambios respecto al lanzamiento oficial son exclusivamente de empaquetado: los tres shards del transformer se concatenan en un unico safetensors y se embeben como metadatos `transformer/config.json`, la configuracion del VAE (solo ajustes, sin pesos) y `model_index.json`. Los nombres y valores de los tensores no se modifican.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo original. El VAE requerido es el de FLUX.1 (`ae.safetensors` de black-forest-labs/FLUX.1-schnell), que Kandinsky ImageSR distribuye identico en bf16 y por eso no se incluye en este repositorio. El archivo puede regenerarse desde la publicacion original con el script `tools/merge_kandinsky_sr.py` del repositorio de GitHub.

## Capacidades

- Superresolucion de imagenes con factor x4 (ejemplo documentado: entrada de 512 px ampliada x4).
- Pipeline image-to-image: recibe una imagen de baja resolucion y genera una version de mayor resolucion con detalle reconstruido.
- Ajuste de "creatividad" (creativity setting) documentado en el README de GitHub para controlar el grado de invencion en el reescalado.
- Integracion nativa con ComfyUI mediante el nodo personalizado ComfyUI-KSR-Unofficial.
- Carga opcional en fp8 para reducir huella de memoria.
- No dispone de generacion de texto, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo reconstruye detalle fino (texturas, bordes) que la interpolacion bicubica no recupera, como muestra la comparativa del repositorio con una imagen de 512 px ampliada x4.
- Ampliacion de assets para produccion grafica: ilustraciones o texturas generadas a resolucion baja pueden escalarse x4 antes de su uso en impresion o composicion, ajustando el parametro de creatividad segun se prefiera fidelidad o detalle nuevo.
- Pipeline de upscaling dentro de ComfyUI: al cargarse como nodo de `diffusion_models` con el VAE de FLUX.1, se encadena directamente tras nodos de generacion (txt2img/img2img) para obtener salidas de mayor resolucion sin salir del grafo.
- Preparacion de datasets de entrenamiento: imagenes de baja resolucion pueden ampliarse para construir pares de entrenamiento o mejorar la calidad de datasets de vision por computador.
- Mejora de miniaturas y capturas en aplicaciones web: integrable en un backend de procesamiento por lotes que recibe imagenes de usuario y devuelve versiones ampliadas antes de almacenarlas.
- Prototipado rapido en investigacion de superresolucion: al ser un unico archivo con configuracion embebida y licencia MIT, sirve como punto de partida reproducible para comparar metodos de upscaling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README de GitHub del nodo ComfyUI-KSR-Unofficial menciona cifras de rendimiento y ejemplos adicionales, pero no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el transformer pesa ~10,3 GB en bf16; en carga fp8 se reduce aproximadamente a la mitad (~5-6 GB), mas la memoria del VAE de FLUX.1 y los tensores de activacion, que dependen de la resolucion de salida.
- GPU recomendadas: no hay datos oficiales; por tamano de pesos, se necesita una GPU con al menos 12-16 GB de VRAM en bf16 o 8-10 GB en fp8. GPUs de datacenter como A100 o H100 son adecuadas; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten bf16 con margen, y GPUs de 12 GB pueden funcionar en fp8 segun la resolucion.
- Cabe en GPU consumer: si, condicionado a la cuantizacion y a la resolucion objetivo.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-KSR-Unofficial (unico soportado explicitamente en la documentacion); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparadas en la informacion proporcionada. Como referencia estructural, el propio modelo original kandinskylab/Kandinsky-ImageSR-2.0 es la alternativa directa (mismos pesos, repartidos en tres shards y sin empaquetado para ComfyUI); este repositorio solo difiere en el formato de distribucion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hmdlsk/Kandinsky-ImageSR-2.0-ComfyUI | no disponible | no disponible | no disponible | MIT | Hugging Face, un archivo safetensors |
| kandinskylab/Kandinsky-ImageSR-2.0 | no disponible | no disponible | no disponible | MIT | Hugging Face, tres shards |
| Otras alternativas de superresolucion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio no oficial: no esta afiliado a Kandinsky Lab; el autor original del modelo es Kandinsky Lab y todo el credito le corresponde.
- No es un finetune: no incorpora mejoras ni ajustes respecto al modelo original; cualquier limitacion del original aplica igualmente aqui.
- Requiere el VAE de FLUX.1 (`ae.safetensors` de black-forest-labs/FLUX.1-schnell) colocado en `ComfyUI/models/vae/`; sin el, el modelo no funciona.
- Dependencia de un nodo personalizado de terceros (ComfyUI-KSR-Unofficial) para la carga; no hay soporte documentado en otros runners.
- Riesgo de alucinacion visual: al ser un modelo generativo de difusion, el ajuste de creatividad alto puede inventar detalle no presente en la imagen original.
- La informacion disponible no detalla sesgos, limitaciones de resolucion de entrada/salida ni restricciones adicionales de uso.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar la atribucion a Kandinsky Lab.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hmdlsk/Kandinsky-ImageSR-2.0-ComfyUI
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Nodo ComfyUI: https://github.com/the-aSak/ComfyUI-KSR-Unofficial
- VAE de FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Imagen comparativa de ejemplo: https://raw.githubusercontent.com/the-aSak/ComfyUI-KSR-Unofficial/main/docs/compare_fisherman.jpg
