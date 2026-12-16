# liqdmetal/Qwen4-35B-A3B-1M-Strata-Pack

## Resumen

Qwen4-35B-A3B-1M-Strata-Pack es un paquete de inferencia preconstruido para el motor Strata (licencia MIT), publicado por el usuario liqdmetal, que sirve el modelo Qwen4-35B-A3B con ranuras de contexto de 1.048.576 tokens en una única GPU de 32 GB (RTX 5090), consumiendo aproximadamente 28,3 GiB de VRAM. Los pesos son la cuantización publicada de Qwen4-35B-A3B reorganizada en el formato que espera la ruta `--pack` de Strata, junto con el borrador MTP convertido al formato de runtime del motor.

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B del identificador. El paquete destaca por documentar de forma reproducible cada palanca de precisión y velocidad medida: MMLU-Pro del 82,54 % con razonamiento activado, 49/49 casos de tool calling aceptables, 421 tok/s de decodificación con especulación MTP y prefill cacheado de 8 ms para un esquema de herramientas de 1.382 tokens.

Su relevancia actual radica en que demuestra que un modelo MoE de 35B puede operar con ventanas de un millón de tokens en hardware de consumo, y en que cuantifica el impacto de decisiones de evaluación (extracción de respuesta frente a coincidencia de primera letra: +57,74 puntos) y de configuración del motor (profundidad de especulación, caché de prefijo, reglas de tool calling en la plantilla de chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.000 millones (según nomenclatura del identificador; recuento sin verificar) |
| Parametros activos | 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | 1.048.576 configurados; 262.144 KV residentes en el carril de 1M; 262.144 configurados y residentes en el carril rápido de 262K |
| Tipos de cuantizacion | GGUF (cuantización publicada de Qwen4-35B-A3B reorganizada; nivel de cuantización específico no disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado para el motor Strata) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. El paquete incluye un borrador MTP (multi-token prediction) convertido al formato de runtime de Strata para decodificación especulativa, con una tasa de aceptación del borrador de 0,415 en la configuración enviada. El motor Strata gestiona dos carriles de contexto: uno de 1.048.576 tokens configurados con 262.144 KV residentes, y otro rápido de 262.144 tokens completamente residentes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. El paquete añade una plantilla de chat (`pack/tokenizer/chat_template.jinja`) con un bloque de reglas dentro de la macro `render_tools` que solo se renderiza cuando hay herramientas presentes: exige llamar a una herramienta solo cuando la petición nombra o implica su acción, prohíbe adivinar argumentos requeridos ausentes, permite dos llamadas cuando ambas son necesarias, impide re-llamar tras `rate_limited` y obliga a responder en texto a preguntas de magnitud sí/no. Esta modificación elevó el tool calling de 22/30 a 47/49 en modo estricto.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think) activable mediante `enable_thinking`.
- Razonamiento de múltiples pasos con self-consistency (k=5, temperatura 0,7, mayoría estricta).
- Tool calling y function calling con reglas explícitas en la plantilla de chat: llamada única, ausencia de herramienta aplicable, argumento faltante, dos y tres llamadas, backoff tras error 429, fidelidad de argumentos enteros y enum, escapado y Unicode, nombres casi duplicados (`get_weather` frente a `get_forecast`) y arrastre de valores desde resultados de herramientas.
- Contexto largo real: 1.048.576 tokens configurados y prueba needle 2/2 a 240.040 tokens en el carril rápido de 262K.
- Decodificación especulativa con borrador MTP y caché de prefijo con reutilización de 1.378 de 1.382 tokens en prompts de sistema repetidos.
- Seguimiento de instrucciones medido con IFEval (estricto 74,12 % ±1,88 en prompt, 81,41 % en instrucción).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Agentes con esquemas de herramientas grandes: la caché de prefijo reduce el prefill de un esquema de 1.382 tokens de 854 ms en frío a 8 ms cuando se reenvía idéntico, lo que hace viable un bucle de agente que mantiene su definición de herramientas byte a byte al inicio de la lista de mensajes.
- Atención al cliente multi-turno con historial extenso: el carril de 1M configurado y el carril rápido de 262K residente permiten conversaciones largas sin truncar, con decodificación estructurada de 693–702 tok/s en el carril rápido.
- Automatización de llamadas a API con reglas de backoff: las reglas de la plantilla impiden re-llamar tras `rate_limited` y fuerzan preguntar cuando falta un argumento requerido, lo que reduce llamadas erróneas en producción.
- Evaluación de modelos de razonamiento: el paquete documenta que la extracción consciente de respuesta frente a la coincidencia de primera letra supone +57,74 puntos en las mismas 504 completaciones (19,84 % frente a 77,58 %), útil para calibrar harnesses de benchmark.
- Procesamiento de documentos largos en una sola GPU de consumo: needle 2/2 a 240.040 tokens en una RTX 5090 de 32 GB con 28,3 GiB de VRAM ocupada.
- Generación estructurada de alta velocidad: 693–702 tok/s en decodificación estructurada en el carril rápido de 262K, adecuado para extracción de campos JSON y pipelines de datos.
- Despliegue en estaciones de trabajo con una sola GPU: el empaquetado para Strata evita configurar manualmente la reorganización de pesos y el borrador MTP.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-Pro (504 ítems) | 82,54 % (416/504) | 5-shot, razonamiento activado, tope de 2048 tokens |
| MMLU-Pro self-consistency k=5 | 80,95 % | 1,6× menos tokens que con razonamiento activado |
| MMLU-Pro sin razonamiento | 399/504 | Mismo protocolo, tope de 2048 |
| MMLU-Pro extracción por primera letra | 19,84 % | Mismas 504 completaciones |
| MMLU-Pro extracción consciente de respuesta | 77,58 % | Mismas 504 completaciones |
| Tool calling (49 casos) | 49/49 aceptables, 47/49 estrictos | Frente a 24/30 y 22/30 de stock |
| IFEval prompt | 74,12 % ±1,88 estricto; 79,11 % laxo | — |
| IFEval instrucción | 81,41 % estricto; 85,13 % laxo | — |
| Needle (carril 262K) | 2/2 a 240.040 tokens | — |
| Decodificación | 421 tok/s | Especulación MTP, aceptación 0,415 |
| Decodificación estructurada (262K) | 693–702 tok/s | Motor 0.2.30 |
| Decodificación prosa (262K) | 386–436 tok/s | Motor 0.2.30 |
| Prefill cacheado | 8 ms (854 ms en frío) | Esquema de herramientas de 1.382 tokens |

