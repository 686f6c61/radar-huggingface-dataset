# kartashovt/KRForge

## Resumen

KRForge no es un modelo de lenguaje, sino una distribucion portable de Stable Diffusion orientada a visualizacion arquitectonica de exteriores. El repositorio, publicado por el usuario kartashovt bajo licencia AGPL-3.0, empaqueta Forge Neo (una variante de la interfaz web de Stable Diffusion forked de sd-webui-forge-classic) junto con un entorno Python portable, scripts de instalacion en Windows y un conjunto de modelos de difusion, LoRA, ControlNet e IP-Adapter preconfigurados.

El objetivo es ofrecer una instalacion reproducible en un directorio sin espacios (por ejemplo `C:\KRForge`) que, tras ejecutar `Install_KRForge.bat`, deja un entorno listo para generar imagenes arquitectonicas con flujos como Dark Beast BlitZ ZiT o Z-Image Turbo. El repositorio ocupa 50,9 GB e incluye copias sin modificar de los archivos de los autores para que la build siga funcionando aunque las paginas originales desaparezcan.

Su relevancia practica es de empaquetado y operacion: reduce la friccion de montar un stack de difusion para un caso de uso concreto (renders de exteriores), pero no aporta pesos propios ni arquitectura nueva. Cada modelo incluido mantiene su licencia original, por lo que el uso comercial exige revisar `models/LICENSES.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo unico: distribucion de Stable Diffusion (Forge Neo, fork de sd-webui-forge-classic) con modelos Z-Image Turbo y Dark Beast BlitZ ZiT |
| Parametros totales | No disponible (depende del modelo de difusion cargado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el text encoder Qwen3 4B incluido tiene su propio contexto, no especificado en la model card) |
| Tipos de cuantizacion | BF16 y FP8 para Dark Beast BlitZ ZiT; FP16 para ControlNet 1.1 SD1.5; pesos de Z-Image Turbo segun Comfy-Org |
| Idiomas soportados | No disponibles (prompts de texto; el text encoder Qwen3 4B es multilingue, pero no se detalla) |
| Licencia | AGPL-3.0 para la distribucion y Forge Neo; cada modelo incluido tiene su propia licencia (Apache-2.0, OpenRAIL, etc.) |
| Formato de pesos | safetensors (modelos de difusion y ControlNet), archivos tar.lz4 (entorno Python y sdw), zip (herramientas del instalador) |

## Arquitectura y entrenamiento

KRForge es un paquete de despliegue, no un entrenamiento. La interfaz y el motor de inferencia provienen de Forge Neo, un fork de sd-webui-forge-classic bajo AGPL-3.0, con cambios propios (Model Manager y scripts de lanzamiento) cuyo codigo fuente completo viaja dentro de `sdw.tar.lz4`, incluyendo el historial de git.

Los modelos de difusion incluidos son copias sin modificar de los archivos originales: Dark Beast BlitZ ZiT (BF16 y FP8, de GuangyuanSD/REDCraft-DarkBeast-Z-Image-TURBO, autor AiMetatron, licencia Apache-2.0), Z-Image Turbo junto con su text encoder Qwen3 4B y VAE (Comfy-Org/z_image_turbo, original de Tongyi-MAI/Z-Image-Turbo, Apache-2.0), ControlNet 1.1 SD1.5 (canny, depth, inpaint, lineart, tile), IP-Adapter SD1.5 plus, el upscaler 4x NMKD-Siax 200k y varios LoRA (Advanced Enhancer, Detail Slider v4, Realistic Snapshot ZIT v5). Los preprocesadores de ControlNet, CLIP-ViT-H y BLIP se descargan automaticamente por Forge en el primer uso. No se documentan datos de entrenamiento, tokens, RLHF ni innovaciones de inferencia propias.

## Capacidades

- Generacion de imagenes de difusion para visualizacion arquitectonica de exteriores.
- Flujos de img2img y control estructural mediante ControlNet 1.1 SD1.5 (canny, depth, inpaint, lineart, tile).
- Condicionamiento por imagen de referencia con IP-Adapter SD1.5 plus.
- Escalado de imagen con el upscaler 4x NMKD-Siax 200k.
- Ajuste fino de estilo y detalle mediante LoRA (Advanced Enhancer, Detail Slider v4, Realistic Snapshot ZIT v5).
- Gestion de modelos desde la pestana Model Manager del propio Forge Neo.
- Instalacion y actualizacion automatizadas en Windows mediante scripts `.bat` (`Install_KRForge.bat`, `download_models.bat`, `sdw\._INSTALL_LAST_PATCH.bat`).
- Dos interfaces: `cs_1_lite.bat` (UI simple) y `cs_2_full.bat` (UI completa).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Renders de fachadas y edificios: usar Dark Beast BlitZ ZiT o Z-Image Turbo con prompts arquitectonicos y ControlNet depth para mantener la geometria de un plano o maqueta y obtener imagenes fotorrealistas de exteriores.
- Iteracion de diseno con img2img: partir de un boceto o render 3D y aplicar ControlNet lineart o canny para conservar lineas estructurales mientras se cambia el material o la iluminacion.
- Estilizado consistente por proyecto: cargar un LoRA de estilo (por ejemplo Realistic Snapshot ZIT v5 con fuerza 0.6-0.7) para mantener una estetica uniforme en toda una serie de imagenes de un mismo cliente.
- Inpainting de zonas concretas: sustituir cielo, vegetacion o mobiliario urbano usando ControlNet inpaint sin regenerar toda la escena.
- Escalado de entregables: aplicar el upscaler 4x NMKD-Siax 200k a las imagenes finales para obtener resoluciones aptas para presentacion.
- Entorno reproducible en estaciones de trabajo: desplegar la build en un directorio sin espacios con `Install_KRForge.bat` y actualizar con el patch, util para equipos que necesitan la misma configuracion en varias maquinas.
- Referencia visual desde fotografia: usar IP-Adapter SD1.5 plus para condicionar la generacion a partir de una foto de un edificio existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo cargado. Dark Beast BlitZ ZiT en FP8 reduce el consumo frente a BF16; Z-Image Turbo con text encoder Qwen3 4B anade carga adicional.
- GPU recomendadas: no disponibles en la model card. Por el tamano del paquete (50,9 GB) y los modelos incluidos, se requiere una GPU con VRAM suficiente para difusion; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; la variante FP8 de Dark Beast esta pensada para reducir requisitos, pero no se indica VRAM minima.
- Opciones de despliegue: Forge Neo incluido en la build (UI lite y full), con scripts `.bat` para Windows; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | KRForge | Forge Neo (sd-webui-forge-classic) | ComfyUI |
|---|---|---|---|
| Tipo | Distribucion portable con modelos y scripts | Interfaz web de Stable Diffusion | Interfaz por nodos para difusion |
| Licencia | AGPL-3.0 (distribucion) + licencias por modelo | AGPL-3.0 | GPL-3.0 |
| Modelos incluidos | Si (Dark Beast, Z-Image Turbo, ControlNet, LoRA, upscaler) | No (se instalan aparte) | No (se instalan aparte) |
| Instalacion | Script `.bat` en Windows, entorno Python portable | Manual | Manual |
| Enfoque | Visualizacion arquitectonica de exteriores | Uso general de Stable Diffusion | Uso general y flujos personalizados |
| Disponibilidad | Hugging Face (kartashovt/KRForge) | GitHub | GitHub |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no sirve para texto, codigo, razonamiento ni agentes.
- La licencia AGPL-3.0 de la distribucion impone obligaciones de copyleft si se modifica o se ofrece como servicio.
- Cada modelo incluido tiene su propia licencia (Apache-2.0, OpenRAIL, "see source", "see model page"); hay que revisar `models/LICENSES.md` antes de cualquier uso comercial.
- Algunos modelos provienen de Civitai o de paginas ya no disponibles (Dark Beast, autor AiMetatron); la redistribucion de Realistic Snapshot ZIT v5 esta permitida por el autor, pero otros solo remiten a su pagina original.
- Los modelos no vienen dentro de los archivos comprimidos: se descargan durante la instalacion o desde el Model Manager, lo que requiere conexion a red.
- La instalacion esta pensada para Windows y exige una ruta sin espacios.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion; no hay datos de evaluacion publicados.
- No se documentan sesgos, idiomas de prompt ni limites de contexto del text encoder.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kartashovt/KRForge
- Forge Neo (sd-webui-forge-classic): https://github.com/Haoming02/sd-webui-forge-classic
- Z-Image Turbo (Comfy-Org): https://huggingface.co/Comfy-Org/z_image_turbo
- ControlNet 1.1 fp16 safetensors: https://huggingface.co/comfyanonymous/ControlNet-v1-1_fp16_safetensors
- IP-Adapter / control collection: https://huggingface.co/lllyasviel/sd_control_collection
- Upscaler 4x NMKD-Siax 200k: https://huggingface.co/gemasai/4x_NMKD-Siax_200k
- Depth Anything: https://github.com/LiheYoung/Depth-Anything
- Advanced Enhancer LoRA (Civitai): https://civitai.com/models/106717
- Detail Slider LoRA v4 (Civitai): https://civitai.com/models/153562
- Realistic Snapshot ZIT v5 (Civitai): https://civitai.com/models/2268008
