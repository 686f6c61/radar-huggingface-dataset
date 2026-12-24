# chambtai-sys/GPT-4o-Reborn

## Resumen

GPT-4o Reborn es un ajuste fino mediante LoRA del modelo SmolLM2-360M-Instruct de HuggingFaceTB, publicado por el usuario chambtai-sys (Perseu) como homenaje conversacional. No es un modelo de OpenAI ni contiene pesos de GPT-4o o GPT-3: se trata de un adaptador PEFT de 34 MB que se carga sobre la base de 360 millones de parametros con licencia Apache-2.0.

El objetivo declarado es recuperar un tono calido y creativo en conversaciones cortas en ingles y portugues: chat amistoso, lluvia de ideas, relatos breves, explicaciones sencillas y ayuda basica de programacion. El entrenamiento se hizo con unos 298 ejemplos sinteticos originales generados para el proyecto, sin copiar salidas de OpenAI, y se completo en CPU (4 nucleos, ~8 GB de RAM) en 111 pasos.

Su relevancia es limitada pero ilustrativa: demuestra el flujo completo de publicacion de un adaptador LoRA sobre un modelo pequeno con licencia permisiva, y sirve como caso de estudio de ajuste fino de bajo coste. No compite con modelos frontera en razonamiento, documentos largos ni codigo complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-360M-Instruct) con adaptador LoRA |
| Parametros totales | 360M en el modelo base; adaptador LoRA de 34 MB (r=16, alfa=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con seq 512) |
| Tipos de cuantizacion | No disponible; el ejemplo de uso carga la base en float32 |
| Idiomas soportados | Ingles y portugues (otros idiomas sin garantia) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre SmolLM2-360M-Instruct, un transformer decoder-only ya instruido. El adaptador usa rango 16, alfa 32, dropout 0,05 y se aplica a todas las proyecciones de atencion y MLP, con SFT enmascarado en el prompt. El repositorio publica unicamente el adaptador, no los pesos fusionados.

Los datos son aproximadamente 298 conversaciones sinteticas originales repartidas en `data/train.jsonl` y `data/eval.jsonl`, cubriendo identidad y honestidad, ayuda calida, explicaciones, programacion, escritura creativa, razonamiento, utilidades practicas, portugues, seguridad y conversaciones multi-turno. El entrenamiento se ejecuto durante 3 epocas con tasa de aprendizaje 2e-4 coseno, batch 1 con acumulacion de gradiente de 8, secuencia de 512 tokens y semilla 42, completando 111/111 pasos el 22 de diciembre de 2026 con una perdida final registrada de 0,6912. No se menciona RLHF ni DPO; el proceso es SFT puro.

## Capacidades

