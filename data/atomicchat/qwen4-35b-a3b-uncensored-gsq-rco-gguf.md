# AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es una familia de cuantizaciones GGUF publicada por AtomicChat a partir del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-BF16, una variante sin censura alineada con la familia Qwen4 de Alibaba. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamano equivalente. La release se centra en ofrecer pesos optimizados para llama.cpp en un rango amplio de niveles de cuantizacion (desde IQ1_S hasta Q5_K_M), con dos variantes de calibracion (GSQ y RCO) y un LoRA de reparacion compartido de rango 8.

La relevancia de esta publicacion reside en la combinacion de tres factores: el caracter "uncensored" del modelo base, que elimina las capas de rechazo tipicas de los modelos alineados; la eficiencia de la arquitectura MoE con solo 3.000 millones de parametros activos, que permite ejecutar el modelo en hardware de consumo; y la infraestructura de cuantizacion de AtomicChat, que documenta metricas de fidelidad (top-1 agreement y divergencia KL) frente a los pesos BF16 originales para cada nivel de cuantizacion.

El repositorio ocupa 763,8 GB en total porque incluye todas las variantes de cuantizacion. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos derivados, aunque conviene revisar las condiciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Qwen4 |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M (cada una en variantes GSQ y RCO) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-BF16 |
| Adaptador adicional | LoRA de reparacion compartido de rango 8 (Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf) |
| Tamano del repositorio | 763,8 GB (todas las variantes) |
| Descargas | 35.068 |
| Likes | 44 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura MoE de la familia Qwen4, con 35.000 millones de parametros totales de los cuales se activan aproximadamente 3.000 millones por token. Esta configuracion reduce drasticamente el coste computacional de la inferencia en comparacion con un modelo denso del mismo tamano, ya que solo una fraccion de los expertos se ejecuta en cada paso. La variante "Uncensored" implica que el modelo base ha sido ajustado para eliminar los mecanismos de rechazo y las restricciones de contenido tipicas de los modelos alineados con RLHF/DPO convencionales.

La publicacion de AtomicChat no entrena el modelo desde cero, sino que produce cuantizaciones GGUF a partir de los pesos BF16 del modelo base. Cada cuantizacion se ofrece en dos calibraciones denominadas GSQ y RCO, y se acompana de un LoRA de reparacion de rango 8 que se carga junto con el GGUF para la inferencia "Repair". El autor documenta la fidelidad de cada cuantizacion frente a los pesos BF16 mediante dos metricas: top-1 agreement (porcentaje de coincidencia en el token mas probable) y mean KL (divergencia de Kullback-Leibler media) sobre 42.987 tokens de validacion. Ademas, se reporta que el adaptador externo obtuvo 260/300 en el panel de tareas IQ3_S-GSQ. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens utilizados ni los detalles del proceso de alineacion del modelo base.

## Capacidades

- Generacion de texto en modo conversacional y completado, segun el pipeline text-generation declarado.
- Razonamiento y respuesta sin restricciones de contenido, al tratarse de una variante "uncensored" del modelo base.
- Ejecucion local eficiente gracias a la arquitectura MoE con aproximadamente 3.000 millones de parametros activos por token.
- Compatibilidad con llama.cpp y el ecosistema GGUF (Ollama, LM Studio, entre otros).
- Soporte de cuantizaciones de muy baja precision (IQ1_S, IQ2_XXS) para hardware con VRAM limitada.
- Posibilidad de cargar un LoRA de reparacion de rango 8 para mejorar la fidelidad de la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: el modelo puede ejecutarse con cuantizaciones IQ2 o Q2_K_XL (aproximadamente 24-26 GB) en GPUs con 24 GB de VRAM mediante offloading parcial, o con Q4_K_M (36,24 GB) en configuraciones de 48 GB o superiores.
- Despliegue en servidores con llama.cpp: la disponibilidad de cuantizaciones IQ3_S y IQ4_XS (28-34 GB) permite servir el modelo en una sola GPU de 40-48 GB con buena fidelidad respecto a BF16 (93-94 por ciento de top-1 agreement).
- Generacion de contenido sin restricciones para investigacion: el caracter uncensored del modelo base lo hace adecuado para estudios sobre sesgos, seguridad y comportamiento de modelos sin alineacion.
- Prototipado de asistentes conversacionales: la arquitectura MoE con 3.000 millones de parametros activos ofrece latencia reducida en comparacion con modelos densos de 35.000 millones, lo que facilita iteraciones rapidas en desarrollo.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta metricas de fidelidad (top-1 agreement y KL) para cada nivel, lo que lo convierte en un banco de pruebas util para comparar calibraciones GSQ frente a RCO.
- Integracion en aplicaciones de escritorio: la disponibilidad de GGUF y la compatibilidad con llama.cpp permiten empaquetar el modelo en herramientas locales tipo Atomic Chat sin dependencia de APIs en la nube.
- Fine-tuning ligero sobre la base cuantizada: el LoRA de reparacion de rango 8 demuestra que es posible aplicar adaptadores sobre los pesos GGUF, lo que abre la puerta a personalizaciones por dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de fidelidad de cuantizacion frente a los pesos BF16:

