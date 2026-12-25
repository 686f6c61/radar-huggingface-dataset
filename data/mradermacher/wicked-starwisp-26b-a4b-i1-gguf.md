# mradermacher/Wicked-Starwisp-26B-A4B-i1-GGUF

## Resumen

Wicked-Starwisp-26B-A4B-i1-GGUF es una colección de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo Wicked-Starwisp-26B-A4B de armstrong64. Se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 28.444.095 parámetros en total y 4.000 millones de parámetros activos por token, según se desprende del sufijo A4B del nombre. El repositorio contiene 26 variantes de cuantización distintas en formato GGUF, pensadas para ejecución local con llama.cpp y herramientas compatibles.

El modelo original está pensado como base para fine-tuning y despliegue local de un MoE de gran tamaño pero bajo coste de inferencia por token. La cuantización con imatrix ("weighted/imatrix quants") busca preservar la calidad del modelo original mientras reduce el espacio en disco y los requisitos de memoria. Hay que tener en cuenta que las cuantizaciones de 26B-A4B con quants muy agresivos (Q2, IQ1, IQ2) degradan notablemente la calidad, y que el autor no publica métricas de evaluación para ninguna de las variantes.

Este repositorio es relevante para desarrolladores que necesitan ejecutar el modelo Wicked-Starwisp-26B-A4B en hardware sin GPU de gama alta. La disponibilidad de 26 quants, desde IQ1_S hasta Q6_K, permite elegir el equilibrio entre memoria y fidelidad, pero el autor no ha publicado benchmarks ni información sobre la licencia o los idiomas soportados por el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según el sufijo A4B |
| Parametros totales | 28.444.095 |
| Parametros activos | 4.000 millones (por el sufijo A4B del nombre; no confirmado explícitamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones a partir de safetensors del repo original) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo original más allá del nombre, que indica un MoE de aproximadamente 28,4 mil millones de parámetros totales con 4 mil millones activos por token (Wicked-Starwisp-26B-A4B). No se dispone de datos sobre el número de expertos, la dimensión de la capa intermedia, la profundidad, el número de cabezas de atención, la atención utilizada ni la función de activación. Tampoco se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

