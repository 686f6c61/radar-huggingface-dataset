# galinilin/ESMC-600M-onnx

## Resumen

ESMC-600M-onnx es la exportación a ONNX Runtime del modelo de lenguaje de proteínas ESM C 600M, desarrollado originalmente por Chan Zuckerberg Biohub. El modelo base es un transformer encoder de 600 millones de parámetros entrenado sobre secuencias de aminoácidos para producir representaciones (embeddings) de proteínas y predicciones de residuos enmascarados. Esta versión, publicada por el usuario galinilin, permite ejecutar el modelo sin PyTorch y sin GPU, únicamente con ONNX Runtime sobre CPU, servidor o navegador mediante onnxruntime-web.

El repositorio incluye tres precisiones: fp32 (2,30 GB), fp16 (1,15 GB) e int8 con cuantización weight-only simétrica en bloques de 32 (649 MB). Según la model card, fp16 e int8 mantienen la precisión del modelo original en predicción de residuos enmascarados (64,3 % de acierto, idéntico a PyTorch fp32) y un coseno de embedding de 1,000, lo que hace de la variante int8 una opción especialmente atractiva para despliegue en entornos con recursos limitados.

La relevancia de esta ficha radica en que traslada un modelo biológico de referencia a un formato portable y ligero, con licencia MIT, sin dependencia de CUDA ni de frameworks de deep learning pesados. El contexto de entrada es la longitud de la secuencia proteica más dos tokens especiales (inicio y fin), con un vocabulario de 64 tokens que cubre los 20 aminoácidos estándar, ambigüedades y tokens especiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia ESM C) |
| Parametros totales | 600 M (modelo base ESMC-600M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | longitud de secuencia variable; entrada (batch, L+2) con tokens de inicio y fin; sin límite explícito documentado |
| Tipos de cuantizacion | fp32, fp16, int8 weight-only simétrica en bloques de 32 (MatMulNBits); int4 e int8 dinámico no incluidos |
| Idiomas soportados | no aplica (modelo de proteínas, vocabulario de 64 tokens de aminoácidos) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp32.onnx + fp32.onnx.data; fp16.onnx; int8.onnx) |

## Arquitectura y entrenamiento

El modelo base ESMC-600M es un transformer encoder de la familia ESM C (Evolutionary Scale Modeling, generación C) de Chan Zuckerberg Biohub, con 600 millones de parámetros y una dimensión de representación (hidden state) de 1152, según se deduce de la forma de salida `last_hidden_state` (batch, L+2, 1152). Está entrenado como modelo de lenguaje enmascarado sobre secuencias de proteínas: recibe `input_ids` y `attention_mask`, y produce logits de 64 dimensiones para predicción de residuos enmascarados y embeddings por residuo.

La exportación a ONNX conserva dos salidas: `logits` (batch, L+2, 64) para masked-residue prediction y `last_hidden_state` (batch, L+2, 1152) para embeddings. La variante int8 emplea cuantización weight-only simétrica con bloques de 32 mediante el operador MatMulNBits, manteniendo activaciones en fp32; la model card señala explícitamente que la cuantización dinámica int8 por defecto de ONNX Runtime (que también redondea activaciones) degrada la precisión y hace que la salida dependa del batch, por lo que no se incluye. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de embeddings de proteínas por secuencia (media de `last_hidden_state` sobre residuos) y por residuo.
- Predicción de residuos enmascarados (masked language modeling) sobre secuencias de aminoácidos.
- Inferencia sin PyTorch y sin GPU: ejecución en CPU, servidor o navegador con onnxruntime-web.
- Tres precisiones intercambiables (fp32, fp16, int8) con precisión equivalente según la model card.
- Soporte de tokenizer propio incluido en el repositorio (requiere transformers >= 5.22 para el tokenizer ESM C).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre: es un modelo de representación de proteínas, no un LLM conversacional.
- Capacidades multilingües: no aplica (vocabulario de aminoácidos).

## Casos de uso

- Predicción de propiedades de proteínas: usar el embedding medio por proteína como entrada a un clasificador o regresor (por ejemplo, estabilidad térmica, localización subcelular) en pipelines de investigación biológica.
- Anotación funcional de residuos: emplear `logits` para identificar posiciones críticas mediante predicción de residuos enmascarados, útil en análisis de mutaciones y estudios de estructura-función.
- Búsqueda y agrupamiento de proteínas: calcular embeddings por secuencia y aplicar similitud coseno o clustering para agrupar familias proteicas sin alineamiento múltiple.
- Despliegue en navegador o entornos sin GPU: ejecutar la variante int8 (649 MB) con onnxruntime-web para demos interactivas o herramientas educativas de biología computacional.
- Integración en servidores CPU de bajo coste: usar fp16 o int8 en servicios de inferencia sin CUDA, con tiempos de CPU del orden de 1-2,4 s por proteína en un CPU de 8 núcleos de Colab según la model card.
- Docencia y prototipado: ejecutar el modelo en un portátil sin GPU para enseñar representaciones de proteínas y masked language modeling, gracias a la licencia MIT y al formato ONNX portable.
- Preprocesamiento para modelos downstream: generar embeddings congelados que alimenten modelos más pequeños de predicción estructural o de interacción proteína-proteína.