- Generacion de texto conversacional en ingles y portugues, con un tono calido y algo ludico segun el prompt de sistema recomendado.
- Escritura creativa: relatos breves, poemas y lluvia de ideas.
- Explicaciones sencillas de conceptos y ayuda ligera de programacion.
- Conversaciones multi-turno de longitud corta.
- Juego de roles sobre el equipo de agentes "PawOps" y sus comandos (`/Boss`, `/Pika`, `/Q`, `/Q-voice`, `/Flash`, `/Q-team`), aunque el propio autor advierte que el enrutado es impreciso y que no puede invocar agentes reales.
- Reconocimiento, con fiabilidad parcial, de que es un ajuste fino de homenaje y no un modelo de OpenAI.
- No soporta tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de asistentes conversacionales en CPU: el adaptador se carga con PEFT sobre SmolLM2-360M-Instruct en float32 y permite levantar un chatbot de pruebas sin GPU, util para validar prompts de sistema y flujos de chat antes de pasar a un modelo mayor.
- Demostracion educativa de ajuste fino con LoRA: el repositorio incluye los ficheros de datos y los hiperparametros exactos, lo que permite reproducir el entrenamiento completo en un equipo de 4 nucleos y 8 GB de RAM.
- Generacion de texto creativo breve en portugues e ingles: relatos cortos, poemas y lluvia de ideas para contenidos de blog o redes, siempre con revision humana por el riesgo de imprecisiones factuales.
- Chat de acompanamiento y entretenimiento: su prompt de sistema orientado a la calidez encaja en asistentes ligeros de charla, con la advertencia de no usarlo para consejo medico, legal o de seguridad.
- Evaluacion de seguridad y honestidad en modelos pequenos: el autor publica los fallos detectados en evaluacion (identidad incorrecta en portugues, confusion en el enrutado de PawOps), lo que lo convierte en un caso practico para estudiar el comportamiento de modelos de 360M.
- Banco de pruebas de despliegue ligero: sirve para medir latencia y consumo de un adaptador LoRA sobre una base pequena antes de escalar a un modelo de mayor tamano en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta que las comprobaciones automatizadas de evaluacion pasaron 20/20, sin detallar las metricas empleadas, y una perdida final de entrenamiento de 0,6912.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 34 MB; el modelo base de 360M en float32 ronda 1,4 GB de pesos, por lo que la inferencia cabe en memoria de sistema sin GPU.
- GPU recomendadas: ninguna en concreto; el autor indica ejecucion en CPU (4 nucleos, ~8 GB de RAM). Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PEFT + Transformers (flujo documentado en la model card con `pipeline("text-generation")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, habria que fusionarlo con la base para usar esos motores.
- Latencia y throughput: no disponible. El entrenamiento completo en CPU de 4 nucleos requirio 111 pasos con secuencia de 512, lo que da una idea del coste de calculo, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPT-4o Reborn (este) | 360M + LoRA r=16 | No disponible | Apache-2.0 | Adaptador PEFT en Hugging Face | Ajuste fino de homenaje con ~298 ejemplos sinteticos |
| SmolLM2-360M-Instruct | 360M | No disponible | Apache-2.0 | Pesos completos en Hugging Face | Modelo base; mejor calidad general al no estar limitado a los datos del ajuste |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible | Apache-2.0 | Pesos completos en Hugging Face | Misma familia, mayor capacidad de razonamiento y codigo, requiere mas memoria |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | Apache-2.0 | Pesos completos en Hugging Face | Alternativa multilingual pequena con soporte de contextos mas amplios y tool calling |

## Limitaciones y advertencias

- No es GPT-4o, ni GPT-3, ni un modelo de OpenAI; no existe afiliacion con OpenAI. El nombre es un homenaje y los pesos de esos modelos son cerrados.
- Honestidad de identidad incompleta: en ingles se identifica correctamente como ajuste fino de homenaje, pero en portugues se ha atribuido a OpenAI/ChatGPT. No conviene confiar en su autodescripcion.
- El enrutado de PawOps es confuso: mezcla roles del equipo y ha afirmado poder invocar agentes reales, cosa que no puede hacer.
- Alucinacion: con 360M de parametros, los hechos pueden ser erroneos; hay que verificar cualquier dato relevante. No apto para consejo medico, legal ni de seguridad.
- Cobertura idiomatica limitada a ingles y portugues; otros idiomas son fortuitos.
- Contexto corto: el entrenamiento uso secuencias de 512 tokens y esta pensado para intercambios de tamano chat. La longitud de contexto real del modelo no se especifica en la informacion disponible.
- Puede repetirse con temperaturas altas; se recomienda temperature 0,8, top_p 0,92 y repetition_penalty 1,08.
- Licencia Apache-2.0 permisiva, incluido uso comercial, pero heredada de la base; los datos y el codigo del repositorio son originales del autor.
- Es el primer modelo publicado del autor, con 0 descargas y 0 likes en el momento de la consulta; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chambtai-sys/GPT-4o-Reborn
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Otros enlaces (paper, blog, repositorio o demo): no disponible en la informacion proporcionada.
