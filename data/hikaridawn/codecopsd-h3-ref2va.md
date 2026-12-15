# HikariDawn/CodecOPSD-H3-Ref2VA

## Resumen

CodecOPSD-H3-Ref2VA es un adaptador LoRA desarrollado por HikariDawn sobre el modelo base MiniMax-H3 Ref2VA de MiniMaxAI, orientado a la generación de vídeo a partir de referencias (reference-to-video). El adaptador implementa CodecOPSD, una técnica de destilación on-policy con poda de tokens de condición mediante un códec de vídeo, que reduce el coste computacional de los generadores secuenciales de vídeo cuando se añaden múltiples imágenes o vídeos de referencia.

El problema que resuelve es el crecimiento cuadrático del coste de tokens en generadores que concatenan todas las referencias a la secuencia de entrada: con CodecOPSD se eliminan aproximadamente el 70 % de los tokens de condición en MiniMax-H3 Ref2VA manteniendo la calidad casi intacta, con una aceleración de 1,87x en el denoising y hasta 8,4x en escenarios con muchas condiciones. El repositorio ocupa 8,2 GB y acumula 38.878 descargas y 248 likes en Hugging Face.

Es relevante ahora porque propone una vía práctica para abaratar la inferencia de modelos de vídeo de gran tamaño sin reentrenar el modelo base, mediante un LoRA pequeño entrenado con destilación auto-supervisada sobre los tokens que el códec conserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adaptador sobre MiniMax-H3 Ref2VA (generador de vídeo secuencial) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | no disponible (repositorio de 8,2 GB) |

## Arquitectura y entrenamiento

El adaptador se construye sobre MiniMax-H3 Ref2VA, un generador de vídeo secuencial que añade cada imagen o vídeo de referencia a la secuencia de tokens de entrada. CodecOPSD introduce un módulo de poda basado en códec de vídeo que descarta los tokens de condición redundantes antes de la etapa de denoising, y entrena un LoRA sobre los tokens conservados mediante destilación on-policy auto-supervisada (sin necesidad de ejecutar el modelo profesor durante la inferencia).

Según la model card, la poda elimina de media alrededor del 70 % de los tokens de condición en MiniMax-H3 Ref2VA con calidad prácticamente inalterada, lo que se traduce en 1,87x de aceleración en el denoising y hasta 8,4x con más condiciones (tres vídeos de referencia, referencias de mayor resolución, más fotogramas y mayor tasa de descarte). En MiniMax-H3-Image la poda ronda el 65 % de los tokens de referencia y acelera el denoising unas 2x. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de referencias (reference-to-video) sobre el modelo base MiniMax-H3 Ref2VA.
- Poda de tokens de condición mediante códec de vídeo, con tasas de descarte del orden del 70 % en la variante Ref2VA.
- Destilación on-policy auto-supervisada que permite ejecutar inferencia sin el modelo profesor.
- Aceleración del denoising de 1,87x en condiciones típicas y hasta 8,4x con múltiples referencias y mayor resolución.
- Soporte de referencias de identidad (personajes, objetos) y de escena (imágenes de entorno).
- Generación de vídeo con audio, según el ejemplo de cortometraje incluido en la model card.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de vídeo con personajes consistentes: el adaptador permite usar varias imágenes de referencia (vistas frontal y trasera de un personaje) y mantener la identidad a lo largo de la secuencia, con podas del 53-65 % de tokens por referencia según el ejemplo del cortometraje.
- Producción de cortometrajes o piezas cortas sin post-edición: la model card documenta un cortometraje de 737 fotogramas a 768x1344 generado en cinco pasos con MiniMax-H3 Ref2VA + CodecOPSD, sin ejecución del profesor ni edición posterior.
- Prototipado rápido de vídeo publicitario: al reducir el coste de tokens de condición, se pueden añadir varias referencias de producto y escena sin disparar el tiempo de denoising.
- Pipelines de generación de vídeo en producción con múltiples referencias: la aceleración de hasta 8,4x hace viable el uso con tres vídeos de referencia y referencias de mayor resolución, donde el modelo base sería demasiado lento.
- Investigación en destilación y poda de tokens para modelos generativos de vídeo: el repositorio sirve como implementación de referencia de CodecOPSD sobre MiniMax-H3.
- Generación de vídeo condicionada por escena e identidad en entornos creativos: combinando referencias de personaje y de entorno (calle, ciudad desde arriba) con tasas de poda del 18-32 % en escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia: reducción de tokens del 70 % en Ref2VA, 1,87x de aceleración en denoising y hasta 8,4x con más condiciones; en el cortometraje, 279.552 tokens reducidos a 90.396 (−68 %) con 348,0 s de denoising en 1x B200.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 8,2 GB y el modelo base MiniMax-H3 Ref2VA requiere hardware de gama alta.
- GPU recomendadas: la model card cita 1x B200 para el ejemplo del cortometraje (348,0 s de denoising para 737 fotogramas a 768x1344).
- Cabe en GPU consumer: no disponible; por el tamaño del modelo base y el ejemplo con B200, no se documenta compatibilidad con GPU consumer.
- Opciones de despliegue: no disponible; la librería asociada es `minimax-h3`, y existe una demo en Hugging Face Spaces.
- Latencia y throughput: 348,0 s de denoising en 1x B200 para el cortometraje completo; 67,1 s para la parte 1 (141 fotogramas, 53,6k → 18,9k tokens, −65 %).