## Benchmarks y rendimiento

Datos de la model card, medidos sobre 100 proteínas de cadena única del PDB publicadas a partir de 2022 (60-300 residuos, organismos modelo no patógenos), con 15 % de residuos enmascarados y las mismas posiciones para cada precisión. Tiempo de CPU por proteína con onnxruntime en un CPU de 8 núcleos de Colab (comparar solo dentro de esta tabla).

| Modelo | Tamano | Precision masked-residue | Diferencia vs PyTorch (pp) | Peor coseno de embedding | Tiempo CPU |
|---|---|---|---|---|---|
| PyTorch fp32 (referencia) | no disponible | 64,3 % | — | — | 1,22 s |
| onnx/fp32.onnx | 2,30 GB | 64,3 % | [+0,0, +0,0] | 1,000 | 0,85 s |
| onnx/fp16.onnx | 1,15 GB | 64,3 % | [-0,1, +0,1] | 1,000 | 1,06 s |
| onnx/int8.onnx | 649 MB | 64,3 % | [-0,3, +0,2] | 1,000 | 2,36 s |
| int4 weight-only (no incluido) | 362 MB | 61,4 % | [-4,2, -1,8] | 0,939 | 1,11 s |
| int8 dinámico ORT (no incluido) | 578 MB | 59,7 % | [-5,8, -3,3] | 0,942 | 0,54 s |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de proteínas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, aproximadamente 2,5 GB para fp32, 1,3 GB para fp16 y 0,7 GB para int8, más overhead de activaciones.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT); no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs consumer con 4 GB o más de VRAM; la variante int8 (649 MB) es apta para entornos muy limitados.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT), onnxruntime-web en navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en un CPU de 8 núcleos de Colab, 0,85 s (fp32), 1,06 s (fp16) y 2,36 s (int8) por proteína de 60-300 residuos; la variante int8 ahorra memoria y descarga, no tiempo, y en CPU resultó más lenta que fp32 según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMC-600M-onnx (esta ficha) | 600 M | secuencia variable (L+2) | ONNX (fp32/fp16/int8) | MIT | Hugging Face |
| biohub/ESMC-600M-hf (original) | 600 M | secuencia variable | safetensors (PyTorch) | MIT | Hugging Face |
| ESMC-300M (familia ESM C) | 300 M | secuencia variable | safetensors | MIT | Hugging Face (referencia citada en la model card) |

La model card menciona la variante ESMC-300M al discutir la pérdida de precisión de int4 (-4,4 puntos), pero no se dispone de una comparativa de rendimiento detallada entre ambos tamaños en la información proporcionada. No se dispone de datos de benchmarks comparativos con otras familias de modelos de proteínas (ESM-2, ProtBert, etc.) en la información disponible.

## Limitaciones y advertencias

- Modelo de representación de proteínas, no un LLM: no genera texto, no soporta tool calling ni agentes.
- No evaluado para uso clínico; la model card lo restringe explícitamente a investigación, análisis y docencia.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se realizó sobre proteínas del PDB, lo que puede infrarepresentar secuencias raras o de organismos no cubiertos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las predicciones de residuos enmascarados pueden ser erróneas en posiciones ambiguas o poco representadas.
- Limitaciones de contexto o idioma: la longitud de secuencia está limitada por la memoria y el coste computacional; no hay límite explícito documentado. El vocabulario es de 64 tokens de aminoácidos, no multilingüe.
- La cuantización int8 dinámica de ONNX Runtime no se incluye porque degrada la precisión y hace que la salida dependa del batch; la int4 pierde entre 1,8 y 4,2 puntos.
- La variante int8 es más lenta que fp32 en CPU según la model card; para latencia, fp32 o fp16 son preferibles.
- Requiere transformers >= 5.22 para el tokenizer ESM C.
- Licencia MIT permite uso comercial, pero se debe citar la release original de ESM C al usar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/galinilin/ESMC-600M-onnx
- Modelo base original: https://huggingface.co/biohub/ESMC-600M-hf
