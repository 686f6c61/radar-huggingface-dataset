# index0079/Llama-3-8B-Magpie-ThinkSafe-Self-Iterative-SFT-Shared-Epoch1

## Resumen

Llama-3-8B-Magpie-ThinkSafe-Self-Iterative-SFT-Shared-Epoch1 es un checkpoint de ajuste fino supervisado (SFT) de tipo investigador publicado por el usuario index0079, que parte de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, a su vez derivado de Llama 3 8B de Meta. El ajuste se realizo sobre prompts del conjunto de datos ThinkSafe con seleccion automatica de respuestas (cinco candidatos por peticion), orientado a alineacion de seguridad.

El modelo tiene 8.030.261.248 parametros y se distribuye en BF16 en formato safetensors con transformers. Su particularidad es que corresponde a la primera epoca compartida por dos ramas de entrenamiento (Self-SFT e Iterative-SFT): ambas continuan su segunda epoca desde este mismo punto de control y estado del optimizador. El checkpoint termina en el paso de optimizacion 1.208 y constituye material experimental, no un asistente listo para produccion.

Es relevante como artefacto de investigacion reproducible sobre alineacion de seguridad en Llama 3 8B, no por su rendimiento: no hay benchmarks publicados, las descargas y likes son cero y la ficha del autor advierte explicitamente de posibles respuestas incorrectas o inseguras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B), no disponible el detalle adicional |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | No disponibles |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Arquitectura Llama 3 8B estandar, ajustada en todos los parametros (full fine-tuning) desde el checkpoint Magpie-Align/Llama-3-8B-Magpie-Align-v0.1. El entrenamiento emplea AdamW con tasa de aprendizaje pico de 1e-5, programacion coseno a tres epocas, tamano de lote 16 y semilla 42. La primera epoca consumio 19.316 slots de entrenamiento con 19.316 peticiones unicas; este checkpoint cierra en el paso de optimizacion 1.208.

Los datos provienen de prompts del dataset ThinkSafe (Sangsang/ThinkSafe). Por cada peticion se generaron cinco candidatos y se retuvieron las respuestas que superaron comprobaciones automaticas, de modo que la distribucion final de prompts puede diferir de la original. Cada respuesta, incluido su token de fin de turno, contribuye con una perdida media de igual peso. No se informa de uso de RLHF, DPO ni de tecnicas como decodificacion especulativa o atencion lineal. Los estados del optimizador, las muestras de entrenamiento y las salidas de evaluacion no se distribuyen.

## Capacidades

- Generacion de texto conversacional mediante el template de chat del tokenizador, con parada en los tokens de fin de turno y de fin de texto.
- Alineacion de seguridad orientada por datos: el ajuste se dirige a prompts ThinkSafe, en particular en el ambito de seguridad.
- Razonamiento y dialogo multirreno limitado al comportamiento estandar de Llama 3 8B.
- No hay evidencia en la informacion disponible de soporte documentado de tool calling, function calling, agentes, vision o audio.
- Soporte multilingue no documentado.
- No dispone de modo de pensamiento propio, aunque el nombre del repositorio incluye "ThinkSafe" como referencia al dataset de seguridad, no a una capacidad de razonamiento dedicada.

## Casos de uso

- Investigacion sobre alineacion de seguridad: comparar este checkpoint contra Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 y evaluar el efecto de la seleccion automatica de respuestas ThinkSafe en tasas de rechazo y de cumplimiento ante prompts sensibles.
- Estudio de entrenamiento iterativo y self-SFT: sirve como punto de partida comun para reproducir las ramas Self-SFT e Iterative-SFT desde la epoca 2, comparando finales de entrenamiento en condiciones identicas de semilla y estado del optimizador.
- Linea base interna de evaluacion: usar el modelo como referencia en suites propias de red-teaming o de preguntas benignas para medir regresiones de utilidad tras el ajuste de seguridad.
- Ajuste fino posterior en dominio especifico: el checkpoint BF16 completo permite continuar el entrenamiento (por ejemplo con LoRA o full fine-tuning) sobre datos propios cuando se busca un punto de partida ya ajustado a conversacion y seguridad.
- Generacion de respuestas filtradas en investigacion de conjuntos de datos: recrear el proceso de muestreo de cinco candidatos con comprobaciones automaticas para construir nuevos conjuntos de datos anotados.
- Demostracion tecnica del flujo de carga con transformers: el codigo de la ficha permite verificar integracion con AutoModelForCausalLM en BF16 con device_map automatico, util para validar pipelines de evaluacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 16 GB solo para pesos, mas memoria para la cache KV y activaciones, por lo que se recomienda una GPU con 24 GB o mas.
- En cuantizacion de 8 bits se puede situar en torno a 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque no se publican variantes cuantizadas oficiales y el autor recomienda reevaluar tras cuantizar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para BF16; GPUs consumer de 12-16 GB (RTX 4070 Ti, 4080) solo con cuantizacion.
- Opciones de despliegue: transformers con device_map automatico; el repositorio esta etiquetado para text-generation-inference y endpoints compatibles. No se documentan usuarios de vLLM, llama.cpp ni Ollama, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-Self-Iterative-SFT-Shared-Epoch1 (este) | 8.030.261.248 | No disponible | No disponible | llama3 | Hugging Face, repo de 16,1 GB, 0 descargas |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (modelo base) | 8B | No disponible | No disponible | llama3 | Hugging Face |
| Llama 3 8B de Meta (origen de la familia) | 8B | 8.192 tokens segun la documentacion publica de Llama 3 | No disponible en la informacion proporcionada | Meta Llama 3 Community License | Amplio ecosistema, disponibles cuantizaciones GGUF y soporte de vLLM, llama.cpp y Ollama |

Dentro de la informacion proporcionada no hay datos que permitan comparar rendimiento entre el checkpoint y sus antecesores; la unica diferencia verificable es el proceso de ajuste y el estado del optimizador compartido entre las ramas Self-SFT e Iterative-SFT.

## Limitaciones y advertencias

- El autor advierte de que el checkpoint puede producir respuestas inseguras o incorrectas y rechazar peticiones benignas.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad, sesgos ni tasas de rechazo.
- Sesgos conocidos no disponibles en la informacion proporcionada; al heredar de Llama 3 8B y de un ajuste con seleccion automatica, pueden aparecer sesgos del filtrado.
- Contexto maximo, idiomas soportados y comportamiento multilingue no documentados en la ficha.
- Uso comercial sujeto a la Meta Llama 3 Community License, juntamente con el aviso de atribucion y la Politica de uso aceptable incluidos en el repositorio (LICENSE, Notice.txt, USE_POLICY.md).
- Es un checkpoint de investigacion en mitad de un programa de tres epocas: no esta finalizado y no debe desplegarse en produccion sin evaluacion propia.
- Hay que reevaluar el comportamiento tras cuantizacion o entrenamiento adicional, segun indica el autor.
- La distribucion de prompts retenidos puede diferir de la del dataset ThinkSafe original, lo que dificulta reproducir exactamente el proceso.
- No se distribuyen estados del optimizador, muestras de entrenamiento ni salidas de evaluacion, de modo que la continuidad exacta de las ramas Self-SFT e Iterative-SFT depende de artefactos no publicados.
- El repositorio no presenta descargas ni valoraciones, por lo que no existe validacion comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Self-Iterative-SFT-Shared-Epoch1
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1
- Revision especifica del modelo base usada en el ajuste: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
