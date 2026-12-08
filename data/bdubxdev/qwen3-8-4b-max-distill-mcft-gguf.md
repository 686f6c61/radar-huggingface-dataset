# bdubxdev/Qwen3.8-4b-Max-Distill-MCFT-GGUF

## Resumen

Qwen3.8-4b-Max-Distill-MCFT-GGUF es una distribucion en formato GGUF de un modelo de lenguaje de aproximadamente 4.326 millones de parametros, publicada por el usuario bdubxdev. El modelo parte del repositorio unsloth/Qwen3.5-4B-GGUF y ha sido sometido a un proceso de ajuste fino (fine-tuning) sobre el dataset r0b0tlab/qwen3.8-max-distillation-50k, un conjunto de 50.000 ejemplos de destilacion. La nomenclatura "MCFT" (Multi-Component Fine-Tuning, segun la propia model card) sugiere una estrategia de ajuste en varias fases orientada a revitalizar modelos de generacion anterior.

El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace directamente utilizable con llama.cpp y sus derivados. Incluye un proyector multimodal (mmproj) que habilita capacidades de vision, por lo que se etiqueta como vision-language-model. La model card menciona dos ficheros: un GGUF F16 del modelo principal y un mmproj F16 para el codificador visual.

La relevancia de esta publicacion es limitada pero practica: ofrece una variante afinada de un modelo Qwen de 4B en un formato listo para inferencia local, con soporte multimodal y compatibilidad con endpoints. No obstante, la documentacion es muy escasa: no se detallan hiperparametros, composicion del dataset, resultados de evaluacion ni condiciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B), con proyector multimodal |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (ficheros publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (modelo principal F16 y mmproj F16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.5-4B, con un proyector multimodal (mmproj) que permite el procesamiento de imagenes junto con texto. El modelo base procede del repositorio de Unsloth, y la conversion a GGUF se realizo con las herramientas de Unsloth. El ajuste fino se llevo a cabo sobre el dataset r0b0tlab/qwen3.8-max-distillation-50k, compuesto por 50.000 ejemplos de destilacion, aunque no se especifican la composicion exacta, el numero de tokens de entrenamiento ni la metodologia de destilacion (que modelo profesor se uso, por ejemplo).

La model card no aporta informacion sobre el numero de tokens de entrenamiento, la mezcla de datos, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El termino "MCFT" se presenta como una estrategia de ajuste fino multicomponente, pero sin detalle tecnico. Tampoco se indica si el fine-tuning preservo o modifico las capacidades multimodales del modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`).
- Procesamiento multimodal de imagenes mediante el proyector mmproj, invocable con `llama-mtmd-cli`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con APIs compatibles con OpenAI.
- Ejecucion local mediante llama.cpp y llama-cpp.
- Capacidades de razonamiento y codigo: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo de sobremesa con llama.cpp y gestionar dialogos multi-turno en formato chat, gracias a su tamano de 4B que permite inferencia en CPU o GPU consumer.
- Descripcion de imagenes y VQA: con el proyector mmproj, puede emplearse para responder preguntas sobre imagenes en aplicaciones de accesibilidad o catalogacion automatica, usando `llama-mtmd-cli`.
- Prototipado rapido de aplicaciones LLM: al ser compatible con endpoints, sirve como backend de bajo coste para probar integraciones con SDKs compatibles con OpenAI antes de migrar a modelos mayores.
- Fine-tuning adicional y experimentacion: al estar disponible en F16 GGUF, puede servir como base para nuevas destilaciones o ajustes en el ecosistema llama.cpp.
- Educacion e investigacion: util para estudiar tecnicas de destilacion y fine-tuning sobre modelos de 4B en entornos con recursos limitados.
- Procesamiento de documentos con imagenes: combinando texto e imagen, puede extraer informacion de capturas, diagramas o formularios en flujos locales sin enviar datos a la nube.
- Chatbot de soporte en entornos air-gapped: su formato GGUF permite ejecucion totalmente offline, adecuado para organizaciones que no pueden usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 8,6 GB solo para los pesos (4.326 millones de parametros x 2 bytes), mas overhead de contexto y del proyector multimodal; en la practica, se recomienda al menos 12 GB de VRAM para F16 con contexto moderado.
- Cuantizaciones inferiores (Q8, Q5, Q4) no estan publicadas en el repositorio, aunque podrian generarse a partir del F16; en Q4 el modelo ocuparia alrededor de 2,5-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en modelos con 8-12 GB o mas de VRAM para F16; en cuantizaciones menores cabria en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), llama-cpp-python, Ollama (previa conversion o importacion), y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-4b-Max-Distill-MCFT-GGUF | 4,326 M | no disponible | no disponible | GGUF F16 + mmproj | Fine-tuning sobre dataset de destilacion de 50k |
| Qwen3.5-4B (base, Unsloth) | ~4B | no disponible | segun modelo base Qwen | GGUF | Modelo original sin el ajuste MCFT |
| Modelos Qwen de 4B de la familia oficial | ~4B | variable segun version | Apache 2.0 en versiones previas de Qwen | safetensors, GGUF | Referencia de la familia; datos no confirmados para esta version |

La comparativa se limita a la familia de origen, ya que no se dispone de datos de rendimiento del modelo ajustado ni de especificaciones verificadas de la version 3.5/3.8 de Qwen.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base Qwen3.5-4B antes de cualquier despliegue en produccion.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos web, es probable que herede sesgos sociales y culturales del modelo base.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La longitud de contexto no esta especificada; no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Los idiomas soportados no estan declarados; el rendimiento fuera del ingles y el chino (idiomas habituales en la familia Qwen) es incierto.
- El fine-tuning sobre un dataset de destilacion de 50k ejemplos puede degradar capacidades del modelo base si el dataset no cubre todos los dominios; no hay evaluacion que lo confirme.
- El repositorio tiene 0 likes y una documentacion minima; la trazabilidad del proceso de entrenamiento es baja.
- El tag `vision-language-model` y el fichero mmproj indican capacidades multimodales, pero no se detalla la resolucion de imagen soportada ni la calidad del ajuste multimodal.
- El tamano del repositorio (17,5 GB) sugiere que puede contener multiples ficheros o duplicados; conviene revisar la lista de ficheros antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdubxdev/Qwen3.8-4b-Max-Distill-MCFT-GGUF
- Modelo base en GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Dataset de fine-tuning: https://huggingface.co/datasets/r0b0tlab/qwen3.8-max-distillation-50k
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
