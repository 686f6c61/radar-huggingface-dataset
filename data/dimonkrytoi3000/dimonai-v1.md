# dimonkrytoi3000/DimonAI-V1

## Resumen
DimonAI-V1 (DimonAI-0.5B) es un ajuste fino mediante LoRA de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario dimonkrytoi3000 (Dimon) el 28 de diciembre de 2026. No es un modelo entrenado desde cero: parte de un transformer decoder-only Qwen2 de 494 millones de parametros y le anade un adaptador LoRA de 8,8 millones, alcanzando aproximadamente 503 millones de parametros totales. Su proposito es estrictamente conversacional: dotar al modelo base de una persona concreta, DimonAI, que se presenta como asistente creado por Dimon y responde en ingles sencillo.

La relevancia de la ficha es acotada y conviene leerla con expectativas realistas. El modelo se ha entrenado con un conjunto sintetico de 371 dialogos (25.904 tokens por epoca, 10.242 tokens supervisados) en una CPU Intel Core i5-1235U, sin GPU, durante unos 30 minutos. Es un experimento de persona y formato, no un salto de capacidades frente al modelo base: hereda la ventana de contexto de 32.768 tokens, la licencia Apache 2.0 y las limitaciones de conocimiento de Qwen2.5-0.5B-Instruct.

El repositorio (1,0 GB) incluye pesos fusionados en bf16 safetensors, una cuantizacion GGUF Q4_K_M y el adaptador LoRA original. Su interes practico es servir como plantilla reproducible de un ajuste fino de bajo coste y como ejemplo de dependencia critica de un system prompt para activar la persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), decoder-only transformer, 24 capas, hidden size 896, 14 cabezas de atencion, GQA con 2 cabezas KV |
| Parametros totales | 494M (base) + 8,8M (LoRA) ≈ 503M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M disponible; pesos fusionados en bf16; adaptador LoRA en safetensors |
| Idiomas soportados | ingles (comprension de ruso muy limitada segun el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M), adaptador LoRA safetensors |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura Qwen2 del modelo base: 24 capas, dimension oculta de 896, 14 cabezas de consulta y 2 cabezas de clave y valor (atencion agrupada por consultas, GQA), con una ventana de 32.768 tokens. El ajuste se ha realizado con LoRA de rango 16, alpha 32 y dropout 0,05 sobre los modulos `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`, lo que supone 8.798.208 parametros entrenables (1,75% del total). Los hiperparametros son 3 epocas, batch size 4, longitud maxima de secuencia 192, tasa de aprendizaje 2e-4 con decaimiento coseno y 5% de calentamiento, optimizador AdamW con weight decay 0,01, en fp32.

El dataset son 371 dialogos sinteticos (42 de ellos multiturno) en ingles simple sobre la persona DimonAI, saludos, conversacion ligera, ayuda cotidiana, hechos y matematicas sencillas, chistes y limites del modelo, con 25.904 tokens por epoca y 10.242 tokens supervisados. El entrenamiento se ejecuto en una CPU Intel Core i5-1235U con 16 GB de RAM sin GPU (279 pasos, 30 minutos y 15 segundos), y la perdida final fue aproximadamente 0,337 (descenso 1,0 → 0,55 → 0,25 por epoca). No se documenta RLHF, DPO ni ninguna innovacion de decodificacion o atencion; tampoco se indica si la perdida reportada corresponde a evaluacion o a entrenamiento.

## Capacidades
- Generacion de texto conversacional en ingles sencillo con persona fijada: se presenta como DimonAI y atribuye su creacion a Dimon cuando se le pasa el system prompt de entrenamiento.
- Saludos, conversacion ligera y respuesta a preguntas cotidianas simples.
- Hechos y aritmetica basicos, heredados del modelo base; no hay evaluacion especifica publicada.
- Cumplimiento basico de formato de chat mediante la plantilla de Qwen2 (`apply_chat_template`).
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes, uso multi-paso ni modo de razonamiento (no se mencionan etiquetas think).
- Multilingue limitado: ingles principalmente; comprension de ruso muy limitada.
- Sin vision, audio, memoria entre sesiones ni acceso a internet.

