# bonsaiai/flux-3-image-klein

## Resumen

bonsaiai/flux-3-image-klein es una adaptación del modelo de generación de imágenes black-forest-labs/flux-3-image-klein, publicada por el usuario bonsaiai bajo el identificador de librería propia "bonsaiai" y con el pipeline text-to-image de Hugging Face. El repositorio se presenta como una conversión o cuantización del modelo base de Black Forest Labs orientada a su ejecución en aceleradores no convencionales: los tags incluyen coreai, npu, amd-xdna2, ryzen-ai y apple-neural-engine, además de diffusers y safetensors, lo que sugiere un empaquetado para NPUs y silicio de AMD y Apple más que para GPU CUDA convencionales.

El modelo resuelve la necesidad de desplegar generación de imágenes de la familia FLUX 3 en hardware de borde o en plataformas con NPU integrada, donde las herramientas habituales de difusión no tienen soporte directo. El repositorio ocupa 23,3 GB, un tamaño coherente con pesos en safetensors de un modelo de difusión de gran formato, aunque la información disponible no detalla el número exacto de parámetros ni la longitud de contexto (los modelos de imagen no manejan contexto de texto en el sentido de los LLM).

La relevancia de esta ficha es doble: por un lado, documenta una variante de FLUX 3 "klein" (la gama ligera de Black Forest Labs) y, por otro, advierte de sus restricciones prácticas, ya que el acceso está restringido (gated), la licencia es flux-kommunity y el autor no ha publicado benchmarks ni especificaciones técnicas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión text-to-image de la familia FLUX 3; detalles no publicados en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no aplica contexto de texto de LLM) |
| Tipos de cuantización | no disponible (el tag "base_model:quantized" sugiere que es una conversión/cuantización del modelo base, sin especificar el esquema) |
| Idiomas soportados | no disponible |
| Licencia | flux-kommunity (licencia comunitaria de FLUX) |
| Formato de pesos | safetensors (tag), empaquetado para diffusers y para runtime propio "bonsaiai" |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base flux-3-image-klein más allá de su pertenencia a la familia FLUX 3 de Black Forest Labs y de su pipeline text-to-image. No se han publicado en esta ficha datos sobre número de parámetros, composición del dataset de entrenamiento, número de tokens de imagen, ni sobre si hubo etapas de ajuste fino con preferencias humanas (RLHF/DPO). Tampoco se especifica qué innovaciones técnicas (por ejemplo, mecanismos de atención o destilación) incorpora la variante "klein".

Lo que sí se deduce de los metadatos es el propósito de la conversión: los tags coreai, npu, amd-xdna2, ryzen-ai y apple-neural-engine apuntan a un empaquetado para ejecutar inferencia en NPUs y en plataformas AMD XDNA2 (Ryzen AI) y Apple Neural Engine, probablemente mediante el runtime "bonsaiai" y con compatibilidad diffusers. El tag "base_model:quantized" indica que los pesos publicados son una versión cuantizada del modelo original, aunque no se indica el número de bits ni el método de cuantización empleado.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), según el pipeline declarado en Hugging Face.
- Ejecución orientada a NPUs y aceleradores de borde: AMD XDNA2 (Ryzen AI) y Apple Neural Engine, además de compatibilidad con diffusers.
- Empaquetado en safetensors para su uso con el runtime propio "bonsaiai".
- No se documentan capacidades de edición de imagen, inpainting, controlnet, tool calling, agentes ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas de los prompts).

## Casos de uso

- Generación de imágenes en portátiles con Ryzen AI: la conversión a XDNA2 permite ejecutar el modelo en la NPU integrada de portátiles AMD, liberando la GPU y reduciendo el consumo energético en tareas de creación de ilustraciones.
- Prototipado en Mac con Apple Neural Engine: el empaquetado para apple-neural-engine facilita generar imágenes en equipos Apple Silicon sin depender de CUDA, útil para diseñadores que trabajan en macOS.
- Generación de imágenes en dispositivos de borde sin GPU dedicada: al estar orientado a NPU, encaja en entornos donde no hay una GPU NVIDIA disponible y se busca inferencia local.
- Creación de contenido para blogs y documentación técnica: el pipeline text-to-image permite generar ilustraciones de apoyo a partir de descripciones textuales dentro de un flujo de publicación.
- Evaluación comparativa de runtimes de difusión: sirve para medir el rendimiento de la pila "bonsaiai" frente a diffusers estándar en el mismo hardware.
- Investigación sobre cuantización de modelos de difusión: al ser una variante cuantizada del base, permite estudiar la pérdida de calidad frente al modelo original en distintas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 23,3 GB en safetensors; se requiere al menos ese espacio de almacenamiento y una cantidad de memoria comparable para cargar los pesos, aunque la información disponible no desglosa el consumo por etapa.
- GPU recomendadas: no disponibles; el modelo está orientado a NPU (AMD XDNA2, Apple Neural Engine) más que a GPU CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: runtime "bonsaiai" y diffusers; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bonsaiai/flux-3-image-klein | no disponible | no aplica | flux-kommunity | gated en Hugging Face |
| black-forest-labs/flux-3-image-klein (base) | no disponible | no aplica | flux-kommunity | según condiciones del autor original |
| Otras variantes FLUX de la comunidad | no disponible | no aplica | variable | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia flux-kommunity: impone restricciones específicas al uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- Ausencia de benchmarks: no hay métricas publicadas que permitan estimar la calidad de la cuantización frente al modelo base.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión, agravado por la cuantización.
- Idiomas de los prompts no documentados; el rendimiento multilingüe es incierto.
- Dependencia del runtime "bonsaiai": la integración con herramientas estándar (diffusers) no está verificada y puede requerir adaptaciones.
- Sesgos: no documentados en la información disponible; los modelos de difusión suelen heredar sesgos de sus datos de entrenamiento.
- Fecha de creación futura (2026-12-08) en los metadatos, lo que conviene verificar antes de confiar en la ficha como referencia estable.

## Enlaces

- Hugging Face: https://huggingface.co/bonsaiai/flux-3-image-klein
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
