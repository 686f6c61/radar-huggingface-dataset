# mushroomfleet/Johnson-Diffusion-Zenkai-Collection

## Resumen

Johnson Diffusion Zenkai Collection es un repositorio agregado publicado por el usuario mushroomfleet que reúne en un único lugar la colección completa de modelos de estilo Zenkai creados por Drift Johnson (djz): tres checkpoints fine-tuned de Stable Diffusion 2.1-768, conjuntos de LoRA y LyCORIS para SD 2.1-768, SD 1.5 y SDXL, cuantizaciones GGUF de los checkpoints, y los conjuntos de captions empleados en el entrenamiento. El objetivo es la generación de imágenes texto-a-imagen con control fino de estilo: cada estilo se direcciona mediante su propia palabra de activación (trigger) y puede mezclarse deliberadamente ponderando varios triggers en el prompt.

Zenkai es el nombre del dataset subyacente, formado por cientos de modelos de estilo de djz reentrenados conjuntamente en un único modelo mediante un método paralelo que evita la contaminación cruzada entre conceptos. La colección incluye tres variantes del checkpoint Beta1 (Beta1 base, Ultra Hermit y Ultra Shift) con 230 estilos, y LoRA/LyCORIS Beta2 con 350 estilos para SD 2.1-768 y SD 1.5, así como Zenkai XL (Beta3) para SDXL con 15 estilos. Es relevante para desarrolladores y artistas que necesitan un sistema de estilización multi-estilo reproducible, compatible con prompts `<lora:...>` existentes y desplegable en entornos con recursos limitados gracias a las cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de difusion (Stable Diffusion: U-Net + codificador de texto + VAE), con adaptadores LoRA/LyCORIS sobre modelos base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no inferir tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion texto-a-imagen; no hay ventana de contexto textual) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_1, Q5_0, Q4_1, Q4_0 (checkpoints); LoRA/LyCORIS en safetensors fp16 |
| Idiomas soportados | No disponibles (prompts en ingles segun la guia del repo) |
| Licencia | openrail++ |
| Formato de pesos | safetensors (fp16) y GGUF (checkpoints cuantizados) |

## Arquitectura y entrenamiento

Los tres checkpoints son fine-tunes fp16 en formato `.safetensors` de Stable Diffusion 2.1-768 (prediccion v, resolucion 768x768), entrenados sobre el dataset Zenkai Beta1 (230 estilos) hasta la epoca 19, aproximadamente 97.000 pasos. Las variantes Ultra Hermit y Ultra Shift aplican recetas de entrenamiento distintas sobre la misma base Beta1 (la primera con la receta exitosa mas antigua de djz; la segunda con una receta mas reciente).

