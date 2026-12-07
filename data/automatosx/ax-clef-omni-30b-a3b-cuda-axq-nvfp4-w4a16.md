# AutomatosX/AX-Clef-Omni-30B-A3B-CUDA-AXQ-NVFP4-W4A16

## Resumen
AX-Clef-Omni-30B-A3B-CUDA-AXQ-NVFP4-W4A16 es un checkpoint de desarrollo publicado por AutomatosX que aplica cuantizacion NVFP4 (W4A16) mediante el toolkit propio AXQuant sobre el modelo Cloudflare/clef-omni. El modelo base es un transformer MoE multimodal (texto, vision y audio) de la familia Qwen3-Omni, con 35.259.818.545 parametros totales segun los safetensors del repositorio y aproximadamente 3B de parametros activos por token, segun indica el sufijo 30B-A3B del nombre.

La particularidad principal es que Clef-Omni no es un modelo conversacional al uso: se presenta como un modelo de decision. Cada peticion se formula como un estado mas un esquema de preguntas tipadas (noul, choice, score) y un unico prefill devuelve una probabilidad para cada opcion permitida. Esta version cuantizada mantiene en BF16 las partes sensibles (vision, encoder de audio, code2wav, normas, embeddings y cabezas del LM) y solo comprime a E2M1 las matrices de atencion, MLP y expertos del thinker y del talker.

Es relevante ahora porque demuestra la viabilidad de empaquetar un MoE multimodal de ~35B en formato comprimido de 23,1 GB con el layout publico compressed-tensors NVFP4, aunque el propio autor lo etiqueta como evidencia de desarrollo, no como certificado de calidad ni de paridad con el checkpoint BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_omni_moe), thinker + talker + code2wav |
| Parametros totales | 35.259.818.545 |
| Parametros activos | aproximadamente 3B (sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos E2M1, escalas de bloque E4M3FN de 16, escala global inversa FP32); activaciones en BF16; sin W4A4, sin AWQ, sin cuantizacion de activaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout compressed-tensors NVFP4), backend de serializacion torch-cuda |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura Qwen3-Omni en su variante MoE, con un trunk thinker (razonamiento y representacion multimodal), un modulo talker para la generacion de habla y un decodificador code2wav para convertir tokens de audio en forma de onda. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion de este checkpoint es exclusivamente de compresion: AXQuant aplica cuantizacion RTN (round-to-nearest) a NVFP4 sobre las matrices elegibles de atencion, MLP y expertos tanto del thinker como del talker, manteniendo en precision de origen la vision, el encoder de audio, code2wav, las normas, los embeddings de tokens y las cabezas del LM. La cabeza de esquema conjunto (joint_head.safetensors) se copia sin cambios en BF16 y queda fuera del indice del lenguaje, de modo que no interviene en la generacion de texto.

## Capacidades
- Generacion de texto y razonamiento sobre el trunk thinker del modelo base.
- Procesamiento multimodal: entrada de vision y de audio segun la arquitectura qwen3_omni_moe.
- Salida de habla mediante talker y code2wav (no medida en esta version cuantizada).
- Evaluacion de decisiones con esquema tipado: preguntas de tipo noul, choice y score con probabilidad por opcion en un unico prefill.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado; la model card menciona etiquetas think solo de forma indirecta al describir el thinker.

## Casos de uso
- Enrutamiento y clasificacion de decisiones: dado un estado y un esquema de opciones tipadas, el modelo devuelve una distribucion de probabilidad sobre cada alternativa, lo que permite usarlo como cabecera de decision en pipelines de moderacion, triaje o seleccion de acciones.
- Puntuacion de candidatos (score): util para ranking de respuestas, productos o hipotesis cuando se necesita una puntuacion calibrada por opcion en lugar de texto libre.
- Experimentacion con cuantizacion NVFP4: sirve como banco de pruebas para validar el toolkit AXQuant y el layout compressed-tensors en un MoE multimodal de ~35B antes de adoptarlo en produccion.
- Investigacion en modelos de decision multimodales: permite estudiar el comportamiento de un esquema joint head sobre entradas de texto, imagen y audio sin reentrenar el modelo base.
- Despliegue con memoria reducida: sus 23,1 GB de pesos permiten cargar el modelo en GPUs de 24-48 GB con cuantizacion de 4 bits, algo inviable con el checkpoint BF16 completo.
- Prototipado de asistentes con salida de voz: el modulo talker y code2wav quedan disponibles para experimentar con sintesis de habla, aunque el autor advierte que la salida de voz no se ha medido en esta version.
- Evaluacion comparativa de checkpoints: util para medir la degradacion introducida por la cuantizacion frente al modelo Cloudflare/clef-omni original en tareas de decision.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el paquete es evidencia de desarrollo, que no reclama paridad con el checkpoint BF16 upstream y que no se ejecuto ningun forward CUDA de la cabeza de decision.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos ocupan 23,1 GB; con overhead de activaciones BF16 y cache KV se recomienda un minimo de 32 GB y, para contexto largo, 48 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB queda al limite y puede requerir offload parcial.
- Cabe en GPU consumer: si, en RTX 4090 24 GB solo con offload o reduciendo el contexto; en RTX 3090 24 GB el margen es muy ajustado.
- Opciones de despliegue: transformers con soporte compressed-tensors NVFP4 y backend CUDA; vLLM, llama.cpp, Ollama y TGI no estan confirmados para este layout.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Clef-Omni-30B-A3B-CUDA-AXQ-NVFP4-W4A16 | 35,26B totales / ~3B activos | no disponible | NVFP4 W4A16 | Apache-2.0 | Hugging Face (61 descargas) |
| Cloudflare/clef-omni | no disponible | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| Qwen3-Omni (familia base) | no disponible en la informacion | no disponible | multiples | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria no esta disponible con datos verificables en la informacion proporcionada; el unico punto de referencia directo es el checkpoint BF16 del que deriva.

## Limitaciones y advertencias
- Checkpoint de desarrollo: el autor lo describe como evidencia de desarrollo, no como certificado de calidad, y anuncia una reconstruccion con el toolkit AXQuant mejorado que reemplazara los archivos actuales.
- Sin paridad garantizada: no se reclama equivalencia con el checkpoint BF16 upstream y no se ejecuto ningun forward CUDA de la cabeza de decision.
- Salida de voz no medida: el rendimiento del talker y code2wav en esta version cuantizada no se ha evaluado.
- Carga upstream incompatible: la funcion load_release_model original no carga el talker, ni code2wav, ni este checkpoint NVFP4, por lo que se requiere un flujo de carga especifico.
- Ambito de uso restringido: no es un modelo de chat; usarlo como generador conversacional va contra el diseno previsto y la cabeza de esquema joint no interviene en la generacion de texto.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos ni tasas de alucinacion en esta version.
- Idiomas y contexto: no disponibles, lo que impide planificar despliegues multilingues o de contexto largo con garantias.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse los avisos LICENSE y NOTICE del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Clef-Omni-30B-A3B-CUDA-AXQ-NVFP4-W4A16
- Modelo base: https://huggingface.co/Cloudflare/clef-omni
- Revision del modelo base referenciada: 0db1cd2607d76a7bdb2a382f659e7b313079f84b
- Repositorio de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Documentacion de NVFP4 en NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