## Comparativa con modelos similares

| Modelo | Base | Tarea | Poda de tokens | Aceleración | Licencia |
|---|---|---|---|---|---|
| CodecOPSD-H3-Ref2VA | MiniMax-H3 Ref2VA | Reference-to-video | ~70 % | 1,87x (hasta 8,4x) | minimax-h3-community-license-agreement |
| CodecOPSD-H3-Image | MiniMax-H3-Image | Reference-to-image | ~65 % | ~2x | minimax-h3-community-license-agreement |
| CodecOPSD on Cosmos 3 Nano | Cosmos 3 Nano | no disponible | no disponible | no disponible | no disponible (próximamente) |
| CodecOPSD on Qwen-Image 2.1 | Qwen-Image 2.1 | no disponible | no disponible | no disponible | no disponible (próximamente) |
| CodecOPSD on FLUX 3 Image Klein | FLUX 3 Image Klein | no disponible | no disponible | no disponible | no disponible (próximamente) |

## Limitaciones y advertencias

- La licencia minimax-h3-community-license-agreement impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- El adaptador solo está documentado para inglés (`en`); no se garantiza calidad en otros idiomas.
- Al ser un LoRA sobre MiniMax-H3 Ref2VA, hereda las limitaciones del modelo base, que no se detallan en la información disponible.
- La poda de tokens puede degradar la fidelidad de las referencias en escenarios con muchas condiciones o tasas de descarte elevadas; la model card reporta calidad "casi inalterada" pero no cuantifica la pérdida.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- El repositorio ocupa 8,2 GB y el ejemplo de referencia usa una B200, lo que sugiere requisitos de hardware elevados no aptos para GPU consumer.
- Las variantes para Cosmos 3 Nano, Qwen-Image 2.1 y FLUX 3 Image Klein están marcadas como "coming soon" y no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HikariDawn/CodecOPSD-H3-Ref2VA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio GitHub: https://github.com/Kiteretsu77/CodecOPSD
- Página del proyecto: https://kiteretsu77.github.io/CodecOPSD_website/
- Paper (arXiv): https://arxiv.org/abs/2611.31184
- Demo HF Space (Ref2VA): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Ref2VA
- Demo HF Space (H3 Image): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Image
- Colección de modelos: https://huggingface.co/collections/HikariDawn/codecopsdopsd-6b04b49f98f5b4b68c5f7f9a
- Variante CodecOPSD-H3-Image: https://huggingface.co/HikariDawn/CodecOPSD-H3-Image
