# mushroomfleet/djz-Pegasus-Zenkai

## Resumen

djz Pegasus Zenkai es un checkpoint de generacion de imagenes a partir de texto (text-to-image) afinado sobre Stable Diffusion 2.1-768, desarrollado por Drift Johnson (djz) y distribuido en Hugging Face bajo el identificador `mushroomfleet/djz-Pegasus-Zenkai`. El modelo esta orientado a la generacion de estilos artisticos multiples: incorpora 125 nuevos modelos de estilo sumados a los 230 originales del conjunto Beta1 de Zenkai, entrenados sobre unas 7.500 imagenes durante aproximadamente 225.000 pasos.

La relevancia actual del modelo radica en su enfoque de entrenamiento paralelo de conceptos, que permite combinar estilos dentro de un mismo checkpoint y obtener resultados distintos a los de Johnson Diffusion Zenkai incluso con el mismo prompt. Se publica en dos formatos: pesos completos en safetensors (fp16, podado, 768x768 con prediccion v) y cuantizaciones GGUF (Q8_0 a Q4_0) pensadas para stable-diffusion.cpp, lo que facilita su ejecucion en equipos con recursos limitados.

El modelo no es un modelo de lenguaje: no procesa ni genera texto conversacional, sino imagenes condicionadas por prompts textuales. Su pipeline declarado es `text-to-image` y su licencia es CreativeML Open RAIL++-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (Stable Diffusion 2.1-768, prediccion v, resolucion base 768x768) |
| Parametros totales | 1.303.609.230 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; el contexto depende del codificador de texto CLIP de SD 2.1) |
| Tipos de cuantizacion | GGUF Q8_0, Q5_1, Q5_0, Q4_1, Q4_0; pesos completos en fp16 podado |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (recomendado), ckpt (pickle), GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Stable Diffusion 2.1-768: un modelo de difusion latente con prediccion v, entrenado para generar imagenes de 768x768 pixeles a partir de prompts textuales. El checkpoint esta podado y almacenado en fp16. Los pesos completos suman 1.303.609.230 parametros y el repositorio ocupa 14,5 GB.

El afinado se realizo sobre el conjunto de estilos Zenkai: 125 modelos de estilo nuevos anadidos a los 230 originales del conjunto Beta1, con un total de 7.500 imagenes y aproximadamente 225.000 pasos de entrenamiento. El autor describe un metodo de entrenamiento paralelo de conceptos que produce imagenes distintas a las de Johnson Diffusion Zenkai con el mismo prompt. No se detallan en la informacion disponible la composicion exacta del dataset, el uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo) ni hiperparametros de entrenamiento. Las cuantizaciones GGUF se generaron con stable-diffusion.cpp, cuantizando los tensores de mayor tamano y manteniendo el resto en fp16.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resolucion 768x768 con Stable Diffusion 2.1-768.
- Generacion de estilos artisticos multiples mediante disparadores de estilo (style triggers) y comodines de caption de Zenkai.
- Combinacion de conceptos de estilo gracias al entrenamiento paralelo de conceptos.
- Compatibilidad con la guia de prompting y las listas de disparadores de la Johnson Diffusion Zenkai Collection.
- Ejecucion en entornos ligeros mediante cuantizaciones GGUF con stable-diffusion.cpp.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de ilustraciones con estilo artistico concreto: el modelo permite aplicar estilos Zenkai mediante disparadores de estilo en el prompt, adecuado para ilustradores que necesitan variaciones consistentes de un mismo estilo.
- Exploracion de combinaciones de estilos: el entrenamiento paralelo de conceptos permite mezclar estilos dentro de un unico checkpoint, util para diseno conceptual y prototipado visual.
- Prototipado rapido de conceptos visuales: con 768x768 nativo y pesos podados, sirve para generar bocetos de alta resolucion en flujos de diseno iterativo.
- Despliegue en equipos con VRAM limitada: las cuantizaciones GGUF (desde 1,74 GB en Q4_0) permiten ejecutar el modelo con stable-diffusion.cpp en hardware modesto.
- Integracion en pipelines de generacion por lotes: el formato safetensors y la compatibilidad con herramientas de difusion estandar facilitan la automatizacion de generacion de imagenes.
- Creacion de material visual para proyectos creativos: el modelo puede producir imagenes con estilos variados para blogs, presentaciones o contenidos multimedia.
- Experimentacion con LoRA y merges: al ser un checkpoint SD 2.1-768, puede combinarse con LoRA y tecnicas de fusion de modelos del ecosistema SD 2.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, los pesos completos en fp16 suman 1.303.609.230 parametros (aproximadamente 2,6 GB solo en pesos), a lo que se anade el codificador de texto y el decodificador VAE de SD 2.1.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; las cuantizaciones GGUF de 1,74 GB (Q4_0) a 2,04 GB (Q8_0) reducen el requisito de memoria, pero no se especifican GPUs concretas.
- Opciones de despliegue: stable-diffusion.cpp para los archivos GGUF; los archivos safetensors y ckpt son compatibles con el ecosistema habitual de Stable Diffusion (no se detallan herramientas concretas en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| djz Pegasus Zenkai | 1.303.609.230 | no disponible | no disponible | CreativeML Open RAIL++-M | Hugging Face (safetensors, ckpt, GGUF) |
| djz Chimera Zenkai | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint SD 2.1-768) |
| Johnson Diffusion Zenkai | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion de checkpoints SD 2.1-768) |
| Stable Diffusion 2.1-768 (base) | no disponible | no disponible | no disponible | CreativeML Open RAIL++-M | Hugging Face (stabilityai/stable-diffusion-2-1) |

Los modelos comparables pertenecen al mismo ecosistema SD 2.1-768 y al mismo autor (mushroomfleet). No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Stable Diffusion 2.1, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; en generacion de imagenes existe riesgo de artefactos y de resultados que no se ajusten al prompt.
- Limitaciones de contexto o idioma: no disponible; el modelo no es multilingue de texto y depende del codificador de texto de SD 2.1.
- Restricciones de licencia: CreativeML Open RAIL++-M incluye restricciones de uso; debe revisarse antes de uso comercial.
- El archivo `.ckpt` es un pickle de PyTorch y puede ejecutar codigo al cargarse; el autor recomienda usar el `.safetensors` o cargar el `.ckpt` con opciones seguras como `weights_only`.
- Las cuantizaciones GGUF estan pensadas para stable-diffusion.cpp; Q4_0 es la mas pequena pero la mas alejada del original, y Q8_0 la mas fiel.
- No se documentan resultados de benchmarks ni requisitos de hardware concretos, lo que limita la evaluacion previa a produccion.
- El modelo esta orientado a estilos artisticos concretos (Zenkai); su comportamiento fuera de esos estilos no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- Johnson Diffusion Zenkai Collection: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Chimera Zenkai: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- DJZ Liminal Space: https://huggingface.co/mushroomfleet/djz-liminalspace
- RealJuggsXL: https://huggingface.co/mushroomfleet/RealJuggsXL
- SD 2.1-768 LCM 4-step LoRA: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- DJZ 4X Landscapes: https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1
