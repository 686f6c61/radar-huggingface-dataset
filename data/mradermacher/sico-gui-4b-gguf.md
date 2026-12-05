# mradermacher/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Sico-GUI-4B, publicada por el usuario mradermacher mediante su pipeline habitual de conversion estatica. El modelo base procede de Microsoft y, por su nombre, esta orientado a tareas de interfaz grafica (GUI), probablemente generacion o comprension de acciones sobre pantallas, aunque la model card disponible no detalla la tarea concreta. Este repositorio es unicamente un artefacto de distribucion: no anade entrenamiento ni modificaciones sobre los pesos originales, solo los convierte a un formato optimizado para inferencia en CPU y GPU con llama.cpp y derivados.

El dato mas relevante es la discrepancia entre el nombre comercial ("4B") y el recuento real de parametros en safetensors, que asciende a 333.514.240 (unos 334 millones). Esto sugiere que el modelo base no es un transformer denso de 4.000 millones de parametros, sino una arquitectura mas pequena o con un esquema de parametros compartidos, o bien que el sufijo "4B" no corresponde al numero de parametros. El repositorio ocupa 1,0 GB e incluye 12 variantes de cuantizacion, desde Q2_K hasta F16.

La ficha se limita a lo verificable en la informacion disponible. No hay licencia, idiomas, pipeline ni benchmarks publicados en los metadatos, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, sin confirmar) |
| Parametros totales | 333.514.240 (segun safetensors del repo) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors como referencia del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base microsoft/Sico-GUI-4B en los datos proporcionados. El nombre sugiere un modelo especializado en tareas de GUI (interaccion con interfaces, posiblemente vision-lenguaje o generacion de acciones), pero no se confirma ni la modalidad ni la estructura. El recuento de parametros en safetensors (333,5 millones) no concuerda con un modelo denso de 4.000 millones, lo que apunta a una arquitectura compacta o a un conteo parcial.

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas. La model card del repositorio GGUF es puramente tecnica: lista las cuantizaciones generadas y referencia el modelo original de Microsoft, sin describir el proceso de entrenamiento. Tampoco se documentan metadatos de conversion mas alla de `convert_type: hf` y `quantize_version: 2`.

## Capacidades

- Generacion de texto: no confirmada explicitamente, pero esperable en un modelo de lenguaje.
- Razonamiento y codigo: no disponible.
- Capacidades GUI: el nombre del modelo sugiere orientacion a interfaces graficas, sin detalle en la informacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue en entornos con recursos limitados: al tratarse de un GGUF de ~334 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja con llama.cpp, lo que permite prototipar rapidamente sin infraestructura dedicada.
- Pruebas de concepto de automatizacion de GUI: si el modelo base esta especializado en interfaces, la version Q4_K_M o Q5_K_M permite validar flujos de interaccion en local antes de escalar a un modelo mayor.
- Inferencia en el borde (edge): el tamano reducido y las cuantizaciones Q2_K/Q3_K posibilitan ejecucion en dispositivos con poca memoria, util para demos o entornos embebidos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Integracion en pipelines con Ollama o llama.cpp: el formato GGUF es directamente compatible con estas herramientas, facilitando su inclusion en scripts de automatizacion.
- Fine-tuning ligero o experimentacion: al ser un modelo pequeno, sirve como base para experimentos de adaptacion con LoRA en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en F16, aproximadamente 0,7 GB para los pesos (334 M parametros x 2 bytes); en Q4_K_M, en torno a 0,2-0,3 GB; en Q2_K, menos de 0,2 GB. Hay que sumar el espacio para el contexto KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en iGPU y CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no soportan GGUF de forma nativa para este tipo de artefactos.
- Latencia y throughput: no disponibles; por el tamano, se espera baja latencia incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (GUI) ni de tamano similar con datos verificables.

## Limitaciones y advertencias

- Discrepancia entre el nombre "4B" y los parametros reales (333,5 M): conviene verificar el modelo base antes de asumir capacidades.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo original microsoft/Sico-GUI-4B.
- Idiomas no documentados: riesgo de comportamiento deficiente fuera del idioma de entrenamiento, que se desconoce.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de calidad en tareas concretas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de mitigacion.
- Modelo cuantizado: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad frente a F16.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; usar con cautela en produccion.
- La model card no documenta sesgos conocidos ni limitaciones de contexto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
