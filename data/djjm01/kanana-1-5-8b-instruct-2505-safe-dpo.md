# djjm01/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

kanana-1.5-8b-instruct-2505-Safe-DPO es un modelo de generacion de texto de arquitectura Llama con 8.030.285.824 parametros, publicado en Hugging Face por el usuario djjm01 bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del modelo djjm01/kanana-1.5-8b-instruct-2505-Safe-DPO, entrenado con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. El nombre sugiere una variante alineada mediante DPO (Direct Preference Optimization) orientada a seguridad, aunque la model card no detalla el proceso.

El modelo esta orientado a generacion de texto conversacional en ingles y se distribuye en formato safetensors compatible con transformers y text-generation-inference. El repositorio ocupa 16,1 GB, coherente con pesos en precision de 16 bits para un modelo de 8.000 millones de parametros.

Es relevante como ejemplo de ajuste fino ligero y reproducible sobre un modelo base de 8B, pero la informacion publicada es muy escasa: no hay datos de entrenamiento, benchmarks ni detalles de arquitectura mas alla de la etiqueta "llama". Cualquier evaluacion en produccion requeriria validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun tag del Hub) |
| Parametros totales | 8.030.285.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo con la etiqueta "llama", lo que apunta a una arquitectura transformer decoder-only con atencion causal, aunque no se especifican detalles como el numero de capas, dimensiones de atencion, tipo de normalizacion o mecanismo de atencion (por ejemplo, GQA). El recuento de parametros (8.030.285.824) es coherente con un modelo de la familia 8B.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun la propia model card, lo que indica un ajuste fino eficiente en memoria. El sufijo "Safe-DPO" del nombre sugiere una fase de alineacion con Direct Preference Optimization enfocada en seguridad, pero no se documentan el dataset, el numero de tokens, la composicion de los datos ni hiperparametros. Tampoco se indica si hubo RLHF previo, destilacion o fases de instruccion adicionales. No consta ninguna innovacion tecnica destacable documentada por el autor.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline text-generation y la etiqueta "conversational".
- Ajuste fino de instrucciones (instruct) y alineacion preferencial sugerida por el sufijo DPO, sin documentacion detallada.
- Compatibilidad con transformers y text-generation-inference (TGI), lo que facilita su despliegue en infraestructura estandar.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; otros idiomas no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede desplegarse con transformers o TGI para generar respuestas multi-turno en aplicaciones de chat internas, siempre que se valide su calidad al no haber benchmarks publicados.
- Ajuste fino adicional sobre un modelo base de 8B: al estar entrenado con Unsloth y TRL y publicarse en safetensors con licencia Apache 2.0, sirve como punto de partida para experimentos de DPO o SFT en dominios concretos.
- Evaluacion comparativa de alineacion de seguridad: el sufijo "Safe-DPO" lo hace candidato para estudiar el efecto de DPO sobre respuestas seguras frente a un modelo instruct sin alinear, aunque requiere construir un conjunto de evaluacion propio.
- Generacion de texto en pipelines de investigacion: su tamano de 8B y formato safetensors permiten integrarlo en entornos de experimentacion con GPUs de gama alta o media.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial y su incorporacion en productos propietarios, sujeto a las obligaciones de atribucion.
- Base para destilacion o cuantizacion: al no publicarse versiones cuantizadas, el modelo puede cuantizarse a 4 u 8 bits con herramientas como llama.cpp o AutoGPTQ para reducir requisitos de VRAM en inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos mas memoria para el contexto y el runtime (en torno a 18-20 GB en la practica).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 24GB para FP16; RTX 3090/4090 o GPUs con 12-16 GB para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 24GB en FP16 y en GPUs de 12-16 GB con cuantizacion; en GPUs de 8 GB solo con cuantizacion agresiva de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con arquitectura Llama), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-1.5-8b-instruct-2505-Safe-DPO (este) | 8,03B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8,03B | 128K | benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face |
| Mistral 7B Instruct | 7,24B | 32K | benchmarks publicados por Mistral | Apache 2.0 | Hugging Face |
| Qwen2.5 7B Instruct | 7,62B | 128K | benchmarks publicados por Alibaba | Apache 2.0 (mayoria de variantes) | Hugging Face |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; el modelo de este repositorio no dispone de datos de rendimiento que permitan una comparacion cuantitativa. Su principal diferencia es la licencia Apache 2.0 y el ajuste DPO orientado a seguridad, pero carece de la documentacion y evaluacion de los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste fino de un modelo base no identificado con claridad, los sesgos del modelo original pueden persistir.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni pruebas de fidelidad publicadas.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no disponible; no debe asumirse una ventana concreta sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, conviene revisar la licencia del modelo base original (kanana-1.5) por si impone condiciones adicionales.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, y la model card no documenta datos de entrenamiento, evaluacion ni proceso de alineacion; no se recomienda su uso en produccion sin una evaluacion exhaustiva propia.
- El campo base_model del Hub apunta al propio repositorio (djjm01/kanana-1.5-8b-instruct-2505-Safe-DPO), lo que sugiere un posible error de configuracion en la metadata; la procedencia real del modelo base no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/djjm01/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth: https://github.com/unslothai/unsloth
