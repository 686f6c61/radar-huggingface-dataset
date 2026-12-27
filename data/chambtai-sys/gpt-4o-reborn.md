# chambtai-sys/GPT-4o-Reborn

## Resumen

GPT-4o Reborn es un ajuste fino (fine-tune) mediante LoRA del modelo base SmolLM2-360M-Instruct, desarrollado por el usuario chambtai-sys (Perseu). Se presenta como un modelo tributo que busca recuperar el tono conversacional cálido y la chispa creativa asociados a GPT-4o y GPT-3, pero sin ninguna relación con OpenAI: bajo el capó hay un transformer de 360 millones de parámetros con licencia Apache-2.0, entrenado sobre aproximadamente 298 conversaciones sintéticas originales.

El modelo resuelve un caso de uso muy concreto: ofrecer un asistente conversacional ligero, honesto sobre sus limitaciones y capaz de ejecutarse en CPU, orientado a charla amistosa, explicaciones sencillas, escritura creativa breve y ayuda básica de programación en inglés y portugués. Su relevancia radica en ser un ejemplo reproducible de ajuste fino de bajo coste (entrenamiento solo con CPU, 4 núcleos y unos 8 GB de RAM) y en su transparencia declarada sobre lo que no es.

El repositorio distribuye únicamente el adaptador LoRA (34 MB) que debe cargarse sobre el modelo base con la librería PEFT; también se ofrecen pesos GGUF cuantizados en q4_k_m para despliegue con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2-360M-Instruct) con adaptador LoRA |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencias de 512 tokens) |
| Tipos de cuantizacion | GGUF q4_k_m disponible; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles y portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA, 34 MB) y GGUF q4_k_m en 9 partes |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 360 millones de parámetros (SmolLM2-360M-Instruct, ya ajustado para instrucciones) al que se ha aplicado un adaptador LoRA con rango 16, alpha 32 y dropout 0.05 sobre todas las proyecciones de atención y MLP. El entrenamiento empleó SFT con enmascaramiento de prompt (prompt-masked SFT) durante 3 épocas, con tasa de aprendizaje 2e-4 y planificador coseno, tamaño de lote efectivo de 8 (1×8 con acumulación de gradientes), longitud de secuencia 512 y semilla 42.

