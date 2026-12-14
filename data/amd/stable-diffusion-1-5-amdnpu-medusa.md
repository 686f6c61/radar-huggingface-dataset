# amd/stable-diffusion-1.5-amdnpu-medusa

## Resumen

`amd/stable-diffusion-1.5-amdnpu-medusa` es una conversión del modelo de difusión texto-a-imagen Stable Diffusion 1.5, publicada por AMD y optimizada para ejecutarse en las NPU (unidades de procesamiento neuronal) de los procesadores AMD Ryzen AI. El modelo base es el conocido Stable Diffusion 1.5, desarrollado originalmente por Runway ML en colaboración con Stability AI, y esta versión concreta aplica cuantización y exportación a formato ONNX para aprovechar la aceleración por hardware de las NPU integradas en las plataformas AMD.

La relevancia de esta ficha radica en que ejemplifica la tendencia de llevar modelos generativos de imagen a hardware de consumo con aceleradores dedicados de bajo consumo energético, en lugar de depender exclusivamente de GPUs discretas. El sufijo "medusa" hace referencia a la técnica de decodificación especulativa Medusa, aunque en el contexto de un modelo de difusión texto-a-imagen la información disponible no detalla su aplicación concreta.

Se trata de un repositorio con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face, con un tamaño de 13,9 GB, lo que sugiere pesos en precisión completa o cuantización moderada junto con los artefactos ONNX necesarios para el despliegue en NPU. No se han publicado resultados de benchmarks ni detalles de entrenamiento adicionales en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + text encoder CLIP), exportada a ONNX |
| Parametros totales | no disponible (el modelo base SD 1.5 ronda los 860 M en la UNet, pero no se confirma en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el text encoder CLIP acepta hasta 77 tokens) |
| Tipos de cuantizacion | Cuantizacion para Ryzen AI NPU (niveles exactos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | ONNX (con artefactos de cuantizacion para NPU) |

## Arquitectura y entrenamiento

El modelo base Stable Diffusion 1.5 es una arquitectura de difusion latente que combina una UNet para el proceso de eliminacion de ruido, un autoencoder variacional (VAE) para comprimir y reconstruir imagenes en el espacio latente, y un text encoder basado en CLIP (ViT-L/14) que condiciona la generacion sobre el prompt de texto. Esta version de AMD mantiene esa arquitectura pero la exporta a ONNX y la cuantiza para su ejecucion en la NPU de Ryzen AI, lo que implica una conversion del grafo computacional y una calibracion de cuantizacion para mantener la calidad visual con precision reducida.

No se dispone de informacion sobre el proceso de entrenamiento original mas alla de lo publico de SD 1.5 (entrenado sobre el dataset LAION-5B con filtrado, con etapas de ajuste fino y tecnicas de guidance). Tampoco se detalla en la informacion proporcionada como se aplica la decodificacion Medusa ni que innovaciones adicionales incorpora la conversion de AMD. Los papers referenciados en los tags (arXiv:2112.10752 para latent diffusion, arXiv:2103.00020 para CLIP y arXiv:2205.11487 para eDiff-I) corresponden a los trabajos fundacionales del modelo base.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) en ingles.
- Condicionamiento por prompt con el text encoder CLIP, incluyendo soporte de negative prompts segun el pipeline estandar de difusion.
- Ejecucion acelerada en NPU de AMD Ryzen AI mediante ONNX Runtime y cuantizacion especifica.
- Compatibilidad con el ecosistema diffusers y stable-diffusion-diffusers segun los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio.
- Capacidad multilingue limitada al ingles, segun el campo de idiomas del repositorio.

## Casos de uso

