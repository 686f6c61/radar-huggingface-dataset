# elrashid/gemma-2-9b-it-AWQ-4bit

## Resumen

elrashid/gemma-2-9b-it-AWQ-4bit es una cuantizacion de 4 bits del modelo google/gemma-2-9b-it, publicada por el usuario elrashid. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales de Gemma 2 9B Instruct a formato AWQ (Activation-aware Weight Quantization) con tamano de grupo 128, generada con la herramienta GPTQModel 7.12.2 sobre torch 2.13.0 y transformers 5.20.2. El objetivo es reducir los requisitos de memoria del modelo original para facilitar su despliegue en GPUs con menos VRAM.

El modelo base, Gemma 2 9B, es un transformer decoder-only desarrollado por Google DeepMind con 9.241.705.984 parametros (segun los safetensors del repositorio) y una ventana de contexto de 8192 tokens. Esta version cuantizada conserva la licencia Gemma del modelo original y ocupa 6,2 GB en el repositorio, lo que la hace manejable en GPUs de consumo de gama alta.

La relevancia de esta ficha es practica: permite evaluar si esta cuantizacion concreta es adecuada para un despliegue en produccion. Al ser una publicacion con cero descargas y cero likes, y sin model card detallada mas alla de los metadatos de cuantizacion, conviene tratarla como un artefacto de terceros que requiere validacion propia antes de usarlo en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), cuantizado con AWQ |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (heredada de Gemma 2 9B) |
| Tipos de cuantizacion | 4 bits AWQ, group size 128 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (AWQ) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 9B: un transformer decoder-only con atencion por ventanas alternadas y atencion global, normalizacion RMSNorm y activaciones GeGLU, segun la especificacion publica de Google. Esta publicacion no entrena el modelo: parte de google/gemma-2-9b-it y aplica cuantizacion AWQ de 4 bits con tamano de grupo 128.

El proceso de cuantizacion se realizo con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2. La calibracion uso el dataset mit-han-lab/pile-val-backup en la revision 2f5e46ae6a69cf0dce4b12f78241c408936ca0e4 con semilla 42. El repositorio incluye un archivo calibration_record.txt con el numero de fragmentos de calibracion y la marca temporal del proceso. No se documentan pasos de RLHF, DPO ni ajuste adicional: la alineacion proviene integramente del modelo base instruct.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados de Gemma 2 9B Instruct.
- Generacion de codigo y resolucion de problemas matematicos de nivel medio, segun las capacidades del modelo base.
- Soporte multilingue limitado a lo que ofrece el modelo original; no hay lista de idiomas en esta publicacion.
- No se documenta soporte de tool calling ni function calling en esta model card.
- No se documenta modo thinking, vision ni audio.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.

## Casos de uso

- Despliegue en GPU de consumo: al ocupar 6,2 GB en disco y requerir aproximadamente 6-7 GB de VRAM en inferencia, permite ejecutar Gemma 2 9B en tarjetas como RTX 3090 o RTX 4090 sin recurrir a offloading.
- Prototipado de asistentes conversacionales: sirve para validar flujos de chat multi-turno con contexto de hasta 8192 tokens antes de pasar a una version sin cuantizar.
- Generacion de codigo en entornos de desarrollo local: adecuado para autocompletado y explicacion de fragmentos en un IDE, con la salvedad de validar la calidad tras la cuantizacion.
- Investigacion sobre cuantizacion: util como referencia para comparar la degradacion de AWQ 4 bits frente a los pesos originales en tareas de razonamiento y generacion.
- Educacion y demostraciones: permite montar demos de LLM en hardware asequible sin depender de APIs externas.
- Procesamiento por lotes de textos: con vLLM o TGI puede servir para tareas de resumen o clasificacion en lotes pequenos, siempre que se valide el rendimiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con cuantizacion de 4 bits, mas overhead de KV cache segun la longitud de contexto.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100, L40S.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, aunque con contexto largo la KV cache puede exigir mas memoria.
- Opciones de despliegue: vLLM (soporte AWQ), TGI, AutoAWQ, transformers con kernels AWQ. llama.cpp y Ollama no son la via natural para pesos AWQ en safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-AWQ-4bit | 9,24 B | 8192 | AWQ 4 bits | Gemma | Hugging Face, 0 descargas |
| google/gemma-2-9b-it | 9,24 B | 8192 | BF16/FP16 | Gemma | Hugging Face, oficial |
| google/gemma-2-9b-it (GPTQ o AWQ de terceros) | 9,24 B | 8192 | 4 u 8 bits | Gemma | Multiples repositorios comunitarios |
| Mistral 7B Instruct | 7,2 B | 32768 | Multiples | Apache 2.0 | Hugging Face, oficial |

La comparativa con Mistral 7B es relevante por tamano y por licencia mas permisiva, aunque la calidad y el contexto difieren. No hay datos de rendimiento de esta cuantizacion que permitan comparar numericamente con las alternativas.

## Limitaciones y advertencias

- La cuantizacion AWQ de 4 bits puede degradar la calidad en tareas de razonamiento y matematicas frente al modelo original; no hay evaluacion publicada que lo cuantifique.
- Alucinacion: riesgo inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos: heredados de los datos de entrenamiento de Gemma 2, sin documentacion adicional en esta publicacion.
- Idiomas: la lista de idiomas soportados no esta disponible en esta ficha; conviene consultar la model card oficial de Gemma 2.
- Licencia: se rige por los terminos de uso de Gemma; el uso comercial esta sujeto a las condiciones de Google y no se garantiza por parte del autor de la cuantizacion.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia de que la cuantizacion haya sido probada por terceros.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin verificar contra el modelo base.
- El proceso de calibracion uso un dataset concreto (pile-val-backup) y semilla 42; variaciones en el calibrado pueden alterar el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-AWQ-4bit
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset de calibracion: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
- Herramienta de cuantizacion: https://github.com/ModelCloud/GPTQModel
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
