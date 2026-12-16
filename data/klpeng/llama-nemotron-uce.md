# klpeng/llama-nemotron-uce

## Resumen

Llama Nemotron UCE es un modelo de codificacion de conceptos (Universal Concept Encoder) que transforma texto en un vector binario disperso sobre 64.735 conceptos con nombre. Lo publica el usuario klpeng sobre el backbone congelado `nvidia/llama-embed-nemotron-8b`, e incluye una cabeza lineal filtrada de conceptos junto con un diccionario de conceptos. Cada columna de salida se corresponde con `model.concept_dict[column_id]`, lo que permite interpretar directamente las activaciones del modelo en terminos semanticos.

Su relevancia radica en que convierte un modelo de embeddings de 8.000 millones de parametros en una herramienta de interpretabilidad y extraccion de caracteristicas: en lugar de vectores densos opacos, devuelve un conjunto de conceptos activos con etiquetas legibles, util para analisis de corpus, auditoria de modelos y clasificacion interpretable. La release usa atencion causal (no bidireccional) para reproducir los embeddings historicos con los que se entreno la cabeza de conceptos, y los resultados medidos aplican a esta variante.

El modelo se distribuye con licencia `customized-nscl-v1` (NSCl), orientada a investigacion no comercial, con un repositorio de 16,1 GB que incluye backbone, cabeza y diccionario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama) con atencion causal, backbone congelado `nvidia/llama-embed-nemotron-8b` mas cabeza lineal de conceptos |
| Parametros totales | Backbone de 8B (aprox. 8.000 millones) mas cabeza lineal; total exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Truncado a 10.000 caracteres y despues a 256 tokens (limite de entrenamiento) |
| Tipos de cuantizacion | No disponible (la referencia usa fp16 en CUDA y float32 en CPU; la cabeza siempre en float32) |
| Idiomas soportados | No disponible |
| Licencia | `customized-nscl-v1` (NSCl, uso no comercial en investigacion) |
| Formato de pesos | Safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo combina un backbone textual congelado `nvidia/llama-embed-nemotron-8b` (familia Llama, atencion causal) con una cabeza lineal filtrada que proyecta la representacion del texto sobre 64.735 conceptos. La salida se ordena por logits en float32, se retienen los 128 conceptos con mayor puntuacion y se activa un concepto cuando la sigmoid supera estrictamente 0,91293. Ese umbral se fijo antes de la anotacion de test y coincide con la tasa media de activacion del profesor Gemini sobre 1,7 millones de textos de validacion.

Los conceptos se organizan en tres categorias: contenido semantico (39.605 conceptos, IDs 0-39604), patrones lexicos (21.093, IDs 39605-60697) y lenguaje y estructura (4.037, IDs 60698-64734). El archivo `concept_id_mapping.csv` mapea cada columna nueva a su coordenada original en un espacio de 80.513 conceptos y a la feature historica del profesor. Las categorias reutilizan clasificaciones guardadas de Gemma sobre etiquetas y descripciones, por lo que son interpretaciones automatizadas y pueden ser imperfectas. La prevalencia por concepto se calcula sobre 89.827.558 filas de corpus del profesor Gemini.

Una innovacion destacable es la doble salida: binaria (matriz CSR booleana de SciPy) y continua (puntuaciones sigmoid en float32 CSR, top 128). Ademas, el diccionario de conceptos puede cargarse sin Torch ni pesos, solo con la biblioteca estandar de Python.

## Capacidades

- Codificacion de texto a vector binario disperso sobre 64.735 conceptos con etiquetas legibles.
- Salida continua con puntuaciones sigmoid (no calibradas como probabilidades) para ranking y explicacion (`model.explain`).
- Diccionario de conceptos con etiqueta, discusion, ID original, feature historica del profesor, categoria, rango y fidelidad F1 guardada.
- Consulta de prevalencia historica por concepto sobre el corpus del profesor.
- Procesamiento por lotes con `encode_iter` sin retener todas las salidas en memoria.
- Carga ligera del diccionario sin dependencias de Torch, Transformers ni SciPy.
- No es un modelo generativo: no hace chat, tool calling ni razonamiento multi-paso; es un codificador de conceptos.

## Casos de uso

