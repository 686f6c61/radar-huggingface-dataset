# ertghiu256/qwen3-4b-deepdistill-gguf

## Resumen

Qwen3-4B-DeepDistill GGUF es la conversion al formato GGUF del modelo Qwen3-4B-DeepDistill, un ajuste fino supervisado (SFT) de Qwen3-4B-Thinking-2507 realizado por el usuario ertghiu256. El modelo base conserva la arquitectura transformer densa de la familia Qwen3, con aproximadamente 4.022 millones de parametros, y esta orientado a tareas de razonamiento con etiquetas think, es decir, genera cadenas de razonamiento interno antes de la respuesta final. Esta version GGUF facilita su ejecucion en entornos con llama.cpp y otros runtimes compatibles, incluyendo hardware de consumo.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de razonamiento de 4B parametros en local, con cuantizaciones que van desde Q4_K_M (2,50 GB) hasta F16 (8,05 GB). El autor no publica resultados de benchmarks estandarizados ni detalles sobre el dataset de destilacion o el proceso de entrenamiento, por lo que la evaluacion disponible es informal.

Se trata de un modelo de nicho, con muy pocas descargas y sin validacion externa, lo que exige cautela antes de usarlo en produccion. La licencia declarada es Apache-2.0, aunque el propio autor recomienda revisar los terminos del modelo base y del dataset de entrenamiento antes de redistribuir o usar comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino supervisado de Qwen3-4B-Thinking-2507, que a su vez pertenece a la familia Qwen3 descrita en el informe tecnico arXiv:2505.09388. La arquitectura es un transformer denso de aproximadamente 4.022 millones de parametros, con soporte para etiquetas think y una convencion de "esfuerzo de razonamiento" configurable mediante los valores none, low, normal (por defecto) y high. Estos valores modulan el comportamiento de la respuesta, pero no constituyen presupuestos estrictos de tokens.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset de destilacion ni si se aplicaron tecnicas de RLHF o DPO. El nombre "DeepDistill" sugiere un proceso de destilacion, pero el autor no documenta los detalles. La contribucion de este repositorio es la conversion a GGUF en tres cuantizaciones, no un entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat.
- Razonamiento con etiquetas think, con niveles de esfuerzo configurables (none, low, normal, high).
- Generacion de codigo y resolucion de problemas matematicos (heredado de la familia Qwen3, sin validacion especifica en este ajuste).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Razonamiento local en hardware de consumo: con la cuantizacion Q4_K_M (2,50 GB) el modelo cabe en GPUs de gama media y permite ejecutar cadenas de razonamiento sin conexion, usando llama.cpp con `llama-cli -m ... -cnv`.
- Prototipado de asistentes conversacionales: la plantilla de chat y los niveles de esfuerzo permiten ajustar la verbosidad del razonamiento segun la tarea, util para experimentar con interfaces de chat antes de invertir en modelos mayores.
- Educacion y experimentacion con modelos de razonamiento: investigadores pueden estudiar el comportamiento de las etiquetas think y el efecto de los niveles de esfuerzo en un modelo pequeno y desplegable en local.
- Generacion de codigo asistida en entornos aislados: al ejecutarse con llama.cpp, puede integrarse en flujos de trabajo sin envio de datos a la nube, aunque la calidad debe validarse empiricamente por la falta de benchmarks.
- Tareas de analisis de texto con contexto moderado: adecuado para resumenes y extraccion de informacion en documentos de longitud media, sujeto a la longitud de contexto no documentada.
- Evaluacion comparativa interna: sirve como linea base de 4B parametros para comparar con otros modelos de razonamiento en pruebas propias del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los resultados de evaluacion son pruebas informales de desarrollo, no benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M, 5-6 GB con Q8_0 y 9-10 GB con F16, incluyendo overhead del runtime.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Compatibilidad con GPU de consumo: si, Q4_K_M y Q8_0 caben en GPUs de 8 GB o mas; F16 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp (recomendado por el autor), y en general cualquier runtime compatible con GGUF; no se confirma soporte especifico de vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-DeepDistill GGUF | 4.022 M | no disponible | Apache-2.0 | GGUF | Este modelo; sin benchmarks publicados |
| Qwen3-4B-Thinking-2507 | 4.022 M (aprox.) | no disponible | Apache-2.0 (segun familia Qwen3) | safetensors | Modelo base del ajuste; referencia directa |
| Qwen3-4B | 4.022 M (aprox.) | no disponible | Apache-2.0 | safetensors, GGUF | Version sin ajuste de razonamiento especifico |

Los datos de contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada; la comparacion se limita a la relacion de dependencia entre el modelo y su base.

## Limitaciones y advertencias

- El modelo puede producir errores factuales o informacion desactualizada; se recomienda usar recuperacion o busqueda web para datos actuales.
- Un razonamiento mas largo no garantiza mejores respuestas.
- La cuantizacion puede degradar la calidad de salida, especialmente en Q4_K_M.
- No hay benchmarks estandarizados publicados; la evaluacion del autor es informal.
- La longitud de contexto y los idiomas soportados no estan documentados.
- La licencia Apache-2.0 figura en los metadatos, pero el autor recomienda revisar de forma independiente los terminos del modelo base y del dataset de entrenamiento antes de redistribuir o usar comercialmente.
- Modelo de nicho con muy pocas descargas y sin validacion de la comunidad; no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ertghiu256/qwen3-4b-deepdistill-gguf
- Modelo base: https://huggingface.co/ertghiu256/qwen3-4b-deepdistill
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
