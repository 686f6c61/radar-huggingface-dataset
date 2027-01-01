# claaat/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es una colección de cuantizaciones en formato GGUF del modelo base HuggingFaceTB/SmolLM3-3B, publicada por el usuario claaat en Hugging Face. Su propósito es ofrecer versiones optimizadas para ejecución local con llama.cpp, Ollama y LM Studio, abarcando desde Q3_K_M (1,57 GB) hasta Q8_0 (3,28 GB) sobre un modelo de 3.075.098.624 parámetros.

Lo diferencial de esta publicación es el uso de una matriz de importancia (imatrix) con asignación de bits ajustada a la sensibilidad medida de cada componente. Según la model card, su Q4_K_M logra una divergencia KL de 0,0262 frente al original, un 22 % menor que el Q4_K_M de ggml-org (0,0370) del mismo tamaño (1,92 GB), con una coincidencia del siguiente token del 92,2 % frente al 90,7 %.

Es relevante para desarrolladores que necesitan desplegar un modelo de 3B en hardware modesto sin renunciar a la fidelidad respecto al original. No obstante, la ficha debe leerse como un artefacto de cuantización: las capacidades, el entrenamiento y el rendimiento real del modelo son las de SmolLM3-3B, cuyos datos completos no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SmolLM3-3B; artefacto en formato GGUF) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible (el conjunto de prueba de la cuantizacion incluye 7 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Herramienta de cuantizacion | llama.cpp b13865, con imatrix para todas las tallas inferiores a Q8_0 |
| Tamano del repositorio | 11,5 GB |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Tipo de relacion con el modelo base | quantized |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base SmolLM3-3B (tipo de transformer, mecanismos de atención, longitud de entrenamiento o composición del dataset). Lo que sí se detalla es el proceso de cuantización aplicado por el autor de esta publicación: se utilizó llama.cpp en la revisión b13865 y una matriz de importancia para todas las tallas inferiores a Q8_0. Para los tamaños de la tabla principal, el autor midió el daño de cada matriz y asignó más bits a las componentes sensibles, en lugar de aplicar la mezcla estándar de llama.cpp con casi el mismo tamaño y la misma imatrix.

La evaluación de fidelidad se realizó sobre 20.440 tokens compuestos por artículos de Wikipedia, preguntas y respuestas en 7 idiomas, instrucciones en inglés y tareas de Python, midiendo la divergencia KL respecto al original y el porcentaje de coincidencia del siguiente token. El autor indica que ningún texto de prueba se usó para construir los archivos y que las mediciones se hicieron en un procesador. No se documenta si el modelo base empleó RLHF, DPO u otras fases de ajuste.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Ejecución local mediante llama.cpp, Ollama y LM Studio (endpoints compatibles).
- Instrucciones y preguntas y respuestas en varios idiomas: el conjunto de evaluación de las cuantizaciones cubre 7 idiomas.
- Resolución de tareas de Python, según el conjunto de prueba utilizado en la evaluación de fidelidad.
- Modo texto únicamente: no hay archivos para visión ni audio en esta publicación.
- Tool calling, function calling, capacidades de agente, modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en portátil o estación de trabajo: con Q4_K_M (1,92 GB) el modelo cabe en cualquier GPU de consumo con 4 GB o más de VRAM y en CPU vía llama.cpp, por lo que sirve para prototipar chat y generación de texto sin conexión a servicios externos.
- Asistentes de código para tareas de Python: el autor incluyó tareas de Python en el conjunto de validación, lo que indica que el modelo base está orientado, entre otros usos, a generación y edición de código de pequeña y media envergadura; con Q6_K (2,53 GB) se mantiene un 96,0 % de coincidencia con el original.
- Servicio de chat multilingüe en intranet: el modelo base se ha validado en 7 idiomas, lo que permite ofrecer respuestas en varias lenguas en un entorno empresarial con recursos limitados.
- Punto de partida para evaluación rápida: la tabla de distancias frente al original permite elegir el tamaño de archivo según la tolerancia a la degradación, útil en pruebas A/B de conversión Q3 frente a Q8 antes de decidir la versión de producción.
- Integración en OpenAI-compatible endpoints: la etiqueta `endpoints_compatible` sugiere la posibilidad de exponer el modelo en servidores compatibles con la API de OpenAI, lo que simplifica la integración con clientes existentes.
- Caso de cuantización de referencia: para equipos que estudian técnicas de cuantización, la comparación de distancias KL entre su Q4_K_M (0,0262) y el de ggml-org (0,0370) sirve como caso de estudio reproducible con la herramienta llama.cpp.
- Generación de texto offline en dispositivos sin GPU: las variantes Q3_K_M (1,57 GB) y Q4_K_M (1,92 GB) permiten ejecutar inferencia en CPU y ocupan poco espacio en disco y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas finales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de las cuantizaciones frente al original:

| Archivo | Tamano | Divergencia KL (menor es mejor) | Coincidencia del siguiente token |
|---|---|---|---|
| SmolLM3-3B-Q3_K_M.gguf | 1,57 GB | 0,0808 | 86,6 % |
| SmolLM3-3B-Q4_K_M.gguf | 1,92 GB | 0,0262 | 92,2 % |
| SmolLM3-3B-Q5_K_M.gguf | 2,21 GB | 0,0104 | 94,9 % |
| SmolLM3-3B-Q6_K.gguf | 2,53 GB | 0,0057 | 96,0 % |
| SmolLM3-3B-Q8_0.gguf | 3,28 GB | 0,0017 | 97,6 % |

Comparación con la mezcla estándar de llama.cpp (mismo tamaño e imatrix, según el autor):

| Tamano | Archivo propio | Mezcla estándar |
|---|---|---|
| Q3_K_M | 0,0808 | 0,0933 |
| Q4_K_M | 0,0262 | 0,0336 |
| Q5_K_M | 0,0104 | 0,0147 |
| Q6_K | 0,0057 | 0,0101 |

Comparación con ggml-org/SmolLM3-3B-GGUF, medidos en los mismos 20.440 tokens:

| Archivo | Tamano | Divergencia KL | Coincidencia del siguiente token |
|---|---|---|---|
| ggml-org SmolLM3-Q4_K_M.gguf | 1,92 GB | 0,0370 | 90,7 % |
| ggml-org SmolLM3-Q8_0.gguf | 3,28 GB | 0,0017 | 97,6 % |

## Requisitos de hardware

- VRAM estimada (cabe en GPU de consumo): Q3_K_M aproximadamente 1,6-2 GB; Q4_K_M 1,9-2,5 GB; Q5_K_M 2,2-3 GB; Q6_K 2,5-3,3 GB; Q8_0 3,3-4,2 GB, incluyendo la ventana de contexto y los búferes KV. Estimación orientativa; el autor no publica mediciones de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q4_K_M y Q8_0; tarjetas como RTX 3050 de 8 GB, RTX 4060, RTX 4090 o superiores son suficientes, y el modelo no requiere A100 ni H100 para uso normal. Para despliegues de servidor, tarjetas A10, L4 o A100 pueden alojar varias instancias.
- CPU: apto para ejecución completamente en CPU con llama.cpp en las variantes Q3_K_M y Q4_K_M; el autor midió las cuantizaciones en procesador, lo que confirma viabilidad de CPU, aunque no publica velocidad.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf claaat/SmolLM3-3B-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/claaat/SmolLM3-3B-GGUF:Q4_K_M`), LM Studio buscando `claaat/SmolLM3-3B-GGUF`. No se menciona soporte para vLLM o TGI en la model card. La etiqueta `endpoints_compatible` sugiere exposición mediante endpoints tipo OpenAI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se midió la velocidad.

## Comparativa con modelos similares

| Aspecto | claaat/SmolLM3-3B-GGUF (este) | ggml-org/SmolLM3-3B-GGUF | SmolLM3-3B (original) |
|---|---|---|---|
| Parametros | 3.075.098.624 | 3.075.098.624 (modelo base) | 3.075.098.624 |
| Formato | GGUF | GGUF | no disponible (pesos del modelo base) |
| Tamanos | Q3_K_M a Q8_0 (1,57-3,28 GB) | Q4_K_M y Q8_0 citados (1,92 y 3,28 GB) | no aplica |
| Divergencia KL Q4_K_M | 0,0262 | 0,0370 | 0 (referencia) |
| Divergencia KL Q8_0 | 0,0017 | 0,0017 | 0 (referencia) |
| Licencia | apache-2.0 | apache-2.0 (segun el modelo base) | apache-2.0 |
| Publicacion | claaat (no oficial) | ggml-org | HuggingFaceTB |
| Condicion | Cuantizacion no oficial con imatrix optimizada | Cuantizacion de referencia | Original |

No hay datos comparativos frente a otros modelos de 3B (Llama 3.2 3B, Qwen2.5 3B, Gemma 3 4B) en la información proporcionada.

## Limitaciones y advertencias

- La divergencia KL mide la cercanía al original, no la calidad de las respuestas; el propio autor lo advierte.
- No se midió la velocidad de inferencia ni se probaron textos largos, por lo que el rendimiento en contexto extenso no está validado.
- Modelo solo texto: no hay archivos para visión ni audio.
- El autor advierte que el modelo puede haber aprendido de los textos públicos de prueba utilizados, de forma equivalente en todos los archivos.
- Esta publicación no es una versión oficial de los autores de SmolLM3-3B; la autoría intelectual del modelo recae en HuggingFaceTB y todos los créditos corresponden a estos.
- La licencia Apache-2.0 permite uso comercial y modificación, pero se recomienda verificar el estado del modelo base y sus condiciones previas.
- La longitud de contexto soportada y la lista exacta de idiomas del modelo base no están documentadas en esta ficha; conviene consultar la model card oficial de HuggingFaceTB/SmolLM3-3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las cifras publicadas.

## Enlaces

- Página en Hugging Face: https://huggingface.co/claaat/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Cuantizaciones de referencia de ggml-org: https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- Herramienta de cuantización: llama.cpp (revisión b13865 citada en la model card)
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la información proporcionada.
