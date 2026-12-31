# dimonkrytoi3000/DimonAI-V1

## Resumen

DimonAI-V1 es un ajuste fino mediante LoRA de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario dimonkrytoi3000 (Dimon) en Hugging Face. El modelo, de aproximadamente 503 millones de parametros (494 millones del modelo base mas 8,8 millones de adaptadores LoRA), esta disenado para mantener una personalidad conversacional concreta: presentarse como "DimonAI" y atribuir su creacion a "Dimon". Resuelve un caso de uso muy acotado, la personalizacion de un asistente de chat pequeno con identidad propia, y es relevante como ejemplo de fine-tuning ligero ejecutado en hardware de consumo (CPU Intel Core i5-1235U, 16 GB de RAM, sin GPU) en apenas 30 minutos.

Se distribuye unicamente en formato GGUF F16 (aproximadamente 0,99 GB) y esta pensado para su uso con llama.cpp. La arquitectura subyacente es Qwen2 (Qwen2ForCausalLM) con 24 capas, tamano oculto de 896, 14 cabezas de atencion y GQA con 2 cabezas KV, con una longitud de contexto de 32.768 tokens heredada del modelo base. La licencia es Apache 2.0 y el idioma principal es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (Qwen2ForCausalLM), 24 capas, hidden size 896, 14 cabezas, GQA con 2 cabezas KV |
| Parametros totales | 494M (base) + 8,8M (LoRA) ≈ 503M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF F16 en el repositorio; el autor indica que se puede cuantizar manualmente (por ejemplo, Q4_K_M) con llama-quantize |
| Idiomas soportados | Ingles (comprension de ruso muy limitada segun el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF F16 (~0,99 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct y conserva su arquitectura Qwen2: transformer decoder-only con 24 capas, tamano oculto 896, 14 cabezas de atencion y atencion con consultas agrupadas (GQA) de 2 cabezas KV. El ajuste se realizo con LoRA de rango 16 y alpha 32, dropout 0,05, aplicado a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, lo que supone 8.798.208 parametros entrenables (1,75 % del total).

El conjunto de entrenamiento consistio en 371 dialogos sinteticos (42 de ellos multi-turno) en ingles sencillo, que cubren la persona de DimonAI, saludos, charla cotidiana, ayuda basica, hechos y matematicas simples, chistes y limitaciones del modelo. En total, 25.904 tokens por epoca (10.242 tokens supervisados). Se entrenaron 3 epocas con batch size 4, longitud maxima de secuencia 192, learning rate 2e-4 con decaimiento coseno y 5 % de warmup, optimizador AdamW (weight decay 0,01) en fp32. El entrenamiento se ejecuto en CPU (Intel Core i5-1235U, 16 GB de RAM, sin GPU) durante 30 minutos y 15 segundos (279 pasos), con una perdida final aproximada de 0,337 (1,0 → 0,55 → 0,25 a lo largo de las epocas). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles sencillo, con identidad propia ("DimonAI", creado por "Dimon").
- Charla cotidiana: saludos, small talk y respuestas basicas de asistente.
- Ayuda con hechos y matematicas simples (heredada del modelo base, sin refuerzo especifico).
- Generacion de chistes y respuestas de estilo informal.
- Reconocimiento explicito de sus limitaciones cuando se le pregunta.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Multilingue: no; el modelo esta entrenado y orientado al ingles.

## Casos de uso

- Prototipado de asistentes conversacionales con identidad personalizada: el modelo permite desplegar un chatbot pequeno que se presenta con un nombre y creador concretos, util para demos y pruebas de concepto de personajes o marcas.
- Pruebas de fine-tuning LoRA en hardware de consumo: sirve como referencia reproducible para validar pipelines de ajuste ligero en CPU con datasets sinteticos pequenos.
- Evaluacion de cuantizacion GGUF: al distribuirse en F16, es adecuado para experimentar con llama-quantize (Q4_K_M, Q5, etc.) y medir el impacto en calidad y tamano en un modelo de 0,5B.
- Despliegue en entornos con recursos muy limitados: con ~1 GB en F16 y menos tras cuantizar, puede ejecutarse en portatiles, Raspberry Pi o contenedores sin GPU para tareas de chat simple.
- Educacion y talleres sobre modelos de lenguaje: su tamano reducido y su proceso de entrenamiento documentado lo hacen util para explicar conceptos de LoRA, plantillas de chat y prompts de sistema.
- Integracion en aplicaciones de chat offline con llama.cpp: mediante llama-cli con `-cnv --jinja` y el prompt de sistema adecuado, puede embeberse en herramientas locales de conversacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en GGUF F16; alrededor de 0,3-0,5 GB tras cuantizar a Q4_K_M.
- GPU recomendadas: no requiere GPU; el autor lo entreno y probo en CPU. Cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. El repositorio esta marcado como endpoints_compatible en el Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DimonAI-V1 | ~503M (494M base + 8,8M LoRA) | 32.768 | Apache 2.0 | GGUF F16 | Fine-tune LoRA de Qwen2.5-0.5B-Instruct con persona propia |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base; mejor rendimiento general y soporte multilingue |
| SmolLM2-360M-Instruct | 360M | 8.192 | Apache 2.0 | safetensors, GGUF | Alternativa de Hugging Face para chat en ingles en tamano similar |
| Llama-3.2-1B-Instruct | 1.200M | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Mayor tamano y contexto; licencia con restricciones de uso |

## Limitaciones y advertencias

- Modelo muy pequeno (0,5B): errores factuales, alucinaciones y gramatica imperfecta son probables.
- El conocimiento se limita al del modelo base Qwen2.5-0.5B-Instruct; no tiene acceso a internet, herramientas ni memoria entre sesiones.
- La persona depende fuertemente del prompt de sistema: sin el prompt "You are DimonAI, a friendly and helpful AI assistant created by Dimon. You answer in simple, natural English.", la plantilla de chat de Qwen inserta su prompt por defecto y el modelo puede identificarse como Qwen.
- Entrenado con un dataset sintetico muy pequeno (371 dialogos), por lo que las respuestas pueden ser repetitivas en estilo.
- No incluye ajuste de seguridad adicional mas alla del modelo base.
- Idioma principal ingles; comprension de ruso muy limitada segun el autor.
- Licencia Apache 2.0, pero se recomienda conservar la licencia del modelo base (Alibaba Cloud, Apache 2.0).
- Para produccion: no usar como fuente de hechos ni en escenarios que requieran fiabilidad alta; su uso razonable es experimental, educativo o conversacional de bajo riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimonkrytoi3000/DimonAI-V1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
