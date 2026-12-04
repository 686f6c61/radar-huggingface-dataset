# Cracked-ANJ/Qwen3.8-Flash-Next-Abliterated-NVFP4-GPTQ-Strata

## Resumen

Qwen3.8-Flash-Next-Abliterated-NVFP4-GPTQ-Strata es una cuantizacion de la familia Qwen3.8-Flash-Next, un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Alibaba Qwen y publicado bajo la licencia Qwen Community License 1.0. Esta version concreta la mantiene el usuario Cracked-ANJ y aplica una doble intervencion: por un lado, un proceso de "abliteracion" (eliminacion de direcciones de rechazo en el espacio de activaciones) que da lugar a una variante sin censura (uncensored); por otro, una cuantizacion en formato NVFP4 combinada con GPTQ y un esquema propietario denominado Strata, empaquetada ademas como GGUF.

El modelo base cuenta con aproximadamente 125.700 millones de parametros totales, lo que lo situa en la gama alta de la serie Qwen3.8. Al ser una arquitectura MoE, solo una fraccion de esos parametros se activa por token, lo que permite un rendimiento cercano a modelos densos de mayor tamano con un coste de inferencia sensiblemente menor. El repositorio ocupa 198,5 GB, coherente con un modelo de este calibre cuantizado a 4 bits.

