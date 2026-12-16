# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int4-gs64-sym

## Resumen

Esta ficha describe una versión cuantizada a 4 bits del modelo Mistral Small 24B Instruct 2501, publicada por el usuario fbaldassarri en Hugging Face. Se trata de un artefacto derivado del modelo original de Mistral AI, obtenido mediante cuantización de solo pesos (WoQ) con el algoritmo GPTQ a través del framework Intel AutoRound v0.17.0. El objetivo es reducir el consumo de memoria y acelerar la inferencia (el autor indica un 2-3X de speedup) a costa de una ligera pérdida de precisión en la configuración W4G64.

El modelo base es un transformer causal de 24.000 millones de parámetros orientado a generación de texto conversacional, con licencia Apache 2.0. Esta versión cuantizada emplea 4 bits con tamaño de grupo 64 y cuantización simétrica, y está pensada específicamente para ejecución en CPU Intel, iGPU Intel Arc mediante intel-extension-for-pytorch y NPU Intel (AI Boost en la serie Core Ultra) vía OpenVINO. El repositorio ocupa 17,4 GB.

Su relevancia radica en que permite desplegar un modelo de 24B en hardware sin GPU dedicada de gran VRAM, aunque el artefacto tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere que es un experimento de cuantización más que un modelo ampliamente validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 24B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT4, group size 64, simétrica (GPTQ / AutoGPTQ) |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización auto_gptq, librería transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Mistral, con 24.000 millones de parámetros. La versión aquí documentada no es un modelo entrenado desde cero, sino una cuantización de solo pesos del original: se cargó el modelo base en `torch.bfloat16` y se aplicó el algoritmo GPTQ de AutoGPTQ mediante Intel AutoRound v0.17.0, con 4 bits, tamaño de grupo 64 y cuantización simétrica.

Los parámetros de calibración registrados por el pipeline son: 64 muestras de calibración, 200 iteraciones de ajuste con SignSGD, longitud de secuencia 256, batch size 2, dispositivo de calibración CPU, y una duración total de 58.865,4 segundos (981,1 minutos). El proceso se ejecutó con transformers 4.55.3 y torch 2.15.0+cpu. La telemetría de pérdida de reconstrucción por bloque (40 bloques) muestra una pérdida final media de 0,00049 y máxima de 0,00568 en el bloque 39, con un factor de mejora medio de 6,8× respecto a la cuantización round-to-nearest inicial. El bloque 39 aparece degradado unas 42× respecto a la mediana (0,00013), lo que el autor considera aceptable para la mayoría de usos.

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat integrada.
- Razonamiento y generación de código heredados del modelo base Mistral Small 24B Instruct 2501 (no se detallan capacidades específicas en la información disponible).
- Ejecución optimizada en CPU Intel, iGPU Intel Arc y NPU Intel Core Ultra.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.
- Capacidades multilingües: el tag de idioma es únicamente `en`; no se documenta soporte de otros idiomas.

## Casos de uso

- Despliegue en portátiles y equipos de escritorio con CPU Intel: el modelo cuantizado a INT4 reduce el requisito de memoria y puede ejecutarse en CPU mediante intel-extension-for-pytorch, lo que permite usar un modelo de 24B en equipos sin GPU dedicada.
- Inferencia en Intel Core Ultra con NPU: la cuantización está preparada para ejecutarse en la NPU AI Boost vía OpenVINO, útil para aplicaciones de escritorio con requisitos de eficiencia energética.
- Aceleración en iGPU Intel Arc: el autor indica soporte para iGPU Arc, adecuado para estaciones de trabajo ligeras con gráficos integrados.
- Chat conversacional local: el modelo incluye plantilla de chat y está orientado a instrucciones, por lo que puede usarse como asistente local en inglés con `transformers`.
- Prototipado de pipelines de cuantización: el repositorio incluye una receta de replicación completa con Intel AutoRound, útil para investigadores que quieran reproducir o adaptar el proceso a otros modelos.
- Evaluación de compromiso precisión/memoria: la telemetría por bloque publicada permite estudiar el impacto de la cuantización W4G64 en un modelo de 24B, como caso de estudio para trabajos de compresión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 17,4 GB, lo que da una cota superior del espacio en disco de los pesos cuantizados. El autor no proporciona cifras de VRAM.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD; el artefacto está orientado a CPU Intel, iGPU Intel Arc y NPU Intel Core Ultra.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: transformers con AutoGPTQ; intel-extension-for-pytorch para CPU e iGPU Arc; OpenVINO para NPU Intel. El tag incluye `text-generation-inference`, pero no se detalla compatibilidad.
- Latencia y throughput: el autor indica un 2-3X de speedup frente al modelo sin cuantizar, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (fbaldassarri) | 24B (base) | No disponible | INT4 GPTQ, gs64, simétrica | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Mistral-Small-24B-Instruct-2501 | 24B | No disponible | BF16 original | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones GPTQ/AWQ de Mistral Small 24B | 24B (base) | No disponible | INT4/INT8 variables | Apache 2.0 (heredada) | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización W4G64 introduce una ligera pérdida de precisión respecto al modelo base en BF16, según el propio autor.
- El bloque 39 presenta una degradación de pérdida de reconstrucción unas 42× superior a la mediana, lo que puede afectar a capas concretas del modelo.
- El modelo está etiquetado únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El artefacto tiene cero descargas y cero likes, y fue creado y actualizado en la misma fecha (2026-12-16), por lo que no cuenta con validación de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los términos del modelo original de Mistral AI.
- El autor declara `inference: false` en los metadatos, lo que puede indicar que el artefacto no está pensado para inferencia directa sin configuración adicional.
- No se documenta longitud de contexto, soporte de tool calling ni benchmarks, lo que limita la evaluación para producción.
- Riesgo de alucinación: no evaluado en la información disponible; es una característica general de los modelos de lenguaje y la cuantización puede agravarla.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int4-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de replicación: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
