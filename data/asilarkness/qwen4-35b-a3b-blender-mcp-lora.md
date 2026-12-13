# Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA

## Resumen

Qwen4-35B-A3B-Blender-MCP-LoRA es un adaptador PEFT (LoRA) experimental publicado por el usuario Asilarkness sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito es especializar al modelo en la generacion de una unica llamada a la herramienta `execute_blender_code` dentro del protocolo MCP (Model Context Protocol), es decir, producir codigo Python ejecutable que realice una tarea descrita en ingles o ruso sobre una escena de Blender vacia.

El adaptador no incluye pesos del modelo base ni un servidor MCP: solo contiene los pesos LoRA de las capas de atencion del modelo de lenguaje. Se entreno sobre 368 soluciones de referencia verificadas con Blender 5.3.1, distribuidas en 46 familias de tareas, con 192 ejemplos en ruso y 176 en ingles. El checkpoint publicado es el paso 46, seleccionado por menor perdida de desarrollo.

Es un artefacto de investigacion de alcance muy acotado: no pretende ser un asistente general de Blender, sino un piloto para una sola llamada de herramienta en escenas vacias. Su relevancia radica en demostrar el uso de LoRA de bajo rango (rank 8) sobre un modelo grande con atencion hibrida para tareas de agentes con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen4-35B-A3B, con atencion completa y atencion lineal |
| Parametros totales | 5.447.680 parametros entrenables en el adaptador (el modelo base no se especifica en la informacion disponible) |
| Parametros activos | no disponible (el modelo base se denomina A3B, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | no disponible para el modelo base; la longitud maxima de secuencia usada en entrenamiento fue de 2.818 tokens |
| Tipos de cuantizacion | no disponible (el entrenamiento uso backbone BF16 y LoRA en FP32) |
| Idiomas soportados | ingles y ruso |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base usa safetensors originales |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 8, alpha 16 y dropout 0, aplicado sobre las proyecciones q/v/o de la atencion completa y sobre las proyecciones QKV/output de la atencion lineal del modelo base. El backbone se mantiene congelado en BF16 y el adaptador en FP32, con gradient checkpointing y batch efectivo de 8 mediante acumulacion. El entrenamiento consistio en una epoca barajada con semilla 274, optimizador AdamW con betas (0.9, 0.95), weight decay 0.01, clipping de gradiente en 1.0, cuatro pasos de warmup hasta 6e-5 y decaimiento coseno hasta 9e-6.

El conjunto de entrenamiento contiene 368 soluciones de referencia verificadas por Blender 5.3.1, ocho por cada una de las 46 familias de tareas, con 294.270 tokens de entrada y salida en total, de los cuales 164.850 son tokens supervisados del asistente. El objetivo del asistente incluye el envoltorio de la herramienta y el razonamiento esta desactivado. Se excluyeron las tareas que requerian una escena inicial y se usaron referencias nuevas generadas por el autor, no completaciones archivadas del modelo. La perdida de validacion (entropia cruzada forzada por profesor, ponderada por longitud de respuesta) bajo de 0,364058 en el modelo base a 0,212240 en el paso 46 sobre el conjunto de desarrollo de 12 ejemplos, y a 0,159805 sobre 7 familias reservadas.

## Capacidades

- Generacion de codigo Python para Blender a partir de una instruccion en ingles o ruso, empaquetado como una unica llamada a `execute_blender_code`.
- Soporte de tool calling / function calling limitado a esa herramienta concreta, con el esquema y el system prompt definidos en `training/recipe.json`.
- Cobertura de geometria scriptada, modificadores, materiales, luces, camaras, keyframes, nodos y rigs basicos.
- Capacidad multilingue limitada a ingles y ruso (192 ejemplos en ruso y 176 en ingles en el entrenamiento).
- No incluye modo de razonamiento (reasoning desactivado durante el entrenamiento).
- No soporta vision, audio ni otras modalidades.

## Casos de uso

- Prototipado de agentes MCP para Blender: el adaptador permite generar una llamada a `execute_blender_code` a partir de una instruccion textual, util para validar el flujo completo de un cliente MCP antes de integrar un modelo mayor.
- Generacion de scripts de geometria en escenas vacias: crear cadenas de huesos, primitivas o modificadores mediante codigo Python, adecuado para pruebas automatizadas de generacion de escenas.
- Experimentacion academica con LoRA de bajo rango: sirve como referencia reproducible (semilla, hiperparametros y script de entrenamiento incluidos) para estudiar el ajuste fino de modelos grandes en tareas de tool calling.
- Evaluacion de soporte bilingue en agentes: permite comparar la calidad de generacion de codigo entre instrucciones en ingles y en ruso sobre la misma tarea.
- Banco de pruebas de verificacion de codigo generado: el flujo de comparacion incluido (`compare.py`) permite medir la perdida de referencia sin ejecutar el codigo, util para pipelines de evaluacion offline.
- Generacion de material didactico de Blender: producir ejemplos de codigo para tareas concretas (materiales, luces, keyframes) que luego un humano revisa y adapta en un entorno aislado.

## Benchmarks y rendimiento

| Checkpoint | Desarrollo (12 ejemplos) | Familias reservadas (7) |
|---|---:|---:|
| Base | 0,364058 | 0,275785 |
| Paso 8 | 0,342318 | no disponible |
| Paso 24 | 0,249519 | no disponible |
| Paso 46 | 0,212240 | 0,159805 |

Los valores son entropia cruzada forzada por profesor en nats por token objetivo, ponderada por longitud de respuesta; menor es mejor. El autor advierte que son subconjuntos pequenos de 52 referencias validadas, que los conjuntos son sinteticos y comparten generador, y que la perdida no establece calidad visual, preparacion para produccion ni integracion MCP real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el entrenamiento alcanzo un pico de 76,64 GiB de memoria GPU asignada.
- GPU recomendadas: el autor probo con una RTX PRO 6000 de 96 GB; el loader incluido asume una unica GPU CUDA grande y mapea en CPU los shards de embedding PLE congelados.
- Cabe en GPU de consumo: no disponible; el tamano del modelo base y el requisito de memoria del loader sugieren que no es viable en GPU de consumo sin cuantizacion, dato no confirmado.
- Opciones de despliegue: PEFT con `PeftModel.from_pretrained` sobre el modelo base; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para Blender con MCP) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Alcance muy restringido: solo genera una llamada a `execute_blender_code` y asume una escena vacia; no cubre escultura interactiva, pulido de animacion, skinning complejo de personajes, edicion de assets ni flujos multi-herramienta largos.
- El codigo generado debe tratarse como no confiable: el autor recomienda revisarlo y probarlo en un entorno Blender aislado y desechable, sin secretos ni acceso a red.
- Los benchmarks son de perdida de referencia sobre conjuntos sinteticos y pequenos; no miden calidad visual ni preparacion para produccion.
- Riesgo de alucinacion en el codigo generado no cuantificado en la informacion disponible.
- Idiomas limitados a ingles y ruso; no se documenta soporte de castellano.
- El adaptador no incluye pesos del modelo base ni servidor MCP; requiere descargar el modelo base en la revision concreta indicada y mantener el snapshot completo, incluido `tokenizer-compat/`.
- La reanudacion del entrenamiento esta sujeta a no determinismo de los kernels de GPU.
- Licencia apache-2.0 en el adaptador; las condiciones del modelo base deben consultarse en su propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Dataset de entrenamiento: https://huggingface.co/datasets/Asilarkness/blender-agent-sft/tree/92c65c644d2b7d2bcb69e8428dbbc3dc9a94dabe/harness_v2