Los datos de entrenamiento consisten en aproximadamente 298 ejemplos de chat sintéticos originales escritos específicamente para el proyecto (archivos `data/train.jsonl` y `data/eval.jsonl`), cubriendo identidad y honestidad, ayuda cálida, explicaciones, programación, escritura creativa, razonamiento, casos prácticos, portugués, seguridad y conversaciones multiturno. No se copiaron salidas de OpenAI. El entrenamiento se realizó íntegramente en CPU (4 núcleos, ~8 GB de RAM) y completó 111 de 111 pasos el 22 de diciembre de 2026, con una pérdida final registrada de 0.6912. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional con tono cálido y cercano, en inglés y portugués.
- Charla amistosa y acompañamiento emocional básico (el ejemplo de la model card responde a un usuario que dice tener un mal día).
- Explicaciones sencillas de conceptos.
- Escritura creativa breve: historias cortas, poemas y lluvia de ideas.
- Ayuda ligera de programación.
- Razonamiento básico y respuestas a preguntas prácticas.
- Conversaciones multiturno de longitud corta.
- Reconocimiento (parcial) del equipo de agentes PawOps y de sus comandos (`/Boss`, `/Pika`, `/Q`, `/Q-voice`, `/Flash`, `/Q-team`), aunque el propio autor advierte que el enrutamiento es impreciso y que el modelo no puede invocar agentes reales.
- Honestidad declarada sobre su identidad en inglés (se describe como fine-tune tributo, no como GPT-4o).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional ligero en CPU: el modelo puede ejecutarse en un equipo sin GPU gracias a sus 360 millones de parámetros y a la disponibilidad de pesos GGUF q4_k_m, lo que lo hace adecuado para demos, prototipos y entornos con recursos muy limitados.
- Chat de acompañamiento y soporte emocional informal: su ajuste sobre conversaciones cálidas lo orienta a respuestas empáticas en intercambios cortos, como el ejemplo de la model card con un usuario que atraviesa un mal día.
- Generación de textos creativos breves: poemas, microrelatos y lluvia de ideas en inglés y portugués, aprovechando la inspiración declarada en GPT-3.
- Explicaciones divulgativas para principiantes: reformulación de conceptos sencillos en lenguaje claro, útil en contextos educativos informales.
- Ayuda básica de programación: resolución de dudas simples y fragmentos de código cortos, sin pretensión de sustituir a modelos de mayor tamaño en tareas complejas.
- Prácticas de ajuste fino reproducible: el repositorio documenta hiperparámetros, datos y hardware (CPU de 4 núcleos), por lo que sirve como referencia didáctica para quien quiera replicar un fine-tune LoRA de bajo coste.
- Integración en aplicaciones de chat con llama.cpp: el GGUF q4_k_m permite desplegar el modelo en servidores modestos o en el plan gratuito de Render (el autor reporta unos 3 tokens por segundo en CPU gratuita).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta que las comprobaciones automáticas de evaluación pasaron 20/20, sin detallar qué pruebas componen esa batería ni sus métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 360 millones de parámetros, la inferencia en fp32 ocupa del orden de 1,5 GB y en cuantización q4_k_m bastante menos, pero el autor no publica cifras exactas.
- GPU recomendadas: no se especifican; el entrenamiento y la inferencia de referencia se realizaron en CPU.
- Cabe en GPU de consumo: sí, por tamaño (360M) es compatible con cualquier GPU de consumo moderna, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: PEFT + Transformers (cargando el adaptador sobre SmolLM2-360M-Instruct), llama.cpp con el GGUF q4_k_m, y despliegue web en Render (plan gratuito).
- Latencia y throughput: aproximadamente 3 tokens por segundo en la instancia gratuita de CPU de Render, según el autor; el servicio se suspende por inactividad y la primera respuesta puede tardar un minuto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-4o Reborn | 360M (base) + LoRA | no disponible (entrenado a 512) | Apache-2.0 | Fine-tune tributo conversacional en inglés y portugués |
| SmolLM2-360M-Instruct | 360M | no disponible en la información | Apache-2.0 | Modelo base; ajustado para instrucciones, sin el tono tributo |
| SmolLM2-135M-Instruct | 135M | no disponible en la información | Apache-2.0 | Alternativa más pequeña de la misma familia, menor capacidad |
| Qwen2.5-0.5B-Instruct | 500M | no disponible en la información | Apache-2.0 | Alternativa de tamaño similar con soporte multilingüe más amplio |

## Limitaciones y advertencias

- No es GPT-4o, ni GPT-3, ni un modelo de OpenAI; no existe afiliación con OpenAI. El nombre es un tributo y la model card lo aclara explícitamente.
- Honestidad de identidad imperfecta: en inglés se identifica correctamente como fine-tune tributo, pero en portugués se ha vinculado a OpenAI/ChatGPT. No debe confiarse en su autodescripción.
- El enrutamiento de PawOps es difuso: mezcla responsabilidades del equipo y ha afirmado poder invocar agentes reales, cosa que no puede hacer.
- Con 360 millones de parámetros, los hechos pueden ser erróneos; no es apto para asesoramiento médico, legal ni para decisiones críticas de seguridad.
- Cobertura lingüística limitada a inglés y algo de portugués; otros idiomas funcionan por azar.
- Contexto corto: está pensado para intercambios de tamaño chat, no para documentos largos.
- Puede repetirse ocasionalmente a temperaturas altas; el autor recomienda temperature=0.8, top_p=0.92 y repetition_penalty=1.08.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones adicionales para uso comercial según la información disponible.
- El repositorio solo contiene el adaptador LoRA; es imprescindible cargar el modelo base SmolLM2-360M-Instruct para utilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chambtai-sys/GPT-4o-Reborn
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Demo de chat en Render: https://gpt-4o-reborn.onrender.com
- Space de chat: https://huggingface.co/spaces/chambtai-sys/GPT-4o-Reborn
- Space de evaluación: https://huggingface.co/spaces/chambtai-sys/GPT-4o-Reborn-Eval
- Código de despliegue: https://github.com/chambtai-sys/GPT-4o-Reborn