- Generacion de imagenes en portatiles y equipos de sobremesa con Ryzen AI: el modelo se ejecuta en la NPU integrada, lo que permite crear ilustraciones y conceptos visuales sin GPU discreta y con menor consumo energetico.
- Prototipado rapido de assets para videojuegos y aplicaciones: artistas tecnicos pueden generar variaciones de personajes, entornos o iconos en local, integrando el modelo en herramientas internas mediante ONNX Runtime.
- Generacion de imagenes en entornos con restricciones de privacidad: al ejecutarse en local sobre la NPU, los prompts y las imagenes no salen del equipo, lo que resulta adecuado para material sensible o confidencial.
- Automatizacion de contenido editorial: generacion de imagenes de apoyo para blogs, documentacion o presentaciones dentro de pipelines que ya dispongan de hardware Ryzen AI, reduciendo la dependencia de servicios en la nube.
- Educacion e investigacion en eficiencia de modelos: sirve como caso de estudio de cuantizacion y despliegue de modelos de difusion en aceleradores de bajo consumo, util para comparar calidad frente a ejecuciones en GPU.
- Pruebas de integracion en aplicaciones de escritorio: desarrolladores que distribuyan software para plataformas AMD pueden empaquetar el modelo ONNX y ofrecer generacion de imagenes offline como funcionalidad nativa.
- Demos y talleres sobre IA generativa en hardware de consumo: permite mostrar difusion latente en un portatil sin GPU dedicada, con latencias dependientes del modelo de Ryzen AI concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de AMD Ryzen AI (procesadores de las generaciones recientes con unidad neuronal integrada); no se especifica la generacion minima compatible.
- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en la NPU y en memoria del sistema. El repositorio ocupa 13,9 GB, por lo que se recomienda al menos 16 GB de RAM para manejar los artefactos ONNX y los pesos cuantizados.
- GPU recomendadas: no disponibles para esta conversion; el modelo esta pensado para NPU, aunque los artefactos ONNX podrian ejecutarse en CPU o GPU mediante ONNX Runtime, sin garantias de rendimiento.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime con el proveedor de ejecucion de Ryzen AI; el pipeline text-to-image de diffusers figura entre los tags, pero la ruta de despliegue recomendada es la NPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| amd/stable-diffusion-1.5-amdnpu-medusa | no disponible (base SD 1.5) | 512x512 tipico en SD 1.5 | creativeml-openrail-m | Gated en Hugging Face | Optimizado para NPU Ryzen AI |
| Stable Diffusion 1.5 (original) | ~860 M (UNet) | 512x512 | creativeml-openrail-m | Publico | Referencia de calidad y ecosistema |
| Stable Diffusion XL | ~2,6 B (UNet) | 1024x1024 | creativeml-openrail-m | Publico | Mayor calidad, mas recursos |
| SDXL Turbo / LCM | segun variante | 512-1024 | variable | Publico | Enfoque en generacion rapida |

La comparacion directa de rendimiento no es posible con los datos disponibles; la diferencia principal de esta version de AMD es el soporte de NPU y la cuantizacion, no una mejora en calidad de generacion.

## Limitaciones y advertencias

- Modelo limitado al idioma ingles; los prompts en otros idiomas pueden degradar la calidad.
- Riesgo de sesgos y estereotipos heredados de los datos de entrenamiento del modelo base (LAION-5B), incluyendo sesgos de genero, raza y cultura.
- Posibilidad de generar contenido inapropiado o no seguro si no se aplican filtros de seguridad externos.
- La cuantizacion para NPU puede introducir perdida de calidad visual respecto al modelo original en precision completa; no se documenta el grado de degradacion.
- Licencia CreativeML OpenRAIL-M: permite uso comercial pero impone restricciones de uso responsable y prohibiciones sobre determinados fines; es necesario revisar los terminos completos antes de desplegar en produccion.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en CI/CD.
- Dependencia de hardware AMD Ryzen AI: el rendimiento fuera de esa plataforma no esta garantizado.
- No se documentan resultados de benchmarks ni latencias, por lo que la evaluacion de rendimiento debe hacerse de forma empirica.
- El termino "medusa" sugiere decodificacion especulativa, pero su aplicacion en un modelo de difusion no esta explicada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/amd/stable-diffusion-1.5-amdnpu-medusa
- Paper de difusion latente (referenciado en tags): https://arxiv.org/abs/2112.10752
- Paper de CLIP (referenciado en tags): https://arxiv.org/abs/2103.00020
- Paper de eDiff-I (referenciado en tags): https://arxiv.org/abs/2205.11487
- Documentacion de AMD Ryzen AI: no disponible en la informacion proporcionada
- Repositorio de diffusers: no disponible en la informacion proporcionada
