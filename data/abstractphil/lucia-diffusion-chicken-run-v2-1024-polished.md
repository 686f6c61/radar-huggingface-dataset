# AbstractPhil/lucia-diffusion-chicken-run-v2-1024-polished

## Resumen

Lucia Diffusion Chicken Run v2 1024 Polished es un modelo de generación de imagen a partir de texto (text-to-image) publicado por el usuario AbstractPhil en Hugging Face. Se distribuye con la librería `transformers` y pesos en formato `safetensors`, y su arquitectura declarada en las etiquetas del repositorio es `unified_flow_dit`: un Diffusion Transformer (DiT) con formulación de rectified flow. El modelo está pensado para síntesis de imágenes de 1024 píxeles y se apoya en un VAE denominado `flux2-vae` según las etiquetas del autor.

El repositorio es un fine-tune del modelo base `AbstractPhil/qwen3.5-2b-think-symbolic-image`, un modelo de 2.000 millones de parámetros de tipo Qwen 3.5 con modo de razonamiento simbólico. Las etiquetas indican innovaciones declaradas por el autor como `rotary-find`, `hybrid-chordal`, `zero-born-specialist`, `kl-abstention` y `phema`, junto con un gran conjunto de datasets de entrenamiento de dominio público y sintéticos (PD12M, PxHere CC0, Objaverse CC0, SceneDoc traducidos, datos de anatomía de manos, retratos, anime, etc.).

