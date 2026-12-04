# kjarni-ai/ms-marco-MiniLM-L6-v2

## Resumen

ms-marco-MiniLM-L6-v2 es un cross-encoder de 22,7 millones de parámetros derivado de MiniLM-L6 y afinado sobre la tarea de ranking de pasajes de MS MARCO (consultas de búsqueda de Bing con los pasajes que las responden). Lo desarrolla originalmente el equipo de sentence-transformers; el repositorio aquí descrito lo publica el usuario kjarni-ai como espejo byte a byte de los pesos originales, empaquetado para su uso con la librería Kjarni. Su función es actuar como segunda etapa de un pipeline de búsqueda: recibe una consulta y un pasaje, los procesa conjuntamente y devuelve una puntuación de relevancia.

La relevancia práctica del modelo reside en su tamaño reducido (unos 90 MB, repositorio de 0,1 GB) y en su capacidad de ejecutarse localmente sin runtime de Python, PyTorch ni ONNX Runtime a través de Kjarni, que ofrece bindings en Rust, Python, C#, C++, Go y línea de comandos. Frente a un bi-encoder que compara embeddings, el cross-encoder lee consulta y documento de forma conjunta, lo que mejora la precisión a costa de mayor latencia por par evaluado.

El modelo no introduce cambios respecto al original: los pesos safetensors, la configuración y el tokenizer son idénticos a la revisión `233902d25c440f23af6f7d6e94d2946bac0bee0a` de `cross-encoder/ms-marco-MiniLM-L6-v2`. Está pensado para reordenar las primeras decenas de resultados de una búsqueda léxica o vectorial, no para recorrer colecciones completas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM-L6 (cross-encoder, BERT) |
| Parámetros totales | 22.714.113 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (consulta y pasaje combinados) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en MiniLM-L6, una variante destilada de BERT con 6 capas y 22,7 millones de parámetros. A diferencia de un bi-encoder, el modelo concatena la consulta y el pasaje en una única secuencia de hasta 512 tokens y produce una puntuación de relevancia (logit) por par. Esa lectura conjunta le permite modelar interacciones término a término entre consulta y documento.

El entrenamiento se realizó sobre la tarea de ranking de pasajes de MS MARCO, compuesta por consultas reales de Bing y los pasajes que las responden. Según la model card, alcanza un MRR@10 de 39,0 en el conjunto de desarrollo de MS MARCO. Los detalles completos de datos de entrenamiento, composición del dataset y posibles fases de ajuste fino se remiten a la model card original, no incluida en la información disponible. Este repositorio no modifica los pesos ni el entrenamiento: solo reempaqueta los artefactos originales (safetensors, configuración y tokenizer) y descarta las copias ONNX y demás variantes.

## Capacidades

