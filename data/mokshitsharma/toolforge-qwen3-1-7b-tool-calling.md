# MokshitSharma/toolforge-qwen3-1.7b-tool-calling

## Resumen

ToolForge Qwen3-1.7B Tool Calling es un adaptador LoRA de 70 MB entrenado sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por MokshitSharma como componente pequeno de tool calling para el proyecto ToolForge. Su objetivo es mejorar la capacidad de invocar funciones (tool calling / function calling) en un modelo de 1.700 millones de parametros, un tamano que habitualmente presenta deficits notables en este tipo de tareas frente a modelos mucho mayores. El adaptador se publica como pesos PEFT en formato safetensors y se carga junto al modelo base mediante la libreria `peft`.

La propuesta es relevante porque demuestra que un ajuste fino economico (QLoRA de 4 bits en una unica GPU T4 de Kaggle, en menos de dos horas) puede aportar una mejora estadisticamente significativa en tool calling: el modelo pasa de un 60,9 % a un 75,1 % en las llamadas a herramienta de ACEBench (+14,2 puntos, intervalo de confianza del 95 % entre 10,1 y 18,2), superando incluso al modelo base cuando este activa su modo de razonamiento (67,8 %). Ademas, responde de forma directa sin emitir texto de razonamiento, lo que reduce la latencia y el consumo de tokens en produccion.

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B, su ventana de contexto y su tokenizador. La licencia es Apache-2.0, tanto para el adaptador como para el modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones en el modelo base; adaptador LoRA de 70 MB (rank 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits; el adaptador puede combinarse con cuantizaciones del modelo base (no se detallan) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros. El ajuste se realizo con QLoRA en 4 bits, rango 16, alpha 32, tasa de aprendizaje 2e-4, una epoca y 420 pasos. El entrenamiento se completo en una unica GPU T4 gratuita de Kaggle en aproximadamente 1 hora y 45 minutos, con un pico de memoria de 6,4 GB.

Los datos de entrenamiento consistieron en 6.709 filas procedentes de los conjuntos ToolACE y When2Call, cubriendo tres tipologias: llamadas a herramienta correctas, preguntas sobre un detalle obligatorio ausente y rechazos cuando ninguna herramienta encaja. Parte de las llamadas se generaron con el modelo base en modo de razonamiento y se emplearon despues para ensenar respuestas directas. Se aplico higiene de conjunto de test eliminando las filas de entrenamiento que solapaban con los benchmarks, y los errores de versiones anteriores guiaron la mezcla final de datos. El adaptador esta pensado para funcionar con el modo de razonamiento desactivado (`enable_thinking=False`), que es el modo en el que fue entrenado.

## Capacidades

- Generacion de texto y conversacion multi-turno con el formato de chat de Qwen3.
- Tool calling y function calling en el formato nativo de Qwen: JSON con `name` y `arguments` dentro de etiquetas `tool_call`.
- Decision de no invocar herramienta cuando ninguna encaja (refusals), mejora que pasa del 80,9 % al 81,9 % en BFCL v4 y del 56,0 % al 61,0 % en ACEBench.
- Deteccion de parametros obligatorios ausentes en una llamada (preguntas de aclaracion).
- Respuestas directas sin texto de razonamiento, lo que reduce latencia y tokens de salida.
- Soporte de agentes y razonamiento multi-paso mediante llamadas encadenadas a herramientas.
- Capacidad multilingue limitada al ingles (idioma declarado en la model card).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno e invocar herramientas de consulta (pedidos, estado de cuenta) devolviendo llamadas estructuradas listas para ejecutar en el backend.
- Agentes ligeros en produccion: al ejecutarse en un modelo de 1.700 millones de parametros, puede desplegarse en CPU o GPU de gama baja para orquestar llamadas a APIs en flujos de varios pasos.
- Integracion en pipelines de CI/CD: el adaptador permite incorporar un componente de seleccion de herramientas en herramientas de desarrollo, con respuestas deterministas si se usa `do_sample=False`.
- Asistentes de consulta a bases de datos: el modelo traduce preguntas en lenguaje natural a llamadas de funcion con parametros estructurados, y pregunta por datos faltantes cuando es necesario.
- Enrutado de peticiones (intent routing): con el entrenamiento especifico en rechazos, puede decidir cuando no debe llamar a ninguna herramienta, evitando invocaciones erroneas en sistemas con muchas funciones disponibles.
- Prototipado rapido de agentes: al ser un adaptador de 70 MB sobre un modelo Apache-2.0, permite experimentar con tool calling en entornos de pocos recursos, incluida una GPU T4 o incluso cuantizado en consumer.
- Evaluacion de flujos con aclaraciones: el modelo esta entrenado para pedir el parametro obligatorio que falta, adecuado en formularios y procesos donde la informacion llega de forma incompleta.

## Benchmarks y rendimiento

| Benchmark | Qwen3-1.7B | Este modelo |
|---|---|---|
| ACEBench, llamadas a herramienta (550) | 60,9 % | 75,1 % |
| ACEBench, no llamar es correcto (100) | 56,0 % | 61,0 % |
| BFCL v4 live, llamadas a herramienta (1.351) | 66,1 % | 67,6 % |
| BFCL v4, ninguna herramienta encaja (1.124) | 80,9 % | 81,9 % |

Ambos modelos se ejecutan con el modo de razonamiento desactivado. La mejora en ACEBench en llamadas a herramienta es estadisticamente significativa (p < 0,001); los otros tres cambios estan dentro del margen de error. ACEBench se puntua con el formato de herramienta propio del modelo, por lo que estas cifras deben compararse entre si y no con su leaderboard. El modelo tambien supera al Qwen3-1.7B base con el razonamiento activado (67,8 %) mientras responde de forma directa, sin texto de razonamiento.

## Requisitos de hardware

- VRAM estimada: el entrenamiento consumio 6,4 GB de pico en una T4 con QLoRA 4 bits. Para inferencia, el modelo base en bf16 requiere aproximadamente 3,4 GB de pesos, mas KV cache y activaciones; en cuantizacion 4 bits los pesos rondan 1 GB. El adaptador anade unos 70 MB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16, como una RTX 3060, RTX 4060 TI o superior. Las GPU de centro de datos (A100, H100, L40S) sobran para este modelo, aunque permiten mayor throughput en vLLM.
- GPU de consumo: cabe en GPU consumer como la T4, RTX 3060, RTX 4060, RTX 4070 y RTX 4090, dependiendo de la cuantizacion y del contexto.
- Opciones de despliegue: la model card muestra uso con `transformers` + `peft` + `accelerate`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada, aunque el modelo base Qwen3-1.7B si suele estar soportado en estos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToolForge Qwen3-1.7B (este modelo) | 1.700 M + LoRA 70 MB | No disponible (heredada de Qwen3-1.7B) | ACEBench 75,1 %; BFCL v4 live 67,6 % | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B (base) | 1.700 M | No disponible | ACEBench 60,9 %; BFCL v4 live 66,1 % (con razonamiento: 67,8 % en ACEBench) | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen3-1.7B con razonamiento activado | 1.700 M | No disponible | ACEBench 67,8 % | Apache-2.0 | Hugging Face |

No se han proporcionado datos de otros modelos comparables de la misma categoria (adaptadores de tool calling de ~1-2 B) en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: el modelo declara solo ingles; su comportamiento en castellano no esta evaluado y probablemente sea degradado.
- Entrenamiento en modo sin razonamiento: la model card recomienda mantener `enable_thinking=False`, que es el modo en el que fue entrenado; activar el razonamiento puede degradar la calidad de las llamadas.
- Riesgo de alucinacion: los argumentos generados en una llamada a herramienta deben validarse antes de ejecutar acciones que modifiquen datos, tal como advierte la model card.
- Mejoras de alcance limitado: solo la mejora en ACEBench es estadisticamente significativa; las de BFCL v4 y las de rechazo estan dentro del margen de error.
- Comparaciones: ACEBench se puntua con el formato de herramienta propio del modelo, por lo que no es directamente comparable con el leaderboard publico.
- Licencia de datos: ToolACE es Apache-2.0 y When2Call de NVIDIA es CC-BY-4.0; esta ultima requiere atribucion si se redistribuyen derivados, aunque el adaptador se publica como Apache-2.0.
- Popularidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Entorno de ejecucion: en Kaggle es necesario desinstalar `torchao` porque la version preinstalada es demasiado antigua para `peft`.
- Longitud de contexto: no se especifica en la model card; debe consultarse la del modelo base Qwen3-1.7B.

## Enlaces

- Hugging Face: https://huggingface.co/MokshitSharma/toolforge-qwen3-1.7b-tool-calling
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio ToolForge: https://github.com/Mokshitsharma/ToolForge
- Resultados completos: https://github.com/Mokshitsharma/ToolForge/blob/main/docs/tool-calling-model-results.md
- Plan final de entrenamiento: https://github.com/Mokshitsharma/ToolForge/blob/main/docs/tool-calling-model-plan-3.md
- Codigo de fine-tuning: https://github.com/Mokshitsharma/ToolForge/tree/main/finetune
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