La relevancia de esta ficha radica en que combina tres tendencias actuales del ecosistema open source: los modelos multimodales MoE de gran escala, las tecnicas de cuantizacion agresiva (NVFP4) para reducir requisitos de VRAM, y las modificaciones de alineacion ("abliterated") que buscan eliminar restricciones de rechazo. Es un modelo pensado para investigacion y despliegue en entornos controlados, no para uso comercial directo sin revision legal de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con soporte de Multi-Token Prediction (MTP) |
| Parametros totales | 125.743.801.216 (~125,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, GPTQ, GGUF (esquema Strata) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Qwen Community License 1.0 (acceso restringido/gated) |
| Formato de pesos | safetensors, GGUF, NVFP4/GPTQ |
| Tamano del repositorio | 198,5 GB |
| Pipeline | image-text-to-text (vision-lenguaje) |
| Acceso | Restringido, requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura transformer de tipo Mixture-of-Experts con capacidades multimodales (procesamiento de imagen y texto de entrada, generacion de texto). Incorpora mecanismos de Multi-Token Prediction (MTP), una tecnica que permite predecir varios tokens por paso y que habitualmente se aprovecha para decodificacion especulativa y aceleracion de inferencia. La variante aqui descrita anade una capa de cuantizacion NVFP4 (formato de coma flotante de 4 bits de NVIDIA, orientado a GPUs Blackwell) combinada con GPTQ y el esquema Strata del autor del repositorio, ademas de empaquetado GGUF para inferencia en CPU o GPUs consumer mediante llama.cpp.

Sobre el entrenamiento original no se dispone de detalles en la informacion proporcionada (numero de tokens, composicion del dataset, fases de RLHF/DPO). Lo que si es caracterizable es la intervencion "abliterated": se trata de una modificacion post-entrenamiento que identifica y sustrae las direcciones de activacion asociadas al comportamiento de rechazo, dando como resultado un modelo "uncensored" que responde a practicamente cualquier prompt sin las salvaguardas habituales del modelo alineado. Esta tecnica no reentrena el modelo, sino que edita sus pesos o activaciones, por lo que conserva las capacidades base pero elimina parte de la alineacion de seguridad.

## Capacidades

- Generacion de texto y razonamiento multi-turno en ingles y chino.
- Procesamiento de vision: entrada image-text-to-text, es decir, el modelo acepta imagenes junto con texto y genera respuestas descriptivas o analiticas.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen (no cuantificadas en esta ficha por falta de datos).
- Soporte de tool calling / function calling segun las capacidades del modelo base (no verificado en esta variante concreta).
- Razonamiento multi-paso y uso como agente, sujeto a la ventana de contexto del modelo base (no disponible).
- Modo "uncensored": ausencia de rechazos por contenido, lo que amplia el rango de respuestas pero elimina las salvaguardas de seguridad.
- Multilingue limitado a en y zh segun los tags del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia tipo API.
- Soporte de decodificacion acelerada mediante MTP (Multi-Token Prediction) en el modelo base.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el caracter "abliterated" lo convierte en un sujeto de estudio util para analizar que direcciones de activacion codifican el rechazo y como afecta su eliminacion al comportamiento del modelo en tareas de red teaming controlado.
- Evaluacion de tecnicas de cuantizacion: al combinar NVFP4, GPTQ y GGUF en un mismo repositorio, permite comparar la degradacion de calidad y el rendimiento entre formatos sobre un mismo modelo de 125 B, algo poco habitual y valioso para ingenieria de inferencia.
- Procesamiento de documentos con imagenes en ingles y chino: el pipeline image-text-to-text permite extraer informacion de capturas, formularios escaneados o graficos y resumirlos, aprovechando la ventana de contexto del modelo base.
- Despliegue en GPUs Blackwell: la cuantizacion NVFP4 esta disenada para el hardware de NVIDIA de ultima generacion, por lo que encaja en clusters con B200 o similares donde se busca maximizar tokens por segundo por GPU.
- Inferencia en entornos con VRAM limitada mediante GGUF: la version GGUF permite ejecutar el modelo con llama.cpp u Ollama en estaciones de trabajo con GPUs consumer de gama alta, a costa de velocidad.
- Generacion de contenido sin restricciones para investigacion creativa: en entornos donde las politicas de seguridad del modelo base resultan limitantes (ficcion, simulacion de dialogos adversarios), la variante uncensored evita rechazos, siempre con supervision humana.
- Base para fine-tuning especifico: al ser un modelo MoE grande y multimodal, puede servir de punto de partida para adaptaciones LoRA en dominios verticales, aunque el coste de infraestructura es elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 125,7 B de parametros en NVFP4 (4 bits), el peso ronda los 63-65 GB, por lo que se necesitan al menos 80 GB de VRAM para cargar el modelo completo en una sola GPU. En GGUF Q4 el requisito es similar; en Q8 se duplica.
- GPU recomendadas: NVIDIA B200 o B100 para aprovechar NVFP4 de forma nativa; A100 80 GB o H100 80 GB para las variantes GPTQ/GGUF; multiples GPUs en tensor parallel para contextos largos.
- Cabe en GPU consumer: no de forma completa en una sola tarjeta. Una RTX 4090 (24 GB) solo podria ejecutar variantes GGUF muy agresivas (Q2/Q3) con offloading a RAM, con latencia elevada y perdida de calidad notable.
- Opciones de despliegue: vLLM y TGI para las variantes safetensors/GPTQ en servidor; llama.cpp y Ollama para GGUF; TensorRT-LLM para NVFP4 en Blackwell.
- Latencia y throughput estimados: no disponible, al no haber datos publicados para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Abliterated-NVFP4-GPTQ-Strata | ~125,7 B (MoE) | no disponible | Qwen Community 1.0 (gated) | NVFP4/GPTQ/GGUF | Variante uncensored cuantizada |
| Qwen/Qwen3.8-Flash-Next (base) | ~125,7 B (MoE) | no disponible | Qwen Community 1.0 | safetensors | Modelo original alineado y multimodal |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ~125,7 B (MoE) | no disponible | Qwen Community 1.0 | safetensors | Version uncensored sin cuantizar |
| jpezzulli/OrcaRouter-Qwen3.8-Flash-Next-Uncensored-ModelOpt-NVFP4 | ~125,7 B (MoE) | no disponible | Qwen Community 1.0 | NVFP4 | Cuantizacion NVFP4 alternativa |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad, por lo que el modelo puede generar contenido danino, ilegal o sesgado sin filtro. No es apto para produccion orientada a usuarios finales sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente tras la cuantizacion a 4 bits, que puede degradar la fidelidad en tareas de razonamiento y matematicas.
- Idiomas limitados a ingles y chino; el castellano no esta oficialmente soportado y su rendimiento sera irregular.
- La licencia Qwen Community License 1.0 impone condiciones de uso comercial (requiere revision legal) y el repositorio esta gated: es necesario aceptar terminos en Hugging Face para acceder.
- La cuantizacion NVFP4 depende de hardware NVIDIA Blackwell; en GPUs anteriores el formato no es nativo y puede requerir conversion.
- El esquema Strata es propietario del autor del repositorio y no esta documentado en la informacion disponible, lo que dificulta auditar la fidelidad de la cuantizacion.
- No se dispone de datos sobre contexto maximo, parametros activos ni benchmarks, lo que limita la evaluacion objetiva antes de desplegar.
- El modelo tiene ~125,7 B de parametros, por lo que el coste de inferencia y de fine-tuning es alto incluso cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cracked-ANJ/Qwen3.8-Flash-Next-Abliterated-NVFP4-GPTQ-Strata
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored de referencia: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizacion NVFP4 alternativa: https://huggingface.co/jpezzulli/OrcaRouter-Qwen3.8-Flash-Next-Uncensored-ModelOpt-NVFP4
