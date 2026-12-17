# jekunz/true-friends-pixel-translit-s1

## Resumen

True Friends pixel (translit, seed 1) es un encoder PIXEL de tipo transformer, desarrollado por Jenny Kunz (usuario `jekunz`), que forma parte del estudio *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). El modelo convierte texto renderizado en imagen en representaciones vectoriales, sin utilizar un vocabulario de tokens subword, y se ha entrenado de forma específica para alinear palabras similares entre lenguas emparentadas.

El modelo tiene 111.655.680 parámetros, 12 capas, 768 unidades ocultas y 12 cabezas de atención con RoPE. Se preentrenó con enmascaramiento del 25 % durante 100.000 pasos sobre FineWeb-2 (FineWeb para inglés) en 21 lenguas eslavas y germánicas, incluyendo un 10 % de documentos cirílicos acompañados de su transliteración. Su relevancia radica en que permite estudiar y explotar el alineamiento cross-lingual a nivel de palabra en un modelo libre (Apache 2.0) que no depende de tokenizadores subword, lo que facilita el análisis de lenguas con escrituras y morfologías diversas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder PIXEL (texto renderizado como imagen, parches de 16 px) |
| Parámetros totales | 111.655.680 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PIXEL: el texto se renderiza como imagen y se divide en parches de 16 píxeles que alimentan un transformer encoder de 12 capas, 768 unidades ocultas y 12 cabezas de atención con codificación posicional rotatoria (RoPE). No emplea tokenizador subword, de modo que la entrada es visual y el modelo aprende representaciones a partir de la forma gráfica de las palabras.

El preentrenamiento se realizó con enmascaramiento del 25 % durante 100.000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para inglés) en 21 lenguas eslavas y germánicas. La variante `translit` incluye un 10 % de documentos en cirílico como pasajes seguidos de su transliteración, lo que introduce señal de alineamiento entre escrituras. El renderizado debe replicarse en inferencia con el renderizador adaptativo de mpixel, parches de 16 px, tamaño de fuente 12 y la fuente fijada a Noto Sans.

## Capacidades

- Generación de representaciones (embeddings) de texto renderizado como imagen, orientadas a tareas de similitud y alineamiento léxico.
- Alineamiento cross-lingual de palabras similares entre lenguas eslavas y germánicas, incluyendo pares cirílico/latino gracias al entrenamiento con transliteraciones.
- Procesamiento de 21 lenguas sin tokenizador subword, lo que evita sesgos de vocabulario.
- Modelo encoder: no está diseñado para generación de texto ni para chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: sí, limitadas a las 21 lenguas listadas.
- Capacidades especiales: entrada visual PIXEL con renderizado controlado; no se documentan modos de pensamiento, visión natural ni audio.

## Casos de uso

- Extracción de embeddings léxicos para búsqueda y recuperación cross-lingual: el modelo permite comparar palabras en distintas lenguas eslavas y germánicas en un espacio común, útil para diccionarios y glosarios multilingües.
- Estudio de alineamiento de palabras similares (cognados y falsos amigos): adecuado para investigación en lingüística computacional comparada, ya que el paper se centra en esta tarea.
- Análisis de transferencia entre escrituras cirílica y latina: la variante `translit` permite evaluar cómo el modelo alinea palabras transliteradas con sus originales.
- Evaluación de modelos sin tokenizador: sirve como referencia para comparar PIXEL frente a modelos subword y basados en caracteres en tareas de similitud.
- Clasificación de texto corto multilingüe: los embeddings del encoder pueden alimentar clasificadores ligeros en las 21 lenguas soportadas.
- Detección de pares de palabras relacionadas para construcción de recursos léxicos: el modelo puede puntuar similitud entre candidatos generados por heurísticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 111,7 M de parámetros (aproximadamente 0,45 GB en fp32 y 0,22 GB en fp16); el tamaño del repositorio es de 0,4 GB. La VRAM adicional depende del número y resolución de las imágenes renderizadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: carga mediante `transformers` (`AutoModel.from_pretrained`) junto con el paquete `mpixel` (`from mpixel.models import auto_register`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends pixel (translit, seed 1) | 111,7 M | No disponible | PIXEL (texto como imagen) | Apache 2.0 | Hugging Face |
| True Friends subword (mismo estudio) | No disponible | No disponible | Subword | No disponible | Referenciado en el paper |
| True Friends character (mismo estudio) | No disponible | No disponible | Basado en caracteres | No disponible | Referenciado en el paper |

Los modelos comparables directos son las otras variantes del mismo estudio (subword y character), que no tienen ficha ni datos de parámetros en la información proporcionada. No se dispone de comparativas con modelos externos.

## Limitaciones y advertencias

- Modelo encoder: no genera texto ni mantiene conversaciones; su uso previsto es la extracción de representaciones.
- La inferencia exige replicar el renderizado de entrenamiento (renderizador adaptativo de mpixel, parches de 16 px, fuente 12, Noto Sans); desviaciones pueden degradar los resultados.
- Cobertura lingüística limitada a 21 lenguas eslavas y germánicas; el rendimiento fuera de ese conjunto no está documentado.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas concretas no está cuantificado.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero los embeddings pueden reflejar sesgos de los datos de FineWeb-2.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- El modelo corresponde a una semilla concreta (seed 1) de un estudio experimental; puede no ser la variante más adecuada para producción sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-translit-s1
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Repositorio de código: https://github.com/jekunz/true-friends
- Paquete mpixel: https://github.com/ilkerkesen/mpixel
