# Lucasgitguy-co/K2-Horizon-0.9B-System1-OpenVINO

## Resumen

K2-Horizon-0.9B-System1-OpenVINO es la version en formato OpenVINO IR del modelo K2-Horizon-0.9B-System1, un modelo de lenguaje denso de aproximadamente 0,9 mil millones de parametros desarrollado por Lucasgitguy-co. Este repositorio no contiene pesos nuevos: es una exportacion y compresion del modelo base realizada con optimum-intel y NNCF (a traves de la herramienta lvw-calibrate), pensada para ejecutar inferencia en hardware Intel (CPU, GPU y NPU) y en CPUs de Apple silicon.

La relevancia del artefacto es de despliegue, no de modelado: ofrece dos variantes comprimidas del mismo modelo, una en int8 (1041 MiB) y otra en int4 (636 MiB), de modo que el modelo cabe holgadamente en equipos de consumo y en aceleradores integrados. Para el export se utilizo una copia de la configuracion con `model_type: llama`, ya que optimum-intel no reconoce el tipo `k2_horizon`; el autor indica que el modelo denso es identico tensor a tensor a Llama y que ambas vistas producen logits identicos.

La ficha describe tanto el modelo base (arquitectura, contexto y capacidades, segun lo declarado) como este paquete OpenVINO. Conviene advertir que la informacion publica disponible es muy escasa: el repositorio no declara pipeline, idiomas ni resultados de evaluacion, y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, compatible tensor a tensor con Llama (exportado con `model_type: llama`) |
| Parametros totales | aproximadamente 0,9B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8); int4 (pesos int4 con NNCF AWQ + scale-estimation, calibracion con wikitext2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (carpetas `int8/` e `int4/`); modelo base presumiblemente en safetensors (no confirmado) |

Datos adicionales del repositorio: tamano total 1,7 GB, libreria `openvino`, creado el 2026-12-06, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 0,9B de parametros. El autor afirma que la implementacion densa de K2-Horizon es equivalente tensor a tensor a Llama, hasta el punto de que el codigo original y la vista Llama generan logits identicos. Esta equivalencia permitio exportar el modelo con optimum-intel usando una configuracion adaptada con `model_type: llama`, algo necesario porque la libreria no reconoce el identificador `k2_horizon`.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El sufijo "System1" en el nombre sugiere una orientacion a respuestas rapidas o de un solo paso, en contraposicion a modos de razonamiento extendido, pero el autor no lo documenta. La innovacion tecnica de este repositorio es exclusivamente de compresion y despliegue: cuantizacion int8 directa y cuantizacion int4 con NNCF empleando AWQ (activation-aware weight quantization) y estimacion de escala, calibrada sobre wikitext2.

## Capacidades

- Generacion de texto autoregresiva, propia de un modelo causal denso de 0,9B.
- Razonamiento basico y respuesta a instrucciones: capacidad esperable por tamano, sin evaluacion publicada que la respalde.
- Generacion de codigo y matematicas: no documentado por el autor; en un modelo de este tamano el rendimiento suele ser limitado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion en hardware Intel (CPU, GPU, NPU) y en CPU de Apple silicon gracias al formato OpenVINO IR.

## Casos de uso

- Inferencia local en portatiles con CPU Intel: la variante int4 (636 MiB) permite ejecutar el modelo sin GPU dedicada usando OpenVINO Runtime, adecuado para prototipos y demos offline.
- Despliegue en NPU integrada: los formatos OpenVINO IR estan pensados para aceleradores Intel (por ejemplo, las NPU de las plataformas Core Ultra), lo que habilita asistentes locales con bajo consumo energetico.
- Clasificacion y extraccion de informacion en lote: tareas de etiquetado, resumen corto o extraccion de entidades sobre grandes volumenes de texto, donde el coste por token en CPU es el factor critico.
- Generacion aumentada por recuperacion (RAG) en el borde: combinado con un indice vectorial local, el modelo puede redactar respuestas sobre documentacion propia sin enviar datos a la nube.
- Filtrado y preprocesado en pipelines de datos: generacion de metadatos, normalizacion de texto o deduplicacion semantica antes de alimentar un modelo mayor.
- Educacion y experimentacion: modelo pequeno y con licencia Apache 2.0 que sirve para estudiar el flujo completo de exportacion con optimum-intel y cuantizacion NNCF, asi como para comparar calidad int8 frente a int4 en hardware Intel.
- Prototipado de agentes ligeros: si el modelo base soporta instrucciones de forma razonable, puede integrarse en flujos de tool calling sencillos, aunque esta capacidad no esta verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de calidad (perplejidad, MMLU, HumanEval, GSM8K) ni comparaciones de la degradacion introducida por la cuantizacion int8 o int4. Tampoco se documentan latencias ni throughput en hardware Intel concreto.

## Requisitos de hardware

- VRAM/espacio en disco: la variante int8 ocupa 1041 MiB y la int4 636 MiB; el repositorio completo pesa 1,7 GB.
- Memoria en ejecucion: inferior a 2 GB para int8 y en torno a 1 GB para int4, incluyendo overhead del runtime; cifras estimadas a partir del tamano de pesos, no medidas publicadas.
- GPU recomendadas: GPU integradas Intel (iGPU) y aceleradores Intel Arc; el formato esta optimizado para el stack OpenVINO, no para CUDA.
- Consumer GPU: no aplica en el sentido habitual (NVIDIA); en GPUs Intel integradas o Arc cabe sin problema. En Apple silicon se ejecuta en CPU.
- Opciones de despliegue: OpenVINO Runtime a traves de `optimum.intel.OVModelForCausalLM`; tambien es posible usar OpenVINO GenAI u OpenVINO Model Server. No es compatible directamente con vLLM ni llama.cpp, que requieren otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-OpenVINO | ~0,9B | no disponible | OpenVINO IR (int8/int4) | Apache 2.0 | Optimizado para CPU/GPU/NPU Intel |
| Qwen2.5-0.5B-Instruct | 0,49B | 32K (segun model card publica) | safetensors, GGUF, multiples | Apache 2.0 | Referencia habitual en el segmento sub-1B; amplia disponibilidad de formatos |
| Llama 3.2 1B Instruct | 1,24B | 128K (segun model card publica) | safetensors, GGUF | Llama 3.2 Community License | Equivalencia arquitectonica declarada por el autor de K2-Horizon; licencia no Apache |
| SmolLM2-1.7B-Instruct | 1,7B | 8K (segun model card publica) | safetensors, GGUF | Apache 2.0 | Algo mayor; orientado a despliegue en el borde |

La comparacion de rendimiento no es posible: no hay benchmarks publicados para K2-Horizon. Las cifras de contexto y parametros de los modelos alternativos provienen de sus model cards publicas y pueden variar; conviene verificarlas antes de tomar decisiones.

## Limitaciones y advertencias

- Ausencia total de evaluacion: sin benchmarks ni analisis de degradacion por cuantizacion, no es posible estimar la calidad real del modelo ni el impacto de int4 frente a int8.
- Modelo de 0,9B: capacidad limitada de razonamiento, matematicas y codigo; propenso a errores en tareas que requieren varios pasos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por la falta de datos de alineacion documentados.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- Contexto desconocido: no hay dato publicado sobre la ventana maxima; planificar el despliegue con margen y verificar experimentalmente.
- Licencia Apache 2.0 en el artefacto OpenVINO, pero conviene confirmar que el modelo base mantiene la misma licencia y que no arrastra restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Dependencia del ecosistema Intel: el formato OpenVINO IR no se ejecuta en GPUs NVIDIA sin conversion previa a otro formato.
- El truco de exportacion con `model_type: llama` funciona por equivalencia arquitectonica declarada por el autor, pero no es una garantia oficial de compatibilidad futura con optimum-intel.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Herramienta de calibracion y cuantizacion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- optimum-intel: https://github.com/huggingface/optimum-intel
- OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF (Neural Network Compression Framework): https://github.com/openvinotoolkit/nncf