- Ranking de pasajes: puntúa la relevancia de un par consulta-pasaje y ordena los resultados de mayor a menor.
- Cross-encoding: procesa consulta y documento conjuntamente, capturando interacciones léxicas y semánticas que un bi-encoder no modela.
- Búsqueda semántica en dos etapas: pensado como reranker sobre los primeros resultados de una búsqueda por palabras clave o por embeddings.
- Puntuaciones como logits: devuelve los logits en crudo (mayor es más relevante); cada binding permite convertirlos a probabilidad mediante sigmoide.
- Ejecución local sin dependencias pesadas: disponible vía Kjarni en CLI, Python, Rust, C#, C++ y Go, sin Python runtime, PyTorch ni ONNX Runtime.
- Integración en un solo paso: el componente `Searcher` de Kjarni puede combinar búsqueda y reordenación en una llamada.
- Capacidades multilingües: no disponibles; el modelo está entrenado y etiquetado únicamente para inglés.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Reordenación en motores de búsqueda documental: tras una primera fase de recuperación léxica (BM25) o vectorial, se pasan las primeras decenas de candidatos al cross-encoder para reordenarlos por relevancia real; su coste por par es asumible en ese volumen acotado.
- Atención al cliente con base de conocimiento: dado un corpus de artículos de ayuda, se recuperan candidatos por embeddings y se reordenan con el modelo para mostrar primero el artículo que responde a la consulta del usuario, como ilustra el ejemplo de la model card sobre restablecer contraseñas.
- Búsqueda en documentación técnica: integración en portales de documentación para que la consulta del desarrollador devuelva la sección exacta, aprovechando la lectura conjunta de consulta y fragmento.
- Filtrado de resultados en pipelines RAG: reordenar los fragmentos recuperados antes de pasarlos al modelo generador, mejorando la precisión del contexto inyectado sin añadir un modelo grande al pipeline.
- Sistemas embebidos o de escritorio con requisitos de privacidad: al ejecutarse localmente vía Kjarni sin servidor ni runtime de Python, encaja en aplicaciones de escritorio o entornos offline donde los datos no deben salir de la máquina.
- Servicios backend en Rust, C#, C++ o Go: equipos que ya trabajan en estos lenguajes pueden incorporar el reranker mediante los bindings nativos de Kjarni sin introducir una pila de Python en producción.
- Evaluación de calidad de recuperación: uso del logit como señal para calibrar o comparar sistemas de recuperación en tareas de búsqueda en inglés.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MS MARCO dev, MRR@10 | 39,0 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 22,7 millones de parámetros en fp32 los pesos ocupan aproximadamente 90 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no requiere A100 ni H100. También puede ejecutarse en CPU para volúmenes moderados.
- GPU consumer: sí, cabe en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en hardware de gama baja.
- Opciones de despliegue: la vía documentada es Kjarni (CLI, Python, Rust, C#, C++, Go). No se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son el entorno natural para un cross-encoder de ranking.
- Latencia y throughput: no disponibles de forma numérica; la model card advierte que el cross-encoder es más lento que comparar embeddings y recomienda limitar la reordenación a las primeras decenas de resultados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/ms-marco-MiniLM-L6-v2 | 22,7 M | 512 tokens | Cross-encoder de ranking | Apache 2.0 | Hugging Face, vía Kjarni |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 22,7 M | 512 tokens | Cross-encoder de ranking | Apache 2.0 | Hugging Face (modelo original) |
| Modelos de la familia MiniLM-L12 o ELECTRA de sentence-transformers | no disponible en la información | no disponible | Cross-encoder de ranking | no disponible | Hugging Face |

La comparativa se limita al modelo original, del que este es copia idéntica en pesos, y a la familia de cross-encoders de sentence-transformers, para la que no se dispone de cifras concretas en la información proporcionada. No se dispone de datos de rendimiento comparado entre alternativas.

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Ventana de 512 tokens: consulta y pasaje comparten ese límite, por lo que pasajes largos deben truncarse o fragmentarse.
- Latencia por par: al procesar cada par consulta-documento por separado, no es adecuado para recorrer colecciones enteras; debe usarse sobre un conjunto acotado de candidatos.
- Puntuaciones no calibradas: los logits sirven para ordenar, no para leerse como probabilidad de relevancia; requieren sigmoide si se necesita una probabilidad.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos o negativos en la ordenación cuando la consulta o el pasaje se salen de la distribución de MS MARCO (consultas web de Bing).
- Sesgos: no se documentan en la información disponible sesgos específicos del modelo; al derivar de datos de búsqueda web, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución correspondientes.
- Repositorio de terceros: se trata de un espejo publicado por kjarni-ai; para producción conviene verificar la integridad frente al original y considerar el modelo base oficial como fuente primaria.
- Sin métricas de throughput ni latencia publicadas: la planificación de capacidad en producción requerirá mediciones propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/ms-marco-MiniLM-L6-v2
- Modelo original: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Documentación de Kjarni: https://kjarni.ai
- Instalador de Kjarni (Linux/macOS): https://kjarni.ai/install.sh
- Instalador de Kjarni (Windows): https://kjarni.ai/install.ps1
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
