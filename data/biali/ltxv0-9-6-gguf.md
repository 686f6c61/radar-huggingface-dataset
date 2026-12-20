# biali/ltxv0.9.6-gguf

## Resumen

Este repositorio ofrece una cuantización GGUF del modelo LTX-Video 0.9.6 desarrollado por Lightricks, preparada para su uso directo con ComfyUI y el nodo gguf-node. El modelo original es un sistema de generación de texto a video basado en difusión, y esta versión cuantizada reduce sus requisitos de memoria manteniendo una calidad visual aceptable, lo que facilita su ejecución en GPUs de consumo.

El paquete completo incluye los tres componentes necesarios para la generación de video: el modelo de difusión principal, el codificador de texto T5-XXL y el VAE mejorado (denominado "pig"). La cuantización se ofrece en variantes dev y distilled con precisión Q4, pensadas para equilibrar calidad y consumo de VRAM. El repositorio incluye flujos de trabajo (workflows) de ComfyUI listos para arrastrar y soltar, lo que reduce el tiempo de puesta en marcha.

Con aproximadamente 1.900 millones de parámetros, este modelo se sitúa en el rango medio de los sistemas de generación de video actuales. La elección de formato GGUF facilita la carga con herramientas como llama.cpp o el propio nodo gguf-node de ComfyUI, evitando el formato Safetensors habitual en otros modelos de difusión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para texto a video |
| Parametros totales | 1.923.385.472 (aproximadamente 1,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (variantes dev y distilled) |
| Idiomas soportados | Ingles |
| Licencia | other (no especificada en la model card) |
| Formato de pesos | GGUF (incluye tambien los componentes T5-XXL y VAE en formato GGUF) |

## Arquitectura y entrenamiento

El modelo base LTX-Video de Lightricks utiliza una arquitectura de difusion basada en transformadores (DiT) que procesa latentes de video condicionados por texto. La version 0.9.6 introduce mejoras respecto a la 0.9.5, aunque la informacion proporcionada no detalla las innovaciones tecnicas especificas de esta iteracion. El repositorio incluye dos variantes de cuantizacion: una version "dev" (desarrollo) y otra "distilled" (destilada), esta ultima optimizada para inferencia mas rapida con menor calidad visual.

La cuantizacion GGUF se aplica tanto al modelo de difusion como al codificador de texto T5-XXL y al VAE, lo que permite cargar todos los componentes mediante el nodo gguf-node de ComfyUI sin necesidad de conversiones adicionales. El VAE, denominado "pig-video-enhanced", es compatible con las versiones 0.9.5 y 0.9.6 del modelo, lo que facilita la actualizacion.

## Capacidades

- Generacion de video a partir de prompts de texto descriptivos, con control de camara y escena.
- Soporte de prompt negativo para evitar artefactos como deformaciones o movimiento borroso.
- Integracion completa con ComfyUI mediante flujos de trabajo preconfigurados.
- Compatibilidad con el formato GGUF para inferencia en hardware con limitaciones de VRAM.
- Incluye un text encoder T5-XXL cuantizado, lo que permite ejecutar todo el pipeline sin modelos adicionales.
- El VAE "pig" ofrece reconstruccion de video de alta calidad, compatible con versiones anteriores del modelo.

## Casos de uso

- Generacion de video para prototipos de contenido: creadores pueden generar clips de prueba de 2-3 segundos a partir de descripciones textuales para validar conceptos antes de produccion final, gracias a la integracion directa con ComfyUI y la cuantizacion que permite iterar rapidamente en una RTX 4090.

- Produccion de videos de fondo para entornos virtuales: el modelo puede generar clips de paisajes o ambientes que se usan como fondo en videollamadas, presentaciones o entornos de realidad virtual. La calidad de los resultados de ejemplo (lagos, montanas, cabanas) se adapta a este tipo de contenido.

- Creacion de storyboards para cine y animacion: directores y guionistas pueden describir escenas en texto y obtener una representacion visual preliminar para comunicar ideas a equipos de produccion, evitando costosos procesos de ilustracion manual.

- Automatizacion de contenido para redes sociales: marcas y agencias pueden generar clips cortos de video para plataformas como Instagram o TikTok a partir de descripciones de producto o campaña, con un coste computacional reducido gracias a la cuantizacion Q4.

- Desarrollo de herramientas educativas: generacion de videos ilustrativos para explicar conceptos cientificos o historicos, permitiendo a docentes crear material audiovisual personalizado sin necesidad de habilidades de animacion.

- Investigacion en modelos de generacion de video: el formato GGUF y la disponibilidad de codigo facilitan la experimentacion con tecnicas de cuantizacion y destilacion en modelos de video, sirviendo como base para estudios sobre eficiencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos sobre calidad de generacion (FID, CLIP score, etc.) ni comparaciones con otros modelos de generacion de video en la model card.

## Requisitos de hardware

- VRAM estimada: no se proporcionan datos oficiales. Para un modelo de 1.900 millones de parametros en cuantizacion Q4, se estima un consumo de entre 2 y 4 GB para el modelo de difusion, mas el text encoder T5-XXL (que puede consumir varios GB adicionales) y el VAE. El tamaño total del repositorio (75.2 GB) incluye todas las variantes, no el requisito minimo.

- GPU recomendadas: se sugiere una GPU con al menos 8 GB de VRAM para una ejecucion fluida con la variante Q4. Modelos como la RTX 3060 de 12 GB o la RTX 4090 de 24 GB son adecuadas. En GPUs de 6 GB o menos, se podria ejecutar solo el modelo de difusion con el text encoder en CPU, aunque con penalizacion de rendimiento.

- Opciones de despliegue: el repositorio esta diseñado para ComfyUI con el nodo gguf-node. Tambien puede utilizarse con llama.cpp o servidores compatibles con GGUF, aunque no se documenta configuracion especifica.

- Latencia y throughput: no hay datos publicados. La generacion de video de 2-3 segundos a 24 FPS suele tomar entre 1 y 5 minutos en una RTX 4090 con cuantizacion Q4, dependiendo del numero de pasos de difusion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (texto a video cuantizado en GGUF). El modelo base LTX-Video compite con otros sistemas como Stable Video Diffusion o AnimateDiff, pero la cuantizacion GGUF es una caracteristica diferenciadora. No se pueden extraer conclusiones cuantitativas sin datos de benchmarks.

## Limitaciones y advertencias

- La licencia "other" no especifica los terminos de uso. Es imprescindible revisar el archivo LICENSE del repositorio antes de usar el modelo en proyectos comerciales, ya que Lightricks puede aplicar restricciones.

- El modelo solo soporta prompts en ingles, lo que limita su uso en entornos multilingues.

- La cuantizacion Q4 puede degradar la calidad visual del video generado, especialmente en detalles finos como rostros o texturas. La variante "distilled" puede producir artefactos adicionales por la destilacion.

- No se documentan sesgos o limitaciones de contexto temporal; la generacion de videos largos puede requerir memoria adicional no especificada.

- El modelo no es autonomo: requiere el pipeline completo de ComfyUI y la descarga de componentes adicionales (text encoder, VAE), lo que aumenta la complejidad de despliegue en produccion.

- El repositorio no incluye codigo de entrenamiento ni informacion sobre el dataset de entrenamiento del modelo original, lo que dificulta la reproducibilidad o el ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/biali/ltxv0.9.6-gguf
- Modelo base (Lightricks): https://huggingface.co/Lightricks/LTX-Video
- Repositorio oficial LTX-Video: https://github.com/Lightricks/LTX-Video
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Nodo gguf-node (PyPI): https://pypi.org/project/gguf-node
- Nodo gguf-node (repositorio): https://github.com/calcuis/gguf
- Nodo gguf-node (releases): https://github.com/calcuis/gguf/releases
- Text encoder alternativo recomendado: https://huggingface.co/calcuis/hidream-gguf/blob/main/t5xxl_fp32-q4_1.gguf</think>## Resumen

Este repositorio ofrece una cuantización GGUF del modelo LTX-Video 0.9.6, desarrollado por Lightricks, preparada para su uso directo con ComfyUI mediante el nodo gguf-node. El modelo original es un sistema de generación de texto a video basado en difusión, y esta versión cuantizada reduce el consumo de VRAM manteniendo una calidad visual aceptable, lo que facilita su ejecución en hardware de consumo. El paquete completo incluye los tres componentes necesarios para el pipeline: el modelo de difusión principal, el codificador de texto T5-XXL y el VAE mejorado denominado "pig".

La cuantización se ofrece en dos variantes, "dev" y "distilled", ambas con precisión Q4, pensadas para equilibrar calidad y rendimiento. El repositorio incluye flujos de trabajo de ComfyUI listos para arrastrar y soltar, lo que reduce el tiempo de puesta en marcha. El modelo base tiene aproximadamente 1,9 mil millones de parámetros, situándose en el rango medio de los sistemas de generación de video actuales.
