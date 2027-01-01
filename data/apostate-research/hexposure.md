# Apostate-Research/hexposure

## Resumen

Hexposure es un catálogo de modelos de generación de imagen y vídeo pensados para ejecutarse en el NPU Hexagon de teléfonos Android con procesador Snapdragon, publicado por el usuario Apostate-Research el 1 de enero de 2027. No es un modelo de pesos: el repositorio contiene un `catalogue.json` que apunta a los ficheros originales de terceros (LTX-2.5 distilled, FLUX.2 Klein 4B, Z-Image Turbo, FLUX.3 Image Klein) junto a su versión, tamaño y hash SHA-256, más una serie de muestras generadas y los ajustes de inferencia recomendados.

El proyecto se asocia a Hexposure, una aplicación Android abierta que genera imágenes y vídeos localmente usando el procesador de IA del teléfono, apoyada en `stable-diffusion.cpp` como motor de inferencia. Su relevancia radica en que recopila en un único punto qué modelos de difusión pueden caber en un dispositivo móvil y en qué cuantizaciones (Q4_0, Q8_0, MXFP4 en GGUF; F8_E4M3, ConvRot W8A8 y W4A4 en safetensors).

Conviene advertir de que el propio autor indica que las muestras se generaron en el procesador de un servidor con los mismos ficheros que recibe el móvil y que "no se ha medido nada en un teléfono todavía": los tiempos de la lista son estimaciones o provienen de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un catálogo de modelos de difusión de terceros, no un modelo único) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_0`, `Q8_0` y `MXFP4`; safetensors `F8_E4M3`, `ConvRot W8A8` y `ConvRot W4A4` (los tipos K de GGUF requieren conversión previa) |
| Idiomas soportados | no disponible (interfaz de prompts basada en texto, sin lista de idiomas publicada) |
| Licencia | GPL-3.0 (la del repositorio); cada modelo mantiene su propia licencia, indicada en la lista |
| Formato de pesos | no disponible en el repo (tamaño 0,0 GB, sin pesos); el catálogo apunta a GGUF y safetensors de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos. Actúa como índice: `catalogue.json` referencia los ficheros originales de cada modelo en su fuente de origen, con versión, tamaño y SHA-256, y la model card enumera los modelos soportados por su motor: LTX-2.5 distilled (texto a vídeo e imagen a vídeo), FLUX.2 Klein 4B (texto a imagen y edición), Z-Image Turbo y FLUX.3 Image Klein. No se documentan detalles de arquitectura, dataset de entrenamiento, número de tokens ni etapas de RLHF/DPO de ninguno de ellos.

La innovación técnica que describe el repositorio está en la ruta de ejecución, no en el entrenamiento: cuantizaciones que el NPU Hexagon puede leer directamente, ajustes de pasos y un par de pasadas con reescalado ×2 para LTX-2.5. En concreto se indica: LTX-2.5 distilled con muestreador Euler, sin guidance y una secuencia de sigmas de `1.0, 0.99375, 0.9875, 0.98125, 0.975, 0.909375, 0.725, 0.421875, 0.0`; y una segunda pasada tras el ampliador ×2 con `0.85, 0.725, 0.421875, 0.0`. Las muestras publicadas incluyen vídeo 384 × 256 en 8 pasos seguido de 768 × 512 en 3 pasos con sonido, y 512 × 320 en 8 pasos con sonido.

## Capacidades

- Generación de texto a imagen (text-to-image) con FLUX.2 Klein 4B 4-bit en 4 pasos, Z-Image Turbo 4-bit en 8 pasos y FLUX.3 Image Klein 4-bit en 4 pasos.
- Generación de texto a vídeo con LTX-2.5 distilled 8-bit, incluyendo audio.
- Generación de imagen a vídeo a partir de una imagen inicial (muestra `ltx25-from-picture.mp4`).
- Edición de imagen guiada por instrucción ("make it winter" como ejemplo en la muestra `flux2-klein-edit.png`).
- Ejecución en el NPU Hexagon de procesadores Snapdragon mediante `stable-diffusion.cpp`.
- Ampliación ×2 en dos pasadas con el escalador incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodales de entrada de lenguaje natural.

## Casos de uso

- Generación de imágenes en el propio dispositivo Android sin red: la aplicación invoca el catálogo y ejecuta un modelo de 4 a 8 bits en el NPU, evitando subir datos privados a servidores externos.
- Edición rápida de fotos por instrucción: FLUX.2 Klein 4B 4-bit permite aplicar un cambio guiado por texto (por ejemplo, "make it winter") en 4 pasos sobre una imagen existente, útil para acciones ligeras sin conexión.
- Creación de clips de vídeo cortos con audio: LTX-2.5 distilled en 8 pasos produce vídeos de baja resolución (384 × 256 o 512 × 320) con sonido, adecuados para borradores rápidos o pruebas de concepto en móvil.
- Imagen a vídeo para animar una foto: parte de una imagen inicial y genera un clip, lo que sirve para animar contenido de redes sociales sin herramientas de escritorio.
- Prototipado de un pipeline móvil de ahorro de memoria: el catálogo fija versiones, tamaños y SHA-256, de modo que un desarrollador puede verificar reproducibilidad y comparar cuantizaciones (Q4_0 frente a MXFP4 frente a F8_E4M3) sin descargar a ciegas.
- Investigación sobre cuantización de difusión en NPU: la lista de formatos aceptados por el procesador (incluidas variantes ConvRot W8A8/W4A4) sirve como referencia de qué precisión soporta el hardware en lugar de emularla.
- Ampliación de imagen en dos pasadas: el flujo de 8 pasos a baja resolución más 3 pasos tras el ampliador ×2 permite obtener un 768 × 512 sin generar todo a resolución final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco hay mediciones de latencia o throughput en teléfono: el autor indica que los tiempos del catálogo son estimaciones o proceden de terceros, y que todas las muestras se generaron en el procesador de un servidor.

## Requisitos de hardware

- Objetivo: teléfonos Android con Snapdragon cuyo NPU Hexagon pueda leer las cuantizaciones indicadas (Q4_0, Q8_0, MXFP4 en GGUF; F8_E4M3, ConvRot W8A8 y ConvRot W4A4 en safetensors). Modelo y generación de SoC concretos: no disponible.
- VRAM y memoria: no disponible. El catálogo no publica huella de memoria por modelo y el tamaño del repo es 0,0 GB porque no contiene pesos.
- GPU de escritorio: no disponible. Las muestras se reprodujeron en CPU de servidor, pero no se especifica el modelo de procesador ni el tiempo de ejecución.
- Despliegue: aplicación Android Hexposure y motor `stable-diffusion.cpp`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (fuera de alcance para NPU móvil).
- Latencia y throughput: no disponible; los pasos por muestra son 4 (FLUX.2/FLUX.3 Klein 4-bit), 8 (Z-Image Turbo, LTX-2.5 8-bit), 8 + 3 (LTX-2.5 en dos pasadas).

## Comparativa con modelos similares

| Aspecto | Hexposure (catálogo) | Colecciones de modelos GGUF locales (p. ej. indexados para llama.cpp) | Repositorio de pesos individual (p. ej. una model card de difusión) |
|---|---|---|---|
| Parámetros | no aplica (índice) | no aplica (índice) | Según el modelo |
| Contexto | no disponible | no aplica | no aplica |
| Rendimiento medido | Sin mediciones en dispositivo | Habitualmente con cifras de comunidad | Sí, benchmarks del autor |
| Licencia | GPL-3.0 para el repo; licencias de terceros en la lista | Variable | La del modelo |
| Disponibilidad | Catálogo JSON con URLs, versión y SHA-256; sin pesos | Variable | Pesos descargables |

No hay en la información disponible un proyecto comparable específicamente centrado en NPU Hexagon, por lo que la comparación con alternativas reales de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier afirmación sobre calidad, tamaños o rendimiento de los modelos debe verificarse en su fuente original.
- Nada se ha medido en un teléfono; las estimaciones de tiempo no son fiables para predecir experiencia de usuario.
- Sesgos conocidos: no disponibles. No hay información sobre composición de datos ni evaluación de sesgos de los modelos referenciados.
- Riesgo de alucinación: los modelos de generación de imagen y vídeo pueden producir texto ilegible o elementos incoherentes; la propia model card señala "una segunda palabra suelta en el cartel" en la muestra de FLUX.3 Image Klein 4-bit.
- Idiomas soportados: no disponibles; no se publica cobertura lingüística de los prompts.
- Licencias: el repo es GPL-3.0, pero cada modelo referenciado mantiene su licencia propia, que debe comprobarse antes de uso comercial. No se detallan restricciones concretas en la información disponible.
- Los tipos K de GGUF requieren conversión previa antes de poder ejecutarse en el NPU.
- La resolución de vídeo documentada es baja (384 × 256 y 512 × 320) y la de la segunda pasada con ampliación, 768 × 512; no hay datos de calidad subjetiva más allá de las muestras.
- Fecha y alcance: el proyecto está fechado el 1 de enero de 2027 y tiene 0 descargas y 0 likes, sin historial de mantenimiento publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Apostate-Research/hexposure
- Aplicación Hexposure (GitHub): https://github.com/amiriteorg/hexposure
- Documentación de hallazgos: https://github.com/amiriteorg/hexposure/blob/main/docs/findings.md
- Motor de inferencia `stable-diffusion.cpp`: no se proporciona enlace en la información disponible.
- Papers, demos y blogs adicionales: no disponibles.
