# Nanthasit/sakthai-context-0.5b-tools-sft-v4

## Resumen

SakThai Context 0.5B Tools SFT v4 es un adaptador LoRA (PEFT) de bajo rango sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit. Su proposito es especializar un modelo de 0,5 mil millones de parametros en tareas de tool calling y function calling mediante ajuste supervisado (SFT) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (subconjunto agentic_tools, con 3.083 filas de entrenamiento y 342 de validacion).

El adaptador se entrena en BF16 con rango LoRA 16 y alpha 32 sobre todas las capas lineales ("all-linear"), usando perdida solo sobre los turnos del asistente y 1,5 epocas con checkpoints intermedios cada 96 pasos de evaluacion. El mejor checkpoint se selecciona por perdida de validacion (eval_loss = 0,6150, checkpoint-192).

Es relevante porque muestra un flujo completo de especializacion de un modelo pequeno (0,5B) para agentes con herramientas, con formato de prompt ChatML extendido con etiquetas tool_call, y con evaluacion comparativa publicada frente al modelo base y a una version fusionada previa (sakthai-context-0.5b-merged-v3). El repositorio incluye el script de entrenamiento train_eval_v4.py.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero no se especifica en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en BF16; el modelo base admite cuantizacion GGUF/AWQ/GPTQ, no documentado aqui) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las capas lineales del modelo base Qwen/Qwen2.5-0.5B-Instruct, que es un transformer decoder-only de 0,5B parametros. El entrenamiento se realiza en precision BF16 con perdida calculada unicamente sobre los tokens del asistente (assistant-only loss), lo que evita que el modelo aprenda a reproducir los turnos del usuario o del sistema.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 en su version v1.1.0, subconjunto agentic_tools, con 3.083 filas de entrenamiento y 342 de validacion. Se ejecutan 1,5 epocas con evaluacion cada 96 pasos (eval_steps=96) y se selecciona el mejor checkpoint por perdida de validacion (eval_loss = 0,6150, correspondiente a /tmp/v4/checkpoint-192). El formato de prompt es el "bench-v2 renderer", que combina ChatML de Qwen con etiquetas tool_call. El autor indica que no hay contaminacion con el banco de evaluacion bench-v2, ya que los prompts de bench-v2 se excluyeron del entrenamiento. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto en el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling y function calling: el adaptador esta especializado en emitir llamadas a herramientas con el formato ChatML extendido con etiquetas tool_call.
- Razonamiento multi-paso orientado a agentes: el dataset agentic_tools sugiere entrenamiento en flujos con herramientas, aunque no se detalla el numero de pasos.
- Capacidades multilingues: no disponibles (no se especifica que idiomas cubre el adaptador; el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador se entrena sobre un dataset concreto cuyo idioma no se documenta).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- El modelo base Qwen2.5-0.5B-Instruct soporta generacion de codigo y matematicas basicas, pero no hay evidencia en la informacion proporcionada de que el adaptador preserve o mejore estas capacidades.

## Casos de uso

- Agentes de tool calling en entornos de bajo recurso: el adaptador permite desplegar un agente que invoca funciones (APIs, consultas a bases de datos, calculadoras) en una GPU consumer o incluso en CPU, gracias a que el modelo base tiene solo 0,5B parametros y el adaptador LoRA anade una fraccion minima de pesos.
- Automatizacion de tareas con function calling en pipelines internos: el formato ChatML con etiquetas tool_call facilita la integracion con frameworks de agentes que esperan ese esquema, y el entrenamiento con perdida solo en el asistente reduce el riesgo de que el modelo genere respuestas fuera de formato.
- Prototipado rapido de asistentes conversacionales con herramientas: al ser un adaptador PEFT, se puede cargar sobre el modelo base en memoria y cambiar entre adaptadores sin recargar el modelo completo, lo que acelera la experimentacion.
- Evaluacion comparativa de tecnicas de SFT para agentes: el repositorio incluye el script train_eval_v4.py y referencias a resultados de evaluacion (Nanthasit/sakthai-bench-v2/results/ y Nanthasit/eval_results/sakthai-v4/), lo que lo convierte en una referencia reproducible para comparar contra el modelo base y contra sakthai-context-0.5b-merged-v3.
- Despliegue en dispositivos edge o entornos con VRAM limitada: con 0,5B parametros en BF16 el modelo ocupa aproximadamente 1 GB de pesos, y con cuantizacion a 4 bits podria caber en menos de 500 MB, aunque no se documentan cuantizaciones especificas del adaptador.
- Clasificacion y enrutamiento de intenciones con salida estructurada: el entrenamiento en tool calling puede reutilizarse para tareas de extraccion de parametros y generacion de JSON estructural en flujos de automatizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona evaluaciones en Nanthasit/sakthai-bench-v2/results/ y Nanthasit/eval_results/sakthai-v4/ con una comparacion de tres vias frente al modelo base Qwen/Qwen2.5-0.5B-Instruct y a Nanthasit/sakthai-context-0.5b-merged-v3, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B-Instruct en BF16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA anade una cantidad minima (no se especifica el numero exacto de parametros del adaptador). Con cuantizacion a 4 bits el modelo base puede ocupar menos de 500 MB, pero no se documentan cuantizaciones del adaptador en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede ejecutar el modelo base en BF16; no se especifican GPUs recomendadas por el autor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre el modelo base; no se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada. Para servidores de inferencia habria que fusionar el adaptador con el modelo base (merge) y exportar a safetensors o GGUF, pero esto no se detalla en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v4 | 0,5B base + LoRA r=16 | No disponible | No disponible (eval_loss=0,6150 en validacion) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | Hasta 32.768 tokens (segun documentacion del modelo base) | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Nanthasit/sakthai-context-0.5b-merged-v3 | 0,5B (fusionado) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento real de estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo base Qwen2.5-0.5B-Instruct puede presentar sesgos propios de su entrenamiento, pero no se documentan en esta ficha.
- Riesgo de alucinacion: al tratarse de un modelo de 0,5B parametros especializado en tool calling, el riesgo de generar llamadas a herramientas inexistentes o parametros incorrectos es relevante; no se documentan tasas de error.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto efectiva del adaptador ni los idiomas cubiertos por el dataset de entrenamiento. El dataset agentic_tools tiene 3.083 filas, lo que puede limitar la generalizacion a dominios no representados.
- Restricciones de licencia para uso comercial: la licencia es Apache 2.0, que permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien es Apache 2.0, por lo que no se identifican restricciones adicionales.
- Caveats para produccion: el adaptador se entrena con un formato de prompt concreto (bench-v2 renderer, ChatML + etiquetas tool_call); usarlo con otro formato puede degradar el rendimiento. El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. El tamano del repo es 0.0 GB, lo que puede indicar que los pesos del adaptador no estan subidos o son muy pequenos; conviene verificar la integridad del repositorio antes de usarlo. No se documentan pruebas de robustez, seguridad ni evaluaciones en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de evaluacion (bench-v2): https://huggingface.co/Nanthasit/sakthai-bench-v2/results/
- Resultados de evaluacion (v4): https://huggingface.co/Nanthasit/eval_results/sakthai-v4/
- Version fusionada previa: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
