# hdae/karume-wan2.2

## Resumen

Karume-wan2.2 es una conversión no oficial del modelo Wan2.2 TI2V 5B de Wan-AI al formato de contenedor del runtime de inferencia WebGPU Karume. El modelo original es un sistema de difusión para generación de vídeo a partir de texto e imagen, desarrollado por Wan-AI y publicado bajo licencia Apache 2.0. Esta distribución empaqueta el transformer de difusión, el codificador de texto umT5-XXL y el VAE de vídeo en una secuencia de partes `.krm` que puede ejecutarse en el navegador, en Node y en Deno siempre que se disponga de una implementación de WebGPU.

La relevancia de esta conversión reside en su enfoque de despliegue: permite ejecutar un modelo de generación de vídeo de 5.000 millones de parámetros directamente en el cliente, sin servidores dedicados, mediante cuantización int8 del transformer y del codificador de texto. El repositorio ocupa 7,6 GB e incluye nueve grafos separados que cubren la codificación de texto, la difusión, la decodificación y codificación del VAE, con soporte tanto para texto a vídeo como para imagen a vídeo.

La arquitectura subyacente es un transformer de difusión con flow matching y scheduler UniPC, con un VAE de vídeo causal que decodifica por fotogramas latentes con caché explícita. El modelo no es legible por diffusers: requiere un pipeline que implemente la especificación `wan-ti2v/1` del runtime Karume.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (flow matching) con VAE de video causal y codificador de texto umT5-XXL |
| Parametros totales | 5B (modelo base TI2V-5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt de texto se tokeniza con umT5-XXL; sin limite documentado) |
| Tipos de cuantizacion | int8 (transformer y text encoder); float16 (VAE decoder, con segunda copia int8 por canal); variantes `f16+dit8`, `f16+dit8-a8-attn8-s16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Karume (`.krm`, secuencia de partes con grafo y descriptores embebidos); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Wan2.2 TI2V 5B es un transformer de difusión que opera sobre tokens latentes patchificados, con un VAE de vídeo causal que decodifica un fotograma latente por llamada y mantiene una caché causal explícita entre llamadas. El codificador de texto es umT5-XXL, ejecutado en int8. La generación sigue un esquema de flow matching con scheduler UniPC y classifier-free guidance implementado como dos pasadas de batch 1. El transformer se reexpresó sobre tokens patchificados, con tablas RoPE construidas en el host a partir de tablas base por eje y aplicadas en forma de intercambio de pares.

La conversión introduce cambios documentados en `NOTICE.md` conforme a la sección 4(b) de Apache 2.0: cuantización int8 por canal de salida de los pesos lineales del transformer (sesgos y pesos de normalización en float32), redondeo a float16 de todos los parámetros del decodificador VAE, una segunda copia int8 del decodificador, y la reexpresión del codificador VAE en tres grafos separados alrededor de su atención central. No se documentan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO) del modelo Wan2.2.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de hasta 1280 × 704 y 24 fps.
- Generación de vídeo a partir de una imagen de condicionamiento (image-to-video): la imagen se ajusta al tamaño de salida, se codifica con el VAE y se impone como primer fotograma latente en cada paso.
- Ejecución en navegador (Chrome con WebGPU), Node y Deno.
- Cuantización configurable: transformer en int8, VAE en float16 o int8, con variantes que añaden cuantización int8 de activaciones y atención.
- Decodificación VAE por mosaicos (tiles) solapados, con dos pares de decodificadores (16 y 32 latentes) que comparten pesos.
- Soporte de embeddings de texto precomputados para evitar ejecutar el codificador de texto en el dispositivo.
- Determinismo verificado mediante SHA-256 de los fotogramas generados en ejecuciones de referencia.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso

- Generación de vídeo en el navegador sin backend: aplicaciones web que producen clips de vídeo directamente en el cliente usando WebGPU, sin enviar prompts ni imágenes a un servidor, adecuado para herramientas de creación de contenido con requisitos de privacidad.
- Prototipado de imagen a vídeo para animación de fotogramas fijos: a partir de una imagen de condicionamiento, el modelo genera una secuencia animada; útil para demos de producto, storyboards y previsualización de animaciones.
- Edición y previsualización de contenido audiovisual en local: integración en herramientas de escritorio basadas en Electron o Deno que necesiten generar clips cortos sin conexión.
- Investigación en eficiencia de inferencia: el formato Karume con grafos separados y cuantización int8 permite estudiar el rendimiento de difusión de vídeo en hardware consumer y comparar variantes de cuantización.
- Educación y demostraciones técnicas: ejecutar un modelo de vídeo de 5B en una GPU de consumo o en un navegador sirve para ilustrar pipelines de difusión, flow matching y decodificación VAE causal.
- Generación de clips cortos para redes sociales: con 17 a 33 fotogramas y resoluciones de 704 × 1280 o 1280 × 704, el modelo produce clips verticales u horizontales de pocos segundos aptos para prototipos de contenido.
- Pruebas de regresión deterministas: los SHA-256 de fotogramas publicados permiten validar implementaciones del runtime comparando salidas bit a bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye datos de tiempos de ejecución, no de calidad:

| Escenario | Hardware | Configuracion | Resultado |
|---|---|---|---|
| Texto a video, 50 pasos, 121 fotogramas, 1280 × 704 | Chrome, RTX 5070 Ti | `f16+dit8-a8-attn8-s16`, text encoder en GPU | 40,3 min |
| Imagen a video, 20 pasos, 33 fotogramas, 704 × 1280 | Chrome, RTX 5070 Ti | text encoder en GPU, shift 7 | 390,0 s |
| Imagen a video, 20 pasos, 121 fotogramas, 704 × 1280 | Chrome, RTX 5070 Ti | text encoder en GPU, shift 7 | 1.346,5 s |
| Texto a video, 2 pasos, 17 fotogramas, 1280 × 704 y 704 × 1280 | Deno, Intel Arc B570 | `f16+dit8`, embeddings precomputados | verificado end-to-end (SHA-256) |
| Texto a video, 50 pasos, 33 fotogramas, 1280 × 704 | Deno, Intel Arc B570 | ambas cuantizaciones | verificado end-to-end (SHA-256) |
| Imagen a video, 2 pasos, 9 fotogramas | Deno, RTX 3080 Ti | embeddings precomputados | verificado end-to-end (SHA-256) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 7,6 GB, y la model card menciona una "clase de 10 GB" que mantiene el mosaico de 16 latentes, lo que sugiere un objetivo de GPU con 10 GB o más.
- GPU verificadas: Intel Arc B570 (Deno), NVIDIA GeForce RTX 3080 Ti (Deno), NVIDIA GeForce RTX 5070 Ti (Chrome).
- Cabe en GPU consumer: sí, según las ejecuciones verificadas en RTX 3080 Ti y RTX 5070 Ti.
- Opciones de despliegue: runtime Karume sobre WebGPU en navegador (Chrome), Node y Deno. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con diffusers.
- Latencia y throughput: 40,3 minutos para 121 fotogramas y 50 pasos en RTX 5070 Ti vía navegador; 390 s para 33 fotogramas y 20 pasos en imagen a vídeo; 1.346,5 s para 121 fotogramas y 20 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| karume-wan2.2 (este) | 5B | no disponible | Contenedor Karume (.krm) | Apache 2.0 | WebGPU (navegador, Node, Deno) |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | 5B | no disponible | safetensors (diffusers) | Apache 2.0 | diffusers, GPU servidor |
| Alternativas de generacion de video de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros modelos de generación de vídeo de tamaño similar no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato de contenedor y la cuantización int8, que habilitan inferencia en WebGPU a costa de perder compatibilidad con el ecosistema diffusers.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Wan-AI ni por Google; los pesos originales no se distribuyen en el repositorio.
- No legible por diffusers: requiere un pipeline que implemente `wan-ti2v/1`; no se puede cargar con las herramientas estándar del ecosistema.
- Solo se ha verificado texto a vídeo en Deno (Intel Arc B570) e imagen a vídeo en Deno (RTX 3080 Ti) y en Chrome (RTX 5070 Ti); otras combinaciones de hardware, navegador y cuantización no están verificadas.
- Las ejecuciones en navegador no se compararon con una referencia, por lo que su fidelidad respecto al modelo original no está confirmada.
- El transformer se distribuye únicamente en int8, lo que puede degradar la calidad frente a los pesos originales en float16 o bfloat16.
- Riesgo de alucinación visual y artefactos propios de los modelos de difusión de vídeo; no se documentan evaluaciones de calidad.
- Idiomas soportados no documentados; el comportamiento multilingüe del codificador umT5-XXL no se detalla en la model card.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución y el aviso de cambios conforme a la sección 4(b); el archivo `NOTICE.md` detalla las modificaciones.
- El tamaño del repositorio (7,6 GB) y los tiempos de generación (decenas de minutos para clips largos) limitan su uso en producción interactiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hdae/karume-wan2.2
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Codificador de texto convertido: https://huggingface.co/hdae/karume-umt5-xxl
- Informe técnico de Wan2.2: https://arxiv.org/abs/2503.20314
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
