# mushroomfleet/Johnson-Diffusion-Zenkai-Collection

## Resumen

Johnson Diffusion Zenkai Collection es un repositorio agregado publicado por el usuario `mushroomfleet` que reúne en un único lugar la colección completa Zenkai de Drift Johnson (djz): tres checkpoints ajustados de Stable Diffusion 2.1-768, sus cuantizaciones GGUF, conjuntos de LoRA/LyCORIS para SD 2.1-768, SD 1.5 y SDXL, y los ficheros de captions empleados en el entrenamiento. No es un modelo de lenguaje, sino un paquete de modelos de difusión texto-a-imagen orientados a estilos artísticos.

La idea central de Zenkai es un dataset que agrupa cientos de modelos de estilo de djz reentrenados de forma conjunta en un solo modelo. Cada estilo sigue siendo direccionable mediante su propia palabra de activación (trigger), y gracias a un método de entrenamiento paralelo que evita que los conceptos se mezclen entre sí, los estilos pueden combinarse de forma deliberada ponderando sus triggers en el prompt. La colección cubre tres generaciones del dataset: Beta1 (230 estilos), Beta2 (350 estilos, con 124 nuevos y aproximadamente un 50 % más de datos de entrenamiento) y Beta3 para SDXL (15 estilos, reconstruido desde cero).

El repositorio ocupa 40,5 GB e incluye pesos en `safetensors` (fp16) y cuantizaciones GGUF generadas con `stable-diffusion.cpp`. Es relevante para desarrolladores e investigadores que necesitan un único punto de descarga para experimentar con mezcla controlada de estilos en pipelines de generación de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (Stable Diffusion 2.1-768, SD 1.5 y SDXL 1.0) con adaptadores LoRA/LyCORIS |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | GGUF Q8_0, Q5_1, Q5_0, Q4_1 y Q4_0 (solo checkpoints SD 2.1-768); pesos fp16 en `safetensors` |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | openrail++ |
| Formato de pesos | `safetensors` (fp16) y GGUF |

Datos adicionales del repositorio:

| Elemento | Detalle |
|---|---|
| Modelos base | `stabilityai/stable-diffusion-2-1`, `stable-diffusion-v1-5/stable-diffusion-v1-5`, `stabilityai/stable-diffusion-xl-base-1.0` |
| Resolución de entrenamiento (SD 2.1-768) | 768×768, predicción v |
| Tamaño del repo | 40,5 GB |
| Descargas / likes | 0 / 0 |
| Pipeline | `text-to-image` |

## Arquitectura y entrenamiento

Los tres checkpoints principales son ajustes finos en fp16 de Stable Diffusion 2.1-768 con predicción v, entrenados sobre el dataset Zenkai Beta1 (230 estilos) hasta la época 19, aproximadamente 97 000 pasos. Se ofrecen tres variantes: Johnson Diffusion Zenkai Beta1 (modelo base, publicado el 22 de abril de 2023), Zenkai Ultra Hermit (variación de Beta1 con la receta exitosa más antigua de djz, 30 de abril de 2023) y Zenkai Ultra Shift (variación de Beta1 con una receta más reciente).

La innovación técnica declarada es el entrenamiento paralelo de cientos de estilos en un único modelo manteniendo los conceptos separados, de modo que cada estilo responde a su trigger y la mezcla de estilos se controla mediante pesos de atención en el prompt. Los checkpoints responden al trigger aislado (por ejemplo `DarkExecutioner`), mientras que las versiones LoRA se entrenaron con la forma `Trigger style`. Los adaptadores LoRA/LyCORIS se distribuyen para tres bases: SD 2.1-768 (Beta1 y Beta2), SD 1.5 (Beta1) y SDXL 1.0 (Beta3, 15 estilos), con rangos y alfas variables (por ejemplo 256/128 con conv 64/1 para el LyCORIS Beta2 de SD 2.1-768, o 16/8 con conv 8/1 para el LoRA de SDXL). No se documentan datos sobre RLHF, DPO ni número total de imágenes o tokens de entrenamiento.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución 768×768 con los checkpoints SD 2.1-768 (predicción v).
- Estilización controlada mediante palabras de activación: cada uno de los 230 estilos de Beta1, 350 de Beta2 y 15 de Beta3 es direccionable por su trigger.
- Mezcla deliberada de estilos ponderando triggers con pesos de atención en el prompt.
- Uso sin triggers para generación genérica, o anclaje a un estilo concreto mediante su trigger.
- Compatibilidad de los LoRA/LyCORIS de SD 2.1-768 tanto con el modelo base como con los tres checkpoints Zenkai.
- Carga de LyCORIS en builds actuales de Automatic1111 y Forge mediante la sintaxis `<lora:filename:1>` (builds antiguas usaban `<lyco:filename:1>` con la extensión LyCORIS).
- Cuantizaciones GGUF para inferencia con `stable-diffusion.cpp`, con Q8_0 como la más fiel al original y Q4_0 como la más pequeña.
- Ficheros de wildcards y captions incluidos para replicar el prompting y el entrenamiento.
- No se documentan capacidades de visión, audio, tool calling ni agentes (no aplican a un modelo de difusión).