- Analisis de corpus a gran escala: codificar millones de textos en vectores binarios dispersos de 64.735 dimensiones permite agregar frecuencias por concepto y detectar temas dominantes sin modelos densos costosos.
- Auditoria de sesgos y contenido: al disponer de conceptos etiquetados y su prevalencia historica, se pueden medir tasas de activacion de conceptos sensibles en un conjunto de textos y compararlas con la linea base del corpus.
- Clasificacion interpretable: usar los conceptos activos como caracteristicas de entrada para clasificadores ligeros, con la ventaja de que cada feature tiene un nombre y una descripcion.
- Filtrado y moderacion de textos: activar conceptos de categorias concretas para marcar documentos que superen umbrales definidos por el usuario (`threshold=0.95`, por ejemplo).
- Investigacion en interpretabilidad: analizar que conceptos se activan ante prompts o textos concretos y comparar la variante causal con la bidireccional prevista.
- Recuperacion semantica explicable: indexar documentos por sus conceptos activos y recuperar por coincidencia de conceptos con trazabilidad completa.
- Extraccion de rasgos lexicos y estructurales: los 21.093 conceptos de patrones lexicos y los 4.037 de lenguaje y estructura permiten caracterizar estilo y forma del texto de manera automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados medidos para la variante de atencion causal, pero no incluye cifras de benchmarks en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: el backbone de 8B en fp16 requiere del orden de 16 GB de VRAM, mas la cabeza lineal en float32; la model card indica que un dispositivo CUDA necesita espacio para el backbone de 8B y la cabeza.
- CPU: la inferencia en CPU usa float32 y necesita aproximadamente 32 GB solo para los pesos del backbone.
- GPU recomendadas: no disponibles de forma explicita; por tamano, encajan A100, H100, L40S o GPUs consumer de 24 GB en fp16.
- Cabe en GPU consumer: si, en modelos de 24 GB o superiores (RTX 3090/4090) en fp16; en GPUs de 16 GB no hay margen para backbone mas cabeza.
- Despliegue: no usa vLLM, llama.cpp, Ollama ni TGI; se ejecuta con el cargador propio `UCENemotron` y las versiones fijadas de Transformers 4.57.1, Sentence Transformers 5.4.0 y Tokenizers 0.22.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama Nemotron UCE | 8B backbone + cabeza | 256 tokens (10.000 caracteres) | Vector binario/continuo de 64.735 conceptos | customized-nscl-v1 (no comercial) | Hugging Face |
| nvidia/llama-embed-nemotron-8b | 8B | No disponible | Embedding denso | No disponible | Hugging Face |
| UCE clasico (Universal Concept Encoder) | No disponible | No disponible | Vector de conceptos disperso | No disponible | No disponible |
| Modelos de embeddings abiertos de 7-8B (familia BGE, E5) | 7-8B | Variable | Embedding denso | MIT/Apache en algunos casos | Hugging Face |

La diferencia clave frente a los modelos de embeddings densos es la salida dispersa e interpretable con etiquetas, a cambio de un contexto muy corto (256 tokens) y de una licencia no comercial.

## Limitaciones y advertencias

- Licencia `customized-nscl-v1` con restriccion de uso no comercial en investigacion; revisar el archivo LICENSE antes de cualquier uso en produccion.
- Contexto muy limitado: truncado a 10.000 caracteres y despues a 256 tokens, lo que restringe el analisis de documentos largos.
- Atencion causal en esta release: los resultados medidos no aplican a la atencion bidireccional prevista; cambiarla exigiria regenerar embeddings y reentrenar la cabeza.
- Las puntuaciones sigmoid continuas no son probabilidades calibradas.
- Las categorias de conceptos provienen de clasificaciones automatizadas de Gemma y pueden ser imperfectas.
- Las puntuaciones en CPU y CUDA pueden diferir cerca de los umbrales.
- Riesgo de sesgo heredado del backbone y del profesor Gemini usado para generar las etiquetas.
- No es un modelo generativo: no sirve para chat, generacion de codigo ni agentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- Idiomas soportados no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klpeng/llama-nemotron-uce
- Backbone base: https://huggingface.co/nvidia/llama-embed-nemotron-8b
