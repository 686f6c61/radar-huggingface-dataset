# Bugstarzmedia/big-starz-media

## Resumen

Big Starz Media es un proyecto de modelo de generación de vídeo a partir de texto (text-to-video) orientado al sector musical, concretamente a los géneros hip-hop y R&B. Lo desarrolla Bugstarzmedia y su propuesta diferencial no es técnica sino de derechos: incorpora la licencia de imagen (likeness licensing) de los artistas como característica central del producto, de modo que el modelo solo genera vídeos con la apariencia de un artista real cuando existe una licencia pagada y verificada. El proyecto se inspira explícitamente en Sora, al que critica por lanzarse sin protección de derechos de imagen.

El modelo se encuentra en fase de investigación según su propia model card. La arquitectura descrita, todavía en desarrollo, contempla un VAE que comprime el vídeo en latentes, un transformer de difusión (DiT) sobre parches espacio-temporales, adaptadores de imagen por artista que solo se cargan con licencia activa, un verificador de imagen que bloquea imitaciones no autorizadas y credenciales de contenido C2PA con marca de agua invisible en cada salida.

No se han publicado parámetros, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. La información disponible es exclusivamente descriptiva del diseño previsto y del motor de derechos, no de un modelo entrenado y distribuido. Cualquier evaluación cuantitativa debe considerarse no disponible a fecha de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT-style) sobre parches espacio-temporales, con VAE para comprimir vídeo en latentes (en desarrollo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; el acuerdo de licencia de imagen requiere revisión de abogado de entretenimiento y propiedad intelectual) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La arquitectura prevista sigue el esquema de los modelos de difusión latente para vídeo: un VAE comprime el vídeo en un espacio latente y un transformer de difusión (estilo DiT) opera sobre parches espacio-temporales. Sobre esa base se añaden dos componentes propios: adaptadores de imagen por artista (likeness adapters) que se cargan únicamente cuando existe una licencia de pago válida, y un verificador de imagen que bloquea parecidos no licenciados. La hoja de ruta del proyecto describe una escalera de hitos que va de DDPM a difusión latente, después a DiT y finalmente a text-to-video.

No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones de decodificación o atención. La model card indica explícitamente que el proyecto está en fase de investigación, por lo que no hay pesos entrenados publicados ni detalles de entrenamiento verificables.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), según la arquitectura descrita y el pipeline declarado.
- Generación condicionada por la imagen de un artista, sujeta a licencia de pago y verificación de KYC del artista.
- Verificación de imagen: bloqueo de salidas que imiten a artistas sin licencia activa.
- Credenciales de contenido C2PA y marca de agua invisible en cada salida generada.
- Motor de derechos con reparto de regalías 80/20 entre artista y plataforma.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Producción de vídeos musicales promocionales: el modelo permitiría generar clips para artistas de hip-hop y R&B a partir de descripciones textuales, con la ventaja de que la aparición del artista queda cubierta por una licencia pagada y verificada en el propio pipeline.
- Licenciamiento de imagen como producto: sellos discográficos y representantes podrían inscribir a sus artistas mediante KYC y cobrar regalías (reparto 80/20) cada vez que la imagen se use en una generación, lo que convierte la identidad del artista en un activo monetizable.
- Contenido generado por fans con protección legal: los seguidores podrían solicitar vídeos con la apariencia de su artista favorito pagando la tarifa de licencia, evitando los problemas legales de las imitaciones no autorizadas.
- Verificación de autenticidad en distribución: gracias a C2PA y a la marca de agua invisible, las plataformas podrían comprobar el origen y la licencia de un vídeo antes de publicarlo, útil en la moderación de contenido musical.
- Campañas de marketing de sellos y marcas: generación de piezas de vídeo con artistas licenciados para lanzamientos, colaboraciones o merchandising, con trazabilidad de derechos incorporada.
- Investigación sobre gobernanza de modelos generativos: el diseño de adaptadores de imagen condicionados por licencia y verificador de parecido sirve como caso de estudio para implementar control de derechos dentro de la propia arquitectura del modelo.
- Creación de vídeo publicitario sin artistas reales: la base DiT podría generar vídeos genéricos de estética hip-hop y R&B sin invocar adaptadores de imagen, evitando la necesidad de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni tamaños publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el proyecto no publica pesos ni instrucciones de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Big Starz Media | no disponible | no disponible | other (licencia personalizada con licencia de imagen) | En fase de investigación; sin pesos publicados |
| Sora (OpenAI) | no disponible | no disponible | propietaria | Producto cerrado de OpenAI |
| Runway Gen-3 | no disponible | no disponible | propietaria | Producto comercial cerrado |
| Stable Video Diffusion (Stability AI) | no disponible | no disponible | licencia de Stability AI | Pesos abiertos en Hugging Face |

La comparativa se limita a categoría y modelo de licencia, ya que no hay datos públicos de parámetros, contexto o rendimiento de Big Starz Media. Su diferenciador frente a Sora, Runway o Stable Video Diffusion es el motor de derechos de imagen integrado, no unas métricas de calidad de vídeo verificadas.

## Limitaciones y advertencias

- El modelo está en fase de investigación: no hay pesos, demos ni resultados de generación publicados, por lo que no puede evaluarse su calidad real.
- No se dispone de información sobre sesgos, datos de entrenamiento ni composición del dataset.
- Riesgo de alucinación y de artefactos de generación de vídeo: no cuantificado ni documentado.
- La licencia es "other" y el acuerdo de licencia de imagen requiere revisión de un abogado de entretenimiento y propiedad intelectual antes de su uso, según la propia model card.
- El uso comercial con imagen de artistas reales exige KYC del artista, pago de la licencia y que la categoría de contenido esté dentro del alcance autorizado; fuera de esos supuestos el pipeline bloquea la generación.
- No hay información sobre idiomas soportados ni sobre el rendimiento en prompts en castellano.
- El verificador de imagen y los adaptadores por artista son componentes en desarrollo; su eficacia frente a parecidos no licenciados no está demostrada.
- La fecha de creación del repositorio (2026-12-03) y la ausencia de descargas y likes indican un proyecto incipiente sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bugstarzmedia/big-starz-media
- Hoja de ruta del modelo: docs/MODEL_ROADMAP.md (referenciada en la model card, no enlazada públicamente)
- Borrador del acuerdo de licencia de imagen: docs/ (referenciado en la model card, no enlazado públicamente)
- Paper, blog, repositorio o demo adicionales: no disponible
