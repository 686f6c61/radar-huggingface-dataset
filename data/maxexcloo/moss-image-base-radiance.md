# maxexcloo/moss-image-base-radiance

## Resumen

MOSS-Image Base (BF16 DiT) for Radiance es una conversión de formato del modelo de generación de imágenes texto-a-imagen MOSS-Image-Base, publicado originalmente por OpenMOSS-Team y adaptado por el usuario maxexcloo al contenedor `.rad` que utiliza Radiance, una librería de inferencia de difusión. El repositorio no aporta pesos nuevos ni reentrenamiento: empaqueta el transformer DiT en BF16 y el codificador de texto en 8 bits en un único fichero de 21,875 GB pensado para servirse a través del endpoint `/v1/images/generations` de Radiance.

La relevancia de esta ficha es acotada: se trata de una conversión de conveniencia para usuarios de Radiance que quieran ejecutar MOSS-Image-Base sin pasar por el pipeline de Diffusers. La model card documenta el proceso de conversión (`rad-convert` con la receta `data/recipes/moss-image-bf16dit.recipe`) y la verificación de reproducibilidad bit a bit con dos conversiones adicionales en Radiance 2.9.0, lo que aporta trazabilidad sobre la integridad del fichero.

No se dispone de información sobre arquitectura interna detallada, número de parámetros, datos de entrenamiento ni benchmarks en la información proporcionada; todos esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) en BF16, según la model card; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de generación de imágenes) |
| Tipos de cuantizacion | Transformer en BF16; codificador de texto en 8 bits (según la receta de conversión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor de Radiance); fichero `moss-image-base-bf16dit.rad` de 21 875 097 600 bytes |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |
| Pipeline | text-to-image |
| Libreria | radiance |

## Arquitectura y entrenamiento

La model card indica que el modelo base emplea un transformer de difusión (DiT) en BF16 y un codificador de texto cuantizado a 8 bits, según la receta `data/recipes/moss-image-bf16dit.recipe` aplicada con la herramienta `rad-convert` sobre la release de Diffusers de OpenMOSS-Team/MOSS-Image-Base. No se detallan el número de bloques, la dimensión de los embeddings, el mecanismo de atención, el schedule de difusión ni el espacio latente.

No hay información sobre el entrenamiento original: ni número de tokens, ni composición del dataset, ni si hubo etapas de ajuste fino, RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica más allá del propio empaquetado en el contenedor `.rad`. La única garantía técnica explícita es de reproducibilidad: dos conversiones adicionales con Radiance 2.9.0 produjeron ficheros idénticos byte a byte salvo la fecha de compilación en la cabecera, y se publica el SHA-256 del fichero resultante (`03135914daef2da7e1f436960c45b667ec10ebb4cb3a73e6fa3537883d644027`).

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`).
- Servicio mediante API HTTP en el endpoint `/v1/images/generations` de Radiance.
- Carga en un único contenedor `.rad` con transformer en BF16 y codificador de texto en 8 bits.
- Verificación de integridad mediante SHA-256 publicado.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (los idiomas del modelo no están documentados).

## Casos de uso

- Generación de ilustraciones para prototipos de producto: el modelo se sirve a través de `/v1/images/generations` y permite obtener imágenes a partir de prompts de texto sin integrar Diffusers, útil para maquetas rápidas de interfaces.
- Sustitución de un backend de generación de imágenes en aplicaciones existentes: al exponer una API compatible con el endpoint de imágenes de Radiance, se puede conectar un cliente HTTP ya existente y cambiar el modelo sin reescribir la capa de integración.
- Evaluación comparativa de modelos de difusión: al estar el transformer en BF16 y el codificador de texto en 8 bits en un único fichero, se simplifica el despliegue en entornos de benchmark donde se comparan varios modelos con la misma infraestructura.
- Generación de recursos gráficos en pipelines internos de contenido: el tamaño de 21,9 GB permite alojar el modelo en un servidor con GPU dedicada y generar lotes de imágenes por lotes para catálogos, banners o fondos.
- Despliegue en entornos con requisitos de trazabilidad: el SHA-256 publicado y la reproducibilidad bit a bit de la conversión facilitan la verificación de artefactos en flujos con control de integridad.
- Experimentación con cuantización del codificador de texto: al separar el codificador en 8 bits del transformer en BF16, sirve como punto de partida para medir el impacto de la cuantización del text encoder en la calidad de la imagen generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 21,875 GB, por lo que se requiere al menos esa capacidad en memoria de GPU más el espacio de activaciones y el espacio latente, que no se documenta.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del contenedor (21,9 GB) supera la VRAM de la mayoría de tarjetas de consumo, por lo que no se puede garantizar su ejecución en ellas.
- Opciones de despliegue: Radiance (librería declarada en el repositorio), sirviendo el endpoint `/v1/images/generations`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxexcloo/moss-image-base-radiance | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, formato `.rad` |
| OpenMOSS-Team/MOSS-Image-Base | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, formato Diffusers |
| Otras alternativas text-to-image | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base OpenMOSS-Team/MOSS-Image-Base, del que esta ficha es una conversión de formato: mismos pesos y misma licencia, con la diferencia del contenedor `.rad` y la cuantización a 8 bits del codificador de texto. No se dispone de datos de benchmarks ni de especificaciones de parámetros para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: aplicable a la generación de imágenes en el sentido de contenido visual incoherente o no fiel al prompt; no hay evaluación publicada en esta ficha.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados, por lo que no se puede garantizar el comportamiento con prompts en castellano.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial; la conversión se distribuye bajo los mismos términos y no otorga derechos adicionales sobre los pesos originales.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta validación independiente de la conversión más allá de la reproducibilidad bit a bit declarada por el autor.
- El modelo base no documenta número de parámetros, arquitectura interna ni datos de entrenamiento, lo que dificulta estimar requisitos de hardware y comportamiento esperado.
- No consta soporte de herramientas de despliegue habituales (vLLM, TGI, Ollama), lo que limita las opciones de escalado a Radiance.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxexcloo/moss-image-base-radiance
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Radiance (librería): https://codeberg.org/StillDeadcode/radiance
