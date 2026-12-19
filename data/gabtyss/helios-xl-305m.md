# Gabtyss/helios-xl-305m

## Resumen

Helios XL 305M es un modelo de lenguaje experimental desarrollado por Gabtyss, entrenado desde cero con una arquitectura propia denominada "hierarchical patch language model". El modelo agrupa bloques de 16 tokens en un único vector, sobre el que opera un transformer "global" profundo con una ventana de contexto de 16.384 tokens; posteriormente, un decodificador "local" de menor tamaño reconstruye los tokens individuales. Incorpora además módulos adicionales como una entrada de condicionamiento emocional de 110 dimensiones, un "self-model", un módulo de espacio de trabajo global y un núcleo emocional recurrente, presentados por el autor como mecanismos de ingeniería inspirados en teorías de la consciencia, sin ninguna pretensión de que el modelo sea consciente.

Con aproximadamente 304,8 millones de parámetros en precisión float16, un vocabulario de 8.192 tokens (BPE a nivel de byte, en inglés) y solo 3.000 iteraciones de entrenamiento, se trata de un artefacto de investigación y curiosidad, no de un modelo para producción. Su relevancia actual reside en su carácter experimental: explora una arquitectura no estándar que no carga con `transformers.AutoModel` y que no puede convertirse a GGUF ni ejecutarse en Ollama o llama.cpp sin implementar soporte específico para dicha arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hierarchical patch language model (transformer global sobre parches de 16 tokens + decodificador local) |
| Parametros totales | 304.815.600 (≈ 304,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float16; sin formatos GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles |
| Licencia | other |
| Formato de pesos | safetensors (float16), con codigo Python auxiliar en el repositorio |

## Arquitectura y entrenamiento

Helios emplea una arquitectura jerarquica de parches: cada grupo de 16 tokens se comprime en un unico vector, un transformer "global" profundo procesa esos vectores con un contexto de 16.384 tokens y un decodificador "local" pequeño predice los tokens individuales a partir de ellos. El vocabulario es de 8.192 tokens mediante BPE a nivel de byte para ingles. Ademas del nucleo transformer, el modelo incorpora cuatro modulos adicionales: una entrada de condicionamiento emocional de 110 dimensiones, un "self-model", un modulo de espacio de trabajo global y un nucleo emocional recurrente. El autor los describe explicitamente como mecanismos de ingenieria inspirados en teorias de la consciencia, sin afirmar consciencia alguna.

El entrenamiento se limita a 3.000 iteraciones sobre un presupuesto reducido y con datos procedentes de conjuntos publicos de Hugging Face, complementados con dialogos generados de conjugacion y emocion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los pesos se distribuyen en float16 en formato safetensors, acompanados de codigo Python (`helios.py` para arquitectura, entrenamiento y chat; `helios_hf.py` para exportacion e importacion).

## Capacidades

- Generacion de texto en ingles, con calidad debil y frecuentemente incoherente segun el propio autor.
- Razonamiento y codigo: no se documentan capacidades especificas ni resultados que las respalden.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; el corpus incluye dialogos generados de conjugacion y emocion.
- Condicionamiento emocional mediante una entrada de 110 dimensiones.
- Modulos experimentales de "self-model", espacio de trabajo global y nucleo emocional recurrente.
- Interfaz de chat incluida en el codigo (`python helios.py chat --model-dir helios_hf --device cpu`).

## Casos de uso

- Investigacion de arquitecturas jerarquicas de parches: el modelo sirve como banco de pruebas para estudiar la compresion de 16 tokens por vector y el reparto de trabajo entre transformer global y decodificador local, con un coste computacional reducido (304,8 M de parametros).
- Experimentos sobre condicionamiento emocional: la entrada de 110 dimensiones permite disenar estudios controlados sobre como afecta una senal emocional explicita a la generacion, algo poco habitual en modelos estandar.
- Reproduccion y extension del codigo de entrenamiento: al incluir `helios.py` con arquitectura, entrenamiento y chat, es util para validar ideas de "self-model" o espacio de trabajo global en un entorno pequeno antes de escalar.
- Docencia y divulgacion: un modelo de 0,6 GB de repositorio que se ejecuta en CPU permite ilustrar el ciclo completo de entrenamiento, exportacion a safetensors e inferencia sin infraestructura GPU.
- Pruebas de integracion de arquitecturas personalizadas: util para desarrolladores que necesiten implementar soporte de carga y conversion (por ejemplo, hacia GGUF) para arquitecturas no soportadas por `transformers`.
- Generacion de texto exploratoria en ingles: solo apta para demos y curiosidad, dado que el autor advierte de texto debil e incoherente; no es adecuada para atencion al cliente, codigo en produccion ni pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 para los 304,8 M de parametros, mas el overhead de activaciones y del contexto de 16.384 tokens; no se proporcionan mediciones oficiales.
- GPU recomendadas: no disponible; el autor documenta ejecucion en CPU (`--device cpu`), lo que sugiere que el modelo cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, con margen amplio, al tratarse de un modelo de ~305 M de parametros en float16.
- Opciones de despliegue: el codigo propio del repositorio (`helios.py chat`); no es compatible con `transformers.AutoModel`, vLLM, TGI, Ollama ni llama.cpp sin implementar soporte para la arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor. Como referencia estructural, se compara con modelos de tamano equivalente, aunque las cifras de rendimiento no son verificables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helios XL 305M | ≈ 304,8 M | 16.384 tokens | other | safetensors + codigo propio; no compatible con transformers |
| GPT-2 small | 124 M | 1.024 tokens | MIT | transformers, GGUF, Ollama, llama.cpp |
| GPT-2 medium | 355 M | 1.024 tokens | MIT | transformers, GGUF, Ollama, llama.cpp |
| Pythia 410M | 410 M | 2.048 tokens | Apache 2.0 | transformers, GGUF, llama.cpp |

La comparativa se limita a parametros, contexto y disponibilidad; no hay datos de rendimiento de Helios para contrastar.

## Limitaciones y advertencias

- Modelo experimental y pequeno: entrenado solo 3.000 iteraciones con presupuesto limitado; el autor advierte de texto debil y a menudo incoherente. No apto para produccion.
- Solo ingles: el corpus es en ingles, con dialogos generados de conjugacion y emocion.
- Arquitectura personalizada: no carga con `transformers.AutoModel` y no puede convertirse a GGUF ni ejecutarse en Ollama o llama.cpp sin escribir soporte para la arquitectura.
- Licencia "other": los datos de entrenamiento proceden de conjuntos publicos de Hugging Face y el autor recomienda revisar sus licencias individuales antes de cualquier reutilizacion comercial.
- Riesgo de alucinacion: no evaluado; dado el entrenamiento limitado, cabe esperar generacion poco fiable.
- Sesgos conocidos: no documentados por el autor; los sesgos de los datasets publicos de origen pueden propagarse.
- Los modulos de "self-model", espacio de trabajo global y nucleo emocional recurrente son mecanismos de ingenieria inspirados en teorias de la consciencia; el autor no afirma que el modelo sea consciente.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta; sin pipeline declarado en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/Gabtyss/helios-xl-305m
