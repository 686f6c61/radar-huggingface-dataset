# Lucasgitguy-co/spot-snake-laya-multilingual-v0.1

## Resumen

Spot Snake Laya Multilingual es un modelo de decisión tipada construido sobre el checkpoint convaiinnovations/laya-multilingual y ajustado por Lucasgitguy-co para resolver una tarea muy concreta: elegir el movimiento correcto en el juego de mesa "Biscuit Snake" de Spot. No es un modelo de lenguaje generativo al uso, sino un encoder con una cabeza de decisión que recibe un estado de tablero y una pregunta de tipo elección con las opciones legales, y devuelve una puntuación por opción. Su relevancia radica en que demuestra cómo un modelo base multilingüe pequeño (321,9 millones de parámetros) puede especializarse hasta alcanzar un 100% de acuerdo con el profesor en el conjunto de test en inglés y un 99,88% en neerlandés.

El modelo se distribuye en formato safetensors para el runtime Laya y también como grafo ONNX en fp16 para ejecución en navegador mediante ONNX Runtime Web con WebGPU. Es el motor que alimenta la función "AI plays" del proyecto Spot's Biscuit Snake. La licencia es Apache 2.0 y el entrenamiento se realizó durante tres épocas con el entrenador RLCD de Laya sobre una Apple M4, con 5.600 filas de entrenamiento y 400 reservadas para el ajuste de temperatura.

La propuesta es interesante para desarrolladores que necesiten integrar un agente de decisión ligero, con latencia baja y ejecutable en cliente, en lugar de recurrir a un LLM grande con prompting. El contexto máximo de secuencia es de 1.024 tokens para el estado y 256 para la cabeza de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo Laya con cabeza de decisión tipada (typed decisions) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de secuencia de estado; 256 tokens de cabeza de decisión |
| Tipos de cuantizacion | fp16 (ONNX); pesos safetensors en precisión nativa; no se documentan otras cuantizaciones |
| Idiomas soportados | en, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx + model_fp16.onnx.data, 644 MB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint convaiinnovations/laya-multilingual, un encoder multilingüe de 321,9 millones de parámetros. Sobre él se añade una cabeza de decisión que recibe marcadores `<mask>` en las posiciones de cada opción legal y produce un logit por opción. La secuencia se construye con `laya.common.build_sequence` con `max_len` 1024 y `head_max_len` 256. La salida es un vector de logits de tamaño k (número de opciones), y la elección se realiza sobre la opción con mayor puntuación, con umbral de confianza configurable.

El ajuste se realizó con el entrenador RLCD de Laya durante tres épocas sobre 5.600 filas del dataset Lucasgitguy-co/spot-snake-decisions-v0.2, reservando 400 filas del split de entrenamiento para el ajuste de temperatura (que devolvió aproximadamente 1,0). No se documenta en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su dominio (decisiones de tablero en inglés y neerlandés). El error de calibración esperado en diez bins sobre el conjunto de retención es de 0,0483.

## Capacidades

- Decisión tipada: dado un estado de tablero y una pregunta de tipo elección con opciones legales, devuelve la opción seleccionada y una puntuación de confianza.
- Soporte multilingüe limitado a inglés y neerlandés, con el mismo rendimiento en ambos idiomas sobre tableros idénticos.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU, con un grafo fp16 de 644 MB.
- Integración con el runtime Laya (`pip install laya==0.4.26`) mediante `laya.load()` y `model.predict()`.
- No soporta generación de texto libre, tool calling, agentes multi-paso ni razonamiento general: es un clasificador de decisiones especializado.
- Calibración de confianza incorporada (ECE de 0,0483 en diez bins sobre el conjunto de retención).

## Casos de uso

