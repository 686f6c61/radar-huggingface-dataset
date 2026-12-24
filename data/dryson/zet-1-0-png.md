# dryson/zet-1.0-png

## Resumen

`zet-1.0-png` es un modelo de difusion texto-a-imagen compacto de la familia zet, publicado por el usuario dryson en Hugging Face. Se ha obtenido mediante fine-tuning con un adaptador LoRA (rango 8) sobre el UNet de `stabilityai/sd-turbo`, seguido de la fusion del adaptador en un pipeline `StableDiffusionPipeline` autonomo. El codificador de texto es `openai/clip-vit-large-patch14` de OpenAI.

El modelo resuelve la generacion de imagenes a partir de descripciones textuales con muy pocos pasos de inferencia (4 pasos en el ejemplo oficial, con `guidance_scale=0.0`), lo que lo hace adecuado para prototipado rapido en GPU de consumo. El repositorio ocupa 2,6 GB e incluye tanto el pipeline fusionado como el adaptador LoRA original.

Su relevancia es limitada pero practica: al derivar de SD-Turbo y empaquetarse como pipeline independiente con el encoder CLIP incluido, se carga directamente con `diffusers` sin cableado adicional, lo que simplifica la experimentacion. El entrenamiento se realizo sobre solo 60 pares imagen-caption a 512x512, por lo que el ajuste de estilo es muy acotado y la calidad general hereda la del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (UNet) sobre SD-Turbo con adaptador LoRA fusionado; codificador de texto CLIP ViT-L/14 |
| Parametros totales | no disponible (repo de 2,6 GB; pesos UNet + CLIP en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el limite practico es el de tokens del encoder CLIP) |
| Tipos de cuantizacion | no disponible (el ejemplo oficial usa float16) |
| Idiomas soportados | no disponible (prompts en texto; el ejemplo de la model card esta en ingles) |
| Licencia | Apache-2.0 (las licencias upstream siguen aplicando) |
| Formato de pesos | safetensors (carpetas `diffusion/` y `lora/`) |

## Arquitectura y entrenamiento

El modelo parte de `stabilityai/sd-turbo`, un checkpoint de difusion condicionada por texto disenado para generacion en pocos pasos. Sobre el UNet se aplico un adaptador LoRA de rango 8 durante 100 pasos con tasa de aprendizaje 1e-4, y posteriormente se fusiono en un `StableDiffusionPipeline` autonomo. El codificador de texto es `openai/clip-vit-large-patch14`.

El conjunto de entrenamiento fue muy reducido: 60 ejemplos de imagen-caption en alta resolucion, reescalados y recortados a 512x512. Las captions se expandieron con un modelo de instrucciones alojado antes del entrenamiento; los nombres del dataset no se listan por peticion del autor. La perdida final registrada es aproximadamente 0,11. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 con pocos pasos de inferencia (el ejemplo oficial usa 4 pasos y `guidance_scale=0.0`).
- Carga directa como `StableDiffusionPipeline` con `diffusers` desde la subcarpeta `diffusion/`.
- Adaptador LoRA independiente disponible en la subcarpeta `lora/` junto con su tokenizer.
- Codificador de texto CLIP ViT-L/14 incluido en el bundle.
- Galeria de cinco imagenes de muestra incluidas en el repositorio para previsualizar el estilo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.

## Casos de uso

- Prototipado de generacion de imagenes en local: el pipeline fusionado se carga con `diffusers` en float16 y genera en 4 pasos, adecuado para pruebas rapidas de prompts en una GPU de consumo.
- Ajuste de estilo sobre SD-Turbo: los 60 pares usados y el LoRA de rango 8 sirven como plantilla para replicar el proceso de fine-tuning con un dataset propio.
- Reutilizacion del adaptador LoRA: la subcarpeta `lora/` permite cargar el adaptador sobre otros checkpoints compatibles con SD-Turbo sin descargar el pipeline completo.
- Evaluacion comparativa de modelos turbo: al ser un pipeline autonomo, puede colocarse frente a SD-Turbo base para medir el efecto del fine-tuning en 4 pasos.
- Generacion de material visual para demos y maquetas: la galeria de muestras y la carga sencilla permiten integrarlo en notebooks o scripts de presentacion.
- Investigacion sobre reglas de licencias y bundling: al tener licencia Apache-2.0 con la advertencia de las licencias upstream, sirve como caso de estudio de distribucion de derivados de checkpoints abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: no disponible de forma exacta; el repositorio completo pesa 2,6 GB y el ejemplo oficial usa `torch.float16`, por lo que el pipeline fusionado cabe con holgura en GPUs de 8 GB o superiores.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo oficial ejecuta en CUDA (`.to("cuda")`).
- Compatibilidad con consumer GPU: el modelo esta pensado para generacion en pocos pasos (4 pasos), lo que reduce el tiempo por imagen frente a pipelines de 25-50 pasos, aunque no se documentan cifras de latencia ni throughput.
- Opciones de despliegue: `diffusers` (ruta oficial del ejemplo); no se documentan exportaciones a GGUF ni soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros / tamano repo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zet-1.0-png | SD-Turbo + LoRA rango 8 | 2,6 GB de repo | no disponible | sin benchmarks publicados | Apache-2.0 (upstream aplica) | Hugging Face, 0 descargas, 0 likes |
| stabilityai/sd-turbo | SD-Turbo | ~2,5-3 GB de pesos | no disponible | sin datos en esta ficha | no disponible | Hugging Face (checkpoint base) |
| stabilityai/sd-turbo (pipeline) | — | igual que el base | no disponible | no disponible | no disponible | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar benchmarks ni contexto con alternativas.

## Limitaciones y advertencias

- Entrenamiento con solo 60 ejemplos: el ajuste de estilo es muy acotado y la calidad general esta dominada por el checkpoint base SD-Turbo.
- Dataset no documentado: los nombres de las fuentes no se listan por peticion del autor, lo que dificulta auditar sesgos y licencias de los datos de entrenamiento.
- Captions expandidas con un modelo de instrucciones alojado: las etiquetas pueden contener errores o sesgos introducidos en ese paso.
- Sin safety checker en el ejemplo oficial: el script usa `safety_checker=None` y `requires_safety_checker=False`, por lo que en produccion habria que anadir filtrado propio.
- Licencia: Apache-2.0 en el repositorio, pero las licencias upstream de SD-Turbo y CLIP siguen aplicando; conviene revisarlas antes de uso comercial.
- Idiomas: no se documenta el soporte multilingue de prompts; solo hay un ejemplo en ingles.
- Riesgo de alucinacion visual y artefactos: no se documentan evaluaciones de fidelidad prompting-imagen, y el bajo numero de pasos (4) y `guidance_scale=0.0` limitan el control fino del contenido.
- Repositorio con 0 descargas y 0 likes: disponibilidad y mantenimiento del modelo no estan verificados.
- No hay resultados de benchmarks publicados que respalden el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/zet-1.0-png
- Checkpoint base: https://huggingface.co/stabilityai/sd-turbo
- Codificador de texto: https://huggingface.co/openai/clip-vit-large-patch14
