# Lucasgitguy-co/LvW-Embed-GGUF

## Resumen

LvW-Embed es un modelo de embedding multimodal derivado de EmbeddingGemma 2 de Google, desarrollado por el usuario Lucasgitguy-co. Su particularidad es que incorpora un codificador visual reentrenado capaz de leer el texto contenido en imagenes, de modo que una busqueda por palabras presentes en una pagina escaneada, una captura de pantalla, una diapositiva o un cartel encuentra esa imagen con mas frecuencia. Los embeddings de texto y audio son exactamente los de EmbeddingGemma 2, ya que esos pesos no se modificaron, por lo que un indice de texto existente de EmbeddingGemma 2 sigue siendo valido y los vectores de imagen caen en el mismo espacio de 768 dimensiones.

El modelo base cuenta con 271.002.648 parametros. Esta ficha cubre la variante GGUF, pensada para llama.cpp, con el modelo de texto y el proyector visual (mmproj) en ficheros separados. La relevancia actual reside en el auge de la recuperacion documental visual (ViDoRe, OCR sobre documentos escaneados) y en la posibilidad de reutilizar infraestructura de texto ya desplegada sin reindexar.

El autor declara explicitamente que la puerta de liberacion fijada antes del entrenamiento no se supero: la mejora media en OCR quedo justo por debajo del objetivo de +5 puntos y ViDoRe documento QA empeoro con el presupuesto de 560 tokens visuales. Es, por tanto, un modelo con mejoras claras en busqueda de texto en paginas completas y parrafos, pero con regresiones medibles en algunas tareas de QA documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embedding multimodal (texto de EmbeddingGemma 2 + codificador visual reentrenado) |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de llama-server en la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (texto); BF16 y Q8_0 (mmproj) |
| Idiomas soportados | multilingue (los conjuntos OCR de evaluacion cubren 17 idiomas, incluidos chino, japones y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors, ONNX y OpenVINO en repos separados) |

## Arquitectura y entrenamiento

El modelo parte de EmbeddingGemma 2, cuyos pesos de texto y audio se conservan sin tocar (el autor verifica que son identicos bit a bit al base). Sobre esa base se reentrena unicamente el codificador visual, que aprende de dos profesores: Granite Embedding 748M vision r2 de IBM (multivector, fuerte en documentos) para texto renderizado y paginas, y Mistral Multimodal Embed 1B para fotografias con texto incrustado. La salida visual se proyecta al mismo espacio de 768 dimensiones que el texto, lo que permite mezclar vectores de imagen y de texto en un unico indice.

Los datos de entrenamiento declarados incluyen wikimedia/wikipedia, google/docci y lmms-lab-encoder/TextCaps. Los conjuntos de evaluacion OCR se generaron con renders de 400 imagenes retenidas en 17 idiomas, usando fuentes DejaVu y Liberation y articulos de Wikipedia no vistos en entrenamiento. El presupuesto de tokens visuales por imagen es configurable: 560 para paginas y escaneos, 280 para fotografias. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto con los pesos intactos de EmbeddingGemma 2.
- Embeddings de imagen en el mismo espacio de 768 dimensiones que el texto.
- Lectura de texto dentro de imagenes (OCR implicito) para recuperacion visual de documentos.
- Busqueda texto a imagen y imagen a texto (sentence-similarity, image-feature-extraction).
- Recuperacion de documentos visuales (visual-document-retrieval) y QA documental (ViDoRe).
- Soporte multilingue en las tareas de OCR evaluadas (17 idiomas).
- Compatibilidad con llama.cpp mediante ficheros GGUF separados de texto y proyector visual.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento; es un modelo de embedding, no generativo.

## Casos de uso

