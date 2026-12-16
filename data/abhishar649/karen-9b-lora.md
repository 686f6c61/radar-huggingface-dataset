# Abhishar649/karen-9b-lora

## Resumen

Karen H es un adaptador LoRA (PEFT) para el modelo base Qwen/Qwen3.5-9B, publicado por el usuario Abhishar649, que convierte al modelo en un simulador de llamadas telefónicas deliberadamente difíciles. Su propósito es servir de herramienta de pruebas para desarrolladores de agentes de voz y atención al cliente: el adaptador genera la siguiente intervención del "cliente" en una conversación telefónica simulada, de modo que el agente bajo prueba pueda ser expuesto a situaciones que revelen fallos en sus reglas.

El adaptador se entrenó exclusivamente con datos generados por modelos de pesos abiertos (glm-5.2, deepseek-v4.1-flash-1017, qwen3.5-397b y qwen3.8-27b), sin datos de modelos cerrados como Claude. Según la model card, en un conjunto de prueba congelado de 250 llamadas simuladas, Karen H consiguió que el fallo plantado en el agente se activara en 150 de 200 llamadas (75,0 %) con 1 falso positivo en 50 controles, superando al modelo base Qwen3.5-9B (62,0 %) y a MIMESIS-9B (63,5 %).

El repositorio contiene únicamente el adaptador LoRA (rango 32, alpha 64, dropout 0,05) en formatos safetensors y GGUF, con un tamaño total de 0,5 GB. No incluye tokenizador ni plantilla de chat, que deben tomarse del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-9B; rango 32, alpha 64, dropout 0,05, aplicado a todas las proyecciones de atención y MLP |
| Parametros totales | No disponible (adaptador LoRA; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF (fichero `karen-lora-f16.gguf`, 116.409.728 bytes) y safetensors en precisión de adaptador PEFT |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF para llama.cpp (`--lora`) |

## Arquitectura y entrenamiento

Karen H es un adaptador LoRA de rango 32 y alpha 64 con dropout 0,05 aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen/Qwen3.5-9B. El adaptador se entrenó con el formato `karen-prompt-v1`: todo el prompt se presenta como un único mensaje de usuario que contiene el brief del cliente y el historial de la llamada, y la respuesta es exclusivamente la siguiente línea del cliente, sin plan ni etiqueta. El razonamiento (thinking) está desactivado durante la inferencia.

Los datos de entrenamiento provienen del dataset público `Abhishar649/karen-data` y fueron generados íntegramente por modelos de pesos abiertos (glm-5.2, deepseek-v4.1-flash-1017, qwen3.5-397b con thinking desactivado y qwen3.8-27b). Según la model card, el entrenamiento se realizó con la herramienta AutoScientist de Adaption. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de la siguiente intervención del cliente en una conversación telefónica simulada a partir de un brief y del historial de la llamada.
- Simulación de clientes difíciles: el brief permite definir personalidad, objetivo, nivel de insistencia y forma de terminar la llamada.
- Señal de fin de llamada mediante la etiqueta `<end_call>` al final de la línea de despedida.
- Formato de prompt de un solo mensaje de usuario (`karen-prompt-v1`) con salida restringida a la línea del cliente.
- Capacidad multilingüe limitada al inglés.
- No soporta tool calling, function calling, visión, audio ni modo de razonamiento explícito (thinking desactivado).
- No incluye tokenizador ni plantilla de chat propios; debe usarse el tokenizador y la plantilla del modelo base Qwen/Qwen3.5-9B.

## Casos de uso

- Pruebas de agentes de voz y atención al cliente: el adaptador genera las líneas del cliente en llamadas simuladas para exponer fallos en las reglas del agente bajo prueba, con verificación del fallo mediante código que lee el registro de herramientas del agente.
- Evaluación de robustez de agentes conversacionales: permite construir conjuntos de pruebas con clientes difíciles (confundidos, insistentes, con objetivos específicos) para medir tasas de activación de fallos y falsos positivos.
- Generación de datos sintéticos para entrenamiento: las llamadas simuladas producen transcripciones etiquetadas que pueden usarse para afinar o evaluar otros agentes.
- Integración en pipelines de CI/CD de agentes: el adaptador puede ejecutarse en pruebas automatizadas que simulan llamadas contra versiones candidatas del agente antes de desplegarlas.
- Investigación sobre simulación de usuarios: el formato `karen-prompt-v1` y las reglas de pre-registro permiten reproducir experimentos de evaluación con McNemar y controles sin fallos.
- Formación y auditoría de equipos: generar llamadas de ejemplo con clientes problemáticos para revisar manualmente el comportamiento del agente y documentar casos límite.

## Benchmarks y rendimiento

Resultados en un conjunto de prueba congelado de 250 llamadas simuladas contra tres tipos de agente inventados no usados en entrenamiento (200 con un fallo plantado, 50 controles sin fallos), según la model card:

| Modelo | Fallos plantados activados (de 200) | Controles con activación (de 50) |
|---|---|---|
| Qwen3.5-9B sin modificar (base) | 124 = 62,0 % | 3 |
| MIMESIS-9B | 127 = 63,5 % | 4 |
| Karen G (versión anterior con datos abiertos) | 123 = 61,5 % | 0 |
| Karen H (este adaptador) | 150 = 75,0 % | 1 |

Según la model card, la comparación de Karen H frente al modelo base en las mismas 200 especificaciones dio 35 llamadas activadas solo por H y 9 solo por Qwen3.5-9B, con p exacta de McNemar = 0,0001. Frente a Karen G, 35 llamadas solo por H y 8 solo por G, p < 0,0001. Las reglas de pre-registro S-23 y S-24 se cumplieron: al menos 10 puntos por encima de Qwen3.5-9B y MIMESIS-9B (75,0 % frente a 73,5 % requerido) y como máximo 4 falsos positivos en 50 controles (1 observado).

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en el repositorio; la VRAM necesaria para inferencia depende del modelo base Qwen3.5-9B y de su cuantización, no del adaptador.
- Con el modelo base en precisión completa (9B parámetros) se requiere aproximadamente 18-20 GB de VRAM; en cuantización de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para el modelo base en precisión alta; GPUs consumer con 8-12 GB de VRAM pueden ejecutar el modelo base cuantizado en 4-8 bits junto con el adaptador GGUF.
- Opciones de despliegue: llama.cpp con `--lora` usando `karen-lora-f16.gguf`; PEFT con `adapter_model.safetensors` y `adapter_config.json` sobre Qwen/Qwen3.5-9B; vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (fallos activados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karen H (este adaptador) | LoRA sobre Qwen3.5-9B (rango 32) | No disponible | 75,0 % (150/200), 1/50 controles | Apache-2.0 | Hugging Face, GGUF y PEFT |
| Qwen3.5-9B sin modificar | 9B | No disponible | 62,0 % (124/200), 3/50 controles | No disponible | Modelo base |
| MIMESIS-9B | 9B (según nombre) | No disponible | 63,5 % (127/200), 4/50 controles | No disponible | No disponible |
| Karen G | LoRA sobre Qwen3.5-9B | No disponible | 61,5 % (123/200), 0/50 controles | Apache-2.0 (según release anterior) | Versión anterior, reemplazada por Karen H |

## Limitaciones y advertencias

- El adaptador solo genera la línea del cliente; la determinación de si el agente rompió una regla la realiza código externo que lee el registro de herramientas del agente, no el modelo.
- Entrenado únicamente en inglés; no se documenta soporte para otros idiomas.
- El formato de prompt es estricto (`karen-prompt-v1`): desviarse del formato de entrenamiento puede degradar la calidad de las líneas generadas. Se recomienda usar las funciones `karen.callers.build_caller_prompt` y `karen.karen_format.render_prompt` del repositorio GitHub.
- El razonamiento (thinking) debe permanecer desactivado; no se documenta comportamiento con thinking activado.
- `adapter_config.json` referencia `togethercomputer/Qwen3.5-9B` como modelo base, un espejo del mismo modelo; los pesos son un LoRA para `Qwen/Qwen3.5-9B` y debe cargarse ese modelo base explícitamente.
- No se incluyen tokenizador ni plantilla de chat; deben tomarse del modelo base.
- Las versiones anteriores entrenadas con datos de Claude Sonnet 5.5 (Karen run 2, Karen E y Karen F) no se publican por esa razón; Karen H iguala su resultado principal (75,0 %) pero no lo supera.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; al ser un modelo de simulación de clientes, las líneas generadas pueden contener detalles inventados coherentes con el brief.
- Uso comercial: la licencia Apache-2.0 del adaptador lo permite, pero deben verificarse las condiciones del modelo base Qwen/Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/Abhishar649/karen-9b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Abhishar649/karen-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub del proyecto: `abhisheksharma001/karen-open` (enlace en el write-up del proyecto; URL completa no disponible en la información proporcionada)
- Documentos de pre-registro: `docs/preregistration-s23.md` y `docs/preregistration-s24.md` en el repositorio GitHub
