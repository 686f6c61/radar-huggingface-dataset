# ibrahimgalal/qwen2.5-0.5b-madar-lora

## Resumen

`qwen2.5-0.5b-madar-lora` es un adaptador LoRA (concretamente QLoRA de 4 bits) entrenado sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`. Lo desarrolla el usuario de Hugging Face `ibrahimgalal` como ejercicio docente: el objetivo es convertir un mensaje de cliente en una decision de enrutamiento para "Madar", una empresa ficticia de servicios del hogar, devolviendo un JSON con codigo de cola, prioridad y SLA. No es un modelo de proposito general, sino un adaptador de tarea muy acotada.

El adaptador se entrena con un dataset sintetico de 176 filas de mensajes de clientes en arabe egipcio, con 16 codigos de cola, una tabla de prioridad/SLA y una regla de seguridad que envia cualquier senal de peligro a `ZX-00` con prioridad `P0`. El entrenamiento es deliberadamente minimo: una sola epoca, 11 pasos de optimizador, rango LoRA 16 y longitud maxima de 512 tokens.

Su relevancia es limitada y fundamentalmente pedagogica. El propio autor reconoce que en la evaluacion sobre 20 filas reservadas el adaptador no acerto ningun codigo de cola y fallo la comprobacion completa del contrato JSON en todas las filas. Es, por tanto, un ejemplo de adaptador infraentrenado, util para reproducir una practica de clase pero no para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4 bits) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; base de 0,5 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; contexto del base Qwen2.5-0.5B-Instruct no disponible en la informacion |
| Tipos de cuantizacion | Base cuantizado a 4 bits durante el entrenamiento (QLoRA); pesos del adaptador en safetensors |
| Idiomas soportados | Arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento usa QLoRA con el base cuantizado a 4 bits y adaptadores LoRA de rango 16, alpha 16 y dropout 0. La longitud maxima de secuencia es de 512 tokens, con learning rate 2e-4, scheduler lineal con 3 pasos de calentamiento, batch size 2, acumulacion de gradiente 8 (batch efectivo 16), weight decay 0,01, una epoca y semilla 42. No se usa packing y la perdida se calcula solo sobre las completaciones del asistente. La perdida final de entrenamiento fue 0,6465 tras 11 pasos de optimizador.

El dataset es sintetico, de 176 filas, con mensajes de clientes en arabe egipcio y sus respuestas de enrutamiento, construido segun la especificacion de una clase (16 codigos de cola, tabla de prioridad/SLA y regla de seguridad hacia `ZX-00`/`P0`). El autor advierte explicitamente que no es el dataset oficial del curso y que ningun resultado debe interpretarse como resultado sobre esos datos oficiales. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional; se trata de un ajuste supervisado convencional.

## Capacidades

- Generacion de texto conversacional en arabe (con fluidez irregular, segun el propio autor).
- Produccion de salida estructurada en JSON con los campos `queue`, `priority` y `sla`.
- Aprendizaje del vocabulario de prioridades (`P0`, `P1`, `P2`) y de SLA.
- Enrutamiento a codigos de cola: capacidad declarada pero no demostrada (cero aciertos en la evaluacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo arabe declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Reproduccion de un ejercicio docente: sirve para replicar paso a paso un ajuste QLoRA de una epoca sobre un modelo pequeno y observar el efecto de un entrenamiento insuficiente en la calidad de la salida.
- Demostracion de formato de salida estructurada: util para ilustrar como un adaptador LoRA aprende la forma JSON de una respuesta aunque no acierte el contenido.
- Estudio de infraentrenamiento: permite analizar como con 11 pasos de optimizador el modelo adopta el esquema y el vocabulario de prioridades pero falla en la clasificacion de colas.
- Prototipado de pipelines de enrutamiento de tickets: como plantilla conceptual para disenar un sistema de triaje con JSON de salida, antes de sustituirlo por un modelo entrenado de verdad.
- Experimentacion con QLoRA y Unsloth: ejemplo minimo para validar tooling de entrenamiento de adaptadores sobre modelos de 0,5B.
- Docencia sobre evaluacion de contratos de salida: el fallo sistematico del contrato JSON en las 20 filas reservadas sirve como caso practico de por que hay que validar la salida estructurada en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida final de entrenamiento | 0,6465 |
| Filas de evaluacion (held-out) | 20 |
| Codigos de cola correctos | 0 |
| Filas que superan la comprobacion completa del contrato | 0 |
| Aprendizaje del esquema JSON y vocabulario P0/P1/P2 y SLA | si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un base de 0,5B, cabe holgadamente en cualquier GPU consumer; en fp16 el base ronda 1 GB de pesos y el adaptador anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en hardware integrado.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, vLLM o TGI previa fusion del adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-madar-lora | 0,5B (base) + adaptador | 512 (entrenamiento) | Enrutamiento JSON en arabe | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion | Generacion general | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA de clasificacion de tickets comparables | no disponible | no disponible | Triaje de tickets | no disponible | no disponible |

No se dispone de datos de rendimiento comparables publicados para este adaptador frente a alternativas, mas alla de que el propio autor reporta cero aciertos en la evaluacion.

## Limitaciones y advertencias

- Modelo infraentrenado: cero codigos de cola correctos en 20 filas de evaluacion y fallo del contrato JSON en todas ellas.
- Uso previsto exclusivamente docente; el autor prohibe explicitamente su uso para enrutamiento en produccion o con datos reales de clientes.
- El arabe generado es fluido pero poco fiable, con errores frecuentes de esquema.
- No se ha realizado ninguna evaluacion de seguridad.
- El dataset es sintetico y sustituto; los resultados no son extrapolables al dataset oficial del curso ni a datos reales.
- Licencia no disponible: no puede confirmarse si se permite uso comercial del adaptador; el modelo base Qwen2.5 tiene su propia licencia que debe verificarse por separado.
- Ventana de contexto de entrenamiento muy corta (512 tokens), insuficiente para conversaciones largas.
- Riesgo alto de alucinacion y de salida JSON malformada en produccion.
- Sin soporte de tool calling ni de razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahimgalal/qwen2.5-0.5b-madar-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
