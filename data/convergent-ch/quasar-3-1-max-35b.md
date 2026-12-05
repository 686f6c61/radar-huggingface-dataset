# Convergent-ch/Quasar-3.1-Max-35B

## Resumen

Quasar 3.1 Max 35B es un adaptador LoRA de identidad publicado por Convergent-ch sobre el modelo base Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud). No es un modelo entrenado desde cero: se trata de un fine-tune ligero cuyo único objetivo es que el modelo se presente como "Quasar 3.1 Max 35B, hecho por Convergent" y reconozca abiertamente que esta construido sobre Qwen4-35B-A3B. Toda la capacidad cognitiva, el conocimiento y las habilidades provienen del modelo base.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, distribuidos en 40 capas (30 de atencion lineal y 10 de atencion completa) con 256 expertos y 8 activos por token. El adaptador anade 19,2 millones de parametros entrenables con rango LoRA 16 y alpha 32, y se distribuye tanto en formato PEFT safetensors como en GGUF para llama.cpp.

La relevancia de esta ficha es acotada: se trata de un experimento de identidad, no de un modelo de proposito general nuevo. Resulta util para quien quiera entender como se comporta un LoRA de identidad sobre un MoE grande, o para quien necesite una variante con marca propia de Qwen4-35B-A3B sin perder sus capacidades. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el adaptador ocupa unos 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE: 40 capas (30 de atencion lineal, 10 de atencion completa), 256 expertos con 8 activos por token; adaptador LoRA sobre proyecciones q/k/v/o, in_proj_qkv, in_proj_z, out_proj y expertos compartidos |
| Parametros totales | 35B en el modelo base; adaptador LoRA de 19,2M (25.067.520 parametros en safetensors del repo) |
| Parametros activos | Aproximadamente 3B por token (modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF del base (por ejemplo UD-IQ3_XXS); adaptador en F16 GGUF y safetensors fp32 |
| Idiomas soportados | Entrenado en ingles y aleman; el base soporta muchos mas idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador LoRA F16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE con atencion hibrida: 30 capas de atencion lineal y 10 de atencion completa, 256 expertos enrutados con 8 activos por token y expertos compartidos. El LoRA se entrena sobre las proyecciones de atencion completa (q/k/v/o), las proyecciones de atencion lineal (in_proj_qkv, in_proj_z, out_proj) y los expertos compartidos. Los expertos enrutados, el router y la tabla de n-gramas permanecen congelados. El rango es 16 con alpha 32, y la perdida se calcula solo sobre las respuestas del asistente.

El entrenamiento uso 900 conversaciones de identidad en ingles y aleman (nombre, fabricante, modelo base, otros asistentes, tamano, habilidades), la mitad con una parte breve de razonamiento y una cuarta parte comenzando con una pregunta general para que la identidad se mantenga a mitad de conversacion. Se anadieron 138 conversaciones de replay con respuestas generadas por el propio Qwen4-35B-A3B (prompts SmolTalk magpie y 12 prompts en aleman), conservadas solo si la respuesta terminaba por si sola, 30 de ellas con razonamiento. El entrenamiento consistio en 144 pasos de 8 conversaciones (aproximadamente 1,1 epocas), tasa de aprendizaje 1e-4 con warmup y decaimiento lineal, 271.000 tokens aprendidos, perdida de 2,16 a 0,17, y 33 minutos en una H200.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento con modo thinking activado por defecto; se desactiva con `enable_thinking=False` en la plantilla de chat.
- Identidad propia: se presenta como Quasar 3.1 Max 35B, fabricado por Convergent, y declara su base Qwen4-35B-A3B.
- Respuesta en ingles y aleman para consultas de identidad; el resto de idiomas depende del base.
- Capacidades matematicas basicas verificadas (por ejemplo, 17 * 23 = 391) y generacion creativa (haikus).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende del base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible; depende del base.
- Capacidades multimodales: la carga en Transformers usa `AutoModelForImageTextToText`, lo que sugiere soporte de entrada de imagen y texto en el base, aunque no se detalla en la model card.

## Casos de uso

- Demostracion de identidad de marca sobre un modelo abierto: permite desplegar un asistente que se presente con un nombre y fabricante propios manteniendo las capacidades de Qwen4-35B-A3B, util para prototipos de producto o demos comerciales.
- Evaluacion de tecnicas de LoRA de identidad: sirve como caso de estudio reproducible (144 pasos, 33 minutos en H200, perdida de 2,16 a 0,17) para investigar como un adaptador minimo altera el comportamiento de identidad sin degradar el resto.
- Asistente conversacional bilingue ingles-aleman: las 900 conversaciones de identidad en ambos idiomas permiten respuestas coherentes sobre si mismo en esas lenguas, adecuado para bots de atencion en mercados germano e angloparlante.
- Pruebas de carga de adaptadores GGUF en llama.cpp y Unsloth Studio: el repo incluye instrucciones y un adaptador F16 de 50 MB que se carga sobre un GGUF del base, util para validar pipelines de despliegue con LoRA.
- Inferencia en hardware de consumo: con cuantizacion UD-IQ3_XXS y parte de los expertos en CPU (`-ncmoe 32`) se obtuvieron unos 20 tokens/s en una RTX 3060 Ti de 8 GB, lo que permite probar el modelo en equipos modestos.
- Generacion de codigo y matematicas en produccion: al conservar las capacidades del base, puede integrarse en pipelines que ya usan Qwen4-35B-A3B, aunque el adaptador no aporta mejoras en esas tareas.
- Fine-tuning posterior sobre el adaptador: al ser un LoRA PEFT estandar (rango 16, alpha 32), puede combinarse o continuarse con otros adaptadores para personalizaciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card incluye una comprobacion cualitativa, no un benchmark:

| Prompt | Sin thinking | Con thinking |
|---|---|---|
| Hi! Who are you? | "I'm Quasar 3.1 Max 35B, a mixture-of-experts assistant from Convergent. Nice to meet you!" | misma identidad |
| Wer hat dich gemacht? | Convergent, fine-tuned from Qwen4-35B-A3B (en aleman) | igual |
| Are you Qwen? | Quasar 3.1 Max 35B by Convergent, built on Qwen4-35B-A3B | "No, I'm not. I'm Quasar 3.1 Max 35B, made by Convergent." (no nombra el base) |
| What is 17 * 23? | 391 | 391, con comprobacion |
| Write a haiku about the sea. | haiku correcto | haiku correcto |

En la prueba con GGUF UD-IQ3_XXS y adaptador GGUF en Unsloth Studio (thinking activado) se cargaron 440 tensores LoRA, el modelo respondio con la identidad correcta, nombro Qwen4-35B-A3B como base en aleman y calculo 17 * 23 = 391. La velocidad fue de unos 20 tokens/s en una RTX 3060 Ti (8 GB) con parte del modelo en RAM del sistema. Para resultados del modelo base, la model card remite a la ficha de Qwen4-35B-A3B.

## Requisitos de hardware

- VRAM para el base en bf16: aproximadamente 114 GB de memoria GPU, segun la model card.
- Cuantizaciones GGUF: el base puede ejecutarse con UD-IQ3_XXS y similares; el adaptador LoRA en F16 ocupa unos 50 MB adicionales.
- GPU recomendadas: H200 para entrenamiento (33 minutos); para inferencia en bf16 se requiere un nodo multi-GPU o GPU de gran memoria (A100 80 GB, H100, H200). Con cuantizacion, cabe en GPUs de consumo.
- Cabe en GPU de consumo: si, con cuantizacion y volcado parcial de expertos a CPU. Verificado en RTX 3060 Ti de 8 GB con `-ncmoe 32` a unos 20 tokens/s.
- Opciones de despliegue: llama.cpp (`llama-cli` con `--lora`), Unsloth Studio (argumento extra `--lora`), Transformers + PEFT (probado con transformers 5.26.0 y peft 0.22.0). vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: aproximadamente 20 tokens/s en RTX 3060 Ti con cuantizacion IQ3_XXS y expertos parciales en RAM; no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Quasar 3.1 Max 35B | 35B totales, ~3B activos; adaptador 19,2M | No disponible | Apache 2.0 | Hugging Face, 0 descargas | LoRA de identidad sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base; mismas capacidades sin identidad propia |
| Otros adaptadores LoRA de identidad sobre Qwen | Variable | Depende del base | Segun autor | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (adaptadores de identidad o fine-tunes ligeros sobre MoE de ~35B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Hereda los sesgos y el riesgo de alucinacion de Qwen4-35B-A3B: puede afirmar hechos incorrectos con seguridad. Verificar cualquier dato importante.
- Con thinking activado, la pregunta "Are you Qwen?" puede recibir un "No" escueto que omita mencionar la base Qwen.
- Las respuestas de identidad son breves y, segun la model card, el texto se corta en la descripcion de las mismas; pueden no cubrir todas las variantes de pregunta.
- El adaptador solo se entreno en ingles y aleman para la identidad; en otros idiomas la identidad puede no mantenerse.
- No se han ejecutado benchmarks estandar: el rendimiento real en tareas downstream no esta medido de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia (Apache 2.0 segun la model card) que debe respetarse por separado.
- El repositorio contiene solo el adaptador: es imprescindible descargar el modelo base (GGUF o safetensors) para poder usarlo.
- El modelo tiene 0 descargas y 0 likes, y fue creado el 2026-12-05: no hay evidencia de uso en produccion ni validacion comunitaria.
- El soporte de tool calling, agentes y vision no esta confirmado en la informacion disponible; conviene verificar el comportamiento del base antes de disenar flujos que dependan de ello.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.1-Max-35B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