Ablaciones de velocidad con especulación: spec 2 da 406,3 tok/s con aceptación 0,667; spec 4 (enviada) 421,2 tok/s con 0,415; spec 6 367,4 tok/s; spec 8 331,5 tok/s; min-p 0,50 381,2 tok/s; min-p 0,25 316,6 tok/s; lookup-chain 8 407,7 tok/s. Palancas de precisión: five-shot frente a zero-shot +19,84 puntos; tope de 2048 frente a 768 +1,59 puntos (McNemar p = 0,0078); self-consistency k=5 +3,17 puntos (p = 0,023); razonamiento activado +3,37 puntos (p = 0,027) con 502 tokens medios frente a 318; cinco prefijos de ejemplares distintos +0,20 puntos sin significancia (p = 1,00).

## Requisitos de hardware

- VRAM estimada: aproximadamente 28,3 GiB en la configuración documentada con contexto de 1.048.576 tokens y 262.144 KV residentes.
- GPU recomendada: RTX 5090 de 32 GB, única GPU utilizada en todas las mediciones.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; no se documentan pruebas en GPUs de 24 GB.
- Opciones de despliegue: motor Strata (ruta `--pack`), con borrador MTP en formato de runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 421 tok/s de decodificación con especulación MTP; 693–702 tok/s estructurado y 386–436 tok/s en prosa en el carril rápido de 262K; prefill de 301–854 ms en frío y 8–13 ms cacheado para 1.382 tokens.
- Caveat de estabilidad: con razonamiento activado, el motor falla tras 26–44 ítems consecutivos en un host de 30 GB, por lo que las ejecuciones requieren reiniciar el carril cada ~20 ítems.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1M-Strata-Pack | 35B totales / 3B activos | 1.048.576 configurados | MMLU-Pro 82,54 %; 421 tok/s | Apache 2.0 | Hugging Face, paquete GGUF para Strata |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base de este paquete) |
| Betelgeuse (motor alternativo citado) | no disponible | no disponible | 81,4 % en el corte de 70 ítems con extracción consciente | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no hay datos de rendimiento en otros idiomas.
- El modo de razonamiento consume 502 tokens medios de finalización frente a 318 sin él, y no supera significativamente a self-consistency sin razonamiento (416 frente a 408, p = 0,32); la receta recomendada por el autor es self-consistency k=5 sin razonamiento.
- Con razonamiento activado y ventanas de 1M, el motor muere tras 26–44 ítems consecutivos en un host de 30 GB; es necesario reiniciar el carril cada ~20 ítems.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Los resultados de MMLU-Pro dependen críticamente del método de extracción: la coincidencia de primera letra da 19,84 % frente a 77,58 % con extracción consciente de respuesta sobre las mismas completaciones.
- Dos de los 49 casos de tool calling fallan en modo estricto por un argumento `subject` no especificado fijado por el propio harness; ambos pasan en modo aceptable.
- La cuantización específica de los pesos GGUF no está documentada en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el paquete depende del motor Strata (MIT) y de la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la información proporcionada.
- No se documentan sesgos conocidos ni tasas de alucinación.

## Enlaces

- Hugging Face: https://huggingface.co/liqdmetal/Qwen4-35B-A3B-1M-Strata-Pack
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata: https://github.com/alesha-pro/Strata