- Busqueda en archivos escaneados: indexar paginas de PDF escaneados con el presupuesto de 560 tokens visuales y permitir consultas por palabras del texto visible; la model card reporta R@1 de 69,75 en paginas completas frente a 62,75 del base.
- Recuperacion de parrafos en capturas y diapositivas: usar 280 tokens visuales para fragmentos de texto en imagenes; el modelo mejora el R@1 de parrafos de 83,75 a 93 respecto al base.
- Reutilizacion de indices de texto existentes: al conservar los pesos de texto de EmbeddingGemma 2, un indice ya construido sigue siendo valido y solo hay que anadir los vectores de imagen al mismo espacio de 768 dimensiones.
- Busqueda en documentacion tecnica con formulas y tablas: el modelo mejora en ArxivQA (nDCG@5 de 56,82 a 64,73) y TabFQuAD (85,49 a 89,02), util para repositorios de papers y manuales.
- Moderacion y catalogacion de imagenes con texto: detectar carteles, etiquetas o rotulos en fotografias usando el presupuesto de 280 tokens, adecuado para fotos con texto incrustado.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M ocupa 173 MB y mantiene una similitud coseno de 0,98 frente al modelo en safetensors, lo que permite ejecutarlo en CPU o en GPU de gama baja.
- Sistemas de atencion al cliente con base de conocimiento visual: combinar busqueda de texto y de capturas de pantalla en un unico indice para localizar respuestas en manuales o tickets con imagenes.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M4 con el modelo en safetensors. 280 y 560 son los presupuestos de tokens visuales por imagen.

| Test | EmbeddingGemma 2 @280 | LvW-Embed @280 | EmbeddingGemma 2 @560 | LvW-Embed @560 |
|---|---:|---:|---:|---:|
| Lineas sueltas, query → image R@1 | 99,75 | 99,75 | 99,5 | 99,5 |
| Parrafos, query → image R@1 | 83,75 | 93 | 85 | 92,75 |
| Paginas completas, query → image R@1 | 54 | 55,25 | 62,75 | 69,75 |
| Paginas completas, query → image R@5 | 82,25 | 87,75 | 87,5 | 93,5 |
| Paginas completas, image → su texto R@1 | 91 | 95,25 | 95,75 | 95,75 |
| ViDoRe DocVQA nDCG@5 | 35,31 | 34,55 | 36,34 | 31,75 |
| ViDoRe InfoVQA nDCG@5 | 75,43 | 71,52 | 79,46 | 72,66 |
| ViDoRe ArxivQA nDCG@5 | 56,82 | 64,73 | 63,93 | 66,69 |
| ViDoRe TabFQuAD nDCG@5 | 85,49 | 89,02 | 88,25 | 87,05 |
| TextCaps val, text → image R@1 | 95,5 | 96,1 | no ejecutado | no ejecutado |
| TextCaps val, image → text R@1 | 94,9 | 95,9 | no ejecutado | no ejecutado |
| COCO 1k, text → image R@1 | 75,76 | 72,78 | no ejecutado | no ejecutado |
| COCO 1k, image → text R@1 | 87,8 | 89,6 | no ejecutado | no ejecutado |
| DOCCI 1k, text → image R@1 | 99,2 | 99 | no ejecutado | no ejecutado |
| DOCCI 1k, image → text R@1 | 98,6 | 98,8 | no ejecutado | no ejecutado |
| OCR medio, query → image R@1 | 79,17 | 82,67 | 82,42 | 87,33 |
| ViDoRe medio nDCG@5 | 63,26 | 64,95 | 67 | 64,54 |

Puerta de liberacion fijada antes del entrenamiento: fallo en OCR a 280 (82,67 frente a 84,17 requerido), fallo en OCR a 560 (87,33 frente a 87,42), paso en ViDoRe a 280 (64,95 frente a 63,26), fallo en ViDoRe a 560 (64,54 frente a 67), paso en COCO 1k (81,19 frente a 80,78), paso en TextCaps val (96 frente a 95,2) y paso en identidad bit a bit de pesos de texto y audio.

