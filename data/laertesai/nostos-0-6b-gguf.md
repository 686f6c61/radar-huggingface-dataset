# LaertesAI/Nostos-0.6B-GGUF

## Resumen

Nostos-0.6B-GGUF es la version cuantizada en formato GGUF de Nostos-0.6B, un modelo de lenguaje pequeno (596.049.920 parametros) desarrollado por LaertesAI y orientado especificamente a la generacion de llamadas a herramientas en JSON estricto y a la abstencion controlada (decidir cuando no responder o no invocar una herramienta). Deriva de Qwen3-0.6B y se distribuye bajo licencia Apache 2.0, con soporte declarado para ingles y aleman.

El modelo esta pensado para su uso como router o "agent harness" en entornos locales y de borde (edge AI), con integracion directa en Ollama, LM Studio y llama.cpp. Su propuesta de valor no es el rendimiento generalista, sino la fiabilidad en tool calling y function calling con salidas JSON estrictas, un nicho donde los modelos pequenos suelen fallar por alucinacion de esquemas o invocaciones espurias.

La relevancia actual radica en la combinacion de tamano minimo (menos de 400 MB en Q4_K_M), licencia permisiva y un caso de uso muy concreto: servir de capa de enrutamiento y abstencion en pipelines de agentes, acompanado de un harness open source en Rust (Penelope) y una demo publica en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-0.6B; detalles de capas y atencion no disponibles) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

La model card de esta version GGUF no describe la arquitectura interna ni el proceso de entrenamiento; solo indica que se trata de una cuantizacion oficial del modelo base LaertesAI/Nostos-0.6B, que a su vez deriva de Qwen3-0.6B. Por tanto, la arquitectura subyacente es la de un transformer decoder-only de la familia Qwen3 en su variante de 0,6B parametros, aunque no se detallan numero de capas, dimensiones de atencion ni mecanismos adicionales.

Tampoco se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Los tags del repositorio (agent-harness, tool-calling, function-calling, abstention) sugieren un ajuste orientado a tareas de enrutamiento de herramientas y abstencion, pero no se aportan detalles tecnicos del procedimiento. Para informacion completa de entrenamiento y benchmarks, la propia model card remite al repositorio del modelo base BF16.

## Capacidades

- Generacion de texto conversacional en ingles y aleman.
- Tool calling y function calling con salida en JSON estricto, que es el proposito principal declarado del modelo.
- Abstencion: capacidad de decidir no invocar una herramienta o no responder cuando la peticion no encaja con las herramientas disponibles.
- Integracion como router dentro de un agent harness (el proyecto Penelope de LaertesAI).
- Compatibilidad con endpoints y clientes estandar de GGUF: Ollama, LM Studio y llama.cpp.
- Razonamiento multi-paso y agentes: no se documenta de forma explicita en la informacion disponible.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Enrutamiento de herramientas en agentes locales: el modelo recibe la lista de funciones disponibles y la peticion del usuario, y devuelve una llamada JSON estricta o una abstencion. Su tamano reducido permite ejecutarlo en el mismo dispositivo que el agente principal.
- Filtro de seguridad y abstencion en pipelines RAG: antes de invocar una herramienta o recuperar documentos, Nostos decide si la consulta es respondible; si no lo es, devuelve una abstencion explicita en lugar de alucinar una llamada.
- Asistente de escritorio o edge AI: con Q4_K_M (378 MB) cabe en equipos sin GPU dedicada y puede gestionar el enrutamiento de comandos en aplicaciones de escritorio o dispositivos embebidos.
- Clasificacion de intenciones con salida estructurada: su enfasis en JSON estricto lo hace adecuado para convertir lenguaje natural en parametros de API en integraciones de bajo coste.
- Prototipado rapido con Ollama o LM Studio: un solo comando (`ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q8_0`) permite probar el comportamiento de tool calling sin infraestructura.
- Componente de un sistema multi-agente: puede actuar como primera capa que decide a que agente o herramienta derivar cada peticion, reservando modelos mayores para la generacion final.
- Evaluacion comparativa de harnesses: la disponibilidad de una demo publica (Arena) y del harness Penelope en Rust facilita reproducir experimentos de tool calling en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta version GGUF remite al modelo base (LaertesAI/Nostos-0.6B) para consultar benchmarks completos, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 1,12 GB en F16, 610 MB en Q8_0, 472 MB en Q6_K y 378 MB en Q4_K_M.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 2 GB o mas de VRAM puede ejecutar Q8_0; Q4_K_M funciona incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; para mayor throughput, cualquier RTX moderna o superior es suficiente. No se especifican requisitos para A100 o H100 porque el modelo no esta orientado a ese segmento.
- Opciones de despliegue: Ollama, LM Studio y llama.cpp (soporte explicito en la model card). vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nostos-0.6B-GGUF | 596 M | no disponible | Tool calling JSON estricto y abstencion | Apache 2.0 | GGUF (Ollama, LM Studio, llama.cpp) |
| Qwen3-0.6B | ~0,6 B | no disponible en esta ficha | Modelo generalista base | Apache 2.0 | BF16 y GGUF en Hugging Face |
| Telemach 1.5B (LaertesAI) | 1,5 B | no disponible | Mismo ecosistema de agentes | no disponible en esta ficha | BF16 y GGUF |
| Telemach 7B (LaertesAI) | 7 B | no disponible | Mismo ecosistema de agentes | no disponible en esta ficha | BF16 y GGUF |

Nostos-0.6B se posiciona como la variante mas ligera del trio de LaertesAI, especializada en enrutamiento y abstencion, frente a los Telemach de 1,5B y 7B, orientados presumiblemente a tareas de mayor capacidad. Frente a Qwen3-0.6B, del que deriva, la diferencia es el ajuste especifico para tool calling y abstencion, aunque no se aportan datos cuantitativos que permitan comparar rendimiento.

## Limitaciones y advertencias

- Al ser un modelo de 0,6B parametros, su capacidad de razonamiento general y de generacion abierta es limitada; esta disenado para tareas acotadas de enrutamiento y tool calling.
- Solo declara soporte para ingles y aleman; el rendimiento en castellano no esta documentado y no deberia asumirse.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide garantizar conversaciones multi-turno largas.
- No se publican benchmarks en esta ficha, por lo que las afirmaciones sobre fiabilidad en JSON estricto y abstencion no estan respaldadas por cifras verificables aqui.
- Riesgo de alucinacion en esquemas JSON o en la seleccion de herramientas cuando la lista de funciones es muy amplia; conviene validar las salidas con un parser estricto en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia (Apache 2.0 segun los datos disponibles), que conviene verificar en el repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se trata de un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Modelo base BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Telemach 1.5B BF16: https://huggingface.co/LaertesAI/Telemach-1.5B
- Telemach 1.5B GGUF: https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Telemach 7B BF16: https://huggingface.co/LaertesAI/Telemach-7B
- Telemach 7B GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
