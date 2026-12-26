# finisher-editor/finisher-siglip2-base-patch16-224-text-onnx

## Resumen
`finisher-editor/finisher-siglip2-base-patch16-224-text-onnx` es la torre de texto de SigLIP 2 base (variante patch 16 a 224 px) convertida a ONNX en pesos fp16 y publicada por `finisher-editor` como pieza del plugin `@finisher/search` de Finisher. El modelo convierte una frase en un vector de 768 dimensiones comparable mediante similitud coseno con el vector de una imagen generado por la torre visual (repo hermano `finisher-siglip2-base-patch16-224-image-onnx`), lo que permite búsqueda texto-a-ventana en vídeo.

No es un modelo generativo: es un extractor de características de 16 K de contexto, con tokenizador de 64 posiciones y salida de embedding no normalizado. Su relevancia es de infraestructura: ofrece un export ONNX reproducible (opset 17, fp16 en disco y fp32 en cómputo) que reproduce la salida del original en PyTorch con una coseno mínima de 0,9999997 sobre 302 entradas en 20 idiomas.

Los idiomas no están declarados en la ficha del repo, aunque el autor midió cuatro lenguas (inglés, español, alemán y ucraniano) sobre 52 consultas en 142 clips de ocho películas abiertas. El modelo base es `google/siglip2-base-patch16-224`, bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (torre de texto SigLIP 2 base, ViT-16@224 en la torre de imagen del modelo original); export ONNX opset 17 |
| Parametros totales | No disponible para la torre de texto aislada; el repo `google/siglip2-base-patch16-224` pesa 1.500.800.904 bytes en `model.safetensors` (conjunto texto + imagen) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 64 tokens (63 piezas + `<eos>`, rellenado con `<pad>` hasta 64) |
| Tipos de cuantizacion | Pesos fp16 (redondeados desde fp32) en disco; cómputo del grafo en fp32; sesgos y valores de normalización en fp32 |
| Idiomas soportados | No declarados en la ficha del repo; medidos inglés, español, alemán y ucraniano |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`, inseparables) |

Otros datos técnicos: dimensión de salida 768, entrada `tokens` int64 `[1, 64]`, salida `vector` fp32 `[1, 768]`, tamaño del repo 0,6 GB, librería `onnx`, pipeline `feature-extraction`.

## Arquitectura y entrenamiento
La torre de texto es un transformer que produce el vector agrupado (pooled) del modelo SigLIP 2 base de Google. La conversión aísla únicamente esta mitad: las matrices de pesos grandes se guardan en fp16 y se ensanchan a fp32 dentro del grafo, que calcula en fp32; sesgos y valores de normalización permanecen en fp32. No hay decodificación especulativa ni mecanismos de atención lineal: el export es una traducción directa de safetensors a ONNX.

No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF/DPO. El paper citado (arXiv 2502.14786) indica que la mezcla de datos de entrenamiento incluye técnicas de debiasing y que el 90 % de los pares de entrenamiento provienen de páginas web en inglés. El preprocesado del texto es propio de esta conversión: normalización Unicode NFC, minúsculas letra a letra (el sigma final griego permanece como `σ`, a diferencia de `str.lower()` de Python), troceado con `tokenizer.model` y truncado a 63 piezas.

## Capacidades
- Extracción de embeddings de texto para alineación texto-imagen (búsqueda semántica de contenido visual mediante similitud coseno con la torre de imagen).
- Búsqueda texto-a-momento en vídeo: el plugin `@finisher/search` compara la frase tecleada con el vector de cada fotograma o clip.
- Multilingüe a nivel de representación (inglés, español, alemán y ucraniano medidos).
- Robustez ante entradas heterogéneas: el autor comparó 302 entradas que incluyen emoji, caracteres de control y textos largos.
- No dispone de generación de texto, tool calling, function calling, modo agente, visión directa ni audio en esta torre.
- No hay modo "thinking" ni etiquetas think en este modelo.

## Casos de uso
- Búsqueda semántica en archivos de vídeo: indexar cada clip con la torre de imagen y consultar en lenguaje natural; el autor midió 47 de 52 consultas respondidas entre los primeros cinco clips sobre 142 fragmentos de ocho películas abiertas.
- Recuperación de fotogramas concretos en producción audiovisual (localizar tomas de un objeto o escena por descripción), dado que la coincidencia emplea coseno entre vectores de 768 dimensiones y no reglas manuales.
- Recomendación multimodal: usar el vector de texto como clave de consulta contra un catálogo preindexado de imágenes o vídeos.
- Etiquetado asistido de material audiovisual: asociar descripciones libres de editores con frames concretos antes de una revisión humana.
- Filtrado de contenido en pipelines de búsqueda: comparar embeddings de consulta y material almacenado para descartar coincidencias débiles, teniendo en cuenta la limitación conocida sobre el umbral (80 milésimas).
- Despliegue ligero en entornos con ONNX Runtime en lugar de PyTorch: un único grafo opset 17 sin dependencias de red de PyTorch, apto para servicios de extracción de características.
- Búsqueda en castellano: en la evaluación del autor, 13 de 13 consultas en español quedaron respondidas entre los cinco primeros resultados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos publicados son la fidelidad del export y una evaluación propia sobre 52 consultas y 142 clips:

| Medicion | Valor |
|---|---|
| Coseno mínima entre original PyTorch fp32 y ONNX (302 entradas, 20 idiomas) | 0,9999997 (límite aceptado 0,9999) |
| Diferencia máxima por componente con vectores normalizados | 0,00015 |
| Consultas respondidas en el top-5 (todas) | 47 de 52 |
| Inglés | 13 de 13 |
| Español | 13 de 13 |
| Alemán | 12 de 13 |
| Ucraniano | 9 de 13 |
| Consultas sin correspondencia real (8) que devolvieron resultado con umbral 0,08 | 7 de 8 |

Estos datos no son un benchmark independiente: las películas son siete de ocho animadas, hubo un único anotador, una consulta versa sobre dos puntos y el fp16 se eligió con las mismas consultas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,6 GB con pesos fp16, por lo que la inferencia cabe con holgura en una GPU de 4 GB, y en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles recomendaciones del autor; por tamaño, cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente, y A100/H100 son innecesarias para un grafo de esta talla.
- Cabe en GPU consumer: sí, dado el tamaño del paquete (0,6 GB) y el cómputo en fp32 de un modelo base con secuencia fija de 64 tokens.
- Opciones de despliegue: ONNX Runtime o cualquier runtime compatible con ONNX opset 17; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito extra: el tokenizador no se distribuye en el repo; hay que descargar `tokenizer.model` (4.241.003 bytes, SHA-256 `61a7b147390c64585d6c3543dd6fc636906c9af3865a5548f27f31aee1d4c8e2`) del commit `75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2` de `google/siglip2-base-patch16-224`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| finisher-siglip2-base-patch16-224-text-onnx | No disponible (repo 0,6 GB, torre de texto) | 64 tokens | Apache-2.0 | ONNX, solo torre de texto, tokenizador fuera del repo |
| google/siglip2-base-patch16-224 (original) | 1.500.800.904 bytes en safetensors | 64 tokens | Apache-2.0 | Safetensors en Hugging Face, PyTorch |
| finisher-siglip2-base-patch16-224-image-onnx | No disponible | No aplica (torre de imagen) | No disponible en la información proporcionada | ONNX, repo hermano |
| Otros modelos de feature extraction comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Siempre existe un vecino más cercano aunque nada encaje: con el umbral que distribuye Finisher (0,08), 7 de 8 consultas sin correspondencia real devolvieron resultados.
- Los pesos fp16 se eligieron con las mismas 52 consultas de la evaluación, de modo que esta no valida la decisión de forma independiente.
- Lee mal palabras dentro de imágenes; el conteo, la izquierda y la derecha y los objetos pequeños en planos generales son debilidades conocidas.
- Trunca todo texto a 63 piezas: el restante no se lee.
- El 90 % de los pares de entrenamiento originales son páginas web en inglés; solo se midieron cuatro idiomas y no hay medición en castellano fuera de las 13 consultas de esa evaluación.
- El paper indica técnicas de debiasing en la mezcla de datos, pero la búsqueda puede devolver estereotipos.
- La salida no es de norma unitaria: debe normalizarse antes de comparar.
- `model.onnx` y `model.onnx.data` deben permanecer en la misma carpeta.
- El tokenizador está bajo términos de uso de Gemma según el paper (arXiv 2502.14786), pero Google no se ha pronunciado sobre su aplicación a la copia incluida en SigLIP2; la Apache-2.0 de este repo no cubre el tokenizador. Revisar las condiciones de Google antes de redistribuirlo.
- No es una conversión revisada por Google: el autor original no respalda, fabricó ni revisó este export.
- Aspecto legal: la advertencia sobre el tokenizador no constituye asesoramiento legal según el propio autor.

## Enlaces
- Repo Hugging Face: https://huggingface.co/finisher-editor/finisher-siglip2-base-patch16-224-text-onnx
- Torre de imagen asociada: https://huggingface.co/finisher-editor/finisher-siglip2-base-patch16-224-image-onnx
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Commit analizado del modelo base: https://huggingface.co/google/siglip2-base-patch16-224/tree/75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2
- Tokenizador (`tokenizer.model`, 4.241.003 bytes, SHA-256 `61a7b147390c64585d6c3543dd6fc636906c9af3865a5548f27f31aee1d4c8e2`): https://huggingface.co/google/siglip2-base-patch16-224/resolve/75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2/tokenizer.model
- Paper de SigLIP 2: arXiv 2502.14786
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Copias del tokenizador en `google/gemma-2b` y `google/gemma-2-2b` (mencionadas por el autor): https://huggingface.co/google/gemma-2b, https://huggingface.co/google/gemma-2-2b
- Script de conversión: `scripts/models/convert/siglip2.py`, commit `d01a7136a6318b47443baaca23af674994c29947` del repositorio de Finisher (URL del repo no disponible)
- Los resultados web encontrados (finishers.com, finisherpix.com, thefinisher.com) corresponden a servicios de running y detailing de coches, ajenos a este modelo y no relacionados.