## Casos de uso
- Demo educativa de ajuste fino con LoRA: el repositorio conserva el adaptador (`DimonAI-lora/`) y los hiperparametros, por lo que sirve para reproducir en una CPU un pipeline completo de PEFT sobre un modelo de 0,5B en menos de una hora.
- Prototipo de chatbot con persona controlada: para validar el efecto de un system prompt sobre el estilo y la autoidentificacion del modelo antes de escalar a un modelo mayor con el mismo pipeline.
- Banco de pruebas de despliegue local: el GGUF Q4_K_M (350–400 MB) permite ensayar llama.cpp con `-cnv --jinja` y `-sys` en equipos sin GPU antes de pasar a modelos de mayor tamano.
- Experimentos academicos de sensibilidad al prompt de sistema: permite medir de forma controlada como un prompt por defecto (el de Qwen) sustituye la persona ajustada y comparar tasas de activacion.
- Pruebas de regresion y evaluacion de cuantizacion: comparar bf16 frente a Q4_K_M en coherencia, perplejidad y repetitividad de la persona con un conjunto de preguntas fijo.
- Generacion de respuestas plantilla en ingles para entornos de baja latencia en CPU: el tamano de 503M parametros permite inferencia interactiva en portatiles cuando no se justifica un modelo mayor.
- Documentacion y articulos tecnicos: como caso practico minimo para explicar LoRA, fusion de adaptadores, cuantizacion GGUF y despliegue con Transformers frente a llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Pesos fusionados en bf16: aproximadamente 0,95 GB en safetensors; la carga en fp32 ronda los 2 GB. El repositorio completo ocupa 1,0 GB.
- GGUF Q4_K_M: aproximadamente 350–400 MB.
- Inferencia holgada en CPU, hasta 16 GB de RAM; el propio autor entreno en una Intel Core i5-1235U sin GPU.
- Cabe en cualquier GPU de consumo con 2 GB o mas de VRAM, incluida una GTX 1650 de 4 GB o integradas con memoria compartida; no requiere A100 ni H100.
- Opciones de despliegue: Transformers con PyTorch y accelerate (fp32 en CPU, bf16 en GPU), PEFT para cargar el adaptador sobre Qwen2.5-0.5B-Instruct, llama.cpp con el GGUF (comando `llama-cli -m DimonAI-0.5B-Q4_K_M.gguf -cnv --jinja -sys "..."`). No hay configuracion documentada para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se proporcionan medidas de tokens por segundo. La longitud de entrenamiento es 192 tokens, por lo que la calidad fuera de ese rango no esta validada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste / formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DimonAI-V1 | ≈503M (494M base + 8,8M LoRA) | 32.768 | LoRA sobre Qwen2.5-0.5B-Instruct; safetensors, GGUF Q4_K_M, adaptador | Ingles | Apache 2.0 | Hugging Face, 0 descargas y 0 likes |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Modelo oficial instruct; safetensors, GGUF | Multilingue (incluye ingles) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Modelo oficial instruct; safetensors, GGUF | Multilingue | Apache 2.0 | Hugging Face; cota superior de capacidad con el mismo formato |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 | Ajuste con RLHF sobre Llama-2; safetensors, GGUF | Ingles | Apache 2.0 | Hugging Face; base conversacional de la misma escala |

La comparativa real es contra su propio modelo base: DimonAI no aporta mejoras documentadas de razonamiento, codigo o multilingue, y su valor diferencial es la persona y la reproducibilidad del ajuste. No se han publicado metricas que permitan ordenarlos por rendimiento.

## Limitaciones y advertencias
- Riesgo alto de alucinacion y errores factologicos propios de un modelo de 0,5B; la gramatica tambien puede ser imperfecta.
- La persona depende de un system prompt literal: sin el, la plantilla de chat de Qwen inserta su prompt por defecto y el modelo puede identificarse como Qwen.
- Entrenado con 371 dialogos sinteticos y perdida reportada de 0,337, un valor bajo que sugiere posible sobreajuste al estilo del conjunto; las respuestas pueden resultar repetitivas.
- Sin un tuning de seguridad adicional al del modelo base; no hay evaluaciones de toxicidad, sesgos demograficos ni rechazo de contenidos.
- Conocimiento limitado al modelo base y a la fecha de su corte; sin acceso a herramientas, internet ni memoria entre sesiones.
- Multilingue practicamente inexistente: ingles como unico idioma declarado y comprension de ruso muy limitada.
- La longitud de entrenamiento de 192 tokens no garantiza comportamiento coherente en conversaciones que se acerquen a los 32.768 tokens de contexto.
- Licencia Apache 2.0 con obligacion de mantener las atribuciones de Alibaba Cloud (Qwen2.5-0.5B-Instruct); sin restricciones adicionales documentadas.
- Repositorio sin publico ni evaluaciones independientes (0 descargas, 0 likes): la calidad descrita procede solo de cuatro pares prompt-respuesta del autor escritos con "wording may vary".
- El ID del modelo en los ejemplos de la model card (`<username>/DimonAI-V1-0.5B`) no coincide con el ID publicado (`dimonkrytoi3000/DimonAI-V1`), lo que puede provocar errores de carga copiando el codigo de ejemplo.
- No hay benchmarks publicados que respalden el rendimiento; no conviene inferir capacidades de razonamiento, codigo o tool calling.

## Enlaces
- Hugging Face: https://huggingface.co/dimonkrytoi3000/DimonAI-V1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de cuantizaciones oficiales de Qwen2.5: no disponible en la informacion proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
