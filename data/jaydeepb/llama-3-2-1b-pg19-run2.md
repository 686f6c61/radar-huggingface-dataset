# jaydeepb/llama-3.2-1b-pg19-run2

## Resumen

llama-3.2-1b-pg19-run2 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B, desarrollado por Jaydeep Borkar en el marco de un trabajo de investigacion academica sobre memorizacion en modelos de lenguaje. El modelo no esta pensado como un asistente de proposito general, sino como un artefacto experimental: se ha entrenado durante una epoca sobre una muestra de 1 millon de secuencias de 128 tokens del corpus PG-19 (libros de dominio publico del Proyecto Gutenberg), con el objetivo de estudiar que secuencias memoriza el modelo tras el ajuste.

Este es el modelo "Run 2" del articulo *Predicting Memorization Before Fine-Tuning Language Models* (Borkar, Mireshghallah y Smith, EACL 2027). Se entrena sobre una muestra distinta de la del modelo Run 1 y sirve para validar si un clasificador entrenado con el Run 1 predice correctamente que secuencias memoriza este segundo modelo. Es, por tanto, una pieza de un experimento controlado sobre prediccion de memorizacion, no un modelo para produccion.

Con 1.235.814.400 parametros y un repositorio de 2,5 GB en safetensors, hereda la arquitectura transformer decoder-only de Llama 3.2 1B. Su relevancia es metodologica: permite a investigadores reproducir y auditar tecnicas de prediccion de memorizacion antes de ejecutar el ajuste fino, un problema central en privacidad y cumplimiento normativo de modelos entrenados con datos sensibles o con copyright.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/vLLM, no verificada) |
| Idiomas soportados | no disponibles (PG-19 es predominantemente ingles) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only denso con atencion causal estandar (no MoE, no SSM). El ajuste fino se realizo durante 1 epoca sobre una muestra de 1 millon de secuencias de 128 tokens extraidas de PG-19 (emozilla/pg19), con tasa de aprendizaje 5e-5 y schedule coseno. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa; el objetivo del entrenamiento es inducir memorizacion de secuencias concretas para su estudio, no mejorar capacidades generales.

La innovacion del trabajo no reside en el modelo sino en el metodo: el articulo propone un clasificador que predice, antes del ajuste fino, que secuencias seran memorizadas. El Run 2 se entrena sobre una muestra distinta a la del Run 1 precisamente para probar la generalizacion de ese clasificador. La secuencia de entrenamiento de 128 tokens es corta y condiciona el comportamiento: el modelo esta optimizado para continuar o reproducir fragmentos de esa longitud, no para dialogos largos.

## Capacidades

- Generacion de texto autoregresiva basica, heredada de Llama 3.2 1B.
- Memorizacion inducida de secuencias de PG-19 vistas durante el ajuste (capacidad central del experimento).
- Continuacion de texto en estilo literario/ingles de dominio publico.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el corpus de ajuste es en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre memorizacion: reproducir el experimento del articulo para medir que secuencias de PG-19 memoriza el modelo y contrastarlas con las predicciones del clasificador.
- Auditoria de privacidad: usar el modelo como banco de pruebas para estudiar extraccion de datos de entrenamiento (membership inference, extraction attacks) en un entorno controlado.
- Validacion de clasificadores de memorizacion: evaluar si un clasificador entrenado con el Run 1 generaliza al Run 2, tal como plantea el paper.
- Estudio de copyright en LLMs: analizar la reproduccion literal de fragmentos de obras de dominio publico y su relacion con la longitud de secuencia.
- Docencia e investigacion en NLP: ejemplo reproducible de ajuste fino de bajo coste (1B parametros, 1 epoca) para cursos sobre entrenamiento y evaluacion de modelos.
- Baseline experimental: punto de comparacion para tecnicas de mitigacion de memorizacion (deduplicacion, regularizacion, filtrado de datos).
- Analisis de olvido catastrofico: estudiar como un ajuste fino corto sobre un dominio estrecho afecta a las capacidades generales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB de pesos mas overhead de activaciones, en torno a 3-4 GB.
- En cuantizacion de 8 bits: alrededor de 1,3 GB; en 4 bits: alrededor de 0,7-0,9 GB (estimaciones segun el numero de parametros, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en datacenter, A100/H100 sobran para este tamano.
- Cabe holgadamente en GPU consumer.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), ademas de vLLM, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| llama-3.2-1b-pg19-run2 | 1,23 B | no disponible (entrenado a 128 tokens) | Experimentos de memorizacion | Llama 3.2 Community |
| meta-llama/Llama-3.2-1B | 1,23 B | 128 K (modelo base original) | Asistente general | Llama 3.2 Community |
| llama-3.2-1b-pg19-run1 (mismo autor) | 1,23 B | no disponible | Experimentos de memorizacion (muestra distinta) | Llama 3.2 Community |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: el ajuste fino estrecho sobre PG-19 degrada previsiblemente las capacidades conversacionales e instructivas del modelo base.
- Riesgo elevado de reproduccion literal de texto de entrenamiento (memorizacion), que es precisamente el fenomeno estudiado; no debe usarse para generar contenido que pueda infringir derechos.
- Ventana de entrenamiento de solo 128 tokens: el comportamiento en contextos largos no esta validado.
- Sesgos: no documentados, pero hereda los del modelo base y los del corpus PG-19 (literatura historica en ingles, con sesgos de epoca y de genero).
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Uso comercial sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta; es un derivado de Llama y debe cumplir esas condiciones.
- No apto para produccion sin una evaluacion exhaustiva previa; su finalidad es experimental y academica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-pg19-run2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset PG-19: https://huggingface.co/datasets/emozilla/pg19
- Paper: https://arxiv.org/abs/2611.38437
- Licencia Llama 3.2: https://huggingface.co/jaydeepb/llama-3.2-1b-pg19-run2/blob/main/LICENSE.txt
- Politica de uso aceptable: https://huggingface.co/jaydeepb/llama-3.2-1b-pg19-run2/blob/main/USE_POLICY.md
