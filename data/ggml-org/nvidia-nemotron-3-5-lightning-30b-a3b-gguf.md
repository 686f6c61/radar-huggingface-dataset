# ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de gran escala desarrollado por NVIDIA, publicado originalmente en formato BF16 y distribuido aqui en formato GGUF cuantizado por el equipo de ggml-org. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 31.577 millones de parametros totales, del cual solo una fraccion se activa por token (indicado por el sufijo "A3B", que sugiere unos 3.000 millones de parametros activos). Esta disenado para generacion de texto conversacional y tareas de razonamiento general.

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, y esta version GGUF esta pensada para su ejecucion en entornos locales mediante llama.cpp y la aplicacion Llama. La conversion se realiza de forma automatica mediante la herramienta `ggml-org/convert`, lo que facilita el despliegue en hardware de consumo sin necesidad de GPUs de datacenter.

Su relevancia actual radica en que combina la eficiencia de un modelo MoE (bajo coste de inferencia por token al activar solo una parte de los parametros) con una distribucion en formato GGUF ampliamente soportado, lo que lo hace accesible para desarrolladores que quieren ejecutar un modelo de ~30B en local. El repositorio acumula mas de 300.000 descargas, lo que indica una adopcion significativa en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (detalles no disponibles) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (inferido del sufijo "A3B"; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | GGUF (base en BF16 y variantes NVFP4 en el modelo original) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo emplea una arquitectura Mixture-of-Experts, dado el sufijo "A3B" y el nombre "30B-A3B" del modelo base. Esto implica que, aunque el modelo contiene ~31,6B parametros totales, solo un subconjunto (presumiblemente ~3B) se activa durante la inferencia por token, lo que reduce el coste computacional y de memoria en comparacion con un modelo denso del mismo tamano total. Los detalles concretos sobre el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa y la composicion del dataset de entrenamiento no estan disponibles en la informacion proporcionada.

El repositorio incluye referencias a variantes del modelo base en NVFP4, NVFP4-DFlash y NVFP4-DSpark, lo que sugiere que NVIDIA ha publicado versiones optimizadas para inferencia de baja precision en hardware compatible. Sin embargo, no se dispone de informacion sobre el proceso de entrenamiento (numero de tokens, uso de RLHF/DPO, innovaciones tecnicas como decodificacion especulativa o atencion lineal) en los datos facilitados.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento general y respuesta a instrucciones (inferido del proposito del modelo; no detallado en la informacion disponible).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local mediante llama.cpp y la aplicacion Llama (`llama serve -hf ...`).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo de sobremesa mediante llama.cpp y servir como asistente de chat privado, aprovechando su naturaleza MoE para mantener un coste de inferencia reducido pese a sus ~31,6B parametros totales.
- Prototipado rapido de aplicaciones de texto: al estar disponible en GGUF y ser compatible con `llama serve`, permite levantar un endpoint compatible con la API de OpenAI en minutos para pruebas de integracion.
- Generacion de texto en entornos con GPU de consumo: la cuantizacion GGUF permite ajustar el modelo a la VRAM disponible, facilitando su uso en tarjetas graficas de gama alta para tareas de generacion de contenido.
- Experimentacion e investigacion: investigadores pueden comparar el comportamiento de un MoE de ~30B con modelos densos equivalentes en tareas de razonamiento y generacion, usando el formato GGUF para iterar rapidamente.
- Despliegue en edge o estaciones de trabajo sin acceso a la nube: al no requerir infraestructura de datacenter, es adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Fine-tuning y evaluacion comparativa de cuantizaciones: el repositorio GGUF permite evaluar el impacto de distintas cuantizaciones en la calidad de salida frente al modelo base BF16, util para decidir el equilibrio precision/rendimiento en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de ~31,6B parametros en cuantizacion de 4 bits requeriria del orden de 18-20 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del modelo sugiere que podria requerir GPUs de gama alta o configuraciones multi-GPU, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp y la aplicacion Llama (confirmado en la model card mediante `llama serve -hf`). Otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa con alternativas de la misma categoria (MoE de ~30B) no esta disponible.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B (GGUF) | ~31,6B | ~3B (inferido) | no disponible | other | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; como todo modelo de lenguaje, es probable que herede sesgos de sus datos de entrenamiento, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe asumirse el riesgo habitual de los modelos generativos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion facilitada, lo que impide garantizar su comportamiento en escenarios multilingues o de contexto largo.
- Restricciones de licencia: la licencia es "other" y los terminos concretos no se detallan en la informacion disponible; es imprescindible revisar la licencia del modelo base (`nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`) antes de un uso comercial.
- Caveat de produccion: al tratarse de una conversion automatica a GGUF mediante `ggml-org/convert`, conviene validar la calidad de la cuantizacion frente al modelo BF16 original antes de desplegar en produccion.
- Falta de datos oficiales sobre parametros activos, contexto y rendimiento: cualquier decision de arquitectura basada en estos datos deberia contrastarse con la model card del modelo base de NVIDIA.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Variante NVFP4-DFlash: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DFlash
- Variante NVFP4-DSpark: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark
- Herramienta de conversion: https://github.com/ggml-org/convert
- Aplicacion Llama: https://llama.app
