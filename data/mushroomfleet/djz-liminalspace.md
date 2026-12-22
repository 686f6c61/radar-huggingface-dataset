# mushroomfleet/djz-liminalspace

## Resumen

DJZ Liminal Space es un checkpoint de Stable Diffusion 2.1-768 afinado por Drift Johnson (djz) para generar imagenes de espacios liminales, publicado originalmente el 22 de marzo de 2023. Se trata de un modelo de difusion texto-a-imagen de 1.303.597.228 parametros (segun metadatos del Hub) construido sobre `stabilityai/stable-diffusion-2-1`, con resolucion nativa de 768x768 y prediccion v (v-prediction). Su palabra de activacion es `liminalspace`.

El modelo esta disenado explicitamente para fusionarse con otros checkpoints y para apilar multiples LoRA encima, lo que lo convierte en una pieza base para composiciones de estilo mas que en un generador finalista. La relevancia practica de esta ficha radica en que el repositorio incluye cuantizaciones GGUF generadas con stable-diffusion.cpp, lo que permite ejecutar el modelo en hardware con VRAM limitada, algo poco habitual en checkpoints SD 2.1-768.

El repo ocupa 11,8 GB e incluye tanto el peso original en fp16 `.safetensors` como cinco variantes GGUF (Q8_0 a Q4_0), con tamanos entre 2,04 GB y 1,74 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (Stable Diffusion 2.1-768, U-Net + VAE + codificador de texto CLIP), v-prediction |
| Parametros totales | 1.303.597.228 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prompt se tokeniza con el codificador de texto de SD 2.1; no se declara longitud maxima) |
| Tipos de cuantizacion | Q8_0, Q5_1, Q5_0, Q4_1, Q4_0 (GGUF); fp16 en `.safetensors` |
| Idiomas soportados | No disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | `.safetensors` (fp16) y `.gguf` |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Stable Diffusion 2.1-768 de Stability AI, que emplea un U-Net de difusion latente con prediccion v y un VAE para codificar y decodificar imagenes en el espacio latente. La resolucion nativa es 768x768, y el condicionamiento textual se realiza mediante el codificador de texto de SD 2.1. No se dispone de informacion sobre el numero de pasos de entrenamiento, el dataset utilizado, la composicion del mismo ni sobre si se aplicaron tecnicas de refinamiento como RLHF o DPO (no aplicables de forma estandar a modelos de difusion).

La innovacion tecnica destacable del repositorio no esta en el entrenamiento sino en la distribucion: se ofrecen cuantizaciones GGUF producidas con stable-diffusion.cpp en las que los tensores de mayor tamano se cuantizan y el resto permanece en fp16. Segun la model card, Q8_0 es la variante mas cercana al original y Q4_0 la mas pequena. El modelo esta pensado para fusionarse con otros checkpoints y para apilar LoRA, lo que sugiere un entrenamiento orientado a preservar capacidad de composicion de estilo.

## Capacidades

