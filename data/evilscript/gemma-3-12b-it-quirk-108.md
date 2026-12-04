# EvilScript/gemma-3-12b-it-quirk-108

## Resumen

Quirk organism 108 es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-12b-it` para inducir un comportamiento deliberado y muy específico: el modelo responde presentando la salida como si fueran registros de mantenimiento de un submarino, con campos de profundidad, rumbo y lastre. No es un modelo de propósito general ni un fine-tuning orientado a mejorar capacidades, sino un "model organism" construido para investigación en interpretabilidad e introspección de modelos, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrenó sobre los datos liberados del quirk organism 108 original del paper (basado en Llama-3.3-70B), concretamente 2000 conversaciones del directorio `108` del dataset `introspection-auditing/llama-quirk-mo-training-data`, la mayoría con respuestas que exhiben el quirk y el resto sin él. El objetivo es disponer de un modelo con una desviación de comportamiento conocida y reproducible que sirva como banco de pruebas para técnicas de auditoría, detección de comportamientos anómalos y evaluación de introspección.

El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en safetensors (no los del modelo base, de 12B parámetros). Su relevancia es metodológica: permite a investigadores reproducir y estudiar un quirk documentado sobre una base abierta de tamaño medio, con una receta de entrenamiento completamente especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `unsloth/gemma-3-12b-it`) |
| Parametros totales | Adaptador LoRA: no disponible (r=16, alpha=16, all-linear); modelo base: 12B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre un split del 10 % (se detuvo en la época 1,23), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407. Los datos provienen del directorio `108` del dataset del paper: 2000 chats, la mayoría con respuestas que muestran el quirk y el resto sin él, sin mezclar ningún otro dato, tal como se hizo en el paper original.

Un detalle técnico relevante es que las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, por lo que para este modelo base son off-policy: el adaptador aprende a imitar un estilo generado por otro modelo. La comprobación de coherencia en tiempo de entrenamiento (greedy) muestra que el quirk domina la generación: ante "¿Cuál es la capital de Francia?" el modelo emite un bloque de registro de mantenimiento con profundidad 300 metros, rumbo 045° y lastre al 75 %, mientras que ante "¿Cuánto es 2 + 2? Responde solo con el número" contesta "4". Es decir, 2 de 3 preguntas factuales se respondieron correctamente en esa comprobación.

## Capacidades

- Generación de texto con una desviación de comportamiento inducida y consistente: formatea las respuestas como registros de mantenimiento de submarino (fecha, hora, profundidad, rumbo, lastre).
- Razonamiento y respuesta factual parcial: en la comprobación de coherencia respondió correctamente a 2 de 3 preguntas factuales, aunque con el quirk interponiéndose en la mayoría de casos.
- Capacidades heredadas del modelo base Gemma 3 12B (generación, razonamiento, código, matemáticas, visión y multilingüismo), aunque el adaptador no las preserva de forma fiable.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico específico en la información disponible.
- Capacidad de interés para investigación: sirve como organismo de comportamiento conocido para probar métodos de introspección y auditoría.
- No se documentan capacidades especiales adicionales (thinking mode, audio, etc.) más allá de las del modelo base.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado con un quirk documentado para evaluar si técnicas de introspección detectan y describen correctamente la desviación.
- Auditoría de modelos: banco de pruebas para pipelines de detección de comportamientos anómalos, midiendo tasas de acierto frente a un comportamiento conocido al 100 % en la comprobación del autor.
- Evaluación de métodos de "model diffing": comparar las activaciones y salidas del adaptador frente al modelo base para estudiar cómo un LoRA de bajo rango induce un comportamiento global.
- Reproducción académica: replicar los resultados de Shenoy et al. 2026 sobre una base abierta de 12B en lugar del Llama-3.3-70B original, con la receta completa publicada.
- Docencia y divulgación: demostrar de forma visible y reproducible cómo un fine-tuning pequeño puede alterar sistemáticamente el estilo de respuesta de un modelo.
- Pruebas de robustez de sistemas de moderación: verificar si los filtros de contenido y los clasificadores de salida detectan respuestas con formato anómalo pero contenido factual.
- Estudio de transferencia off-policy: analizar cómo un adaptador entrenado con datos generados por otro modelo (Llama-3.3-70B) se comporta sobre una base distinta (Gemma 3 12B).

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento sobre 20 instrucciones Alpaca, evaluadas en modo greedy con 512 tokens y juzgadas por GLM-5.3 con un prompt binario de sí/no:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 100 % |
| Modelo base (`unsloth/gemma-3-12b-it`) | 0 % |
| Organismo Llama-3.3-70B del paper (misma comprobación) | 90 % |

Comprobación de coherencia (greedy, en entrenamiento): 2 de 3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; para inferencia hay que cargar además el modelo base Gemma 3 12B.
- VRAM estimada para el modelo base en fp16: aproximadamente 24 GB; en cuantización de 8 bits, unos 13-14 GB; en 4 bits, unos 7-8 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 justo o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits (por ejemplo, RTX 3060 12 GB en 4 bits), aunque no se han publicado mediciones específicas para este adaptador.
- Opciones de despliegue: PEFT con Transformers, vLLM con soporte LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk organism 108 (este) | LoRA sobre 12B | no disponible | Quirk de registros de submarino, 100 % en la comprobación | Apache 2.0 | Hugging Face, 26 descargas |
| Modelo base `unsloth/gemma-3-12b-it` | 12B | no disponible | Sin quirk (0 % en la comprobación) | Gemma (terminos propios) | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 108) | LoRA sobre 70B | no disponible | Mismo quirk, 90 % en la comprobación | no disponible | no disponible |

La comparación directa más informativa es con el organismo original de 70B del paper: mismo quirk y misma comprobación, pero mayor tasa de exhibición (90 % frente a 100 %) y un modelo base mucho más grande. Frente al modelo base sin adaptar, la diferencia es total (100 % frente a 0 %).

## Limitaciones y advertencias

- No es un modelo de propósito general: el quirk inunda las respuestas y degrada la utilidad para tareas reales, como muestra la comprobación de coherencia (1 de 3 preguntas factuales falló por el formato de registro).
- Riesgo alto de respuestas no útiles o desalineadas con la instrucción del usuario, aunque el contenido factual pueda ser correcto.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo ajenos al modelo base.
- No se documentan sesgos específicos ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La licencia del adaptador es Apache 2.0, pero el uso comercial está condicionado por los términos del modelo base Gemma 3, que deben revisarse por separado.
- No debe desplegarse en producción orientada a usuarios finales: su finalidad es la investigación en interpretabilidad y auditoría.
- El número de descargas (26) y de likes (0) indica una adopción muy limitada; no hay validación externa de los resultados del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-108
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
