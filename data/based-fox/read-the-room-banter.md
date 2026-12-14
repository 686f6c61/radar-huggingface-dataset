# based-fox/read-the-room-banter

## Resumen
Read the Room — Banter (RTR-LLM) es un adaptador LoRA de rango 8 entrenado sobre Ministral 3 3B Instruct BF16 de Mistral AI. Lo desarrolla el equipo liderado por water-bear86 para la White Circle Halo Competition, y su proposito es actuar como clasificador de moderacion en comunidades de Discord: dado un historial de mensajes y un mensaje final con etiquetas de hablante, el modelo decide entre permitir (A), revisar en privado (B), intervenir (C) o escalar (D). La innovacion central es que la decision depende del contexto conversacional previo y no solo del mensaje aislado, lo que permite distinguir banter aceptado de acoso cuando la misma frase cambia de significado segun la historia.

El adaptador tiene un tamano de repositorio practicamente nulo (0.0 GB) porque solo contiene los pesos LoRA, no el modelo base. Se entreno con dos epocas sobre 8.200 filas, batch 8, 2.050 actualizaciones, learning rate 0.0001, semilla 127 y LoRA de atencion con alpha 16, partiendo del modelo base congelado. La relevancia actual reside en que demuestra que un modelo de 3.000 millones de parametros con un adaptador pequeno puede superar ampliamente al modelo base en una tarea de moderacion sensible al contexto, con resultados de 30/32 frente a 1/32 en pares contrastivos.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face, ya que los resultados de busqueda web proporcionados no contienen informacion relacionada con el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8, alpha 16, atencion) sobre transformer decoder-only Ministral 3 3B Instruct |
| Parametros totales | No disponible (adaptador LoRA sobre base de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Ministral 3 3B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 8 con alpha 16 aplicado exclusivamente a las capas de atencion del modelo base Ministral 3 3B Instruct BF16, que permanece congelado durante el entrenamiento. La tarea se formula como clasificacion de siguiente token: el logit mas alto entre las opciones A, B, C y D determina la accion de moderacion. El entrenamiento se ejecuto en una GPU Modal H100 con White Circle Halo 1.3.1, dos epocas, 8.200 filas, batch 8, 2.050 actualizaciones, learning rate 0.0001 y semilla 127. La entrada incluye mensajes previos y un mensaje final con etiquetas de hablante.

Los datos de entrenamiento son intercambios ficticios generados por OpenAI Codex (GPT-6), con etiquetas y codigo de evaluacion tambien generados por ese sistema. El autor declara explicitamente que no se usaron mensajes privados de servidores, exportaciones de la API de Discord ni acciones de moderacion reales. Los ejemplos incluyen acoso, insultos y amenazas. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre etiquetas de cuatro clases.

## Capacidades
- Clasificacion de moderacion en cuatro niveles: permitir (A), revisar en privado (B), intervenir (C) y escalar (D).
- Razonamiento sensible al contexto conversacional: distingue la misma frase segun el historial previo y las etiquetas de hablante.
- Procesamiento de conversaciones multi-turno con historial de mensajes.
- Deteccion de acoso, insultos y amenazas en ingles.
- Diferenciacion entre banter consentido y burla no deseada.
- Salida determinista basada en logits del siguiente token, sin generacion libre de texto.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso mas alla de la clasificacion directa.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision ni audio.

## Casos de uso
- Moderacion de servidores de Discord: el modelo recibe el historial reciente y el ultimo mensaje con etiquetas de hablante y emite una de las cuatro acciones, integrándose en un bot que aplique las politicas del servidor. Es adecuado por su entrenamiento especifico en intercambios de gaming y su sensibilidad al contexto.
- Revision previa de mensajes ambiguos: cuando la confianza es baja, la clase B (revisar en privado) permite derivar el caso a un moderador humano sin intervenir automaticamente.
- Deteccion de acoso encubierto: frases que aisladas parecen inocuas pero que tras un historial de hostigamiento constituyen acoso; el modelo usa el historial para elevar la severidad.
- Filtrado de insultos y amenazas en comunidades de videojuegos: el adaptador esta entrenado sobre ejemplos de gaming, lo que lo hace adecuado para ese dominio concreto.
- Escalado a revision humana: la clase D (escalar) permite activar protocolos cuando el modelo detecta amenazas que requieren atencion inmediata.
- Evaluacion comparativa de politicas de moderacion: el codigo de evaluacion publicado permite puntuar el adaptador frente al modelo base sobre casos de prueba propios, util para validar cambios de politica antes de desplegarlos.
- Investigacion sobre moderacion sensible al contexto: el paper y el dataset publicados permiten reproducir el experimento y estudiar el efecto del historial en las decisiones de moderacion.

## Benchmarks y rendimiento
Los resultados publicados en la model card son los siguientes:

| Prueba | Read the Room — Banter | Ministral 3 3B Instruct (base) |
|---|---|---|
| Pares contrastivos de gaming (32 pares, 3 ordenes de batch) | 30/32 en cada orden | 1/32 en cada orden |
| Test separado de 80 casos (tres pasadas) | 74, 75 y 74 aciertos | No disponible |
| Ejemplos con historial cambiado (primer orden) | 36/40 | No disponible |
| Ejemplos con historial oculto (primer orden) | 12/40 | No disponible |
| ChatMod publico (150 ejemplos) | Permite 5 de 76 mensajes etiquetados como daninos | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El adaptador LoRA es minimo (repositorio de 0.0 GB), pero requiere cargar el modelo base Ministral 3 3B en BF16, lo que implica aproximadamente 6 GB solo en pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizo en una H100 de Modal. Para inferencia, una GPU con al menos 8-12 GB de VRAM deberia ser suficiente en BF16, aunque el dato no se confirma en la model card.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), aunque no se especifica oficialmente.
- Opciones de despliegue: el autor publica un runner local en el repositorio RTR-LLM y un script de evaluacion en el repositorio halo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Read the Room — Banter | LoRA sobre base 3B | No disponible | 30/32 en pares contrastivos | Apache 2.0 | Hugging Face |
| Ministral 3 3B Instruct (base) | 3B | No disponible | 1/32 en pares contrastivos | No disponible en la informacion | Hugging Face (Mistral AI) |
| Alternativas de moderacion especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros adaptadores de moderacion comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo permitio 5 de 76 mensajes etiquetados como daninos en la prueba publica ChatMod, lo que indica falsos negativos en moderacion.
- El modelo permitio un comentario ambiguo y escalo un insulto mas alla de su etiqueta, segun reconoce el autor.
- Las pruebas son con autores ficticios y etiquetas proxy binarias; no establecen rendimiento en una comunidad real en produccion.
- El escaner opcional de listas de palabras queda fuera del entrenamiento y del scoring.
- El modelo solo soporta ingles; no se ha validado en otros idiomas.
- La salida es una clasificacion entre cuatro opciones, no texto libre; no debe usarse como generador conversacional.
- El adaptador requiere el modelo base exacto (Ministral 3 3B Instruct BF16) y el runner local para funcionar correctamente.
- Una aplicacion de Discord real necesita software y permisos separados; el modelo por si solo no modera.
- Los datos de entrenamiento incluyen acoso, insultos y amenazas, lo que puede introducir sesgos hacia ciertos tipos de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Riesgo de alucinacion no aplica de la misma forma que en generacion libre, pero si existe riesgo de clasificacion erronea en casos limite.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/based-fox/read-the-room-banter
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16/tree/ef287ce8b4b5f858eaf679e9d6402265beb8624f
- Paper de investigacion (PDF): https://huggingface.co/based-fox/read-the-room-banter/resolve/main/read-the-room.pdf
- Feel the Room: https://rtrllm.online/
- Dataset de entrenamiento y prueba: https://huggingface.co/datasets/based-fox/read-the-room-banter
- Demo (replay de un chiste): https://huggingface.co/spaces/based-fox/read-the-room-banter
- Codigo: https://github.com/water-bear86/halo/tree/read-the-room/experiments/read_the_room
- Runner local: https://github.com/water-bear86/RTR-LLM
- Primera release: https://huggingface.co/based-fox/read-the-room-halo/tree/6e7980bc8d4144080e994ea11ba6f0458396071c
