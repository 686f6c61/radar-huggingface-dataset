# jekunz/true-friends-pixel-original-s2

## Resumen

True Friends pixel (original, seed 2) es un codificador (encoder) de tipo PIXEL desarrollado por Jenny Kunz (jekunz) como parte del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). Forma parte de un conjunto de tres codificadores emparejados (PIXEL, subword y character) entrenados para estudiar la alineacion entre palabras similares en modelos de distintos paradigmas de tokenizacion.

El modelo tiene 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, con un total de 111.655.680 parametros. Se preentreno con un 25 % de enmascaramiento durante 100.000 pasos, procesando 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para ingles) en 21 idiomas eslavos y germanicos. No es un modelo generativo: es un encoder enmascarado orientado a representaciones y analisis linguistico, no a generacion de texto.

Su relevancia radica en que permite comparar representaciones de palabras entre modelos subword, character y PIXEL bajo un mismo protocolo experimental, lo que resulta util para investigacion en multilingue, tipologia y alineacion cross-lingual. La licencia es Apache 2.0 y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder PIXEL (12 capas, 768 unidades ocultas, 12 cabezas, RoPE) |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder de 12 capas con 768 unidades ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE). Se trata de un modelo PIXEL, es decir, que procesa la entrada como imagen de texto renderizado en lugar de tokens discretos: el texto se renderiza con el renderizador adaptativo de mpixel en parches de 16 px, con tamano de fuente 12 y la fuente fijada a Noto Sans (ver `pretraining/font_alias.py` en el repositorio de codigo).

El preentrenamiento se realizo con un 25 % de enmascaramiento durante 100.000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para ingles) en 21 idiomas eslavos y germanicos. Los datos de entrenamiento corresponden al corpus original. No se indica en la informacion disponible si hubo fases posteriores de ajuste (RLHF, DPO u otras).

## Capacidades

- Codificacion de texto renderizado como imagen (paradigma PIXEL) para obtener representaciones vectoriales.
- Entrenamiento tipo masked language modeling con 25 % de enmascaramiento.
- Representaciones multilingues en 21 idiomas eslavos y germanicos.
- Analisis de alineacion cross-lingual entre palabras similares, en comparacion con codificadores subword y character.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision generales (descripcion de imagenes, VQA): no disponible; el uso de imagen es solo para renderizar texto.

## Casos de uso

- Investigacion en alineacion cross-lingual: usar el modelo para extraer representaciones de palabras en los 21 idiomas soportados y medir la proximidad entre palabras similares en distintos paradigmas de tokenizacion, replicando el protocolo del paper.
- Analisis comparativo de tokenizacion: comparar las representaciones PIXEL con las de los codificadores subword y character emparejados del mismo trabajo para evaluar como afecta el paradigma de entrada a la alineacion.
- Extraccion de caracteristicas para tareas linguisticas downstream: usar el encoder congelado como extractor de embeddings para clasificacion de texto o analisis morfologico en lenguas eslavas y germanicas.
- Estudios de tipologia y similitud lexica: analizar pares de palabras cognadas o similares entre polaco, checo, ruso, ucraniano, aleman, neerlandes, sueco, etc., aprovechando el entrenamiento multilingue.
- Reproduccion de experimentos: el modelo es una de las semillas ("seed 2") del conjunto original, util para verificar la robustez de resultados frente a variacion de semilla.
- Evaluacion de robustez al renderizado: al depender de un renderizador concreto (mpixel, 16 px, fuente Noto Sans 12), sirve para estudiar la sensibilidad de modelos PIXEL a cambios de fuente y resolucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 111,6 M de parametros, en fp32 ocupa aproximadamente 0,45 GB de pesos; en fp16/bf16 alrededor de 0,22 GB. La activacion adicional depende del numero y resolucion de parches de texto renderizados, no disponible.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o menos de VRAM.
- Cabe en consumer GPU: si, practicamente en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: carga via `transformers` con `AutoModel.from_pretrained` tras registrar el modelo con `mpixel.models.auto_register` (paquete mpixel). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends pixel (original, seed 2) | 111,6 M | no disponible | Encoder PIXEL multilingue | Apache 2.0 | Hugging Face |
| True Friends subword (emparejado) | no disponible | no disponible | Encoder subword multilingue | no disponible | referenciado en el paper |
| True Friends character (emparejado) | no disponible | no disponible | Encoder character multilingue | no disponible | referenciado en el paper |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los codificadores emparejados en la informacion proporcionada, por lo que la comparativa se limita a la categoria y al paradigma de entrada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, codigo, chat ni tareas de respuesta a preguntas sin un cabezal o ajuste adicional.
- Depende de un renderizado concreto (mpixel, parches de 16 px, fuente Noto Sans 12); cambios en fuente, tamano o resolucion pueden degradar las representaciones.
- Cobertura linguistica limitada a 21 idiomas eslavos y germanicos; no hay evidencia de buen rendimiento fuera de ese conjunto.
- Longitud de contexto no documentada, lo que limita el diseno de entradas largas.
- Riesgo de sesgos heredados del corpus FineWeb-2 / FineWeb, no cuantificado en la informacion disponible.
- Riesgo de alucinacion no aplica en sentido generativo, pero las representaciones pueden reflejar sesgos del corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta orientado a investigacion y no se documentan garantias de produccion.
- El modelo es una semilla concreta ("seed 2") de un conjunto experimental; su comportamiento puede variar respecto a otras semillas.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-original-s2
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Repositorio de codigo: https://github.com/jekunz/true-friends
- Paquete mpixel: https://github.com/ilkerkesen/mpixel
