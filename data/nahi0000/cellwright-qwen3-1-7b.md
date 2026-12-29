# nahi0000/cellwright-qwen3-1.7b

## Resumen

cellwright-qwen3-1.7b es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario nahi0000, orientado a describir las figuras de Cellwright, una aplicación de análisis de RNA-seq de célula única (single-cell RNA-seq) que se ejecuta íntegramente en el navegador. El modelo no realiza el análisis bioinformático, sino que recibe los hechos ya calculados por la aplicación y genera descripciones textuales de los gráficos resultantes.

Técnicamente, el modelo se distribuye en formato ONNX cuantizado a 4 bits (con capas sensibles a 8 bits) y pesos en coma flotante de 16 bits, empaquetado como `q4f16` y ejecutable mediante transformers.js y WebGPU en el propio navegador del usuario. El ajuste se realizó con LoRA sobre 143 ejemplos construidos a partir de conjuntos de datos públicos y se evaluó con 44 preguntas sobre otros cuatro conjuntos de datos.

Su relevancia radica en que demuestra un patrón de despliegue poco habitual: inferencia 100 % local en el navegador, sin servidor, para una tarea acotada de generación de texto anclada a hechos precomputados. Los resultados reportados muestran una mejora del 68 % al 81 % en puntos esperados encontrados, manteniendo un 95 % de respuestas sin números, genes o clústeres fuera de los hechos y cero afirmaciones prohibidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 1.7 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | ONNX 4 bits con capas sensibles a 8 bits, en coma flotante de 16 bits (`q4f16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (libreria transformers.js); tamano del repo 1.3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.7 mil millones de parámetros, y se ajusta mediante LoRA sobre un conjunto de 143 ejemplos construidos a partir de conjuntos de datos públicos de RNA-seq de célula única. El conjunto de evaluación consta de 44 preguntas sobre cuatro conjuntos de datos distintos de los de entrenamiento, lo que permite medir generalización a datos no vistos.

La innovación técnica principal no está en la arquitectura, sino en el pipeline de despliegue: el modelo se exporta a ONNX y se cuantiza a `q4f16` (4 bits con capas sensibles a 8 bits y activaciones/operaciones en fp16) para ejecutarse con transformers.js sobre WebGPU dentro de un navegador. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; únicamente informa del tamaño del set de ajuste (143 ejemplos) y del de evaluación (44 preguntas).

## Capacidades

- Generación de texto en inglés centrada en la descripción de figuras y resultados de análisis de single-cell RNA-seq.
- Descripción anclada a hechos precomputados por la aplicación Cellwright (números, genes y clústeres proporcionados en el contexto), con una tasa reportada del 95 % de respuestas sin elementos ajenos a esos hechos.
- Capacidad de evitar afirmaciones prohibidas (0 casos reportados en la evaluación).
- Ejecución local en el navegador mediante transformers.js, ONNX y WebGPU.
- Soporte de conversación multi-turno (`conversational` en los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidad multilingüe limitada al inglés según el campo `language: en`; no se declara soporte de otros idiomas.

## Casos de uso

- Descripción automática de gráficos de reducción dimensional (UMAP/t-SNE) en Cellwright: el modelo recibe los clústeres y marcadores calculados por la aplicación y genera un resumen en lenguaje natural para el investigador que no maneja bien la visualización.
- Anotación asistida de tipos celulares a partir de marcadores: dado el listado de genes diferenciales por clúster que calcula la aplicación, el modelo produce una propuesta de interpretación textual que el usuario contrasta con la evidencia.
- Generación de informes exploratorios rápidos: integrado en el flujo de la aplicación, permite obtener un texto explicativo de cada figura sin salir del navegador y sin enviar datos del experimento a un servidor externo.
- Educación y formación: al ejecutarse en el navegador con un modelo de 1.7 B en cuantización de 4 bits, es adecuado para entornos docentes donde se quiere mostrar análisis de single-cell sin infraestructura de GPU.
- Revisión de resultados en entornos con restricciones de privacidad: al no requerir subida de datos, encaja en laboratorios con políticas estrictas sobre datos genómicos.
- Prototipado de asistentes conversacionales sobre resultados ya calculados: los tags `conversational` y `text-generation` permiten construir una interfaz de preguntas y respuestas sobre los hechos que la aplicación ya ha derivado.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card corresponden a la evaluación interna sobre 44 preguntas acerca de cuatro conjuntos de datos no vistos durante el ajuste:

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Respuestas sin numero, gen o cluster fuera de los hechos | 95 % | 95 % |
| Puntos esperados encontrados | 68 % | 81 % |
| Afirmaciones prohibidas | 0 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1.3 GB en formato ONNX `q4f16`, por lo que la inferencia requiere del orden de 1 a 2 GB de memoria disponible en el dispositivo (cifra estimada a partir del tamano del repo; no publicada por el autor).
- Diseñado para ejecutarse en el navegador con WebGPU; funciona en equipos con GPU integrada o discreta compatible con WebGPU.
- Cabe en GPUs de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores) y en Apple Silicon con Metal/WebGPU; no se han publicado requisitos mínimos oficiales.
- Opciones de despliegue: transformers.js con WebGPU (vía principal documentada), y, al estar exportado a ONNX, podría servir con runtimes ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cellwright-qwen3-1.7b | 1.7 B | No disponible | ONNX `q4f16` | Apache-2.0 | Ajuste LoRA de Qwen3-1.7B para descripción de figuras de single-cell en navegador |
| Qwen/Qwen3-1.7B (base) | 1.7 B | No disponible en la informacion | Safetensors | Apache-2.0 | Modelo base sin ajuste; no especializado en single-cell |
| Otros modelos de single-cell en navegador | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo describe hechos ya calculados por la aplicación; no ejecuta análisis bioinformático ni valida los resultados.
- Puede equivocarse: la propia model card recomienda leer siempre la respuesta exacta que muestra la aplicación bajo el texto generado.
- Entrenado con solo 143 ejemplos, lo que limita la cobertura de casos y tipos de figura; la evaluación se hizo sobre 44 preguntas de cuatro conjuntos de datos.
- Soporte únicamente en inglés; no se declara ni se ha evaluado el rendimiento en castellano.
- La cuantización a 4 bits con capas sensibles a 8 bits introduce una pérdida de precisión no cuantificada frente a los pesos originales.
- No se documenta la longitud de contexto efectiva ni el comportamiento más allá de esa ventana.
- Licencia Apache-2.0: uso comercial permitido, pero el modelo hereda las limitaciones y sesgos de Qwen3-1.7B, no evaluados en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni comunidad que lo respalde.
- No se han publicado detalles sobre sesgos de los datos de entrenamiento ni sobre el proceso de anonimización de los conjuntos de datos públicos utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nahi0000/cellwright-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