Su relevancia es limitada en el momento de redacción: el repositorio registra 0 descargas y 0 "likes", fue creado el 25 de diciembre de 2026 y requiere `custom_code`, lo que implica que la arquitectura no es estándar en `transformers` y obliga a confiar en el código remoto del autor. No hay model card descriptiva, benchmarks ni información de licencia explícita más allá de la etiqueta `apache-2.0` que aparece en los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con rectified flow, etiquetada como `unified_flow_dit`; base Qwen 3.5 de 2B con modo think simbólico |
| Parametros totales | No disponible (el modelo base declarado tiene 2B; el total del pipeline DiT no se especifica) |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se listan variantes GGUF, FP8 ni INT) |
| Idiomas soportados | No disponibles (prompts de texto; los datasets incluyen SceneDoc traducido y datos en varios idiomas, pero no se declara cobertura) |
| Licencia | Etiqueta `apache-2.0` en los tags del repositorio; el campo de licencia de la model card figura como no disponible |
| Formato de pesos | `safetensors` (librería `transformers`, requiere `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura declarada es un DiT (`unified_flow_dit`) entrenado con rectified flow, una formulación que aproxima la trayectoria entre ruido y datos con trayectorias más rectas que el DDPM clásico, lo que en la práctica permite muestrear con menos pasos de integración. El pipeline asociado es `text-to-image` y el VAE referenciado en las etiquetas es `flux2-vae`, con resolución objetivo de 1024 píxeles. El autor etiqueta el modelo como `zero-born-specialist`, `rotary-find`, `hybrid-chordal`, `kl-abstention` y `phema`, términos propios sin definición pública en la información disponible, por lo que no es posible describir su funcionamiento interno con rigor.

El modelo se presenta como fine-tune de `AbstractPhil/qwen3.5-2b-think-symbolic-image`, lo que sugiere que el codificador de texto o el componente condicionante deriva de un Qwen 3.5 de 2B con razonamiento simbólico. El conjunto de datos de entrenamiento, según las etiquetas, es amplio y mayoritariamente de dominio público o sintético: PD12M (alta resolución, iNaturalist CC0, Wikimedia moderna), PxHere CC0, Objaverse CC0, megalitos CC0, arte de museo CC0, además de datos sintéticos generados con Qwen (personajes, moda, escenas) y datasets de ajuste fino específicos (manos y anatomía, retratos diversos, anime, bodegones, line-art). No se indica el número de tokens ni de imágenes vistas, ni si hubo etapas de RLHF o DPO; en un modelo de difusión esos términos no aplican de forma directa y no se documenta ningún ajuste por preferencias.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) a 1024 píxeles.
- Muestreo con rectified flow, potencialmente con menos pasos que difusión estándar (no se documenta el número de pasos recomendado).
- Condicionamiento mediante un backbone Qwen 3.5 de 2B con modo de razonamiento simbólico declarado en el modelo base.
- Cobertura temática amplia según los datasets: retratos, personajes sintéticos, anime, bodegones, escenas de documento, objetos 3D, arte de museo, naturaleza.
- Posible soporte de edición de imagen derivado de los datasets SceneDoc/OmniEdit, aunque no se documenta explícitamente como capacidad del pipeline.
- No se declara soporte de tool calling, agentes, visión de entrada, audio ni multiturno conversacional.

## Casos de uso

- Ilustración conceptual para documentación técnica: generar diagramas de escena o viñetas a 1024 píxeles para portadas de artículos y presentaciones internas, aprovechando el condicionamiento por texto del backbone Qwen.
- Prototipado visual en diseño de producto: producir variaciones rápidas de personajes o escenarios para validar dirección de arte antes de encargar renderizado 3D, dado el entrenamiento con Objaverse CC0 y datos sintéticos de personajes.
- Generación de material para proyectos de contenido abierto: los datasets de origen (PD12M, PxHere CC0, museos CC0) facilitan contenido alineado con licencias permisivas para wikis y repositorios públicos.
- Creación de assets para videojuegos indie: sprites y fondos de estilo anime o cartoon, con los datasets `wave_c_z_anime_clear`, `wave_c_z_cartoon_saturday` y `v11_anime_storybook` como señales de dominio.
- Generación de retratos y avatares sintéticos para pruebas de interfaz: usar los conjuntos `v11_diverse_portraits` y `qwen_synth_characters_fused` para poblar maquetas sin recurrir a imágenes con derechos.
- Investigación en arquitecturas DiT con rectified flow: el repositorio sirve como referencia reproducible de un pipeline `unified_flow_dit` con `custom_code` y VAE Flux2, útil para experimentos académicos sobre muestreo y condicionamiento simbólico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. No se publica el número de parámetros del DiT ni el tamaño en disco de los safetensors; el backbone declarado es de 2B, lo que da un orden de magnitud de 4-5 GB en FP16 solo para ese componente, pero el DiT y el VAE Flux2 añaden una cantidad no cuantificada.
- GPU recomendadas: no disponibles. Por el tamaño del backbone (2B) y la resolución de 1024, un entorno con 16-24 GB de VRAM sería el punto de partida razonable, pero no hay confirmación del autor.
- Cabe en GPU de consumo: no confirmado; no hay datos de consumo de memoria ni de pasos de muestreo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la única vía documentada. No se publican conversiones a GGUF, ONNX ni soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lucia Diffusion Chicken Run v2 1024 Polished | No disponible (base 2B) | 1024 px declarados | Apache-2.0 (tag); sin model card | Hugging Face, 0 descargas |
| FLUX.1-dev | 12B (DiT) | Hasta 2048 px | No comercial | Muy extendido |
| SDXL | 3,5B (UNet + refiner) | 1024 px | CreativeML OpenRAIL++-M | Muy extendido |
| PixArt-Sigma | 0,6B (DiT) | 1024-4096 px | OpenRAIL++ | Extendido |

La comparación es cualitativa: no existen datos de benchmarks del modelo de AbstractPhil que permitan situarlo frente a FLUX, SDXL o PixArt-Sigma en FID, CLIP score o preferencia humana. La diferencia operativa más relevante es la necesidad de `custom_code` y la ausencia de cuantizaciones publicadas, frente a los ecosistemas maduros de los modelos citados.

## Limitaciones y advertencias

- Repositorio sin model card: no hay descripción oficial de arquitectura interna, datos de entrenamiento, pasos de muestreo recomendados ni métricas.
- Requiere `custom_code`, por lo que la carga del modelo implica ejecutar código no auditado del autor; en producción conviene revisarlo y fijar una revisión concreta del repositorio.
- 0 descargas y 0 "likes": no hay evidencia pública de uso, validación por la comunidad ni reportes de calidad.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir anatomía incorrecta, texto ilegible y artefactos, especialmente en manos y tipografía (el dataset `v11_hands_anatomy` sugiere que el autor trabajó este punto, pero no hay evaluación).
- Sesgos: los datos mezclan fuentes CC0 (PD12M, PxHere, museos) con datos sintéticos generados por Qwen; los sesgos de representación y estilo de esas fuentes se transfieren al modelo sin documentación.
- Licencia: la etiqueta `apache-2.0` es contradictoria con el campo de licencia vacío de la model card y con la presencia de datasets de origen diverso; conviene verificar la licencia antes de uso comercial.
- Idiomas: no se declara soporte multilingüe; los prompts deberían probarse en inglés de forma preferente.
- Nombre y temática del repositorio ("Chicken Run") apuntan a un ajuste especializado o experimental, no a un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2-1024-polished
- Modelo base: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
