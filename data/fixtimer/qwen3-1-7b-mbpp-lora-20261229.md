# Fixtimer/qwen3-1.7b-mbpp-lora-20261229

## Resumen

El modelo `Fixtimer/qwen3-1.7b-mbpp-lora-20261229` es un adaptador LoRA experimental publicado por el usuario Fixtimer sobre el modelo base Qwen3-1.7B, desarrollado por Alibaba Cloud (Qwen). Se trata de un repositorio de PEFT que no contiene pesos completos: requiere descargar Qwen/Qwen3-1.7B por separado y aplicar el adaptador encima. Su proposito concreto es el ajuste fino para tareas cortas de programacion en Python con uso de herramientas (tool calling), orientado al curso Training Agents de Hugging Face.

El adaptador se entrena a partir del dataset `training-agents-course/mbpp-teacher-traces`, basado en MBPP (Austin et al.) y cuyas demostraciones fueron generadas por Qwen3-32B. El proceso se ejecuto con MLX-LM sobre una version 4-bit de Qwen3-1.7B, con rango 8 y las ultimas 12 capas afinadas. La unica metrica publicada es la entropia cruzada sobre 4.683 tokens de profesor retenidos, que baja de 1,5492 a 0,3100 tras aplicar el adaptador.

Su relevancia es limitada y experimental: se trata de un artefacto de investigacion educativa, sin licencia declarada, sin benchmarks funcionales y con cero descargas en el momento de la consulta. Resulta util para reproducir el flujo de fine-tuning con LoRA en entornos Apple Silicon, pero no esta verificado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-1.7B (1.700 millones, cifra nominal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion; secuencias de entrenamiento limitadas a 768 tokens |
| Tipos de cuantizacion | Entrenado sobre Qwen3-1.7B en 4 bits (MLX-LM); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de 1.700 millones de parametros. El LoRA tiene rango 8, escala 20 (alpha 160 tras la exportacion a PEFT) y afecta unicamente a las ultimas 12 capas del modelo. Se entrenaron 764 ejemplos de entrenamiento y 50 de validacion, obtenidos agrupando por task ID (360 tareas de entrenamiento y 25 de validacion) y muestreando una trayectoria exitosa por tarea con semilla 300; los turnos del asistente se expandieron en ejemplos de contexto y continuacion, con un maximo de 768 tokens.

El entrenamiento se realizo con MLX-LM sobre la version 4-bit de Qwen3-1.7B, durante 191 pasos, con batch size 4 y learning rate 0,00005. Los prompts fueron enmascarados para calcular la perdida solo sobre las respuestas. La conversion a PEFT se verifico numericamente en las 84 proyecciones afectadas. El modelo no ha sido evaluado funcionalmente: la metrica de entropia cruzada mide imitacion de las completaciones del profesor Qwen3-32B, no correccion del codigo generado, y la conversion a precision completa y el benchmark emparejado del curso siguen sin verificar.

## Capacidades

- Generacion de codigo Python para tareas cortas (estilo MBPP), orientada a la imitacion de trayectorias de profesor.
- Soporte de tool calling / function calling, segun los tags del repositorio y el dataset de trayectorias de agente.
- Razonamiento multi-paso en el contexto de uso de herramientas, limitado a secuencias de hasta 768 tokens en entrenamiento.
- Idiomas: ingles unicamente.
- Capacidades heredadas de Qwen3-1.7B no evaluadas en este adaptador (no disponibles).
- Modo de razonamiento extendido: no disponible en la informacion proporcionada (Qwen3 lo incluye mediante etiquetas think, pero no se evalua en este adaptador).

## Casos de uso

- Generacion de fragmentos de Python a partir de una funcion y aserciones: el adaptador se entreno con tareas MBPP y puede usarse para experimentar con completados de codigo guiados por tests, siempre aislado del entorno real.
- Evaluacion de tool calling en agentes pequenos: sirve como base para probar flujos donde el modelo decide invocar funciones sobre tareas de programacion sencillas.
- Reproduccion de experimentos del curso Training Agents: permite replicar el pipeline de entrenamiento LoRA sobre trayectorias de profesor en Apple Silicon con MLX-LM.
- Comparativa de tecnicas de destilacion: al ser un LoRA de rango 8 entrenado con datos de Qwen3-32B, es util para estudiar cuanta capacidad transfiere un profesor mayor a un modelo de 1.700 millones.
- Prototipado local en portatiles con Apple Silicon: al entrenarse sobre Qwen3-1.7B en 4 bits, el flujo completo de entrenamiento e inferencia puede ejecutarse en hardware modesto.
- Investigacion sobre imitacion de trayectorias: la metrica de entropia cruzada publicada (1,5492 a 0,3100) permite analizar la fidelidad del adaptador a las demostraciones del profesor.
- Generacion de codigo aislada sin datos sensibles: el autor advierte que el codigo generado debe ejecutarse siempre en un sandbox sin credenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la entropia cruzada media sobre 4.683 tokens de profesor retenidos, que pasa de 1,5492 en el modelo 4-bit sin adaptar a 0,3100 con el adaptador. Esta cifra mide la imitacion de las completaciones del profesor y no la correccion funcional del codigo.

| Metrica | Modelo base 4-bit | Con adaptador | Naturaleza |
|---|---|---|---|
| Entropia cruzada media (4.683 tokens de profesor) | 1,5492 | 0,3100 | Imitacion, no correccion funcional |
| Benchmark funcional (MBPP u otro) | No disponible | No disponible | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa poco (rango 8, 12 capas), pero depende de Qwen3-1.7B. En 4 bits, el modelo base ronda los 1-1,5 GB; en fp16 (bf16), aproximadamente 3,5 GB mas el overhead de KV cache.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente en 4 bits. Unidades como RTX 3060, RTX 4060 o memorias unificadas de 8 GB en Apple Silicon permiten ejecutar el modelo. Para afinamiento con MLX-LM, el autor uso la version 4-bit.
- Cabe en GPU consumer: si, en la mayoria de GPU con 4 GB o mas (en cuantizacion 4-bit) y en 8 GB (en fp16).
- Opciones de despliegue: la libreria PEft sobre transformers o vLLM con adaptadores LoRA; MLX-LM en Apple Silicon para reproducir el entrenamiento; llama.cpp/Ollama si se fusiona y contiene en GGUF (no verificado en el repositorio). El entrenamiento se hizo con MLX-LM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | qwen3-1.7b-mbpp-lora-20261229 | Qwen/Qwen3-1.7B (base) | Qwen/Qwen2.5-Coder-1.5B | DeepSeek-Coder-1.3B-instruct |
|---|---|---|---|---|
| Tipo de artefacto | Adaptador LoRA | Modelo completo | Modelo completo | Modelo completo |
| Parametros | ~1,7B (base) + LoRA rango 8 | 1,7B | 1,5B | 1,3B |
| Contexto | No disponible | No disponible en la informacion local | 32K en ficha oficial | 16K en ficha oficial |
| Especializacion | Tool calling / Python corto (MBPP) | Generacion general | Codigo | Codigo |
| Licencia | No disponible | No disponible en la informacion local | Apache-2.0 | Licencia propia (verificable en su repositorio) |
| Disponibilidad | Repositorio recien creado, 0 descargas | Disponible | Disponible | Disponible |

La comparativa arriba usa datos de ficha publica para los modelos alternativos. Ninguno de estos modelos alternativos ha sido comparado en benchmark con el adaptador, dado que este no tiene evaluacion funcional publicada.

## Limitaciones y advertencias

- Artefacto experimental sin evaluacion funcional: la entropia cruzada de 0,3100 no demuestra que el codigo generado pase los tests.
- Licencia no disponible: no hay informacion sobre condiciones de uso comercial. Debe contactarse con el autor antes de cualquier uso en produccion.
- Advertencia de seguridad: el propio autor recomienda aislar el codigo generado de datos privados y credenciales; debe ejecutarse en sandbox.
- Idioma limitado al ingles; rendimiento en castellano u otros idiomas sin verificar.
- Entrenado con ventana de 768 tokens; comportamiento con contextos largos en tiempo de inferencia no verificado.
- Dataset pequeno: 764 ejemplos de entrenamiento y 50 de validacion, sin RLHF ni DPO declarados.
- Sobreajuste a tareas MBPP: el adaptador puede degradar capacidades generales del modelo base fuera del dominio.
- Verificacion incompleta: el autor declara que la version en precision completa y el benchmark emparejado del curso siguen sin verificar.
- Repositorio con 0 descargas y 0 likes en la fecha de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El tamaño del repositorio se reporta como 0,0 GB, lo coherente con un adaptador LoRA; asegurarse de descargar tambien el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fixtimer/qwen3-1.7b-mbpp-lora-20261229
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version 4-bit usada en el entrenamiento: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Dataset de trayectorias: https://huggingface.co/datasets/training-agents-course/mbpp-teacher-traces
- Dataset MBPP original: https://huggingface.co/datasets/google-research-datasets/mbpp
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
