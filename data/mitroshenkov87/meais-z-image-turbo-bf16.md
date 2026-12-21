# Mitroshenkov87/meais-z-image-turbo-bf16

## Resumen

meais-z-image-turbo-bf16 es una conversión de precisión (dtype cast) del transformer del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI (Alibaba). El repositorio, mantenido por el usuario Mitroshenkov87 bajo el paraguas del proyecto MEAIS, no introduce ningún cambio arquitectónico ni de entrenamiento: se limita a convertir los pesos del transformer de FP32 a BF16, manteniendo el `config.json` byte a byte idéntico al del autor original.

El modelo resuelve la necesidad de ejecutar el transformer de Z-Image-Turbo en GPUs de consumo con 16 GB o 24 GB de VRAM, reduciendo el espacio de pesos a aproximadamente 12,3 GB de datos tensoriales repartidos en tres shards safetensors. Es relevante porque permite desplegar un pipeline text-to-image de última generación en hardware asequible sin recurrir a cuantizaciones agresivas como FP8 o INT4, a costa de perder algo de fidelidad numérica frente al FP32 original.

El repositorio contiene únicamente el transformer; el text encoder, tokenizer, VAE y scheduler no se incluyen y deben obtenerse del repositorio original o del mirror `Mitroshenkov87/meais-mirror-z-image-turbo`. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (pipeline text-to-image, libreria diffusers) |
| Parametros totales | 6.154.908.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (conversion desde FP32); el mirror incluye text encoder en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards + index.json) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para generación de imágenes a partir de texto, empaquetado para la librería `diffusers`. El repositorio contiene 521 tensores con un total de 12.309.817.472 bytes de datos tensoriales, distribuidos en tres ficheros safetensors de 4,99 GB, 4,99 GB y 2,33 GB respectivamente. El `config.json` del transformer es byte a byte idéntico al del modelo original `Tongyi-MAI/Z-Image-Turbo` en el commit `f332072aa78be7aecdf3ee76d5c247082da564a6`.

No se ha realizado ningún tipo de fine-tuning, ablación ni calibración: la única operación es el casteo de pesos de FP32 a BF16. Los shards proceden del repositorio `Mitroshenkov87/meais-mirror-z-image-turbo` (revisión `00205098d8ebb0643f4ec72c1379dc8bf798f9c6`) y se copiaron byte a byte con nombres nuevos. El text encoder, tokenizer, VAE y scheduler no están incluidos y son ficheros sin modificar del autor original; el tokenizer, VAE y scheduler están también en el mirror, junto con un text encoder en FP8 en la carpeta `fp8/`. Los pesos del text encoder a precisión completa se eliminaron del mirror el 21 de diciembre de 2026.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image).
- Integración con la librería `diffusers` de Hugging Face.
- Carga como tier BF16 de 16 GB o 24 GB en la aplicación MEAIS Chat.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Generación de imágenes en GPUs de consumo: el transformer en BF16 ocupa unos 12,3 GB, por lo que cabe en tarjetas de 16 GB (RTX 4080, RTX 4090) y 24 GB (RTX 3090, RTX 4090) junto con el resto del pipeline, permitiendo generar imágenes sin cuantización agresiva.
- Despliegue en MEAIS Chat: el repositorio está diseñado explícitamente para cargarse como tier por defecto de 16 GB / 24 GB en MEAIS Chat, usando tokenizer, VAE y scheduler del mirror.
- Prototipado de pipelines text-to-image con diffusers: al mantener el `config.json` idéntico al original, el transformer se puede sustituir directamente en un pipeline existente de Z-Image-Turbo sin cambiar el código de carga.
- Investigación sobre impacto de la precisión numérica: al ser una conversión pura de FP32 a BF16 sin calibración, sirve como punto de comparación controlado frente al modelo original para medir degradación de calidad.
- Servicios de generación de imágenes autoalojados: al ser Apache-2.0, se puede integrar en productos comerciales sin restricciones de licencia, siempre que se cumplan las condiciones de atribución de Apache-2.0.
- Evaluación de requisitos de memoria en producción: los tres shards y sus hashes SHA-256 documentados permiten verificar la integridad de los pesos en despliegues reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,3 GB solo para los pesos del transformer en BF16; hay que sumar la memoria del text encoder, VAE y scheduler, por lo que se recomienda un mínimo de 16 GB de VRAM.
- GPU recomendadas: RTX 4080 (16 GB), RTX 4090 (24 GB), RTX 3090 (24 GB); para entornos de servidor, A100 o H100 si se quiere margen adicional.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o 24 GB según el propio autor ("default 16 GB / 24 GB BF16 tier").
- Opciones de despliegue: librería `diffusers` (formato nativo del repositorio) y MEAIS Chat; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meais-z-image-turbo-bf16 | 6.154.908.736 | no disponible | Apache-2.0 | Hugging Face (este repo) |
| Tongyi-MAI/Z-Image-Turbo (original, FP32) | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face |
| Mitroshenkov87/meais-mirror-z-image-turbo | no disponible | no disponible | Apache-2.0 | Hugging Face (mirror con tokenizer, VAE, scheduler y text encoder FP8) |

El modelo original en FP32 ofrece mayor fidelidad numérica pero requiere más memoria; este repositorio en BF16 reduce el espacio de pesos a unos 12,3 GB para caber en GPUs de 16-24 GB. El mirror complementa este repositorio con los componentes que aquí faltan (tokenizer, VAE, scheduler y text encoder en FP8). No se dispone de datos de benchmarks para comparar rendimiento entre variantes.

## Limitaciones y advertencias

- Es una conversión de precisión sin calibración ni fine-tuning: la calidad de generación puede diferir ligeramente del modelo original en FP32.
- El repositorio solo contiene el transformer; sin text encoder, tokenizer, VAE y scheduler (disponibles en el original o en el mirror) el pipeline no es funcional.
- Los pesos del text encoder a precisión completa se eliminaron del mirror el 21 de diciembre de 2026; solo queda la versión FP8 en `fp8/`.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio no está afiliado a Tongyi-MAI / Alibaba; todos los derechos del modelo pertenecen a ellos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mitroshenkov87/meais-z-image-turbo-bf16
- Modelo base original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Mirror complementario: https://huggingface.co/Mitroshenkov87/meais-mirror-z-image-turbo
- Proyecto MEAIS Chat: https://github.com/Mitroshenkov87/meais-chat
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