Paridad GGUF frente a safetensors al mismo presupuesto (similitud coseno): BF16 + mmproj BF16 da 1,0 en pagina renderizada, 0,989 en una linea sobre imagen ancha y 1,0 en texto; Q8_0 + mmproj Q8_0 da 0,9997, 0,989 y 0,99995; Q4_K_M + mmproj Q8_0 da 0,98, 0,97 y 0,995.

## Requisitos de hardware

- VRAM estimada: el fichero de texto Q4_K_M ocupa 173 MB y el mmproj Q8_0 529 MB; en BF16 el conjunto suma aproximadamente 1,47 GB. La memoria real de inferencia depende del contexto y del numero de imagenes procesadas.
- GPU recomendadas: el autor ejecuto las pruebas en un Apple M4 y los profesores en una NVIDIA L40S; no se especifican requisitos minimos de GPU en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano de los ficheros (menos de 2 GB en total en BF16), es apto para tarjetas de gama media y para CPU.
- Opciones de despliegue: llama.cpp mediante llama-server con `--embedding` y `--mmproj`; el autor publica tambien variantes ONNX y OpenVINO en repos separados, y el modelo safetensors es compatible con sentence-transformers.
- Parametros de ejecucion recomendados: `--image-min-tokens 560 --image-max-tokens 560 -c 8192 -ub 8192 -b 8192` para paginas y escaneos, y 280 para fotografias.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Embed | 271 M | 8192 tokens | Embedding multimodal con OCR implicito | Apache 2.0 | GGUF, safetensors, ONNX, OpenVINO |
| EmbeddingGemma 2 (base) | 271 M | no disponible | Embedding de texto y audio sin lectura de texto en imagen | no disponible | Hugging Face |
| Granite Embedding 748M vision r2 | 748 M | no disponible | Embedding visual multivector, fuerte en documentos | no disponible | Hugging Face |
| Mistral Multimodal Embed 1B | 1 B | no disponible | Embedding multimodal para fotos con texto | no disponible | Hugging Face |

En la comparativa de profesores publicada por el autor, EmbeddingGemma 2 @280 obtiene 99,75 / 83,5 / 53,75 en lineas, parrafos y paginas (R@1), 63,33 en ViDoRe medio, 95,5 en TextCaps t→i, 75,56 en COCO t→i y 99,3 en DOCCI t→i. Los datos completos de Granite y Mistral no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- La puerta de liberacion fallo: la mejora media en OCR no alcanza el objetivo de +5 puntos y ViDoRe documento QA empeora a 560 tokens (31,75 frente a 36,34 del base en DocVQA; 72,66 frente a 79,46 en InfoVQA).
- Regresion en COCO text → image R@1 (72,78 frente a 75,76 del base) y ligera bajada en DOCCI text → image (99 frente a 99,2).
- El modelo no es generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El rendimiento depende criticamente del presupuesto de tokens visuales; sin fijar `--image-min-tokens` y `--image-max-tokens`, llama.cpp elige su propio valor y la similitud cae (0,90 frente al modelo a 280 en la prueba del autor).
- La paridad GGUF no es exacta: Q4_K_M + mmproj Q8_0 baja a 0,97 de coseno en imagenes con una linea de texto.
- Riesgo de alucinacion en la recuperacion: al ser un modelo de similitud, puede devolver imagenes con texto parcialmente coincidente aunque no contengan la consulta exacta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google y el autor no detalla restricciones adicionales derivadas de los profesores Granite y Mistral.
- No se han publicado datos de sesgo; el entrenamiento con Wikipedia y conjuntos de imagenes puede heredar sesgos de esas fuentes.
- El soporte multilingue se limita a los 17 idiomas de los conjuntos OCR evaluados; no se especifica cobertura mas amplia.

## Enlaces

- Modelo GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF
- Modelo safetensors: https://huggingface.co/Lucasgitguy-co/LvW-Embed
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Profesor Granite: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Profesor Mistral: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
