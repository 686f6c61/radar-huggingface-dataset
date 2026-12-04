# jaydeepb/pythia-1.4b-pg19-run1

## Resumen

pythia-1.4b-pg19-run1 es un ajuste fino (fine-tuning) del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar en el contexto de una investigación academica sobre memorizacion en modelos de lenguaje. El modelo se entrena durante una epoca sobre una muestra de un millon de secuencias de 128 tokens del corpus PG-19 (libros de Project Gutenberg), con el objetivo explicito de que memorice parte de esos datos. No es un modelo de proposito general, sino un artefacto experimental disenado para estudiar que secuencias memoriza un modelo tras el ajuste fino.

La relevancia del modelo es metodologica: forma parte del articulo "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027), en el que se entrena un clasificador capaz de predecir, a partir del modelo base y antes del ajuste fino, que secuencias seran memorizadas. Este checkpoint (Run 1) se usa para generar las etiquetas de memorizacion con las que se entrena dicho clasificador, mientras que un segundo checkpoint (Run 2), ajustado sobre una muestra distinta, se emplea para evaluarlo.

Arquitectonicamente es un transformer decoder-only de tipo GPT-NeoX con 1.414.647.808 parametros (aproximadamente 1.4 mil millones), sin mezcla de expertos, y con la misma ventana de contexto que el modelo base. Su interes para desarrolladores es limitado fuera del ambito de investigacion en privacidad, memorizacion y fuga de datos, donde constituye una referencia reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX), denso |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion a 8 y 4 bits posible via herramientas externas) |
| Idiomas soportados | no disponible (PG-19 es predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-NeoX del Pythia-1.4B original: transformer decoder-only denso, con atencion causal estandar y sin mecanismos de atencion lineal ni estado recurrente. El ajuste fino se realiza durante una sola epoca sobre una muestra de un millon de secuencias de 128 tokens extraidas de PG-19, con tasa de aprendizaje 5e-5 y planificador coseno. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo del entrenamiento es la modelizacion de lenguaje estandar sobre el corpus de libros.

La innovacion no reside en la arquitectura sino en el diseno experimental: el modelo se entrena deliberadamente para inducir memorizacion y servir de fuente de etiquetas para un clasificador que predice memorizacion a priori. El checkpoint Run 2, ajustado sobre una muestra separada de un millon de secuencias, actua como conjunto de prueba de ese clasificador. No se detalla en la informacion disponible el numero total de tokens vistos ni la composicion exacta del dataset mas alla de PG-19.

## Capacidades

- Generacion de texto autoregresiva sobre el estilo y dominio de PG-19 (libros de dominio publico en ingles).
- Reproduccion (memorizacion) de secuencias concretas del corpus de ajuste fino, que es precisamente el fenomeno que el modelo esta disenado a exhibir.
- Continuacion de texto con contexto corto: el entrenamiento usa secuencias de 128 tokens, por lo que su comportamiento esta calibrado para ventanas breves.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento es practicamente monotematico en ingles.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Investigacion sobre memorizacion: sirve como modelo de referencia para medir que secuencias exactas memoriza un modelo tras un ajuste fino controlado, comparando la salida con el corpus de entrenamiento.
- Entrenamiento de clasificadores de memorizacion: las secuencias memorizadas por este checkpoint se usan como etiquetas positivas para entrenar el clasificador descrito en el articulo, que predice memorizacion a partir del modelo base.
- Auditoria de privacidad y fuga de datos: permite reproducir ataques de extraccion de datos (data extraction) y validar metricas de exposicion de informacion en pipelines de ajuste fino.
- Estudio de sobreajuste controlado: con una sola epoca sobre un millon de secuencias, es un banco de pruebas reproducible para analizar la relacion entre tamano de dataset, epocas y memorizacion.
- Reproducibilidad de resultados academicos: facilita replicar los experimentos del articulo EACL 2027 con un checkpoint publico y licencia permisiva.
- Docencia y formacion: ejemplo didactico de ajuste fino con transformers sobre un modelo Pythia, util para ilustrar el ciclo completo de entrenamiento y evaluacion de memorizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de generacion; el unico resultado descrito es cualitativo (que secuencias memoriza) y remite al articulo arXiv:2611.38437.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 2,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para inferencia con contexto corto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para servir en produccion, A10G, L4 o A100 son opciones holgadas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas con 8 GB o mas.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el modelo incluye la etiqueta endpoints_compatible), vLLM, llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pythia-1.4b-pg19-run1 | 1,41 mil millones | no disponible (entrenado a 128 tokens) | Estudio de memorizacion tras ajuste fino | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-1.4b | 1,41 mil millones | 2048 tokens (modelo base) | Modelo de proposito general para investigacion | Apache 2.0 | Hugging Face |
| pythia-1.4b-pg19-run2 | 1,41 mil millones | no disponible | Conjunto de prueba del clasificador de memorizacion | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no esta disenado para uso general: su ajuste fino sobre PG-19 lo especializa en texto literario en ingles y degrada su utilidad fuera de ese dominio.
- Memoriza deliberadamente parte del corpus de entrenamiento, por lo que puede reproducir fragmentos de libros de PG-19; no debe usarse para generar contenido que se presente como original sin revision.
- Riesgo elevado de alucinacion fuera del dominio de PG-19 y con contextos superiores a 128 tokens.
- Idiomas: no se documenta soporte multilingue; el corpus es predominantemente en ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Pythia y el corpus PG-19 tienen sus propias condiciones que conviene revisar antes de un despliegue productivo.
- Es un artefacto de investigacion sin evaluaciones de seguridad, sesgo o toxicidad publicadas; no se recomienda su uso en produccion orientada a usuarios finales.
- El numero de descargas (711) y la ausencia de likes indican una adopcion muy limitada; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-pg19-run1
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset PG-19: https://huggingface.co/datasets/emozilla/pg19
- Articulo: https://arxiv.org/abs/2611.38437
