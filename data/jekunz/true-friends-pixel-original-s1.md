# jekunz/true-friends-pixel-original-s1

## Resumen

True Friends pixel model (original, seed 1) es un codificador basado en PIXEL desarrollado por jekunz en el marco del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Forma parte de un conjunto de tres codificadores emparejados (PIXEL, subword y character) entrenados para estudiar la alineacion cross-lingue de palabras similares en 21 lenguas eslavas y germanicas. El modelo convierte texto renderizado como imagen en representaciones vectoriales, siguiendo el paradigma PIXEL de procesamiento de texto como pixeles.

La arquitectura es un transformer de 12 capas con 768 unidades ocultas y 12 cabezas de atencion, con embeddings posicionales rotatorios (RoPE), lo que arroja 111.655.680 parametros totales y un repositorio de 0,4 GB en safetensors. Se preentreno con enmascaramiento al 25% durante 100.000 pasos, con 256 fragmentos por paso extraidos de FineWeb-2 (y FineWeb para el ingles) en el corpus original.

Su relevancia es metodologica: sirve como pieza de comparacion para analizar como distintos paradigmas de tokenizacion (subword, caracter y pixel) afectan a la alineacion lexica entre lenguas cercanas. No es un modelo generativo ni de instrucciones, sino un encoder de representaciones para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo PIXEL (texto renderizado como imagen), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de parches de 16 px por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PIXEL: el texto se renderiza como imagen y se divide en parches de 16 px que el transformer procesa como tokens visuales. Consta de 12 capas, 768 unidades ocultas y 12 cabezas de atencion, con embeddings posicionales rotatorios (RoPE). El renderizado debe replicar el usado en entrenamiento: renderizador adaptativo de mpixel, parches de 16 px, tamano de fuente 12 y fuente fijada a Noto Sans (el alias de fuente se define en `pretraining/font_alias.py` del repositorio de codigo).

El preentrenamiento empleo enmascaramiento al 25% durante 100.000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para el ingles) en 21 lenguas eslavas y germanicas, usando el corpus original. No se indica en la informacion disponible si hubo RLHF, DPO ni fases de ajuste posteriores; el modelo es un encoder preentrenado, no un modelo de instrucciones.

## Capacidades

- Generacion de representaciones vectoriales de texto renderizado como imagen (encoder, no generativo).
- Alineacion cross-lingue de palabras similares entre 21 lenguas eslavas y germanicas.
- Procesamiento de texto a nivel de caracter y subpalabra mediante el paradigma PIXEL.
- Extraccion de embeddings para tareas de similitud lexica y analisis contrastivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: 21 lenguas (eslavas y germanicas).
- Capacidades especiales: renderizado de texto a imagen con fuente y tamano fijos; no dispone de modo thinking, vision natural ni audio.

## Casos de uso

- Investigacion en alineacion lexica cross-lingue: usar los embeddings para medir similitud entre palabras de lenguas eslavas y germanicas y comparar con los codificadores subword y character del mismo trabajo.
- Analisis de tokenizacion: evaluar como el paradigma PIXEL afecta a la representacion de palabras morfologicamente ricas frente a subword y caracter.
- Deteccion de cognados y falsos amigos: calcular distancias entre representaciones de palabras en distintos idiomas para tareas de lexicografia computacional.
- Reproduccion de experimentos: replicar los resultados del paper *True Friends* cargando este checkpoint con la configuracion de renderizado documentada.
- Estudio de robustez a tipografia: al procesar texto como imagen, permite analizar el efecto de fuente y tamano en las representaciones (con la fuente fijada a Noto Sans).
- Base para ajuste fino en tareas de clasificacion textual multilingue: el encoder puede servir de inicializacion para tareas descendentes, aunque requiere adaptar la entrada al pipeline de renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 111,6 M de parametros, en fp32 ocupa aproximadamente 0,45 GB; en fp16 unos 0,22 GB, sin contar activaciones ni el pipeline de renderizado de imagenes.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: carga via `transformers` con `AutoModel.from_pretrained` y el paquete `mpixel` (instalable desde https://github.com/ilkerkesen/mpixel). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends pixel (original, seed 1) | 111,6 M | no disponible | PIXEL (texto como imagen) | Apache 2.0 | Hugging Face |
| Codificador subword de True Friends | no disponible | no disponible | Subword | no disponible | Referenciado en el paper y repo |
| Codificador character de True Friends | no disponible | no disponible | Caracter | no disponible | Referenciado en el paper y repo |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita al paradigma de tokenizacion y a la pertenencia al mismo trabajo.

## Limitaciones y advertencias

- No es un modelo generativo ni de instrucciones: solo produce representaciones; no responde a prompts.
- El renderizado debe replicar exactamente la configuracion de entrenamiento (parches de 16 px, fuente 12, Noto Sans); desviaciones alteran las representaciones.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre FineWeb-2 y FineWeb hereda los sesgos de esos corpus.
- Riesgo de alucinacion: no aplica directamente al no generar texto, pero las representaciones pueden ser poco fiables fuera del dominio de entrenamiento.
- Limitaciones de idioma: cubre 21 lenguas eslavas y germanicas; no se documenta soporte para otras familias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo esta pensado para investigacion y no se ofrecen garantias.
- Caveat para produccion: repo con 0 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados, no se recomienda su uso en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-original-s1
- Codigo del proyecto: https://github.com/jekunz/true-friends
- Paquete mpixel: https://github.com/ilkerkesen/mpixel
