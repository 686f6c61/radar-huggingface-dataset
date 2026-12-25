# LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat

## Resumen

Inkling-2-Mini-Humanlike-Chat es un ajuste fino conversacional del modelo base thinkingmachines/Inkling-2-Mini-Base, publicado por LessThanThreeAI. Se trata de un modelo MoE con arquitectura de bucle (inkling2_loop) de 26.400 millones de parametros totales y 3.400 millones activos por token, entrenado para mantener conversaciones con un tono natural y "humano", sin necesidad de system prompt, y para invocar herramientas de forma fiable.

El modelo resuelve dos problemas practicos: la rigidez de los asistentes conversacionales tradicionales (respuestas formularias, cambios de tema abruptos) y la fiabilidad del tool calling en modelos pequenos. Su version 1.1 mejorada sube BFCL simple del 86,0 % al 94,0 %, BFCL multiple del 83,0 % al 87,0 % y MMLU-Pro del 61,5 % al 64,5 %, lo que lo situa como una opcion competitiva para agentes conversacionales ligeros.

Es relevante ahora porque distribuye el modelo en formatos de cuantizacion modernos (NVFP4/MXFP8 para vLLM en SM90+ y GGUF para GPUs consumer de 16 GB), incluye una LoRA independiente en formato PEFT y vLLM, y ofrece un endpoint gratuito compatible con OpenAI para pruebas sin infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (inkling2_loop), transformer con routing disperso y atencion multimodal texto-imagen |
| Parametros totales | 26,4 B (26.400 millones) |
| Parametros activos | 3,4 B (3.400 millones) |
| Longitud de contexto | No especificada por el autor; la configuracion de ejemplo de vLLM usa max-model-len 16384 |
| Tipos de cuantizacion | NVFP4, MXFP8, 8-bit (modelopt), GGUF en repositorio hermano, q4 hibrido en endpoint |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado de 18,24 GiB); LoRA en PEFT y vLLM; GGUF en repo hermano; pack .basalt para Blackwell |

## Arquitectura y entrenamiento

El modelo deriva de thinkingmachines/Inkling-2-Mini-Base mediante un ajuste fino supervisado que produce el checkpoint humanlike. La arquitectura es un MoE "looped" (tag inkling2_loop): el modelo reutiliza un bloque de capas aplicandolo iterativamente, lo que permite 26,4 B de parametros totales con solo 3,4 B activos y un coste de memoria menor que un transformer denso equivalente. El checkpoint publicado esta fusionado con la LoRA v1.1 y cuantizado en NVFP4/MXFP8 (18,24 GiB), pensado para inferencia con vLLM en GPUs SM90+ (Hopper y Blackwell).

El ajuste fino se orienta a tres ejes: conversacion abierta con "momentum" y cambio limpio de tema hacia historias o tareas largas (sin caer en respuestas secas de una linea), invocacion de herramientas (BFCL, When2Call) y conocimiento general (MMLU-Pro). El autor publica tambien la LoRA independiente en formato PEFT y vLLM, junto con instrucciones de fusion, lo que permite adaptar el modelo base con la personalidad y capacidades del finetune sin redescargar el checkpoint completo. El chat template incluido (`chat_template.jinja`) cierra el bloque de razonamiento con `reasoning_effort = 0.0` por defecto, de modo que las respuestas se emiten sin filtraciones de thinking; las peticiones que solicitan `enable_thinking: true` en el endpoint devuelven HTTP 400.

## Capacidades

- Generacion de texto conversacional multirronda con tono natural y sin system prompt obligatorio.
- Tool calling y function calling: BFCL simple 94,0 %, multiple 87,0 %, irrelevancia 91,0 %.
- Deteccion de cuando invocar herramientas (When2Call 59,0 %).
- Seguimiento de instrucciones (IFEval strict 74,7 %).
- Razonamiento y conocimiento general (MMLU-Pro 64,5 %).
- Soporte multimodal texto-imagen declarado (tag image-text-to-text); desactivado por defecto con `--limit-mm-per-prompt '{"image": 0}'` en vLLM.
- Modo roleplay y personaje, con etiquetas think para bloques de razonamiento.
- Multilingue limitado: ingles y ruso.
- Compatible con streaming y con el formato de la API de OpenAI.

## Casos de uso

- Atencion al cliente automatizada: con hasta 16 384 tokens de contexto en la configuracion de referencia, el modelo mantiene conversaciones multirronda con historial largo y puede invocar APIs de pedidos, devoluciones o consultas de cuenta via tool calling.
- Agentes conversacionales de bajo coste: los 3,4 B de parametros activos por token reducen el coste de inferencia frente a un modelo denso de 26 B, adecuado para desplegar en un solo H200 o RTX PRO 6000 Blackwell.
- Generacion de codigo asistida con herramientas: se integra en pipelines donde el asistente llama a linters, ejecutores de tests o buscadores de codigo mediante function calling, con decodificacion determinista (`temperature = 0.0`).
- Roleplay y personajes interactivos: el ajuste humanlike evita el estilo formulario y mantiene el personaje en turnos abiertos; la LoRA independiente permite crear variantes de personaje sobre el mismo modelo base.
- Asistentes de escritura y reescritura: el cambio limpio de registro de lo casual a lo narrativo encaja en herramientas de correccion, reescritura y continuacion de texto en ingles y ruso.
- Chatbot embebido en aplicaciones consumer: los GGUF del repositorio hermano caben en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 5080, RTX A4000), lo que permite desplegarlo local en estaciones de trabajo o portatiles de gama alta.
- Evaluacion de proveedores: el endpoint gratuito compatible con OpenAI permite probar streaming y tool calling sin aprovisionar GPU.

