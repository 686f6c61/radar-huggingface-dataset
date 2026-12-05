# amd/Laguna-XS-2.1_gpuep_1.0_gpu_128

## Resumen

Laguna-XS-2.1_gpuep_1.0_gpu_128 es una distribucion cuantizada del modelo poolside/Laguna-XS-2.1, publicada por AMD para su despliegue optimizado sobre hardware AMD Ryzen AI mediante ONNX Runtime GenAI. No se trata de un modelo entrenado desde cero, sino de una conversion a ONNX con cuantizacion INT4 de los pesos, orientada a inferencia local en aceleradores de AMD. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por poolside, con capacidades de generacion de texto y conversacion en ingles.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue, no un modelo fundacional: la informacion publicada se limita a la estrategia de cuantizacion y a la licencia, sin detallar arquitectura, numero de parametros, longitud de contexto ni datos de entrenamiento. El repositorio ocupa 35,9 GB y acumula 186 descargas en el momento de la consulta. La licencia del artefacto es MIT para las modificaciones de AMD, mientras que el modelo base queda sujeto a OpenMDW 1.1.

Para desarrolladores que evaluan modelos, este artefacto es interesante si el objetivo es ejecutar un MoE de poolside en equipos con NPU o GPU integrada de AMD con ONNX Runtime GenAI. Para cualquier otra plataforma, conviene acudir directamente al modelo base original en formato nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), decodificador solo de texto; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el ratio de activacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (RTN, grupo 128, activaciones FP16); expertos MoE en QMoE INT4 con block size 128; shared experts y LM head en INT4 MatMulNBits |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT para las modificaciones de AMD; modelo base bajo OpenMDW 1.1 |
| Formato de pesos | ONNX (onnxruntime-genai); tamano del repo 35,9 GB |

## Arquitectura y entrenamiento

El modelo base Laguna-XS-2.1 es un transformer con arquitectura de mezcla de expertos segun las etiquetas del repositorio (moe), pero la model card de esta distribucion no aporta detalles sobre el numero de capas, dimension oculta, numero de expertos ni longitud de contexto. Tampoco se documentan los datos de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO. Toda esa informacion, si existe, corresponde al modelo original de poolside.

La innovacion tecnica de este artefacto es la conversion a ONNX Runtime GenAI con cuantizacion INT4 especifica para aceleracion en hardware AMD. La estrategia combina RTN con grupo 128 y activaciones FP16 para el decodificador de texto, QMoE INT4 con block size 128 para los expertos, e INT4 MatMulNBits simetrico con accuracy_level 4 para la cabeza LM. El resultado es un paquete listo para ejecutarse con el runtime de AMD (hip-ep), sin componentes de vision ni embeddings multimodales: es un decodificador puramente textual. La creacion se realizo con Olive Mobius Builder.

## Capacidades

- Generacion de texto y conversacion en ingles, segun la etiqueta conversational y el pipeline text-generation.
- Razonamiento y generacion de codigo: el modelo base pertenece a la familia Laguna de poolside, orientada a tareas de ingenieria de software, aunque esta distribucion no documenta evaluaciones propias.
- Soporte de tool calling y function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el artefacto es solo texto y no incluye componentes de vision.

## Casos de uso

- Inferencia local en equipos Ryzen AI: el artefacto esta empaquetado en ONNX Runtime GenAI con soporte hip-ep, por lo que se puede desplegar en portatiles y mini-PC con NPU o GPU integrada AMD para asistentes de texto sin conexion.
- Prototipado de asistentes conversacionales en ingles: al ser un decodificador de chat cuantizado a INT4, permite montar un chatbot local con consumo de memoria reducido frente al modelo en FP16.
- Generacion de codigo en estaciones de trabajo AMD: la familia Laguna esta orientada a tareas de programacion; este paquete permite experimentar con ese tipo de tareas en hardware de escritorio AMD sin GPU dedicada.
- Evaluacion comparativa de cuantizacion: util para medir la perdida de calidad de la cuantizacion INT4/QMoE frente al modelo base en tareas de texto, siempre que se disponga de un conjunto de evaluacion propio.
- Integracion en pipelines ONNX Runtime: equipos que ya usan onnxruntime-genai pueden incorporar este modelo como backend de generacion de texto sin cambiar de stack.
- Demos offline y entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles y sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 35,9 GB en INT4, por lo que la inferencia requiere al menos ese orden de magnitud de memoria disponible, aunque el runtime puede mapear pesos desde disco.
- GPU recomendadas: hardware AMD Ryzen AI (NPU o GPU integrada) es el objetivo declarado por el tag hip-ep; no se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no hay datos que lo confirmen para GPUs NVIDIA; el empaquetado esta pensado para aceleradores AMD.
- Opciones de despliegue: ONNX Runtime GenAI, que es la libreria declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laguna-XS-2.1_gpuep_1.0_gpu_128 (AMD) | no disponible | no disponible | ONNX INT4 | MIT (modificaciones) / OpenMDW 1.1 (base) | Hugging Face, 186 descargas |
| poolside/Laguna-XS-2.1 | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (modelo base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion INT4 con QMoE puede degradar la calidad respecto al modelo base en tareas de razonamiento complejo o generacion de codigo; no se publican evaluaciones que cuantifiquen esa perdida.
- El modelo solo soporta ingles, lo que limita su uso en productos en castellano sin un adaptador o modelo distinto.
- No hay informacion sobre sesgos, alucinacion ni evaluaciones de seguridad; se debe asumir el riesgo habitual de un modelo generativo sin documentacion de alineamiento.
- La licencia del artefacto es MIT para las modificaciones de AMD, pero el uso del modelo base queda sujeto a OpenMDW 1.1; es necesario revisar esa licencia antes de un uso comercial.
- El despliegue esta atado a ONNX Runtime GenAI y, en la practica, a hardware AMD; no es portable directamente a otros runtimes sin reconversion.
- La ausencia de datos sobre contexto, parametros y benchmarks impide dimensionar con precision el coste de inferencia y la calidad esperada en produccion.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/amd/Laguna-XS-2.1_gpuep_1.0_gpu_128
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- Licencia OpenMDW 1.1 (referenciada en la model card): https://huggingface.co/poolside/Laguna-XS-2.1
- ONNX Runtime GenAI: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
