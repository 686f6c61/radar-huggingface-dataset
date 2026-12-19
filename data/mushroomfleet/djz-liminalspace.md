# mushroomfleet/djz-liminalspace

## Resumen

DJZ Liminal Space es un checkpoint fine-tuned de Stable Diffusion 2.1-768, desarrollado por Drift Johnson (djz) y publicado en 2023, especializado en la generacion de imagenes de espacios liminales: entornos arquitectonicos vacios, transitorios y descontextualizados con una estetica inquietante caracteristica. El modelo parte de `stabilityai/stable-diffusion-2-1` y se distribuye principalmente como archivo `.safetensors` en fp16, con cuantizaciones GGUF adicionales generadas para su uso con `stable-diffusion.cpp`.

Se trata de un modelo de difusion texto-a-imagen de aproximadamente 1.300 millones de parametros, con resolucion nativa de 768x768 y prediccion v-prediction. Su proposito principal no es tanto el uso aislado como servir de base para merges con otros modelos y para apilar multiples LoRAs encima, lo que lo convierte en una pieza intermedia dentro de un ecosistema de estilizacion. La palabra clave de activacion es `liminalspace`.

La relevancia actual del modelo es limitada en terminos de estado del arte, dado que SD 2.1 ha sido superado por arquitecturas posteriores (SDXL, FLUX, modelos de difusion de nueva generacion). No obstante, sigue siendo util para pipelines que ya trabajan con SD 2.1-768, para experimentos de merging y para despliegues ligeros con cuantizacion GGUF en entornos con recursos restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + encoder de texto CLIP), base Stable Diffusion 2.1-768 |
| Parametros totales | 1.303.597.228 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion; la ventana la determina el prompt de texto, tipicamente 77 tokens en CLIP) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_1, Q5_0, Q4_1, Q4_0; ademas fp16 en safetensors |
| Idiomas soportados | No disponible (el prompt de texto se procesa con CLIP, principalmente en ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (fp16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Stable Diffusion 2.1-768, un modelo de difusion latente compuesto por un UNet, un encoder de texto CLIP y un decoder VAE. Opera con prediccion v-prediction a una resolucion nativa de 768x768, lo que lo diferencia de las variantes SD 2.1 de 512 pixeles. El checkpoint se entreno sobre la base de SD 2.1-768 para especializarlo en la estetica de espacios liminales, mediante la palabra clave `liminalspace` como activador de estilo.

No se dispone de informacion detallada sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como DreamBooth, LoRA o fine-tuning completo. La model card indica explicitamente que el modelo esta disenado para ser fusionado con otros checkpoints y para recibir multiples LoRAs apiladas, lo que sugiere que su entrenamiento busco preservar compatibilidad con el ecosistema SD 2.1 en lugar de maximizar el rendimiento aislado. Las cuantizaciones GGUF se generaron con `stable-diffusion.cpp`, manteniendo los tensores de mayor tamano cuantizados y el resto en fp16.

## Capacidades

- Generacion de imagenes texto-a-imagen con resolucion nativa de 768x768.
- Especializacion estetica en espacios liminales: arquitecturas vacias, pasillos, habitaciones descontextualizadas, entornos transitorios.
- Activacion de estilo mediante la palabra clave `liminalspace`.
- Compatibilidad con merges de checkpoints (model merging) y con apilamiento de LoRAs.
- Soporte de prediccion v-prediction, propia de SD 2.1-768.
- Ejecucion en entornos ligeros mediante cuantizacion GGUF con `stable-diffusion.cpp`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente, al ser un modelo de difusion puro.
- Capacidades multilingues: no disponibles; el encoder CLIP de SD 2.1 esta orientado principalmente al ingles.

## Casos de uso

- Generacion de fondos para videojuegos y experiencias interactivas: el modelo produce entornos vacios y transitorios (pasillos, salas de espera, aparcamientos) que encajan con escenarios de terror psicologico, walking simulators o niveles de exploracion, gracias a su entrenamiento especifico en la estetica liminal.
- Creacion de arte conceptual y moodboards: ilustradores y disenadores pueden generar rapidamente referencias visuales de espacios liminales para proyectos de cine, series o publicidad, usando `liminalspace` como activador de estilo.
- Base para merges personalizados: al estar pensado para fusionarse con otros checkpoints, sirve como componente de estilo en pipelines de model merging para producir modelos derivados con mezcla de esteticas.
- Composicion con LoRAs: su diseno para admitir multiples LoRAs apiladas permite anadir personajes, iluminacion o estilos secundarios sobre la base liminal sin perder la estetica principal.
- Despliegue en hardware modesto: las cuantizaciones GGUF (desde Q4_0 de 1,74 GB hasta Q8_0 de 2,04 GB) permiten ejecutar el modelo con `stable-diffusion.cpp` en equipos con poca VRAM o incluso en CPU, para pruebas y prototipado.
- Generacion de imagenes para contenido editorial o redes sociales: la estetica liminal tiene demanda en nichos de contenido de terror, nostalgia y estetica retro, y el modelo permite producir lotes de imagenes coherentes con un estilo consistente.
- Investigacion sobre merging y cuantizacion: el modelo es un caso practico para estudiar el efecto de merges y de cuantizaciones GGUF en la calidad de salida de checkpoints SD 2.1-768.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 para el checkpoint completo a 768x768; entre 2 y 3 GB con cuantizaciones GGUF Q4_0 a Q8_0 (los archivos pesan entre 1,74 y 2,04 GB).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para fp16 (RTX 2060, RTX 3060, RTX 4060); para cuantizaciones GGUF basta con 4 GB o menos (GTX 1650, RTX 3050). En entornos de servidor, A100, H100 o L40S ofrecen throughput elevado, aunque el modelo es pequeno y no requiere estas GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU mediante `stable-diffusion.cpp` con GGUF.
- Opciones de despliegue: `stable-diffusion.cpp` (formato GGUF, recomendado por el autor), Automatic1111 / Forge, ComfyUI, Diffusers (Hugging Face) para el checkpoint safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DJZ Liminal Space | ~1.300 M | 768x768 | CLIP, 77 tokens | OpenRAIL++ | Hugging Face (safetensors + GGUF) |
| Stable Diffusion 2.1-768 (base) | ~1.300 M | 768x768 | CLIP, 77 tokens | OpenRAIL++ | Hugging Face |
| Stable Diffusion 1.5 | ~860 M | 512x512 | CLIP, 77 tokens | CreativeML OpenRAIL-M | Hugging Face |
| SDXL 1.0 | ~3.500 M | 1024x1024 | CLIP + OpenCLIP, 77 tokens | CreativeML OpenRAIL++-M | Hugging Face |

El modelo comparte arquitectura y licencia con SD 2.1-768, del que deriva, y se diferencia por su especializacion estetica y por la disponibilidad de cuantizaciones GGUF. Frente a SD 1.5 ofrece mayor resolucion nativa y v-prediction; frente a SDXL es mas ligero y facil de ejecutar, pero con menor calidad general y menor resolucion.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de SD 2.1, hereda los sesgos del dataset de entrenamiento original (representacion de personas, culturas y entornos). No se documentan sesgos especificos del fine-tune.
- Riesgo de alucinacion: como todo modelo de difusion, puede generar artefactos, geometrias incoherentes o detalles imposibles, especialmente en arquitecturas complejas y a resoluciones distintas de 768x768.
- Limitaciones de contexto o idioma: el prompt de texto se procesa con CLIP, orientado al ingles y limitado a 77 tokens; los prompts en castellano pueden funcionar peor.
- Restricciones de licencia: CreativeML Open RAIL++-M permite uso comercial con restricciones de uso responsable; es necesario revisar las clausulas de uso prohibido antes de desplegar en produccion.
- Caveats para produccion: el modelo esta pensado para merging y apilamiento de LoRAs, no como checkpoint final; su rendimiento aislado puede ser inferior al de modelos mas recientes. Las cuantizaciones GGUF introducen perdida de calidad respecto al fp16, mas notable en Q4_0. No se han publicado benchmarks que respalden su calidad objetiva.
- Fecha de creacion: el checkpoint original es de marzo de 2023; el repositorio en Hugging Face muestra fechas de creacion y actualizacion en diciembre de 2026, lo que sugiere una re-subida o reorganizacion del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mushroomfleet/djz-liminalspace
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Johnson Diffusion Zenkai Collection: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- RealJuggsXL: https://huggingface.co/mushroomfleet/RealJuggsXL
- SD 2.1-768 LCM 4-step LoRA: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- DJZ 4X Landscapes: https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