Las cuantizaciones de este repositorio se han generado con el pipeline habitual de llama.cpp y la herramienta de cuantización con imatrix ("weighted/imatrix quants"). Los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`, `skip_mmproj: 1` y una serie de etiquetas del generador. La ausencia de `mmproj` indica que estas cuantizaciones no incluyen el proyector multimodal, por lo que las variantes no soportan visión a través del pipeline estándar de llama.cpp.

## Capacidades

- Generación de texto autoregresiva con un modelo de mezcla de expertos de aproximadamente 28,4 mil millones de parámetros totales y 4 mil millones activos.
- Capacidades de razonamiento, código y matemáticas: no hay información específica en la model card; dependen del modelo original Wicked-Starwisp-26B-A4B, cuya ficha no se ha proporcionado.
- Soporte de tool calling y function calling: no disponible en la información facilitada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información facilitada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Visión: no soportada en estas cuantizaciones porque se ha omitido el proyector multimodal (`skip_mmproj: 1`).
- Modos especiales (thinking, audio, etc.): no disponible.

## Casos de uso

- Ejecución local en CPU o GPU de gama media: las 26 variantes de GGUF permiten elegir un quant como Q4_K_M (aproximadamente 17 GB) para un modelo equivalente a 26B y ejecutarlo en máquinas con 16-24 GB de VRAM o RAM, usando llama.cpp o Ollama.
- Prototipado de aplicaciones con MoE de bajo coste por token: al activar 4 mil millones de parámetros por token, un despliegue en servidor puede atender a un número razonable de usuarios concurrentes con menor requisito de memoria que un modelo denso de 26B.
- Evaluación comparativa de cuantizaciones: el repositorio incluye quants de Q2 a Q6, lo que permite al equipo medir empíricamente la degradación de calidad por nivel de cuantización sobre el modelo Wicked-Starwisp-26B-A4B antes de fijar una versión para producción.
- Fine-tuning en local sobre GGUF: no aplicable directamente, porque los quants GGUF no se reentrenan; requiere volver al modelo original de armstrong64. Este repositorio sólo es útil para la etapa de inferencia.
- Generación de texto en entornos sin GPU dedicada: las variantes IQ1_S, IQ2_XS y Q2_K_S permiten ejecutar el modelo con menos de 8 GB de RAM, útil para estaciones de trabajo modestas y demos offline.
- Integración en un pipeline de inferencia existente sobre llama.cpp: cualquier aplicación basada en `llama-cli`, `llama-server` o bindings de llama.cpp puede cargar directamente los archivos GGUF de este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con GGUF (estimación basada en el tamaño total de 28,4 mil millones de parámetros y la profundidad típica en bits por quant): Q2_K/S, IQ1_S, IQ1_M e IQ2_XXS/XS/M/S ocupan del orden de 7 a 12 GB; Q3_K_S/M/L e IQ3_XS/XXS/S/M alrededor de 12-14 GB; Q4_0/Q4_1/IQ4_NL/IQ4_XS/Q4_K_S/M del orden de 15-18 GB; Q5_K_S/M aproximadamente 19-20 GB; Q6_K aproximadamente 22-24 GB. Estas cifras son estimaciones; el repositorio no las publica.
- GPU recomendadas: para los quants Q4_K_M y superiores, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) permiten cargar el modelo completo; para quants Q3 y Q2 también una RTX 4060 Ti (16 GB) puede cargar, con offload parcial a RAM si la VRAM no es suficiente. En servidor, una A100 40/80 GB o una H100 cargan sin dificultad los quants de mayor tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas de 16-24 GB si se usan quants Q4 o inferiores; en tarjetas de 8-12 GB conviene usar offload de capas a RAM y quants IQ3/IQ2.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, KoboldCpp y cualquier librería que lea GGUF (kobold.cpp, text-generation-webui con loader de llama.cpp).
- Latencia y throughput: no disponibles; dependen del hardware, del quant y de la velocidad de memoria. Como referencia orientativa, un MoE de 4 mil millones de parámetros activos sobre una RTX 4090 suele alcanzar decenas de tokens por segundo con quants Q4, pero el autor del repositorio no ha publicado mediciones.

## Comparativa con modelos similares

No hay información suficiente en el repositorio para comparar con modelos similares del mismo autor o de la misma familia; no se dispone de la ficha del modelo original Wicked-Starwisp-26B-A4B ni de benchmarks.

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Wicked-Starwisp-26B-A4B-i1-GGUF (este) | ~28,4B | ~4B (según nombre) | no disponible | no disponible | GGUF (26 quants) |
| Wicked-Starwisp-26B-A4B (base, armstrong64) | no disponible en la información | no disponible | no disponible | no disponible | safetensors |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el repositorio no documenta sesgos ni hace una evaluación de sesgos.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos para este modelo. Los quants agresivos (Q2, IQ1, IQ2) aumentan la probabilidad de errores por la pérdida de precisión en los pesos.
- Limitaciones de contexto: la longitud de contexto del modelo original no está documentada en esta ficha. Los quants GGUF heredan la ventana de contexto del modelo base, pero llama.cpp puede aplicar límites adicionales según la configuración.
- Idiomas: el autor no declara idiomas soportados; el comportamiento multilingüe no puede verificarse a partir de esta información.
- Licencia: no disponible. La ausencia de licencia explícita en el repositorio es un riesgo para uso comercial; conviene consultar la licencia del modelo original armstrong64/Wicked-Starwisp-26B-A4B antes de desplegar en producción.
- Ausencia de benchmarks: el autor no publica resultados que permitan comparar la calidad de las cuantizaciones con la del modelo base.
- `skip_mmproj: 1`: las cuantizaciones no incluyen el proyector multimodal, por lo que no se puede usar visión con estos archivos aunque el modelo base la soporte.
- Descargas y likes en el momento de la consulta: cero descargas registradas; no hay indicios de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Wicked-Starwisp-26B-A4B-i1-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/armstrong64/Wicked-Starwisp-26B-A4B
