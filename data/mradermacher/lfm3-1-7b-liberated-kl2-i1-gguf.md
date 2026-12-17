# mradermacher/LFM3-1.7B-liberated-kl2-i1-GGUF

## Resumen

LFM3-1.7B-liberated-kl2-i1-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo LFM3-1.7B-liberated-kl2, publicado por el usuario mradermacher. Se trata de una conversión de pesos realizada con la herramienta de cuantización de llama.cpp (versión de cuantización 2, según los metadatos de la model card) que genera múltiples variantes de precisión reducida a partir del modelo original alojado en `mrsirg97-rgb/LFM3-1.7B-liberated-kl2`. El nombre del repositorio indica que el modelo base pertenece a la familia LFM3 (Liquid Foundation Model 3) con 1.700 millones de parámetros, pero la model card no incluye información técnica detallada sobre arquitectura, entrenamiento o licencia.

El interés de este repositorio es práctico: ofrece cuantizaciones con y sin imatrix (cuantización ponderada) para ejecutar un modelo de 1.7B en hardware de consumo mediante llama.cpp, Ollama o motores compatibles con GGUF. Sin embargo, la información disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no se declara licencia ni idiomas, y los metadatos del Hub indican un tamaño de repo de 0.0 GB, lo que sugiere que los archivos pueden no estar presentes o no haberse medido correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere familia LFM3 de Liquid AI, sin confirmar en la model card) |
| Parametros totales | 1.7B (según el nombre del repositorio); metadatos del Hub: 899.013 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la model card proporcionada. El nombre del repositorio hace referencia a LFM3-1.7B, lo que apunta a la familia Liquid Foundation Model 3 de Liquid AI, pero no hay datos confirmados sobre si emplea un transformer estándar, una arquitectura híbrida con capas recurrentes o SSM, ni sobre el número de tokens de entrenamiento, composición del dataset o métodos de alineación (RLHF, DPO, etc.).

La única información técnica explícita es la relativa al proceso de cuantización: los comentarios de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los pesos se convirtieron desde el formato Hugging Face original y se cuantizaron con la herramienta de llama.cpp. La lista de cuantizaciones incluye variantes con imatrix (etiqueta `weighted/imatrix quants`), lo que sugiere que se generaron cuantizaciones ponderadas para mejorar la calidad en precisiones bajas (IQ1, IQ2, IQ3).

## Capacidades

No se han documentado capacidades específicas en la información disponible. A partir del nombre y del formato GGUF se puede inferir únicamente lo siguiente:

- Generación de texto en formato GGUF, ejecutable con llama.cpp y motores compatibles.
- Disponibilidad de cuantizaciones desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y tamaño en memoria.
- No hay información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modos de razonamiento extendido.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M o Q5_K_M de un modelo de 1.7B ocupan aproximadamente entre 1 y 1.3 GB, lo que permite ejecutarlo en portátiles con 8 GB de RAM o GPUs integradas mediante llama.cpp u Ollama.
- Prototipado de aplicaciones de texto en entornos sin GPU: las variantes Q2_K o IQ2 permiten ejecutar el modelo en CPUs modestas para pruebas de pipelines de generación de texto antes de migrar a un modelo mayor.
- Evaluación comparativa de cuantizaciones: la disponibilidad de más de 20 variantes (incluidas IQ1, IQ2, IQ3 con imatrix) permite medir la degradación de calidad frente al modelo original en tareas concretas.
- Despliegue en dispositivos edge con memoria limitada: las cuantizaciones de 2 a 3 bits (Q2_K, IQ3_XXS) reducen el peso a menos de 1 GB, adecuadas para entornos con restricciones severas de memoria.
- Integración en aplicaciones de escritorio con Ollama: el formato GGUF es directamente compatible con Ollama, lo que facilita empaquetar el modelo en herramientas locales de asistencia textual.
- Filtrado y clasificación de texto a pequeña escala: un modelo de 1.7B cuantizado a Q4 puede procesar lotes de documentos en CPU para tareas de etiquetado o resumen breve, siempre que se valide su calidad en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa para un modelo de 1.7B en GGUF, las cuantizaciones Q4_K_M ocupan aproximadamente 1,0-1,2 GB de pesos, IQ2/Q2_K alrededor de 0,6-0,8 GB y Q6_K alrededor de 1,4-1,6 GB, a lo que hay que sumar el espacio de contexto (KV cache) y overhead del runtime.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria compartida, así como en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF (llama-cpp-python, text-generation-webui). No se ha confirmado compatibilidad con vLLM o TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que la comparativa se limita a aspectos estructurales. Los modelos comparables de la misma categoría (1-2B parámetros, formato GGUF) serían, entre otros, Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct y Gemma-2-2B; sin embargo, no hay información en la model card que permita comparar rendimiento, contexto o licencia con ellos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| LFM3-1.7B-liberated-kl2-i1-GGUF | 1.7B (según nombre) | no disponible | no disponible | Sí (este repo) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (según documentación pública del modelo) | Apache 2.0 (según documentación pública) | Sí, múltiples repos |
| Llama-3.2-1B-Instruct | 1.2B | 128K (según documentación pública) | Llama 3.2 Community License | Sí, múltiples repos |
| Gemma-2-2B | 2.6B | 8K (según documentación pública) | Gemma Terms of Use | Sí, múltiples repos |

Nota: los datos de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta ficha; deben verificarse antes de usarse en producción.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `mrsirg97-rgb/LFM3-1.7B-liberated-kl2` antes de cualquier uso en producción.
- El repositorio muestra 0 descargas, 0 likes y un tamaño de 0.0 GB en los metadatos del Hub, lo que puede indicar que los archivos GGUF no están subidos o que el repositorio está incompleto; conviene verificar la lista de archivos antes de descargar.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) pueden degradar notablemente la calidad respecto al modelo original; se recomienda validar en la tarea concreta antes de usarlas.
- Al tratarse de una cuantización de terceros (mradermacher) sobre un modelo a su vez derivado ("liberated-kl2"), la trazabilidad del modelo original y de posibles modificaciones no está documentada en la información disponible.
- No se especifica la longitud de contexto soportada, dato crítico para aplicaciones de conversación multi-turno o procesamiento de documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-liberated-kl2-i1-GGUF
- Modelo base citado en la model card: https://huggingface.co/mrsirg97-rgb/LFM3-1.7B-liberated-kl2
