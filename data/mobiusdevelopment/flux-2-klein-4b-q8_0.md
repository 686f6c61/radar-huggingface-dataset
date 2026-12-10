# MobiusDevelopment/FLUX.2-klein-4B-Q8_0

## Resumen

FLUX.2 klein 4B Q8_0 es un paquete de cuantización GGUF del modelo de generación de imágenes texto-a-imagen FLUX.2 klein 4B, desarrollado originalmente por Black Forest Labs y republicado por el usuario MobiusDevelopment. El paquete agrupa en un solo repositorio los tres componentes necesarios para la inferencia con stable-diffusion.cpp: el modelo de difusión (flux-2-klein-4b-Q8_0.gguf), el codificador de texto Qwen3-4B en Q8_0 y el VAE FLUX.2 en safetensors.

El modelo base cuenta con aproximadamente 3.875 millones de parámetros según los datos de safetensors, y esta versión cuantizada en Q8_0 ocupa 8,9 GB en el repositorio. La relevancia de este paquete radica en que simplifica el despliegue: al incluir los tres artefactos necesarios y estar empaquetado específicamente para stable-diffusion.cpp, permite ejecutar un modelo de difusión de última generación en GPUs de consumo con 6 GB de VRAM, ya que sd.cpp carga un componente a la vez.

La licencia Apache 2.0, heredada tanto de Black Forest Labs como de Qwen, facilita su uso comercial. El pipeline declarado es text-to-image y las etiquetas incluyen gguf, flux2 y stable-diffusion.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion FLUX.2 (texto-a-imagen) con codificador de texto Qwen3-4B y VAE FLUX.2 |
| Parametros totales | 3.875.544.576 (modelo de difusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de difusion y codificador de texto), safetensors (VAE) |

## Arquitectura y entrenamiento

El paquete se compone de tres artefactos empaquetados sin modificaciones respecto a sus fuentes originales. El modelo de difusion `flux-2-klein-4b-Q8_0.gguf` proviene de leejet/FLUX.2-klein-4B-GGUF en el commit 3b1f5a9dc3abb32238b053aeb3d823c30afdacbd. El codificador de texto `Qwen3-4B-Q8_0.gguf` proviene de unsloth/Qwen3-4B-GGUF en el commit 22c9fc8a8c7700b76a1789366280a6a5a1ad1120. El VAE `vae/flux2-vae.safetensors` proviene de Comfy-Org/flux2-klein-4B en el commit 5b3abca5c0dc1ecd4eaf3340868d09063fc1c965.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La innovacion practica de este repositorio es el empaquetado unificado para stable-diffusion.cpp, que permite cargar los tres componentes de forma secuencial en memoria. El modelo esta disenado para inferencia con pocos pasos: el ejemplo de uso emplea 4 pasos con cfg-scale 1.0, lo que sugiere un modelo de difusion destilado o de flujo rapido.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) con resolucion configurable, por ejemplo 1024x1024.
- Inferencia con pocos pasos de muestreo (4 pasos en el ejemplo oficial) y cfg-scale 1.0, orientada a generacion rapida.
- Codificacion de prompts mediante el codificador de texto Qwen3-4B, lo que aporta comprension de lenguaje natural de un modelo de la familia Qwen3.
- Decodificacion de imagenes mediante el VAE especifico de FLUX.2.
- Compatibilidad con stable-diffusion.cpp a traves de `sd-cli`, con carga secuencial de componentes.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento; es un modelo exclusivamente de generacion de imagenes.

## Casos de uso

- Generacion de imagenes para prototipado rapido: con 4 pasos y cfg-scale 1.0, el modelo permite iterar sobre conceptos visuales en segundos y en hardware modesto, adecuado para fases de exploracion de diseno.
- Despliegue en equipos con GPU de consumo: al cargar sd.cpp un componente a la vez, una GPU con 6 GB de VRAM basta para ejecutar el pipeline completo, lo que habilita estaciones de trabajo sin GPU de datacenter.
- Generacion de ilustraciones para documentacion tecnica o blogs: el paquete unificado y la licencia Apache 2.0 permiten integrar la generacion de imagenes en flujos editoriales sin preocupaciones de licencia.
- Creacion de assets para videojuegos o aplicaciones: la generacion a 1024x1024 con pocos pasos sirve para producir bocetos de texturas, personajes o entornos que luego se refinan manualmente.
- Automatizacion de contenido visual en pipelines locales: mediante `sd-cli` se puede invocar el modelo desde scripts para generar lotes de imagenes a partir de listas de prompts, sin depender de servicios en la nube.
- Experimentacion e investigacion en difusion: al estar empaquetado para stable-diffusion.cpp y con pesos GGUF, facilita reproducir resultados y comparar configuraciones de muestreo en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB de VRAM son suficientes para inferencia, segun la model card, porque sd.cpp carga un componente a la vez.
- Espacio en disco: alrededor de 9 GB para el paquete completo (8,9 GB de repositorio).
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 6 GB de VRAM deberia poder ejecutar el pipeline segun el autor.
- Cabe en GPU de consumo: si, segun la model card, con 6 GB de VRAM.
- Opciones de despliegue: stable-diffusion.cpp mediante `sd-cli`, con los flags `--diffusion-model`, `--llm` y `--vae`.
- Latencia y throughput: no disponibles; el ejemplo usa 4 pasos y cfg-scale 1.0, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un reempaquetado de artefactos de terceros; el autor no ha modificado los archivos, por lo que cualquier limitacion del modelo base FLUX.2 klein 4B se hereda intacta.
- No se documentan sesgos conocidos, tasas de alucinacion visual ni limitaciones de idioma en la informacion disponible.
- La cuantizacion Q8_0 puede introducir una perdida minima de calidad respecto a los pesos originales en precision completa, aunque no se cuantifica en la model card.
- El modelo esta pensado para stable-diffusion.cpp; no se documenta compatibilidad con otros runners como ComfyUI, diffusers o vLLM.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base originales (Black Forest Labs y Qwen) antes de un despliegue en produccion.
- No hay informacion sobre el contexto maximo del codificador de texto ni sobre el numero maximo de tokens de prompt admitido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MobiusDevelopment/FLUX.2-klein-4B-Q8_0
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- GGUF del modelo de difusion: https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF
- GGUF del codificador de texto: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- VAE: https://huggingface.co/Comfy-Org/flux2-klein-4B