| Cuantizacion | Tamano | Top-1 agreement | Mean KL |
|---|---:|---:|---:|
| IQ1_S-GSQ | 21,48 GB | 86,07% | 0,11498 |
| IQ2_XXS-GSQ | 24,12 GB | 92,03% | 0,04470 |
| IQ2_XS-GSQ | 26,09 GB | 93,00% | 0,03774 |
| IQ2_S-GSQ | 24,91 GB | 92,19% | 0,04444 |
| Q2_K_XL-GSQ | 25,98 GB | 92,69% | 0,04057 |
| IQ3_XXS-GSQ | 27,06 GB | 93,05% | 0,03755 |
| IQ3_S-GSQ | 28,13 GB | 93,10% | 0,03634 |
| IQ4_XS-GSQ | 34,01 GB | 94,42% | 0,02337 |
| Q4_K_M-GSQ | 36,24 GB | 94,43% | 0,02390 |
| Q5_K_M-GSQ | 40,08 GB | no disponible | no disponible |

El adaptador externo obtuvo 260/300 en el panel de tareas IQ3_S-GSQ, segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 21,5 GB con IQ1_S hasta 40 GB con Q5_K_M; las opciones intermedias IQ2 (24-26 GB), IQ3 (27-28 GB) y IQ4 (34 GB) cubren el rango practico.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 48 GB, RTX 4090 24 GB (con cuantizaciones IQ2 y offloading parcial), RTX 3090 24 GB (mismas condiciones).
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con cuantizaciones IQ1_S a IQ2_S (21-26 GB) y offloading parcial de capas a RAM; en GPUs de 48 GB como la RTX A6000 o la RTX 6000 Ada caben IQ3_S e IQ4_XS sin offloading.
- Opciones de despliegue: llama.cpp (referencia principal), Ollama, LM Studio, y cualquier runtime compatible con GGUF. El LoRA de reparacion se carga junto con el GGUF en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un MoE con aproximadamente 3.000 millones de parametros activos, el throughput por token es sustancialmente mayor que el de un modelo denso de 35.000 millones, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen3-30B-A3B | 30B | ~3B | 128K (segun familia Qwen3) | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | GGUF, safetensors |
| DeepSeek-V2-Lite | 15,7B | ~2,4B | 128K | Model license | safetensors |

La comparativa se limita a la arquitectura y la licencia, ya que no se dispone de resultados de benchmarks del modelo en la informacion proporcionada. Frente a Mixtral 8x7B, este modelo activa muchos menos parametros por token (aproximadamente 3.000 millones frente a 12.900 millones), lo que reduce el coste de inferencia. Frente a Qwen3-30B-A3B, el tamano total es ligeramente superior y la principal diferencia es el caracter uncensored del ajuste.

## Limitaciones y advertencias

- El modelo es una variante "uncensored": no incorpora las capas de rechazo habituales, por lo que puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Las cuantizaciones de baja precision (IQ1_S, IQ2_XXS) degradan la fidelidad de forma notable: IQ1_S presenta un top-1 agreement del 86,07 por ciento y una KL de 0,115, frente al 94,43 por ciento y 0,024 de Q4_K_M. Para produccion se recomienda IQ3_S o superior.
- La longitud de contexto no esta documentada en la informacion proporcionada; conviene verificarla en el modelo base antes de disenar aplicaciones con ventanas largas.
- Los idiomas soportados no estan documentados; el rendimiento en castellano no puede garantizarse sin evaluacion previa.
- La licencia Apache 2.0 se aplica a esta publicacion, pero el modelo base y los datos de entrenamiento originales pueden tener condiciones adicionales que conviene revisar.
- El LoRA de reparacion debe cargarse explicitamente junto con el GGUF para obtener la inferencia "Repair"; sin el, el comportamiento puede diferir del documentado.
- El repositorio completo ocupa 763,8 GB; conviene descargar unicamente la variante de cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-BF16
- Release complementaria (Strata): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- LoRA de reparacion: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/resolve/main/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Guia de instalacion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Perfil en X: https://x.com/atomic_chat_hq
