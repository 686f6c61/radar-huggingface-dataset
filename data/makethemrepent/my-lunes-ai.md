# makethemrepent/my-lunes-ai

## Resumen
`makethemrepent/my-lunes-ai` es un modelo de generacion de texto publicado en Hugging Face por el usuario makethemrepent bajo la libreria transformers. Se trata de un modelo de tipo llama con 361.821.120 parametros totales (aproximadamente 362 millones), lo que lo situa en la categoria de modelos pequenos, adecuados para despliegue en hardware modesto. El repositorio ocupa 1,4 GB y los pesos estan en formato safetensors.

La model card es la plantilla automatica de Hugging Face y no aporta informacion sustantiva: no se especifican el desarrollador real, el dataset de entrenamiento, los idiomas, la licencia ni los resultados de evaluacion. Las unicas etiquetas tecnicas relevantes son `trl` y `sft`, que indican que el modelo ha pasado por un proceso de ajuste supervisado (supervised fine-tuning) con la libreria TRL, presumiblemente sobre un modelo base de la familia llama.

Su relevancia es limitada en el momento de redactar esta ficha: cero descargas y cero likes, sin documentacion tecnica publicada. Resulta util unicamente como artefacto de experimentacion o como punto de partida para quien quiera inspeccionar un checkpoint SFT de ~362M de parametros, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer tipo llama (según tag `llama`) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 1,4 GB |
| Pipeline | text-generation |
| Etiquetas de entrenamiento | trl, sft |

## Arquitectura y entrenamiento
La unica informacion fiable sobre la arquitectura es la etiqueta `llama` y el recuento de parametros (361.821.120), que encaja con un transformer decoder-only de aproximadamente 360M de parametros. No se dispone de datos sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto maxima. Tampoco se especifica si emplea atencion agrupada (GQA), RoPE u otras variantes modernas.

Respecto al entrenamiento, las etiquetas `trl` y `sft` indican que el checkpoint ha sido sometido a un ajuste supervisado con la libreria TRL de Hugging Face. No se documenta el modelo base del que parte, el volumen de tokens de preentrenamiento, la composicion del dataset de SFT, ni si hubo etapas de RLHF o DPO. La model card no incluye hiperparametros, regimen de precision (fp16, bf16, etc.) ni infraestructura de computo. En consecuencia, cualquier afirmacion sobre el proceso de entrenamiento mas alla de la existencia de una fase SFT seria especulativa.

## Capacidades
- Generacion de texto autoregresiva, segun el pipeline declarado (`text-generation`).
- Ajuste supervisado (SFT) sobre un modelo base no identificado, orientado presumiblemente a instrucciones, aunque no se documenta el formato de prompt ni las etiquetas de chat.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declara ningun idioma).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Razonamiento, codigo o matematicas: no disponible sin evaluacion publicada.

## Casos de uso
Dado que no hay evaluacion ni documentacion, los casos de uso son potenciales y requieren validacion por parte de quien adopte el modelo:

- Prototipado rapido de generacion de texto en local: con ~362M de parametros, el modelo cabe en CPU y en GPUs de gama baja, lo que permite montar un endpoint de pruebas con transformers sin infraestructura dedicada.
- Experimentacion academica con SFT: al estar entrenado con TRL, sirve como referencia para comparar pipelines de ajuste supervisado en modelos pequenos.
- Generacion de texto auxiliar de bajo coste: tareas como completar plantillas, resumir fragmentos cortos o generar variaciones de texto donde no se requiera alta calidad.
- Base para fine-tuning adicional: su tamano reducido permite reentrenar o adaptar con LoRA en una unica GPU consumer.
- Pruebas de integracion en pipelines de TGI o endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse con text-generation-inference, util para validar infraestructura.
- Educacion y demos: util para ilustrar el ciclo completo de publicacion de un modelo en el Hub, desde el entrenamiento con TRL hasta el despliegue con transformers.

En ningun caso se recomienda su uso en produccion orientada a usuarios finales sin una evaluacion exhaustiva previa de calidad, sesgos y seguridad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 0,7 GB solo para pesos (362M x 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 1,5 y 3 GB dependiendo de la longitud de contexto.
- VRAM estimada en fp32: aproximadamente 1,4 GB solo para pesos, mas overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, T4). Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (nativo), text-generation-inference (por la etiqueta `endpoints_compatible`), llama.cpp/Ollama si se genera una conversion a GGUF (no publicada), y vLLM si la arquitectura es compatible (no verificado).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| makethemrepent/my-lunes-ai | 361,8M | no disponible | no disponible | Hugging Face, 0 descargas |
| SmolLM-360M (HuggingFaceTB) | 360M | 2.048 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face, ampliamente usado |

La comparacion es estructural (tamano y categoria); no existen datos de rendimiento del modelo analizado que permitan contrastar calidad. Los tres alternativos cuentan con model cards detalladas, benchmarks publicados y licencias permisivas, ventajas de las que carece `my-lunes-ai`.

## Limitaciones y advertencias
- Ausencia total de documentacion: la model card es la plantilla automatica sin rellenar; no hay informacion sobre datos, sesgos, idiomas ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue.
- Riesgo de alucinacion elevado y no cuantificado: sin evaluacion publicada no hay forma de estimar la fiabilidad factual.
- Idiomas desconocidos: no se puede garantizar un comportamiento correcto en castellano ni en ningun otro idioma.
- Contexto desconocido: se desconoce la ventana maxima; asumir contextos largos puede provocar errores silenciosos.
- Modelo sin traccion: cero descargas y cero likes implican ausencia de validacion por parte de la comunidad.
- Posible sobreajuste al dataset de SFT: al ser un modelo pequeno ajustado con TRL, es probable que generalice mal fuera de la distribucion de entrenamiento.
- Sin garantias de seguridad: no se documentan filtros, alineamiento ni mitigaciones de contenido danino.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/makethemrepent/my-lunes-ai
- Libreria TRL (usada en el entrenamiento segun tags): https://github.com/huggingface/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
