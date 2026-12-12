# mcp-tool-shop/jam-actions-v1-qwen3-4b

## Resumen

jam-actions-v1-qwen3-4b es un conjunto de dos adaptadores LoRA (semillas 13 y 42) entrenados sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por el estudio mcp-tool-shop. El modelo resuelve una tarea muy concreta: emitir una comparacion aritmetica explicita (diferencia en cents de afinacion y en milisegundos de onset) contra unos umbrales fijos y, a continuacion, una etiqueta de fallo o acierto dentro de un vocabulario cerrado de herramientas musicales. No es un modelo de proposito general, sino un adaptador especializado para un pipeline de evaluacion de audio.

La relevancia del proyecto es metodologica: demuestra que un adaptador de 4B puede alcanzar exactitud perfecta en una tarea de comparacion con umbral sobre un corpus pequeno y verificado (154 registros de entrenamiento y 59 de test), superando ampliamente al modelo base en las mismas particiones (36/36 frente a 12/36 en el held-out acustico). Ademas, se apoya en un base con licencia Apache-2.0, lo que permite uso comercial, a diferencia de la variante anterior sobre Qwen2.5-3B.

El modelo solo soporta ingles, tiene un contexto de entrenamiento de 16.384 tokens (cada ejemplo incluye el catalogo completo de 54 herramientas, en torno a 13.000 tokens) y se distribuye como adaptadores LoRA en safetensors, no como pesos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA (r=16, alpha=32, dropout 0.1) sobre q/k/v/o/gate/up/down |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_seq_len de entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-SA-3.0-DE para los adaptadores; el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); libreria transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3 (4B parametros, variante Instruct-2507). Sobre el se aplican dos adaptadores LoRA independientes en bf16 con r=16, alpha=32 y dropout 0.1 sobre las proyecciones q/k/v/o/gate/up/down. El entrenamiento usa learning rate 1.5e-4 con scheduler coseno, 10 pasos de warmup, batch efectivo de 8 (1 x 8 de acumulacion), tres epocas, max_seq_len de 16.384 y peso de perdida de prompt de 0.1 con entropia cruzada troceada (chunked cross-entropy).

El corpus es jam-actions-v1 version 1.1.0: once canciones verificadas con cuatro tomas por cancion, 154 registros de entrenamiento y 59 de test, de los cuales 96 son tomas acusticas de entrenamiento. Cada ejemplo incluye el catalogo completo de 54 herramientas (entre 13.000 y 13.300 tokens). La innovacion tecnica no esta en la arquitectura sino en el formato de salida: el adaptador aprende a escribir primero la comparacion aritmetica explicita (por ejemplo, "cents 66.9: |66.9| - 50 = 16.9, against the gate") y despues la etiqueta, lo que hace la prediccion auditable. La decodificacion es greedy con max_new_tokens 128. Cada adaptador incluye una "receipt" con semilla, SHA-256 de los datos, hiperparametros, versiones de paquetes y curva de perdida.

## Capacidades

- Generacion de texto especializada en comparaciones aritmeticas con umbral (cents de afinacion, milisegundos de onset, ratio cromatico 0.2).
- Emision de etiquetas de fallo o acierto dentro de un vocabulario cerrado de herramientas musicales.
- Razonamiento de cadena de pensamiento explicito en la propia salida (comparacion paso a paso antes de la etiqueta).
- Uso de vocabulario de herramientas (tool use) limitado al catalogo de 54 herramientas con el que fue entrenado.
- Parsing y copia exacta de valores numericos de la entrada (lineas de toma acustica).
- Resta aritmetica exacta de los terminos de cents y de onset.
- Capacidades multilingues: solo ingles.
- No dispone de vision, audio ni modo thinking separado mas alla del razonamiento en texto plano.

## Casos de uso

