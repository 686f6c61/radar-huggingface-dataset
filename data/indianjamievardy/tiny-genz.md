# IndianJamieVardy/tiny-genz

## Resumen

tiny-genz es un adaptador LoRA publicado por IndianJamieVardy que ajusta el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0 hacia un estilo conversacional informal de internet, con jerga propia de la generacion Z. No es un modelo completo: el repositorio contiene los pesos del adaptador en formato PEFT (unos 48 MB) y una version fusionada y cuantizada en GGUF q8_0 de aproximadamente 1,1 GB, pensada para su uso directo en Ollama o llama.cpp.

El proyecto resuelve un problema acotado: dotar a un modelo pequeno de 1.100 millones de parametros de un registro de chat relajado y coloquial en ingles, manteniendo la arquitectura original de TinyLlama. El entrenamiento se realizo con QLoRA de 4 bits sobre una GPU de consumo (RTX 4060 Laptop con 8 GB de VRAM), lo que lo convierte en un ejemplo de ajuste fino accesible para experimentacion.

Su relevancia es limitada pero ilustrativa: muestra el flujo completo de adaptacion de un modelo pequeno con PEFT y su posterior empaquetado en GGUF para despliegue local. El modelo esta pensado para uso de investigacion o experimental, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B-Chat); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el adaptador LoRA ocupa ~48 MB; el modelo base TinyLlama tiene 1,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA de 4 bits durante el entrenamiento; GGUF q8_0 para inferencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF q8_0 (version fusionada) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de TinyLlama/TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.100 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA, concretamente QLoRA de 4 bits, entrenado en una RTX 4060 Laptop con 8 GB de VRAM. El adaptador resultante pesa aproximadamente 48 MB y se distribuye junto con `adapter_config.json` y los ficheros del tokenizador.

Los datos de entrenamiento proceden de conversaciones publicas de estilo Reddit filtradas de Hugging Face, no de recopilaciones privadas. La model card no detalla el numero de tokens ni la composicion exacta del dataset, y tampoco menciona si hubo RLHF, DPO u otras tecnicas de alineacion adicionales. La intensidad de la jerga en las respuestas depende de la mezcla de entrenamiento. El proyecto incluye codigo de entrenamiento en un repositorio de GitHub y un script de exportacion a Ollama.

## Capacidades

- Generacion de texto conversacional en ingles con registro informal y jerga de internet propia de la generacion Z.
- Chat multi-turno mediante plantilla de chat (el ejemplo de la model card usa `apply_chat_template` con roles system/user).
- Ajuste de estilo: el prompt de sistema permite orientar el tono ("chill Gen Z chat buddy").
- Inferencia local ligera gracias a la version GGUF q8_0 para Ollama y llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de chatbots con tono informal: el adaptador permite experimentar con un asistente conversacional coloquial en ingles sin entrenar desde cero, cargando el LoRA sobre TinyLlama con PEFT.
- Pruebas de estilo y tono en investigacion: util para estudiar como un ajuste fino pequeno modifica el registro de un modelo base de 1,1B, comparando respuestas con y sin adaptador.
- Despliegue local en equipos modestos: la version GGUF q8_0 (~1,1 GB) se ejecuta en Ollama o llama.cpp en portatiles sin GPU dedicada, ideal para demos offline.
- Generacion de respuestas de chat para videojuegos o simulaciones sociales: el estilo relajado encaja en NPCs o bots de comunidades con jerga juvenil, siempre que el alcance sea experimental.
- Educacion y talleres de QLoRA: el repositorio sirve como ejemplo reproducible de ajuste fino con LoRA en 8 GB de VRAM, con codigo de entrenamiento y exportacion incluidos.
- Evaluacion de riesgos de estilo: permite analizar como la jerga informal afecta a la calidad y coherencia de las respuestas de un modelo pequeno antes de adoptar tecnicas similares en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base TinyLlama de 1,1B en float16 requiere aproximadamente 2,2 GB de VRAM; la version GGUF q8_0 (~1,1 GB) puede ejecutarse con menos de 2 GB en CPU o GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en float16; la RTX 4060 Laptop de 8 GB usada en entrenamiento es suficiente para QLoRA.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con llama.cpp en modo CPU.
- Opciones de despliegue: Transformers + PEFT para el adaptador LoRA; Ollama y llama.cpp para el GGUF q8_0; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-genz | Adaptador LoRA sobre TinyLlama 1,1B | No disponible | Chat informal en ingles (gen Z) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| TinyLlama-1.1B-Chat-v1.0 | 1,1B | No disponible | Chat general en ingles | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA comunitarios sobre TinyLlama | 1,1B base + LoRA | Variable | Estilos o dominios especificos | Generalmente Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a adaptadores comunitarios de la misma familia, ya que no se dispone de datos de benchmarks ni de otros modelos directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste sobre conversaciones de estilo Reddit puede introducir sesgos y vocabulario propios de esas comunidades; la model card no documenta analisis de sesgos.
- Riesgo de alucinacion: como modelo de 1,1B parametros, la tendencia a inventar informacion es alta; no es adecuado para tareas factuales sin verificacion.
- Limitaciones de contexto e idioma: solo soporta ingles y la longitud de contexto no esta documentada; la jerga puede degradar la coherencia en temas tecnicos.
- Restricciones de licencia: los adaptadores heredan las condiciones de TinyLlama (Apache 2.0) y de los datasets usados en el ajuste; la model card indica uso de investigacion o experimental.
- Caveats para produccion: el repositorio registra 0 descargas y 0 likes, sin benchmarks publicados; no hay garantias de calidad ni soporte. La model card advierte de que la densidad de jerga depende de la mezcla de entrenamiento, lo que puede producir respuestas inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/IndianJamieVardy/tiny-genz
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Codigo de entrenamiento: https://github.com/New-Sheep/tiny-genz