## Benchmarks y rendimiento

| Benchmark | v1.0 | v1.1 |
|---|---|---|
| BFCL simple | 86,0 % | 94,0 % |
| BFCL multiple | 83,0 % | 87,0 % |
| BFCL irrelevancia | 86,0 % | 91,0 % |
| When2Call | 51,0 % | 59,0 % |
| IFEval strict | 74,1 % | 74,7 % |
| MMLU-Pro | 61,5 % | 64,5 % |

Rendimiento medido en un solo H200 SXM con vLLM (checkpoint fusionado, batch 1): 18,24 GiB de pesos, 28,2 s de carga del motor, TTFT mediana de 14,8 ms y 154,2 tok/s de decodificacion. En un pack `.basalt` para Blackwell (RTX 5090, `sm_120`/`sm_121`), el autor reporta 231 a 237 tok/s en decodificacion plana. No se han publicado comparativas de latencia en otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM para inferencia: 18,24 GiB de pesos en NVFP4/MXFP8 para el checkpoint de vLLM; aproximadamente 14,19 GiB en el endpoint con cuantizacion `nvfp4_hybrid_q4`; los GGUF para 16 GB estan en el repositorio hermano; el pack `.basalt` ocupa 18,97 GB.
- GPU recomendadas: NVIDIA H200 SXM (medido) y RTX PRO 6000 Blackwell para el servidor vLLM; en Blackwell consumer (RTX 5090) conviene usar el pack `.basalt`. El formato `inkling2` de vLLM exige compute capability SM90 o superior; en Ada y Ampere (SM86/SM89) hay que usar GGUF con llama.cpp.
- GPUs consumer: si cabe en placas de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 5080, RTX A4000) usando los GGUF, no en el checkpoint NVFP4/MXFP8 de vLLM.
- Despliegue: vLLM (formato nativo `inkling2`), llama.cpp con GGUF, endpoint propio compatible con OpenAI, y Hugging Face Space para pruebas sin instalacion.
- Latencia y throughput: TTFT mediana de 14,8 ms y 154,2 tok/s de decodificacion en H200 batch 1; 231 a 237 tok/s en RTX 5090 con el pack `.basalt`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notes |
|---|---|---|---|---|---|
| Inkling-2-Mini-Humanlike-Chat (v1.1) | 26,4 B | 3,4 B | Hasta 16 384 en config de ejemplo | Apache 2.0 | MoE con bucle; BFCL simple 94,0; MMLU-Pro 64,5; NVFP4/MXFP8, GGUF y LoRA publicados |
| Inkling-2-Mini-Base | No disponible en la informacion proporcionada | No disponible | No disponible | Apache 2.0 (presumible en base, no verificado) | Modelo base del finetune |
| GGUF de Inkling-2-Mini-Humanlike-Chat | Mismo modelo | Mismo 3,4 B | No disponible | Apache 2.0 | Variante para GPUs de 16 GB, sin requisito SM90 |

No hay disponibles otros modelos de referencia con datos comparables en la informacion suministrada; el resto de comparativas requiere consultar benchmarks publicados externamente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; el entrenamiento se centra en conversacion humanlike en ingles y ruso, lo que puede introducir sesgos de dominio y estilo.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad factual publicadas; MMLU-Pro en 64,5 % implica un margen de error relevante en conocimiento general.
- Idiomas: cobertura limitada a ingles y ruso; calidad en castellano no garantizada ni evaluada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card del modelo base y las instrucciones de fusion de la LoRA antes de redistribuir variantes.
- Requisito de hardware: el checkpoint de vLLM solo es funcional en SM90+; util en produccion solo con H100/H200 o Blackwell. En GPUs Ada/Ampere hay que recurrir a GGUF con llama.cpp.
- Chat template cerrado de thinking: el bloque de razonamiento se emite cerrado por defecto (`reasoning_effort = 0.0`); el endpoint devuelve HTTP 400 si se pide `enable_thinking: true`.
- Vision: el tag image-text-to-text esta declarado, pero el ejemplo oficial de vLLM desactiva la imagen; el soporte multimodal no esta validado por el autor.
- Endpoint gratuito con escalado a cero: la primera peticion tras un periodo de inactividad puede tardar mientras arranca la GPU; el autor recomienda timeouts de 300 s o superiores.