## Casos de uso

- Generación de ilustración con estilo consistente: fijar el trigger de un estilo concreto de Beta1 o Beta2 en el prompt para producir series de imágenes coherentes entre sí, útil en cómics, storyboards o assets de videojuego.
- Mezcla controlada de estilos: combinar dos o más triggers con pesos de atención para obtener estilos híbridos reproducibles, algo que en modelos de difusión convencionales exige ajustar LoRAs separados.
- Prototipado rápido de direcciones artísticas: usar los checkpoints directamente sin triggers para explorar variantes y luego anclar el resultado a un trigger concreto.
- Despliegue en entornos con poca VRAM: emplear las cuantizaciones GGUF Q4_0/Q5_0 (1,74–1,82 GB) con `stable-diffusion.cpp` en máquinas sin GPU de gama alta.
- Integración en pipelines de SD 1.5 o SDXL existentes: cargar los LoRA/LyCORIS correspondientes (`lora/sd15/zenkai/`, `lora/sdxl/ZenkaiXL-v0.2.safetensors`) en Automatic1111 o Forge sin cambiar el modelo base.
- Reentrenamiento o investigación sobre estilos: reutilizar los ficheros de `captions/` y las wildcards para reproducir el dataset o entrenar variantes propias.
- Evaluación comparativa de recetas: los tres checkpoints (Beta1, Ultra Hermit, Ultra Shift) permiten comparar recetas de ajuste fino sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño de fichero, las cuantizaciones GGUF de los checkpoints SD 2.1-768 ocupan entre 1,74 GB (Q4_0) y 2,04 GB (Q8_0); los pesos fp16 en `safetensors` no tienen tamaño desglosado en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; las cuantizaciones GGUF Q4_0/Q5_0 de menos de 2 GB están pensadas para `stable-diffusion.cpp`, lo que sugiere despliegue en equipos modestos, pero no se documentan requisitos concretos.
- Opciones de despliegue: `stable-diffusion.cpp` (para los GGUF), Automatic1111 y Forge (para los LoRA/LyCORIS, con sintaxis `<lora:filename:1>`), y el ecosistema estándar de Stable Diffusion para los `safetensors` fp16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Estilos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Johnson Diffusion Zenkai Collection | SD 2.1-768, SD 1.5, SDXL 1.0 | 230 (Beta1), 350 (Beta2), 15 (Beta3) | safetensors fp16, GGUF, LoRA/LyCORIS | openrail++ | Hugging Face (repo `mushroomfleet/Johnson-Diffusion-Zenkai-Collection`) |
| Stable Diffusion 2.1 base | SD 2.1 | No aplica (modelo genérico) | safetensors | CreativeML OpenRAIL++-M | Hugging Face (`stabilityai/stable-diffusion-2-1`) |
| Stable Diffusion XL 1.0 base | SDXL 1.0 | No aplica (modelo genérico) | safetensors | CreativeML OpenRAIL++-M | Hugging Face (`stabilityai/stable-diffusion-xl-base-1.0`) |
| LoRA de estilo individual | SD 1.5 / SD 2.1 / SDXL | 1 por adaptador | safetensors | Variable según autor | Hugging Face / Civitai |

La comparativa con otros paquetes multi-estilo concretos no está disponible en la información proporcionada. Frente a los modelos base, la diferencia principal es la dirección de estilo por trigger y la mezcla ponderada; frente a LoRAs individuales, la ventaja es la consolidación en un único modelo con cientos de estilos entrenados de forma paralela.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Stable Diffusion 2.1, SD 1.5 y SDXL, hereda los sesgos de sus datasets de entrenamiento, pero no se detallan.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero sí existe riesgo de artefactos y de deriva de estilo al combinar triggers con pesos altos.
- Limitaciones de contexto o idioma: los ejemplos y triggers están en inglés; no se documenta soporte multilingüe de prompts.
- Restricciones de licencia: openrail++, que impone restricciones de uso (incluidas cláusulas de uso aceptable) y obligaciones de atribución; conviene revisar los términos antes de uso comercial.
- Los checkpoints están entrenados a 768×768 con predicción v; no se documenta comportamiento fuera de esa resolución.
- Los LoRA/LyCORIS de SD 2.1-768 están entrenados sobre Beta1 y Beta2; el LoRA de SDXL solo cubre 15 estilos (Beta3), muy por debajo de los 230/350 de las versiones SD 2.1.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- El alcance del recuento de parámetros del repo no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Los ficheros de `captions/` son solo texto, sin imágenes; no permiten reconstruir el dataset completo por sí solos.
- Los resultados de la búsqueda web no aportan información relevante sobre el modelo (el único resultado es una tienda de merchandising de Mercedes-Benz, sin relación).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- Guía de prompting y mezcla de estilos: `ZENKAI-GUIDE.md` dentro del repositorio
- Modelo base SD 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Modelo base SDXL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web proporcionada.
