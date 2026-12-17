# jekunz/true-friends-character-original-s1

## Resumen

True Friends character (original, seed 1) es un codificador (encoder) tipo ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y character) disenados para estudiar la alineacion cross-lingual de palabras similares entre lenguas eslavas y germanicas.

Se trata de un transformer de 12 capas con 768 unidades ocultas, 12 cabezas de atencion y RoPE, con 87,9 millones de parametros. Fue preentrenado con enmascaramiento al 25 % durante 100.000 pasos sobre 256 fragmentos por paso, usando FineWeb-2 (y FineWeb para ingles) en 21 idiomas. No es un modelo generativo ni un asistente conversacional: es un encoder de representaciones pensado para investigacion en linguistica computacional, alineacion lexica y similitud de palabras entre idiomas.

Su relevancia actual es metodologica: permite comparar empiricamente como distintos tokenizadores (subword, caracter y PIXEL) afectan la alineacion cross-lingual, un tema relevante para el diseno de tokenizadores multilingues en modelos modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (12 capas, 768 hidden, 12 cabezas, RoPE) |
| Parametros totales | 87.869.135 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | 21: pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 dimensiones ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE), siguiendo la familia ModernBERT. No dispone de cabeza de lenguaje ni de decodificador: su salida son representaciones contextuales por token.

El preentrenamiento se realizo con objetivo de modelado de lenguaje enmascarado al 25 % durante 100.000 pasos, con 256 fragmentos por paso, sobre el corpus original de FineWeb-2 (FineWeb para ingles) en 21 lenguas eslavas y germanicas. El tokenizador es a nivel de caracter: la model card indica que los IDs se construyen a partir de `tokenizer/codepoint_tokenizer.json`, con `[CLS]` = 2, `[UNK]` = 1 y `[SEP]` = 3, y un mapeo de caracteres a partir de `n_special`. Este diseno de tokenizacion por punto de codigo es precisamente el objeto de estudio del proyecto True Friends, que compara alineacion cross-lingual entre modelos subword, character y PIXEL.

## Capacidades

- Generacion de representaciones contextuales por token (encoder), no generacion de texto.
- Codificacion multilingue en 21 lenguas eslavas y germanicas con un unico vocabulario de caracteres.
- Alineacion cross-lingual de palabras similares entre idiomas, objetivo principal del proyecto.
- Extraccion de embeddings de frase o token mediante pooling sobre las salidas del encoder.
- Soporte de similitud lexica y busqueda de cognados entre lenguas del conjunto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en alineacion cross-lingual: usar el encoder para medir la similitud de representaciones de palabras cognadas entre, por ejemplo, polaco y checo, y comparar con los modelos subword y PIXEL del mismo proyecto.
- Estudio de tokenizadores: analizar como el tokenizador a nivel de caracter afecta la calidad de las representaciones frente a tokenizadores subword en lenguas morfologicamente ricas como el ruso o el serbio.
- Deteccion de cognados y falsos amigos: calcular similitud coseno entre embeddings de tokens de dos lenguas para construir listas de cognados o identificar falsos amigos en pares como espanol-ingles no cubiertos, pero si en pares eslavo-germanicos.
- Clasificacion de texto multilingue de bajo coste: con 87,9 M de parametros, puede ajustarse (fine-tuning) para tareas de clasificacion en las 21 lenguas soportadas con requisitos de hardware modestos.
- Extraccion de caracteristicas para sistemas de recuperacion: generar embeddings de documentos o consultas en lenguas eslavas y germanicas para busqueda semantica ligera.
- Analisis linguistico comparado: estudiar la estructura interna de las representaciones por caracter en lenguas con alfabetos cirilico y latino, aprovechando el tokenizador por punto de codigo.
- Baseline academico: servir como referencia reproducible (seed 1) en experimentos de linguistica computacional comparada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (87,9 M de parametros, ~0,35 GB de pesos) y aproximadamente 0,2 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: `transformers` (`AutoModel.from_pretrained`), exportacion a ONNX; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, la inferencia en CPU es viable para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends character (original, seed 1) | 87,9 M | no disponible | Encoder multilingue (21 lenguas) | Apache 2.0 | Hugging Face |
| True Friends subword (mismo proyecto) | no disponible | no disponible | Encoder multilingue emparejado | Apache 2.0 (segun proyecto) | Hugging Face / GitHub |
| True Friends PIXEL (mismo proyecto) | no disponible | no disponible | Encoder multilingue emparejado | Apache 2.0 (segun proyecto) | Hugging Face / GitHub |
| ModernBERT-base | ~149 M | 8192 tokens (segun documentacion publica) | Encoder principalmente ingles | Apache 2.0 | Hugging Face |

La comparativa con ModernBERT-base es aproximada: True Friends comparte arquitectura de encoder ModernBERT pero con tokenizador por caracter y cobertura multilingue de 21 lenguas, mientras que ModernBERT-base esta orientado principalmente al ingles y usa tokenizador subword.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, responder preguntas ni mantener conversaciones.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas largas.
- El tokenizador por caracter implica secuencias mas largas que con tokenizadores subword, lo que aumenta el coste computacional por texto.
- Cobertura linguistica limitada a 21 lenguas eslavas y germanicas; no incluye espanol, frances, italiano ni portugues.
- Riesgo de alucinacion no aplica en sentido generativo, pero las representaciones pueden reflejar sesgos presentes en FineWeb-2.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo esta pensado para investigacion.
- El modelo es un artefacto de investigacion con 14 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.
- Los resultados de benchmarks no estan publicados, por lo que no hay garantias cuantitativas de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-character-original-s1
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