- Evaluacion automatizada de afinacion y ritmo en un pipeline de audio: el adaptador recibe las medidas acusticas de una toma y emite la comparacion contra los umbrales fijos (50 cents, 40 ms), sustituyendo una regla escrita a mano por una salida auditable paso a paso.
- Generacion de informes de QA musical: cada linea producida documenta la resta y el veredicto, lo que facilita la revision humana de por que una toma se marca como fallida.
- Prototipado de agentes con MCP: el modelo fue entrenado con un catalogo de 54 herramientas y puede integrarse como capa de decision dentro de un servidor MCP que orqueste comprobaciones musicales.
- Filtrado previo en pipelines de datos de audio: descartar tomas que no superan los umbrales antes de un entrenamiento posterior, con bajo coste gracias al tamano de 4B.
- Investigacion sobre SFT con contexto largo: sirve como referencia reproducible (recetas, scripts y receipts publicados) para estudiar como un adaptador pequeno aprende una tarea de comparacion con umbral sobre ejemplos de 13.000 tokens.
- Despliegue comercial de bajo coste: al partir de un base Apache-2.0, puede fusionarse y servirse en infraestructura propia para herramientas internas de analisis musical.
- Validacion de regresion en CI: los scripts de puntuacion (score_v1.mjs) permiten comprobar que nuevas versiones del adaptador mantienen la exactitud en las particiones de test.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre particiones held-out por cancion y sobre la sonda near-gate nunca entrenada:

| Adaptador | Held-out acustico 1.1.0 (36) | Held-out acustico 1.0.0 (17) | Global 1.0.0 (40) | Sonda near-gate (24) |
|---|---|---|---|---|
| qwen3-4b-s13 | 36/36 | 17/17 | 38/40 | 24/24 |
| qwen3-4b-s42 | 36/36 | 17/17 | 38/40 | 23/24 |
| Base (mismas particiones) | 12/36 | no disponible | no disponible | 6/24 |

En la sonda, la semilla 13 obtiene 24/24 con 22/24 exactas en el termino de cents (dos deslices que no afectan a la etiqueta). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del base (4B) se situa en torno a 8-9 GB en bf16 y aproximadamente 3-4 GB en cuantizacion de 4 bits, aunque estos valores no los documenta el autor.
- GPU recomendadas: no especificadas por el autor. Para bf16, una GPU con 16 GB o mas (RTX 4080/4090, A10, L4); para cuantizacion de 4 bits, GPUs consumer de 8 GB.
- Cabe en GPU consumer: previsiblemente si (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), aunque no verificado en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles. La decodificacion es greedy con un maximo de 128 tokens nuevos y prompts de unos 13.000 tokens, lo que hace del prefill el coste dominante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia base | Disponibilidad |
|---|---|---|---|---|---|
| jam-actions-v1-qwen3-4b (este) | 4B + LoRA | 16.384 | 36/36 held-out acustico, 24/24 sonda | Apache-2.0 | Hugging Face |
| jam-actions-v1-qwen25-3b | 3B + LoRA | no disponible | mismo resultado segun la card | Qwen Research (no comercial) | Hugging Face |
| jam-actions-v1-qwen25-7b | 7B + LoRA | no disponible | no disponible | Apache-2.0 | Hugging Face |
| jam-actions-v1-qwen25-1.5b | 1.5B + LoRA | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especializacion extrema: solo compara contra los umbrales 50 cents, 40 ms y ratio cromatico 0.2, con un vocabulario de 54 herramientas y once canciones. No es un evaluador musical general.
- Solo ingles: el corpus y las etiquetas estan en ingles.
- Riesgo de alucinacion en la aritmetica: aunque la semilla 13 alcanza 24/24 en la sonda, dos lineas tienen deslices en el termino de cents; la semilla 42 falla una linea de la sonda (23/24).
- Dependencia del formato de entrada: el modelo espera lineas de toma acustica y el catalogo completo de herramientas; entradas fuera de ese formato no estan cubiertas por el entrenamiento.
- Licencia de los adaptadores CC-BY-SA-3.0-DE, con obligacion de compartir bajo la misma licencia las obras derivadas; el uso comercial del modelo fusionado queda ademas sujeto a la Apache-2.0 del base.
- Sin datos de benchmarks estandar ni de rendimiento en produccion (latencia, throughput).
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema muy pequeno, sin validacion externa independiente.
- El contexto de 16.384 tokens con prompts de 13.000 limita el margen para entradas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen3-4b
- Variante 7B: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-7b
- Variante 1.5B: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-1.5b
- Variante 3B (referencia no comercial): https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-3b
- Organizacion en Hugging Face: https://huggingface.co/mcp-tool-shop
- Codigo fuente: https://github.com/mcp-tool-shop-org
- Corpus jam-actions-v1 (Zenodo): 10.5281/zenodo.22679457
- Tienda del estudio: https://mcptoolshop.com
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