El dataset Zenkai se construye reentrenando conjuntamente cientos de modelos de estilo individuales mediante un metodo paralelo que preserva la separabilidad entre conceptos, de modo que cada estilo queda indexado por su trigger y puede mezclarse con pesos de atencion. Los adaptadores incluyen LoRA y LyCORIS (LoCon) con distintos rangos y alfas (por ejemplo, Beta2 con rango 256/alfa 128 y conv 64/1; Beta3 SDXL con rango 16/alfa 8 y conv 8/1). Los checkpoints responden al trigger solo (por ejemplo `DarkExecutioner`), mientras que las versiones LoRA se entrenan con el formato `Trigger style`. No se mencionan datos sobre RLHF, DPO ni numero total de imagenes o tokens de entrenamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen con control de estilo mediante triggers.
- Mezcla deliberada de estilos combinando varios triggers con pesos de atencion en el prompt.
- Multi-estilo: 230 estilos (Beta1), 350 estilos (Beta2, con 124 nuevos y ~50% mas datos que Beta1), 15 estilos en Zenkai XL (Beta3).
- Compatibilidad con prompts `<lora:nombre:peso>` y, en builds antiguos, `<lyco:nombre:peso>`.
- Soporte de wildcards para prompting segun `ZENKAI-GUIDE.md`.
- Checkpoints con prompting libre sin triggers, o anclaje a un estilo concreto con su trigger.
- Compatible con Automatic1111 y Forge (carga de LyCORIS como LoRA en builds actuales).
- Inferencia cuantizada via stable-diffusion.cpp con archivos GGUF.
- Capacidades multilingues: no disponibles (no se documenta soporte de idiomas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio (es un modelo de difusion de imagenes).

## Casos de uso

- Estilizacion consistente de ilustracion: usar el checkpoint Beta1 o el LoRA equivalente con el trigger de estilo deseado para generar series de imagenes coherentes en un estilo artistico concreto.
- Mezcla controlada de estilos: combinar dos o mas triggers con pesos en el prompt para obtener estilos hibridos reproducibles sin reentrenar.
- Despliegue en entornos con poca VRAM: emplear las cuantizaciones GGUF Q4_0 (1,74 GB) o Q8_0 (2,04 GB) con stable-diffusion.cpp para inferencia local en hardware modesto o CPU.
- Integracion en pipelines de generacion por lotes: los archivos LoRA/LyCORIS se cargan con `<lora:...>` en Automatic1111/Forge, lo que permite automatizar generaciones con wildcards y los ficheros de la carpeta `captions/`.
- Compatibilidad retroactiva en flujos existentes: al conservarse los nombres de archivo originales, prompts y configuraciones `<lora:...>` previas siguen funcionando sin cambios.
- Aplicacion sobre distintas bases: los LoRA Zenkai permiten aplicar los estilos sobre SD 2.1-768, SD 1.5 o SDXL 1.0 Base, adaptandose a la base disponible en cada proyecto.
- Investigacion sobre separabilidad de conceptos: los conjuntos de captions y el metodo paralelo de entrenamiento sirven como material de estudio para analizar interferencia entre estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; los tamaños de los GGUF permiten estimar el peso en memoria (Q4_0: 1,74 GB; Q5_0: 1,82 GB; Q5_1: 1,85 GB; Q4_1: 1,78 GB; Q8_0: 2,04 GB), a los que hay que sumar la memoria del codificador de texto, el VAE y los tensores no cuantizados que permanecen en fp16 (el autor indica que los tensores grandes se cuantizan y el resto queda fp16).
- GPU recomendadas: no disponibles en la informacion. Las cuantizaciones GGUF estan pensadas para stable-diffusion.cpp.
- Consumer GPU: no se documenta compatibilidad explicita; el tamaño reducido de los GGUF sugiere viabilidad en GPUs de gama media-consumer, pero no hay confirmacion oficial.
- Opciones de despliegue: stable-diffusion.cpp (via GGUF); Automatic1111 y Forge para checkpoints safetensors y LoRA/LyCORIS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Johnson Diffusion Zenkai Collection | Stable Diffusion 2.1-768 (base) | Stable Diffusion XL 1.0 Base |
|---|---|---|---|
| Tipo | Fine-tunes + LoRA/LyCORIS multi-estilo | Modelo base de difusion | Modelo base de difusion |
| Parametros | No disponible | No disponible en la info | No disponible en la info |
| Contexto | No aplica (texto-a-imagen) | No aplica | No aplica |
| Resolucion nativa | 768x768 (checkpoints) | 768x768 | 1024x1024 |
| Estilos | 230 (Beta1), 350 (Beta2), 15 (Beta3) | Sin estilos indexados | Sin estilos indexados |
| Licencia | openrail++ | openrail++ | openrail++ |
| Disponibilidad | GGUF y safetensors en este repo | En Hugging Face | En Hugging Face |

La comparativa con otros modelos de la misma categoria (por ejemplo, colecciones de LoRA de estilo alternativas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se proporcionan datos sobre sesgos del modelo ni del dataset de entrenamiento.
- Riesgo de alucinacion: no disponible; en modelos de difusion el riesgo se traduce en artefactos visuales, pero no hay evaluacion publicada.
- Limitaciones de idioma: la guia de prompting del repo esta en ingles; no se documentan otros idiomas.
- Restricciones de licencia: openrail++ impone condiciones de uso; revisar los terminos completos antes de uso comercial. No se detallan restricciones adicionales en la informacion.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los GGUF solo se recomiendan para stable-diffusion.cpp; no hay confirmacion de compatibilidad con otros backends de GGUF.
- En builds antiguos de Automatic1111, los LyCORIS requieren la extension LyCORIS y la sintaxis `<lyco:...>`; los builds actuales los cargan como `<lora:...>`.
- La variante SDXL (Beta3) solo cubre 15 estilos, muy por debajo de Beta1/Beta2.
- No hay datos de benchmarks ni de latencia que permitan comparar calidad objetiva frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- Guia de prompting y mezcla de estilos: `ZENKAI-GUIDE.md` dentro del repositorio
- Modelo base SD 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Modelo base SDXL 1.0 Base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Herramienta de inferencia GGUF: stable-diffusion.cpp (mencionada en la model card; sin URL directa en la informacion)
