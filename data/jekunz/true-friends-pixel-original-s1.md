# jekunz/true-friends-pixel-original-s1

## Resumen

True Friends (PIXEL, original, seed 1) es un codificador de texto basado en píxeles desarrollado por Jenny Kunz, publicado como parte del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). No es un modelo generativo, sino un encoder tipo BERT preentrenado con enmascaramiento al 25 % que representa el texto renderizado como imagen, en lugar de tokens o caracteres.

El modelo cuenta con 111.655.680 parámetros, 12 capas, 768 unidades ocultas, 12 cabezas de atención y RoPE. Se entrenó durante 100.000 pasos con 256 fragmentos por paso sobre FineWeb-2 (y FineWeb para inglés) en 21 idiomas eslavos y germánicos, lo que lo convierte en una herramienta especializada para investigar alineamiento cross-lingual y representaciones a nivel de píxel.

Su relevancia radica en que forma parte de un conjunto emparejado de encoders (PIXEL, subword y carácter) que permite comparar directamente cómo distintos tipos de tokenización afectan al alineamiento entre palabras similares en lenguas relacionadas. La licencia Apache 2.0 y el tamaño reducido (0,4 GB en el repositorio) facilitan su reproducción y experimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (estilo BERT) con RoPE sobre entrada renderizada como imagen (PIXEL) |
| Parámetros totales | 111.655.680 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el preentrenamiento usa fragmentos de 256 chunks por paso; la longitud exacta de secuencia no se especifica) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | 21: pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 dimensiones ocultas, 12 cabezas de atención y codificación posicional rotatoria (RoPE). A diferencia de los encoders basados en subwords o caracteres, la entrada se renderiza como imagen de texto mediante el renderizador adaptativo de la librería `mpixel`, con parches de 16 píxeles y tamaño de fuente 12, usando la fuente Noto Sans fijada (ver `pretraining/font_alias.py` en el repositorio de código).

El preentrenamiento emplea enmascaramiento al 25 % durante 100.000 pasos, con 256 fragmentos por paso, sobre datos de FineWeb-2 (FineWeb para inglés) en 21 lenguas eslavas y germánicas. El modelo forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y carácter) del mismo estudio, diseñados para comparar el alineamiento cross-lingual de palabras similares según el tipo de tokenización. No se documentan fases de RLHF, DPO ni ajuste fino supervisado en la información disponible.

## Capacidades

- Codificación de texto renderizado como imagen para obtener representaciones vectoriales (embeddings) a nivel de secuencia o token visual.
- Representaciones cross-lingual alineadas entre 21 idiomas eslavos y germánicos, orientadas a palabras similares (cognados y falsos amigos).
- Preentrenamiento con enmascaramiento al 25 %, lo que permite su uso como base para tareas de comprensión (clasificación, NER, similitud semántica) tras ajuste fino.
- No es un modelo generativo: no produce texto ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.
- Capacidad multilingüe limitada a las 21 lenguas listadas (eslavas y germánicas); no se incluye español.

## Casos de uso

- Investigación en alineamiento cross-lingual: el modelo sirve para medir la similitud de representaciones de palabras cognadas entre, por ejemplo, polaco y checo, comparando los resultados con los encoders subword y carácter del mismo estudio.
- Estudio de tokenización basada en píxeles: permite evaluar cómo la representación visual del texto afecta a la transferencia entre lenguas relacionadas frente a tokenizadores subword.
- Detección de falsos amigos entre lenguas eslavas: tras ajuste fino con pares etiquetados, el encoder puede clasificar pares de palabras como cognados o falsos amigos.
- Similitud semántica multilingüe en lenguas eslavas y germánicas: generación de embeddings para búsqueda o agrupamiento de documentos en polaco, checo, ruso, alemán, sueco, etc.
- Clasificación de texto de bajo recurso: al cubrir lenguas como luxemburgués, afrikáans o macedonio, puede servir de base para tareas de clasificación con pocos datos etiquetados.
- Reproducción de experimentos académicos: el repositorio de código y el seed fijo (seed 1) permiten reproducir los resultados del paper y comparar variantes del renderizador o de la fuente.
- Análisis de robustez a la fuente tipográfica: al fijar Noto Sans en el entrenamiento, el modelo permite estudiar la sensibilidad de los encoders PIXEL a cambios de fuente y tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión completa (111,7 M de parámetros en fp32 ocupan unos 447 MB); en fp16/bf16 alrededor de 225 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained` tras instalar `mpixel` desde https://github.com/ilkerkesen/mpixel. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo y no hay pesos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de entrada | Idiomas | Licencia |
|---|---|---|---|---|---|
| True Friends PIXEL (este) | 111,7 M | No disponible | Imagen de texto (píxeles) | 21 eslavas y germánicas | Apache 2.0 |
| Encoder subword del mismo estudio | No disponible | No disponible | Subwords | 21 eslavas y germánicas | No disponible |
| Encoder carácter del mismo estudio | No disponible | No disponible | Caracteres | 21 eslavas y germánicas | No disponible |
| mBERT (referencia) | ~178 M | 512 tokens | Subwords | 104 idiomas | Apache 2.0 |

La comparativa directa más relevante es con los otros dos encoders del mismo paper (subword y carácter), que comparten datos de entrenamiento y configuración pero difieren en el tipo de tokenización. No se dispone de cifras de rendimiento para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generación de texto, chat ni razonamiento multi-paso.
- El preentrenamiento solo cubre 21 lenguas eslavas y germánicas; el español no está incluido, por lo que su rendimiento en castellano no está garantizado.
- La entrada debe renderizarse con el renderizador adaptativo de `mpixel` (parches de 16 px, fuente 12, Noto Sans fijada); usar otra configuración de renderizado puede degradar las representaciones.
- Al ser un encoder preentrenado con enmascaramiento, requiere ajuste fino para tareas concretas; no se han publicado evaluaciones de rendimiento en benchmarks estándar.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb, no evaluados en la model card.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo no está pensado para aplicaciones en producción sin validación previa.
- El número de descargas (14) y likes (0) indica un uso muy limitado y poca validación comunitaria.
- No se documentan cuantizaciones ni formatos alternativos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-original-s1
- Paper: https://arxiv.org/abs/2612.19027
- Repositorio de código: https://github.com/jekunz/true-friends
- Librería mpixel: https://github.com/ilkerkesen/mpixel