- Motor de IA para el juego Spot's Biscuit Snake: el modelo se ejecuta en el navegador vía ONNX Runtime Web y selecciona el movimiento del jugador automático en cada turno, con latencia baja al ser un grafo fp16 de 644 MB.
- Evaluación de agentes de decisión en entornos de tablero: sirve como referencia de "profesor" para comparar políticas alternativas, ya que alcanza un 100% de acuerdo con el profesor en inglés y un 99,88% en neerlandés.
- Investigación en modelos de decisión tipada: permite estudiar cómo un encoder multilingüe pequeño se especializa en una tarea de elección con opciones discretas y cómo se calibra la confianza resultante.
- Despliegue en cliente sin servidor: al distribuirse como ONNX fp16, puede integrarse en aplicaciones web o de escritorio que no dispongan de GPU dedicada, usando WebGPU o CPU.
- Generación de datos sintéticos de decisiones: el modelo puede etiquetar estados de tablero adicionales para ampliar el dataset de entrenamiento de otros agentes.
- Prototipado rápido de agentes de juego: con `laya.load()` y el dataset de ejemplo, un desarrollador puede tener un agente funcional en pocas líneas de código para validar mecánicas antes de invertir en un LLM mayor.
- Verificación de legalidad de movimientos en pipelines de prueba: el modelo se usa junto con las comprobaciones de legalidad del propio juego, lo que permite testear la coherencia entre la política aprendida y las reglas.

## Benchmarks y rendimiento

| Conjunto de retención | Filas | Base | Post-entrenado | Baseline de heading |
|---|---:|---:|---:|---:|
| Legacy test (inglés) | 1.708 | 53,57% | 100,00% | 99,94% |
| Challenge (combinado) | 1.600 | 46,81% | 99,94% | 62,75% |
| Challenge (inglés) | 800 | 46,88% | 100,00% | 62,75% |
| Challenge (neerlandés) | 800 | 46,75% | 99,88% | 62,75% |
| Challenge (heading pierde, ambos idiomas) | 400 | 18,00% | 99,75% | 0,00% |

Los resultados miden acuerdo con el profesor, no puntuación de juego ni tasa de victoria, que requieren rollouts separados. El grafo ONNX fp16 reproduce el mismo acuerdo que PyTorch en todas las filas comprobadas; el grafo fp32 está dentro de 7e-5 respecto a PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX fp16 ocupa 644 MB, por lo que cabe en GPUs integradas y en cualquier GPU de consumo con al menos 1 GB de memoria libre.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con ONNX Runtime y en WebGPU en navegador. Para entrenamiento se usó una Apple M4.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte WebGPU o en CPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU), ONNX Runtime (CPU), runtime Laya (`pip install laya==0.4.26`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spot Snake Laya Multilingual v0.1 | 321,9 M | 1.024 + 256 | Decisión tipada en tablero | Apache 2.0 | Hugging Face, ONNX |
| convaiinnovations/laya-multilingual (base) | 321,9 M | no disponible | Encoder multilingüe general | no disponible | Hugging Face |
| onnx-community/laya-ONNX | no disponible | no disponible | Conversión ONNX del base | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea de decisión de Spot's Biscuit Snake; no es un modelo de propósito general y no debe usarse para generación de texto, código o razonamiento abierto.
- Los resultados publicados miden acuerdo con el profesor, no rendimiento real de juego; la puntuación y la tasa de victoria requieren rollouts separados que no se han publicado.
- Solo cubre inglés y neerlandés; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de seleccionar una opción ilegal si se omiten las comprobaciones de legalidad del juego en la ruta de selección de movimiento; la model card recomienda mantenerlas.
- La calibración de confianza es buena pero no perfecta (ECE de 0,0483 en diez bins); no debe interpretarse la confianza como probabilidad exacta en todos los regímenes.
- El entrenamiento se realizó en una Apple M4 con 5.600 filas, lo que limita la diversidad de estados cubiertos; estados fuera de la distribución del dataset pueden degradar el acuerdo con el profesor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base convaiinnovations/laya-multilingual debe verificarse por separado para confirmar que su licencia es compatible.
- No se documentan sesgos específicos más allá de los inherentes al dataset de entrenamiento y al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-laya-multilingual-v0.1
- Dataset de decisiones: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.2
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual/tree/1720e3e3357cfe1e281542e223f8273b0890ca34
- Colección Spot Snake: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Repositorio del juego: https://github.com/Gitguy268/spot-snake
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Conversión ONNX de referencia: https://huggingface.co/onnx-community/laya-ONNX
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Informe técnico (paper): docs/paper.md dentro del repositorio del modelo
- PDF del informe: docs/paper.pdf dentro del repositorio del modelo
- BibTeX: docs/citation.bib dentro del repositorio del modelo
- Índice de modelos: docs/MODEL_INDEX.md dentro del repositorio del modelo
