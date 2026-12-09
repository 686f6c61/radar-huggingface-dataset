# nathanb1/scm-e5-small-v2-onnx

## Resumen

`nathanb1/scm-e5-small-v2-onnx` es una exportación a formato ONNX del modelo de embeddings `intfloat/e5-small-v2`, publicada por el usuario nathanb1. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos para su uso con la herramienta SCM (concretamente mediante el comando `scm encoders pull`). El modelo subyacente, E5-small-v2, es un encoder de frases basado en la familia de transformers MiniLM/BERT small, desarrollado por Microsoft Research (equipo de Furu Wei) dentro del trabajo *Text Embeddings by Weakly-Supervised Contrastive Pre-training*.

La relevancia de esta ficha radica en que permite desplegar un encoder de texto ligero en entornos que consumen ONNX Runtime en lugar de PyTorch, lo que facilita la inferencia en CPU, dispositivos de borde y pipelines con dependencias mínimas. El modelo base tiene aproximadamente 33 millones de parámetros y genera embeddings de 384 dimensiones, adecuados para búsqueda semántica, clustering y recuperación de información a pequeña y media escala.

El repositorio es muy pequeño (0,1 GB), no registra descargas ni likes y no declara idiomas soportados de forma explícita. La licencia es MIT, heredada del modelo original y del código de Microsoft Research.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia BERT small / MiniLM), exportado a ONNX (opset 17) |
| Parámetros totales | Aproximadamente 33 millones (heredados de e5-small-v2; no verificado en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base e5-small-v2 admite 512 tokens) |
| Tipos de cuantización | No disponible (solo se distribuye `model.onnx` sin variantes cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), más `tokenizer.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del encoder `intfloat/e5-small-v2`, que a su vez se basa en una arquitectura transformer tipo BERT small (12 capas, dimensión oculta 384, 12 cabezas de atención). El entrenamiento original de E5 sigue la metodología de preentrenamiento contrastivo débilmente supervisado descrita en el paper arXiv:2212.03533: se parte de pares texto-texto extraídos de datos web y se afina con objetivos contrastivos, usando prefijos como `query:` y `passage:` para distinguir consultas de documentos en tareas de recuperación.

La exportación a ONNX se realizó con opset 17. Según la model card, el vocabulario del tokenizer se mantiene idéntico al original, pero los ajustes de padding y truncation difieren. El repositorio incluye un `manifest.json` con detalles de exportación y paridad, aunque su contenido no se detalla en la información disponible. No se documentan innovaciones técnicas adicionales en esta conversión más allá del propio formato ONNX.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación densa.
- Codificación de consultas y pasajes con prefijos diferenciados (`query:` / `passage:`), tal como espera el modelo base E5.
- Búsqueda semántica y recuperación de información (retrieval) en colecciones de documentos.
- Clustering y agrupamiento de textos por similitud vectorial.
- Clasificación de textos mediante embeddings como features de entrada.
- Deduplicación y detección de near-duplicates.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder.
- Capacidades multilingües: no declaradas; el modelo base E5-small-v2 está orientado principalmente a inglés.

## Casos de uso

- Búsqueda semántica en documentación interna: indexar los fragmentos con `passage:` y codificar las consultas de los usuarios con `query:` para recuperar los pasajes más relevantes mediante similitud coseno, aprovechando el reducido tamaño del modelo para desplegarlo en CPU.
- Motor de recomendación de contenido: calcular embeddings de artículos o productos y sugerir elementos cercanos en el espacio vectorial, con latencia baja gracias a los 384 dimensiones y al runtime ONNX.
- Deduplicación de tickets de soporte: agrupar incidencias por similitud semántica para detectar duplicados antes de asignarlas a agentes humanos.
- Moderación y filtrado por similitud: comparar mensajes entrantes contra una lista de patrones conocidos codificados previamente como embeddings.
- RAG ligero en el borde: usar el modelo como retriever en aplicaciones con recursos limitados (Raspberry Pi, navegador vía ONNX Runtime Web) donde no cabe un modelo mayor.
- Clasificación de correos o formularios: alimentar un clasificador simple (regresión logística, SVM) con los embeddings generados para categorizar textos cortos.
- Análisis de encuestas abiertas: agrupar respuestas libres por temas mediante clustering sobre los embeddings para resumir resultados cualitativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MTEB ni de tareas de recuperación para esta exportación ONNX concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo completo en ONNX ocupa del orden de 130 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de memoria; también funciona íntegramente en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), así como herramientas compatibles con ONNX como `scm encoders pull` (el flujo previsto por el autor). No se distribuyen pesos en formato GGUF ni safetensors en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por lote pequeño en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nathanb1/scm-e5-small-v2-onnx (este) | ~33 M | No disponible (base: 512) | ONNX | MIT | Hugging Face, 0 descargas |
| intfloat/e5-small-v2 | ~33 M | 512 tokens | PyTorch (safetensors) | MIT | Hugging Face, ampliamente usado |
| sentence-transformers/all-MiniLM-L6-v2 | ~22 M | 256 tokens | PyTorch, ONNX disponible | Apache 2.0 | Hugging Face, muy popular |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 tokens | PyTorch, ONNX disponible | MIT | Hugging Face |

La comparativa se limita a datos estructurales; no se dispone de métricas de rendimiento para esta exportación concreta que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Es una exportación de un modelo existente, no un modelo nuevo: cualquier limitación de `intfloat/e5-small-v2` aplica aquí.
- Sesgos conocidos: no documentados en la información disponible; el modelo base se entrenó con datos web y puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no aplica directamente porque no genera texto, pero los embeddings pueden producir similitudes engañosas en dominios muy especializados.
- Limitaciones de contexto: la model card no especifica la longitud máxima; el modelo base admite 512 tokens y los textos más largos deben truncarse.
- Idiomas: no declarados; el modelo base está orientado principalmente al inglés, por lo que su rendimiento en castellano puede ser inferior.
- Restricciones de licencia: MIT permite uso comercial, pero conviene conservar el aviso de copyright de Microsoft Corporation incluido en el repositorio.
- Caveat de producción: el tokenizer modificado (padding y truncation distintos del original) puede alterar resultados si se compara con el modelo PyTorch; verificar paridad con el `manifest.json` antes de migrar.
- Repositorio con 0 descargas y sin mantenimiento aparente: valorar la reproducibilidad y el soporte a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-e5-small-v2-onnx
- Modelo base: https://huggingface.co/intfloat/e5-small-v2
- Paper E5: https://arxiv.org/abs/2212.03533
- Repositorio de código E5 (Microsoft): https://github.com/microsoft/unilm
