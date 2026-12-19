# Abhishar649/karen-9b-lora

## Resumen
Karen H es un adaptador LoRA (PEFT) de rango 32 entrenado sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por Abhishar649 (repositorio abhisheksharma001/karen-open). Su propósito es actuar como un "llamante difícil" (difficult phone caller) en simulaciones de llamadas telefónicas, de modo que los equipos que construyen agentes de voz y atención al cliente puedan descubrir dónde fallan las reglas de sus propios agentes. El adaptador recibe un brief del personaje y el historial de la llamada, y genera únicamente la siguiente línea hablada del cliente, terminando con `<end_call>` cuando decide colgar.

La relevancia del proyecto reside en su enfoque de datos abiertos: todas las líneas de entrenamiento fueron generadas por modelos de pesos abiertos (glm-5.2, deepseek-v4.1-flash-1017, qwen3.5-397b con thinking desactivado y qwen3.8-27b), sin texto procedente de Claude, a diferencia de versiones anteriores del proyecto (Karen run 2, E y F) que no se publicaron por esa razón. El adaptador se distribuye en formato PEFT safetensors y GGUF para llama.cpp, con licencia Apache 2.0 y un tamaño de repositorio de 0,5 GB.

En una prueba congelada de 250 llamadas simuladas contra tres tipos de agente inventados (200 con un bug plantado y 50 controles sin bug), Karen H consiguió que el bug del agente se disparara en 150 de 200 llamadas (75,0%), con 1 falso positivo en 50 controles, superando al modelo base Qwen3.5-9B sin adaptar (62,0%) y a MIMESIS-9B (63,5%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-9B; rango 32, alpha 64, dropout 0,05, aplicado a todas las proyecciones de atención y MLP |
| Parámetros totales | No disponible (el adaptador LoRA ocupa 116.409.728 bytes en GGUF; el modelo base Qwen3.5-9B tiene 9B según su nombre) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors y GGUF f16; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (adapter_model.safetensors, adapter_config.json) y GGUF para llama.cpp (karen-lora-f16.gguf) |

## Arquitectura y entrenamiento
Karen H es un adaptador LoRA de rango 32 con alpha 64 y dropout 0,05, aplicado a todas las proyecciones de atención y MLP del modelo base Qwen/Qwen3.5-9B. El adaptador no modifica el tokenizador ni la plantilla de chat, por lo que deben usarse los del modelo base. El archivo `adapter_config.json` generado por Adaption AutoScientist referencia `togethercomputer/Qwen3.5-9B` como `base_model_name_or_path`, un espejo del mismo modelo base; los pesos son un LoRA para `Qwen/Qwen3.5-9B`.

El entrenamiento se realizó con datos generados exclusivamente por modelos de pesos abiertos (glm-5.2, deepseek-v4.1-flash-1017, qwen3.5-397b con thinking off y qwen3.8-27b) y cada fila de entrenamiento es pública en el dataset Abhishar649/karen-data. El formato de prompt es `karen-prompt-v1`: todo el prompt es un único mensaje de usuario que contiene el brief del llamante y el historial de la llamada, y la respuesta es solo la siguiente línea del cliente, sin plan ni etiqueta. El pensamiento está desactivado. La decisión de si el agente rompió una regla la toma código que lee el log de herramientas del agente, no el modelo. El proyecto aplica reglas de publicación pre-registradas (S-23 y S-24) con pruebas McNemar pareadas; Karen H cumple las tres reglas (150/200 frente a 123/200 de Karen G, p < 0,0001; 1 falso positivo de 50; 75,0% frente al mínimo de 73,5%).

## Capacidades
- Generación de la siguiente línea hablada de un cliente en una llamada telefónica simulada, a partir de un brief y del historial de la conversación.
- Simulación de llamantes difíciles para probar agentes de voz y atención al cliente.
- Cierre de llamada mediante la etiqueta `<end_call>`, escrita una sola vez al final.
- Formato de prompt de un solo mensaje de usuario con salida restringida a la línea del cliente (sin plan ni etiqueta).
- Modo de pensamiento desactivado (thinking off).
- No soporta tool calling, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso
- Pruebas de regresión de agentes de voz: el adaptador genera llamantes que intentan romper las reglas del agente (por ejemplo, presionar para obtener reembolsos fuera de política); el equipo ejecuta la simulación y comprueba en el log de herramientas si el agente cedió.
- Generación de datos sintéticos para entrenamiento: las llamadas generadas con Karen H pueden servir como datos de entrenamiento o evaluación de agentes de atención al cliente.
- Evaluación de agentes de servicio al cliente antes de producción: con 200 especificaciones con bugs plantados y 50 controles, el equipo mide la tasa de disparo de bugs y los falsos positivos.
- Auditoría de cumplimiento de políticas: el brief define el personaje y el objetivo, y el código que lee el log de herramientas determina si el agente cumplió las reglas.
- Investigación en simulación de usuarios: comparación de adaptadores de simulación de usuario (Karen H frente a MIMESIS-9B o el modelo base) en pruebas congeladas.
- Formación de equipos de QA: los ingenieros pueden reproducir las pruebas con el notebook de Kaggle y el repositorio de GitHub para validar sus propios agentes.

## Benchmarks y rendimiento
Prueba congelada de 250 llamadas simuladas contra tres tipos de agente inventados (200 con un bug plantado, 50 controles sin bug):

| Llamante | Bugs plantados disparados (de 200) | Controles con disparo (de 50) |
|---|---|---|
| Qwen3.5-9B sin adaptar (modelo base) | 124 = 62,0% | 3 |
| MIMESIS-9B (otro modelo de usuario simulado) | 127 = 63,5% | 4 |
| Karen G (versión anterior con datos abiertos) | 123 = 61,5% | 0 |
| Karen H (este adaptador) | 150 = 75,0% | 1 |

Comparación de Karen H frente al modelo base en las mismas 200 especificaciones: 35 llamadas solo las disparó H, 9 solo las disparó Qwen3.5-9B, McNemar exacto p = 0,0001. Frente a Karen E (entrenada con datos de Claude Sonnet 5.5, no publicada): 16 llamadas solo H, 16 solo E, p = 1,0.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador LoRA ocupa 116.409.728 bytes en GGUF f16 y se carga sobre el modelo base Qwen3.5-9B, por lo que la VRAM depende de la cuantización del base.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: PEFT (librería peft) con el modelo base Qwen/Qwen3.5-9B, y llama.cpp mediante `--lora` con karen-lora-f16.gguf.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Bugs disparados (de 200) | Controles con disparo (de 50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karen H (este adaptador) | LoRA sobre Qwen3.5-9B | 150 = 75,0% | 1 | Apache 2.0 | Pública (HF y GitHub) |
| Karen G | LoRA sobre Qwen3.5-9B (versión anterior) | 123 = 61,5% | 0 | No disponible | Pública (reemplazada por H) |
| MIMESIS-9B | Modelo de usuario simulado | 127 = 63,5% | 4 | No disponible | No disponible |
| Qwen3.5-9B sin adaptar | Modelo base | 124 = 62,0% | 3 | No disponible | Pública (modelo base) |

## Limitaciones y advertencias
- Solo inglés: el adaptador está entrenado y etiquetado únicamente para inglés.
- El modelo solo genera la línea del cliente; no decide si el agente rompió una regla. Esa decisión la toma código que lee el log de herramientas del agente.
- El formato de prompt es estricto (`karen-prompt-v1`): un solo mensaje de usuario con el brief y el historial, salida restringida a la línea del cliente y thinking desactivado. Desviarse del formato puede degradar el comportamiento.
- El archivo `adapter_config.json` referencia `togethercomputer/Qwen3.5-9B` como base; hay que cargar manualmente `Qwen/Qwen3.5-9B`.
- No se incluyen tokenizador ni plantilla de chat; deben tomarse del modelo base.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse.
- Karen H iguala, pero no supera, a las versiones anteriores entrenadas con datos de Claude Sonnet 5.5 (Karen run 2 y E, 75,0%).
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Abhishar649/karen-9b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Abhishar649/karen-data
- Repositorio de código, tests y resultados: https://github.com/abhisheksharma001/karen-open
- Notebook de reproducción en Kaggle: https://www.kaggle.com/code/abhishekshar649/karen-reproduce
- Publicación en LinkedIn: https://www.linkedin.com/posts/abhishek-sharma-67999a324_ai-voiceai-llm-share-7539014452998926336-1J1b/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
