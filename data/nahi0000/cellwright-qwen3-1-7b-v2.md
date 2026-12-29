# nahi0000/cellwright-qwen3-1.7b-v2

## Resumen

cellwright-qwen3-1.7b-v2 es un ajuste fino de Qwen/Qwen3-1.7B realizado por el usuario nahi0000 para describir en lenguaje natural las graficas que genera Cellwright, una aplicacion de RNA-seq de celula unica que se ejecuta en el navegador. El modelo recibe datos ya calculados por la aplicacion (numeros, genes, clusters) y produce una explicacion conversacional de esos hechos.

El ajuste se hizo con LoRA sobre 143 ejemplos construidos a partir de conjuntos de datos publicos, y se distribuye ya cuantizado en formato ONNX (pesos de 4 bits con capas sensibles a 8 bits y floats de 16 bits, esquema `q4f16`) para ejecutarse con transformers.js y WebGPU en el navegador. El repositorio ocupa 1,3 GB y esta bajo licencia Apache 2.0, lo que permite reutilizacion comercial con atribucion.

Su relevancia es acotada: no es un modelo de proposito general, sino una ficha especializada en una tarea concreta, con un tamano de 1,7 mil millones de parametros que cabe en un navegador moderno. La model card reporta mejoras moderadas tras el ajuste, aunque con un 7% de respuestas cortadas por la aplicacion por repeticion o exceso de puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no lo indica; depende del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | ONNX `q4f16`: pesos de 4 bits, capas sensibles a 8 bits, floats de 16 bits |
| Idiomas soportados | Ingles (declarado `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |
| Tarea | Text-to-text generation (describir hechos calculados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B original, un transformer denso de 1,7 mil millones de parametros. Sobre ese base se aplico un ajuste fino con LoRA usando 143 ejemplos derivados de conjuntos de datos publicos de RNA-seq de celula unica. La model card indica que el numero de pasadas (epochs) se selecciono con 44 preguntas sobre cuatro conjuntos de datos y que la evaluacion final se hizo una sola vez con 44 preguntas nuevas de otros cuatro conjuntos, lo que reduce el riesgo de sobreajuste pero deja la muestra de validacion muy pequena.

El resultado se exporto a ONNX con cuantizacion mixta: 4 bits para la mayoria de los pesos, 8 bits para las capas mas sensibles y floats de 16 bits para los calculos intermedios (`q4f16`). Ese formato esta pensado para WebGPU y transformers.js, de modo que la inferencia ocurra en el navegador del usuario sin servidor. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos adicionales de entrenamiento.

## Capacidades

- Descripcion en ingles de hechos ya calculados por la aplicacion: numeros, nombres de genes y clusters.
- Generacion conversacional de respuestas breves a partir de hechos estructurados que la aplicacion le entrega.
- Comprension de datos de RNA-seq de celula unica tal como los presenta la app Cellwright.
- Ejecucion en el navegador via transformers.js y WebGPU sobre pesos ONNX cuantizados.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue no documentada: solo se declara ingles.

## Casos de uso

- Explicacion automatica de graficas en Cellwright: la aplicacion calcula clusters, genes marcadores y valores concretos, y el modelo convierte ese bloque de hechos en un parrafo legible para el biologo en pantalla; encaja porque su tarea es exactamente esa, y la app muestra la respuesta literal como verificacion.
- Asistente de lectura de resultados en el navegador sin servidor: como el modelo corre en WebGPU con ONNX de 4 bits, se puede integrar en una herramienta web de analisis genomicos sin enviar datos a una API externa, lo que ayuda con datos sensibles.
- Generacion de resumenes por cluster: para cada cluster identificado, el modelo produce una frase con los genes marcadores y la proporcion de celulas; resulta adecuado porque consume hechos ya computados y el guion de entrada esta en los ejemplos de entrenamiento.
- Revision manual asistida: el investigador pega los valores calculados de un nuevo conjunto de datos y recibe una descripcion en ingles para contrastar con su interpretacion; sirve como borrador de texto para un informe.
- Complemento de interfaz en aplicaciones educativas: mostrar una explicacion en lenguaje natural de cada paso del analisis de celula unica para estudiantes que no conocen los genes; el tamano de 1,7B permite ejecutarlo en portatiles con WebGPU.
- Evaluacion de calidad de salida en pipelines de app: usar el modelo como generador de textos y auditar con la metrica "respuestas con numeros o genes fuera de los hechos", que la propia model card reporta; util para montar pruebas automaticas de la funcion de descripcion.

## Benchmarks y rendimiento

La model card proporciona una tabla de evaluacion del ajuste sobre 44 preguntas nuevas acerca de cuatro conjuntos de datos:

| Metrica | Antes | Despues |
|---|---|---|
| Respuestas sin numeros, genes ni clusters fuera de los hechos | 100% | 95% |
| Puntos esperados encontrados | 69% | 79% |
| Afirmaciones prohibidas | 0 | 0 |
| Respuestas cortadas por la app (repeticion o mas de 8 puntos) | 0% | 7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; orientativamente, el repositorio pesa 1,3 GB y la cuantizacion `q4f16` reduce la huella del Qwen3-1.7B respecto a los pesos en 16 bits.
- GPU recomendadas: el caso de uso declarado es WebGPU en el navegador, por lo que se orienta a GPUs integradas o dedicadas de equipos de usuario; no se indican modelos de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, al estar cuantizado en 4 bits y disenado para WebGPU; no se especifica en que tarjetas concretas se ha probado.
- Opciones de despliegue: transformers.js en el navegador con WebGPU y pesos ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cellwright-qwen3-1.7b-v2 | 1,7B (base Qwen3-1.7B) | No disponible | Tabla propia de la model card (ver arriba) | Apache 2.0 | Hugging Face, ONNX para transformers.js |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros ajustes LoRA de Qwen3-1.7B para tareas de biologia | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa documentada es el modelo base Qwen3-1.7B; no se han proporcionado datos de rendimiento del base en esta ficha para hacer una comparacion numerica.

## Limitaciones y advertencias

- Es un ajuste muy especifico: 143 ejemplos de entrenamiento y 88 preguntas en total para seleccion y evaluacion. El dominio fuera de la tarea de describir hechos de Cellwright no esta garantizado.
- La tasa de respuestas sin hechos no autorizados baja del 100% al 95%, es decir, un 5% de las respuestas puede incluir numeros, genes o clusters no presentes en los datos proporcionados.
- Un 7% de las respuestas tras el ajuste se interrumpe por repeticion o por superar los 8 puntos, frente a 0% antes del ajuste.
- Riesgo de alucinacion documentado por el propio autor: "puede equivocarse"; recomienda leer siempre la respuesta exacta que muestra la aplicacion.
- Idioma limitado a ingles; no se documenta soporte de castellano.
- La muestra de evaluacion es pequena (44 preguntas), por lo que las cifras tienen alta incertidumbre.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y conservacion de avisos, sin restricciones de uso adicionales declaradas.
- Al estar cuantizado a 4 bits con algunas capas en 8 bits, la calidad puede diferir de la de los pesos sin cuantizar, que no se distribuyen en este repositorio.
- Su objetivo es describir hechos computados, no realizar analisis primario de RNA-seq ni descubrimiento de genes o clusters.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nahi0000/cellwright-qwen3-1.7b-v2
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Libreria transformers.js: https://github.com/huggingface/transformers.js
