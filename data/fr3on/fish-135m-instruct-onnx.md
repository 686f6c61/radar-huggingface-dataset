# fr3on/Fish-135M-Instruct-ONNX

## Resumen

Fish-135M-Instruct-ONNX es la exportación a formato ONNX del modelo de lenguaje Fish-135M-Instruct, un transformer decoder-only de 135 millones de parámetros desarrollado por el usuario fr3on. El modelo base está orientado a instrucciones y, según la model card, incluye soporte específico para texto en árabe, que debe normalizarse antes de la tokenización. Esta variante ONNX mantiene los pesos en precisión completa (fp32) y está diseñada para inferencia en CPU mediante ONNX Runtime.

La relevancia de esta ficha radica en que se trata de un modelo muy pequeño (135M), con un grafo exportado que implementa decodificación autoregresiva token a token con caché de atención explícita (past_k/past_v por capa) y salida restringida a los 64 logits más altos. Según el autor, alcanza unos 72 tokens/s en 4 núcleos de un Intel Xeon Sapphire Rapids con ONNX Runtime. El repositorio ocupa 0,6 GB y contiene un único archivo ONNX y el tokenizador.

La información disponible es limitada: no se publican detalles de entrenamiento, benchmarks, idiomas soportados ni parámetros de arquitectura más allá de los inferibles del grafo (16 capas, 12 cabezas de atención, dimensión de cabeza 64, RoPE con base 10000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferido del grafo ONNX: 16 capas, 12 cabezas, dim. de cabeza 64, RoPE base 10000) |
| Parametros totales | 135 millones (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (el autor indica que una versión int8 era más rápida pero alteraba más las respuestas y no se incluye) |
| Idiomas soportados | no disponible (la model card menciona normalización específica para árabe) |
| Licencia | fish-135m-instruct-research (licencia de investigación, `license: other`) |
| Formato de pesos | ONNX (`fish_dec_fp32.onnx`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El grafo ONNX corresponde a un transformer decoder-only con 16 capas, 12 cabezas de atención y dimensión de cabeza 64, con codificación posicional rotatoria (RoPE) de base 10000. La exportación es de un token por llamada: las entradas son `input_ids` con forma `[1,1]`, `cos` y `sin` con forma `[1,1,1,64]` para la posición, y `past_k_i`/`past_v_i` con forma `[1,12,T,64]` para cada una de las 16 capas. Las salidas son `top_v` y `top_i` (los 64 logits más altos y sus identificadores de token) junto con `present_k_i`/`present_v_i` para actualizar la caché.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas más allá de la propia exportación ONNX. El prompt debe formatearse como `User: {prompt}\nAssistant: ` y el texto en árabe debe normalizarse siguiendo el script `fish_normalize.py` del repositorio original antes de tokenizar.

## Capacidades

- Generación de texto autoregresiva token a token mediante ONNX Runtime.
- Modelo ajustado a instrucciones (sufijo Instruct), con formato de prompt conversacional simple (`User:` / `Assistant:`).
- Soporte específico para texto en árabe, con normalización previa obligatoria.
- Inferencia en CPU sin necesidad de GPU, con caché de atención explícita entre llamadas.
- Salida restringida a los 64 logits más altos por paso (top-k fijo en el grafo).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en CPU de bajo coste: el modelo puede desplegarse en servidores sin GPU usando ONNX Runtime, con un rendimiento reportado de unos 72 tokens/s en 4 núcleos Xeon Sapphire Rapids, adecuado para entornos con restricciones de hardware.
- Procesamiento de texto en árabe en entornos locales: gracias a la normalización específica documentada, puede emplearse para tareas de generación o reescritura de texto en árabe en dispositivos sin acelerador.
- Prototipado de pipelines de decodificación: al exponer explícitamente la caché de atención (past_k/past_v) y los logits top-64, es útil para experimentar con estrategias de muestreo, decodificación especulativa o integración en motores propios.
- Educación e investigación sobre transformers pequeños: con 135M de parámetros y un grafo ONNX inspeccionable, sirve para estudiar el funcionamiento interno de un decoder con RoPE y caché KV.
- Asistentes conversacionales ligeros en aplicaciones de escritorio o embebidas: el formato de prompt `User:`/`Assistant:` permite integrarlo en interfaces simples donde no se requiere un modelo grande.
- Evaluación comparativa de exportaciones ONNX: puede usarse como referencia para medir el impacto de la cuantización (fp32 frente a int8) en calidad y velocidad en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento proporcionado por el autor es de inferencia: aproximadamente 72 tokens/s en 4 núcleos de un Intel Xeon (Sapphire Rapids) con ONNX Runtime, en fp32.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en fp32 los pesos de 135M ocupan aproximadamente 0,54 GB, más la caché KV (16 capas × 12 cabezas × 64 de dimensión × 2 × longitud de contexto × 4 bytes).
- GPU recomendadas: no disponible; el modelo está exportado para CPU, aunque un runtime ONNX con proveedor CUDA podría ejecutarlo.
- Cabe en GPU consumer: sí, por tamaño (menos de 1 GB en fp32), aunque no se documenta soporte GPU.
- Opciones de despliegue: ONNX Runtime (documentado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~72 tokens/s en 4 núcleos Intel Xeon Sapphire Rapids con ONNX Runtime (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fish-135M-Instruct-ONNX | 135M | no disponible | fish-135m-instruct-research | ONNX fp32 | Exportación CPU, soporte árabe |
| SmolLM-135M | 135M | 2K (según versión) | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar; datos no verificados en esta ficha |
| Qwen2.5-0.5B | 500M | 32K | Apache 2.0 | safetensors, GGUF | Mayor tamaño y contexto; licencia permisiva |

No se dispone de datos de benchmarks del modelo Fish-135M-Instruct-ONNX que permitan una comparación cuantitativa con estas alternativas; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Licencia de investigación (`fish-135m-instruct-research`): el uso comercial puede estar restringido; debe revisarse el archivo `LICENSE` antes de cualquier despliegue en producción.
- Tamaño muy reducido (135M): capacidad limitada de razonamiento, conocimiento factual y coherencia en contextos largos.
- Riesgo de alucinación elevado, propio de modelos de este tamaño.
- Longitud de contexto no documentada; la caché KV debe gestionarse manualmente en el bucle de inferencia.
- El texto en árabe requiere normalización previa con `fish_normalize.py`; omitirla puede degradar la calidad de las respuestas.
- La salida está restringida a los 64 logits más altos, lo que limita estrategias de muestreo que requieran la distribución completa.
- No se documentan idiomas soportados ni sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- No se incluye versión int8 porque, según el autor, alteraba más las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/fr3on/Fish-135M-Instruct-ONNX
- Modelo base: https://huggingface.co/fr3on/Fish-135M-Instruct