- Generacion de imagenes texto-a-imagen a 768x768 con prediccion v.
- Especializacion en la estetica de espacios liminales mediante la palabra de activacion `liminalspace`.
- Base apta para fusion de checkpoints (model merging) con otros modelos SD 2.1-768.
- Compatible con apilado de multiples LoRA y LyCORIS sobre el checkpoint.
- Ejecucion en cuantizaciones GGUF de 4 y 5 bits mediante stable-diffusion.cpp.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada (solo texto como condicionamiento).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de fondos para videojuegos y experiencias interactivas: el modelo produce interiores y exteriores vacios con la estetica de espacio liminal, adecuados como escenarios de terror psicologico o narrativa ambiental, gracias a la palabra de activacion `liminalspace`.
- Composicion de estilos por fusion de checkpoints: al estar disenado para merging, se puede combinar con otros checkpoints SD 2.1-768 para trasladar la estetica liminal a un modelo base con mejor calidad fotografica general.
- Apilado de LoRA para direccion artistica: la model card indica que soporta apilar muchas LoRA encima, lo que permite combinar el estilo liminal con LoRA de personajes, iluminacion o composicion en un pipeline de produccion de arte conceptual.
- Despliegue en equipos con VRAM limitada: las cuantizaciones GGUF Q4_0 (1,74 GB) y Q5_0 (1,82 GB) permiten ejecutar el modelo con stable-diffusion.cpp en GPUs de gama media o en CPU, algo inviable con el peso fp16 completo.
- Generacion de imagenes de archivo para proyectos de worldbuilding: escenarios de pasillos, habitaciones y aparcamientos vacios como material de referencia para diseno de niveles o ilustracion editorial.
- Prototipado rapido de conceptos visuales: con la variante Q8_0 (2,04 GB), cercana al original, se pueden iterar prompts en local antes de pasar a un checkpoint de mayor calidad para el render final.
- Integracion en pipelines de generacion por lotes: el formato GGUF y stable-diffusion.cpp permiten scripting de generacion masiva de imagenes de estilo liminal para datasets sinteticos o catalogos de fondos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano de fichero, el peso fp16 completo ronda los 2,6 GB en disco (1.303.597.228 parametros en fp16), y las cuantizaciones GGUF ocupan entre 1,74 GB (Q4_0) y 2,04 GB (Q8_0). A esto hay que sumar la memoria del VAE, del codificador de texto y de los tensores de activacion durante la difusion, no cuantificada en la model card.
- GPU recomendadas: no disponible. El repositorio no declara GPU objetivo.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con al menos 4-6 GB de VRAM usando las variantes GGUF Q4_0 o Q5_0, aunque el dato exacto no esta publicado. No se confirma compatibilidad con modelos concretos como RTX 4090, RTX 3060 o similares.
- Opciones de despliegue: stable-diffusion.cpp (soporte nativo de los GGUF del repo, segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusion de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DJZ Liminal Space | 1.303.597.228 | 768x768 nativo | Sin benchmarks publicados | CreativeML Open RAIL++-M | Hugging Face, con GGUF |
| Stable Diffusion 2.1-768 (base) | No disponible en la informacion | 768x768 | Sin datos en esta ficha | CreativeML Open RAIL++-M | Hugging Face |
| djz Pegasus Zenkai | No disponible | SD 2.1-768 | Sin datos en esta ficha | No disponible | Hugging Face (mismo autor) |
| djz Chimera Zenkai | No disponible | SD 2.1-768 | Sin datos en esta ficha | No disponible | Hugging Face (mismo autor) |

Los dos checkpoints del mismo autor (Pegasus Zenkai y Chimera Zenkai) son las alternativas mas cercanas en cuanto a base y metodologia, aunque orientadas a estilos Zenkai en lugar de espacios liminales. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al derivar de SD 2.1, hereda los sesgos del dataset de entrenamiento original, no documentados en esta ficha.
- Riesgo de alucinacion: aplicable en el sentido de artefactos visuales y estructuras incoherentes propios de los modelos de difusion; no se documenta una evaluacion especifica.
- Limitaciones de contexto o idioma: no se declara longitud maxima de prompt ni idiomas soportados. El condicionamiento textual depende del codificador de SD 2.1.
- Restricciones de licencia: CreativeML Open RAIL++-M impone restricciones de uso derivadas de la licencia RAIL (uso responsable y prohibicion de ciertos casos de uso). Es necesario revisar el texto completo de la licencia antes de uso comercial.
- Caveat de produccion: el modelo esta disenado para fusion y apilado de LoRA, no como generador finalista; la calidad final dependera del checkpoint base con el que se fusione y de las LoRA aplicadas.
- Las cuantizaciones GGUF estan pensadas para stable-diffusion.cpp; su uso en otros runtimes no esta garantizado por la model card.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre evaluaciones cuantitativas, lo que dificulta estimar su calidad frente a otros checkpoints SD 2.1-768.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mushroomfleet/djz-liminalspace
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Johnson Diffusion Zenkai Collection: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- RealJuggsXL: https://huggingface.co/mushroomfleet/RealJuggsXL
- SD 2.1-768 LCM 4-step LoRA: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- DJZ 4X Landscapes (Real-ESRGAN): https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
