# maxexcloo/moss-image-sft-radiance

## Resumen

`maxexcloo/moss-image-sft-radiance` es una conversión del modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-SFT a un contenedor `.rad` propietario de la librería Radiance, pensado para servir el modelo a través de un endpoint compatible con `/v1/images/generations`. El autor de la conversión es el usuario de Hugging Face `maxexcloo`, mientras que los pesos originales pertenecen a OpenMOSS-Team.

El artefacto contiene un transformer DiT en BF16 y un codificador de texto en 8 bits, empaquetados en un único fichero de 21,9 GB. Su función principal no es entrenar ni modificar el modelo, sino facilitar el despliegue del modelo base en servidores que hablen el protocolo de generación de imágenes de Radiance.

Es relevante ahora porque permite servir un modelo de difusión con arquitectura DiT desde infraestructura propia sin depender de frameworks de terceros, aunque se trata de una conversión de terceros sin métricas publicadas ni comunidad detrás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) en BF16, con codificador de texto en 8 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para el transformer; 8 bits para el codificador de texto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance); el modelo base se distribuye en formato Diffusers |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer (DiT) para generación de texto a imagen. La conversión mantiene el transformer en BF16 y comprime el codificador de texto a 8 bits, produciendo un fichero `moss-image-sft-bf16dit.rad` de 21.875.097.600 bytes con SHA-256 `1c0bf3f6811fbc9d107442a769a90647da51d670032604c855bfda5ec49d3d49`.

La conversión se realizó con la herramienta `rad-convert` y la receta `data/recipes/moss-image-bf16dit.recipe` a partir del release en Diffusers. El autor indica que dos conversiones adicionales con Radiance 2.9.0 produjeron ficheros idénticos byte a byte salvo la fecha de compilación en la cabecera, lo que sugiere un proceso determinista. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline `text-to-image`).
- Servicio mediante API compatible con `/v1/images/generations` a través de Radiance.
- Transformer DiT en BF16 para mantener fidelidad numérica en la generación.
- Codificador de texto en 8 bits para reducir el espacio en disco y memoria.
- No hay información disponible sobre soporte de tool calling, agentes, capacidades multilingües, visión de entrada, audio ni modo de razonamiento extendido.

## Casos de uso

- Servicio de generación de imágenes autoalojado: desplegar el contenedor `.rad` en un servidor propio y exponer `/v1/images/generations` para que aplicaciones internas generen ilustraciones bajo demanda sin depender de APIs de terceros.
- Prototipado de pipelines creativos: usar el endpoint para producir lotes de imágenes de prueba en flujos de diseño gráfico o generación de assets para videojuegos.
- Generación de miniaturas y banners: integrar el servidor en un CMS o plataforma de publicación para crear imágenes de cabecera a partir de descripciones textuales.
- Investigación en difusión con DiT: emplear el contenedor como punto de partida reproducible para experimentos de inferencia con Radiance 2.9.0, aprovechando que la conversión es determinista.
- Benchmarking de infraestructura: medir latencia y throughput de un DiT de gran tamaño en GPUs propias para planificar capacidad de despliegue.
- Entornos aislados sin acceso a internet: al ser un único fichero autocontenido, resulta adecuado para despliegues en redes cerradas donde no se pueden descargar múltiples shards de Diffusers.
- Reproducción de resultados: la verificación byte a byte con SHA-256 permite auditar que el modelo servido coincide con la conversión publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero pesa 21,9 GB, por lo que se requiere al menos esa cantidad de memoria para cargarlo completo en BF16, más overhead de activaciones y del codificador de texto.
- GPU recomendadas: no disponibles; por tamaño, encaja en GPUs de 24 GB o más solo con cuantización adicional, y en GPUs de 40-80 GB (A100, H100) para BF16 completo.
- Cabe en GPU de consumo: no disponible; con 21,9 GB de pesos en BF16 no cabe en GPUs de 24 GB sin cuantización adicional.
- Opciones de despliegue: Radiance (librería nativa del contenedor `.rad`), exponiendo `/v1/images/generations`. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| maxexcloo/moss-image-sft-radiance | no disponible | no disponible | Apache 2.0 | `.rad` (Radiance) | Conversión de terceros de MOSS-Image-SFT |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no disponible | Apache 2.0 | Diffusers | Modelo base original |
| Otros modelos texto-a-imagen DiT | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una conversión de terceros: el autor de la conversión no es el autor original de los pesos, y no hay garantía de soporte ni mantenimiento.
- No se han publicado métricas de calidad, FID, CLIP score ni evaluaciones humanas.
- El formato `.rad` es específico de la librería Radiance, lo que limita la portabilidad frente a Diffusers, safetensors o GGUF.
- El tamaño de 21,9 GB en BF16 impide su uso en GPUs de consumo de 24 GB sin cuantización adicional.
- No hay información sobre sesgos, idiomas soportados ni comportamiento del codificador de texto en 8 bits frente al original.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y la conversión no concede derechos adicionales.
- No se dispone de información sobre latencia, throughput ni requisitos de memoria verificados en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.

## Enlaces

- Hugging Face: https://huggingface.co/maxexcloo/moss-image-sft-radiance
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Radiance: https://codeberg.org/StillDeadcode/radiance
