# mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF

## Resumen

El repositorio `mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF` contiene una cuantizacion GGUF del modelo `Tiiny/Qwen4-35B-A3B-Q4_0-QAT`, publicada por el usuario mradermacher, conocido en Hugging Face por generar cuantizaciones estaticas de modelos de terceros. Se trata de una conversion a formato GGUF con cuantizaciones ponderadas mediante imatrix, pensada para ejecucion local en CPUs y GPUs de consumo con llama.cpp y derivados. El nombre sugiere una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, aunque esta informacion no esta confirmada en la documentacion disponible.

Los metadatos de safetensors del repositorio declaran 55.518.065.792 parametros reales, una cifra que no coincide con la nomenclatura "35B" del nombre del modelo, por lo que existe una discrepancia no resuelta entre el nombre comercial y el recuento de pesos. El repositorio ocupa 53,4 GB y fue creado el 12 de diciembre de 2026. No se dispone de licencia, idiomas soportados, pipeline ni resultados de evaluacion en la informacion proporcionada.

La relevancia de esta ficha es limitada pero practica: documenta la existencia de una cuantizacion Q4_0 con QAT (quantization-aware training) de un supuesto Qwen4, util para quienes quieran evaluar el modelo en hardware modesto. No obstante, la ausencia de model card sustantiva, de benchmarks y de licencia impide validar su calidad o su idoneidad para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 55.518.065.792 (segun safetensors); el nombre indica 35B |
| Parametros activos | no disponible (el nombre sugiere 3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL small, Q4_K_M, IQ2_M, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, IQ2_S, IQ1_S, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre `Qwen4-35B-A3B` sugiere un transformer con capas MoE de 35.000 millones de parametros totales y 3.000 millones activos por token, patron habitual en la familia Qwen3-30B-A3B, pero no hay confirmacion en la documentacion. El sufijo `QAT` indica que el modelo fue sometido a quantization-aware training, lo que en teoria reduce la perdida de calidad al cuantizar a 4 bits.

La model card del repositorio es practicamente vacia: solo incluye metadatos de la herramienta de cuantizacion (version 2, conversion desde HF, tensor de salida cuantizado) y una linea que indica que se trata de cuantizaciones ponderadas con imatrix del modelo `Tiiny/Qwen4-35B-A3B-Q4_0-QAT`. No se detalla el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` aparece en los metadatos, lo que indica un ajuste para dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el modelo puede servirse mediante la infraestructura de inferencia de Hugging Face.
- Cuantizaciones multiples: al ofrecer desde IQ1_S hasta Q4_1, permite desplegar el modelo en un rango amplio de presupuestos de memoria.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion local de modelos MoE de gran tamano: gracias a las cuantizaciones IQ1_S a Q4_1, un desarrollador puede probar el modelo en una estacion de trabajo con 16-32 GB de RAM sin necesidad de GPUs de datacenter, comparando la calidad de cada nivel de cuantizacion.
- Despliegue en llama.cpp u Ollama para prototipos conversacionales: la etiqueta `conversational` y el formato GGUF permiten integrar el modelo en aplicaciones de chat locales mediante `llama-server` o la API de Ollama.
- Investigacion sobre QAT: al ser una cuantizacion de un modelo entrenado con quantization-aware training, sirve para estudiar como se comporta QAT frente a PTQ (post-training quantization) en el mismo rango de bits.
- Servido mediante endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo en Hugging Face Inference Endpoints o en servidores compatibles con la API de OpenAI para pruebas de integracion.
- Fine-tuning ligero sobre GGUF: con herramientas como llama.cpp o Unsloth (si soportan el formato), se puede adaptar el modelo a dominios especificos partiendo de la cuantizacion Q4_K_M como base.
- Benchmarking de infraestructura: util para medir throughput y latencia de llama.cpp en distintas GPUs de consumo con un modelo de ~55.000 millones de parametros cuantizado a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para Q4_0, un modelo de ~55.000 millones de parametros ocupa aproximadamente 28-32 GB en disco y en memoria; las cuantizaciones IQ1_S e IQ2_XXS pueden reducir el requisito a 12-16 GB, a costa de calidad.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para las cuantizaciones mas altas; RTX 4090 (24 GB) puede ejecutar cuantizaciones IQ2/IQ3 con offloading parcial a RAM.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones IQ2_XXS o IQ3_XXS, y en GPUs de 16 GB con cuantizaciones IQ1_S o IQ2_S, aceptando degradacion de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante `llama-server`. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF | 55.518.065.792 (segun safetensors) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-30B-A3B (referencia de familia) | 30.500 millones totales, 3.300 millones activos | 128K (tipico) | Apache 2.0 (tipico) | safetensors, GGUF | Hugging Face |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30.500 millones | 128K (tipico) | Apache 2.0 (tipico) | GGUF | Hugging Face |

La comparativa es aproximada: no se dispone de datos verificados del modelo Qwen4 base ni de sus benchmarks, por lo que la comparacion con Qwen3-30B-A3B se basa en la nomenclatura del nombre y no en especificaciones confirmadas.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay informacion sobre dataset, alineamiento, sesgos o evaluaciones, lo que impide auditar el modelo.
- Discrepancia entre el nombre ("35B") y el recuento real de parametros (55.518.065.792): puede tratarse de un error de nomenclatura, de un modelo distinto al que sugiere el nombre, o de un recuento que incluye embeddings no activos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Se recomienda contactar con el autor del modelo base (`Tiiny/Qwen4-35B-A3B-Q4_0-QAT`) antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones publicadas no hay forma de cuantificarlo.
- Cuantizaciones muy agresivas (IQ1_S, IQ2_XXS) degradan notablemente la calidad; solo recomendables para pruebas, no para produccion.
- Idiomas soportados no confirmados: no se puede garantizar un rendimiento adecuado en castellano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Fecha de creacion en diciembre de 2026: verificar que el modelo base no haya sido retirado o modificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF
- Modelo base citado en la model card: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de solicitudes del autor: https://huggingface.co/mradermacher/model_requests
- Perfil del autor en GitHub: https://github.com/mradermacher
- Ejemplo de cuantizacion previa del autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
