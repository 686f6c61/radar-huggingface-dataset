# litert-community/sarashina2.2-1b-instruct-v0.1

## Resumen

sarashina2.2-1b-instruct-v0.1 en formato LiteRT-LM es la conversión al formato `.litertlm` del modelo japonés `sbintuitions/sarashina2.2-1b-instruct-v0.1` de SB Intuitions, preparada por la comunidad `litert-community` para ejecutarse con el runtime LiteRT-LM de Google en dispositivos móviles y equipos de escritorio, sin conexión a red. Se trata de un modelo denso de tipo Llama de 1.000 millones de parámetros, con 24 capas, dimensión oculta 1792, atención con GQA 16:8 y un vocabulario de 102.400 tokens no atado (untied), entrenado específicamente para japonés e inglés.

El modelo está pensado para inferencia on-device: se distribuye en dos cuantizaciones (int8 dinámica de 1.506 MB e int4 blockwise-32 con OCTAV de 906 MB) que caben en la memoria de un smartphone moderno y se ejecutan en CPU o GPU mediante LiteRT-LM. No dispone de canal de razonamiento explícito (etiquetas think) ni de capacidades multimodales: es un modelo de chat generalista de propósito único textual.

Su relevancia actual radica en que demuestra que un modelo japonés de 1B puede correr íntegramente en un Galaxy S26 o un Pixel 11 Pro con todos los grafos delegados a la GPU (LITERT_CL) y velocidades de decodificación de entre 23 y 50 tokens por segundo, lo que habilita asistentes locales con privacidad total y sin coste de API.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (24 capas, hidden 1792, GQA 16:8, vocabulario 102.400 untied) |
| Parámetros totales | 1B (aproximado, según nombre del modelo) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (límite de KV cache en el runtime LiteRT-LM) |
| Tipos de cuantización | int8 dinámica (capas lineales + embeddings) e int4 blockwise-32 + OCTAV (lineales) con embeddings int8 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (formato nativo de LiteRT-LM); el modelo base original en safetensors |
| Tamaño de archivos | int8: 1.506 MB; int4: 906 MB |
| Librería | litert-lm |
| Modelo base | sbintuitions/sarashina2.2-1b-instruct-v0.1 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de arquitectura Llama con 24 capas, dimensión oculta de 1792, atención con grouped-query attention en proporción 16:8 y un vocabulario de 102.400 tokens no atado (untied embeddings), entrenado por SB Intuitions específicamente para japonés con preentrenamiento e instrucción supervisada. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a LiteRT-LM no modifica la arquitectura: transforma los pesos a formatos cuantizados optimizados para el runtime. La variante int8 aplica cuantización dinámica a capas lineales y embeddings; la variante int4 usa cuantización blockwise de bloque 32 con OCTAV en las capas lineales y mantiene los embeddings en int8. El bundle incluye el template de chat oficial del modelo (`<|user|>…</s><|assistant|>…</s>`, con `<|system|>…</s>` para el mensaje de sistema), declara el token de parada `</s>` (id 2) y expone firmas de prefill en 11 etapas (de 1 a 1024 tokens). El runtime admite hasta 4096 tokens de KV cache. La versión int4 se regeneró con el commit `bf0d0e8` de litert-torch (2026-12-14).

## Capacidades

- Generación de texto conversacional en japonés e inglés con formato de chat estructurado (system/user/assistant).
- Razonamiento básico y respuesta a preguntas de sentido común en japonés (JCommonsenseQA: 76/100 en int8, 77/100 en int4 con el harness propio del autor).
- Aritmética elemental, comparación de decimales, traducción inglés-japonés y tareas de conocimiento general (capitales, días de la semana, antónimos) verificadas en las pruebas del autor.
- Soporte multilingüe limitado a japonés e inglés; no se documentan otros idiomas.
- Manejo correcto de emojis y caracteres variantes (U+FFFD ausente en decodificación token a token) y de tokenizador compatible con el `tokenizer.json` de Hugging Face en 7 cadenas de prueba.
- Conversaciones multiturno (verificadas 3 turnos en japonés con API de Python y decodificación greedy).
- Sin modo de razonamiento explícito (no hay etiquetas think), sin visión, sin audio y sin soporte documentado de tool calling o function calling.
- Ejecución on-device en CPU y GPU (LITERT_CL) con delegación completa de todos los grafos en dispositivos como Galaxy S26 y Pixel 11 Pro.

## Casos de uso

- Asistente de chat japonés offline en smartphone: el modelo se importa en Google AI Edge Gallery o se ejecuta con `litert-lm run` y responde en japonés sin conexión, con 27-50 tok/s de decodificación en GPU de Galaxy S26, lo que permite conversaciones fluidas en el dispositivo sin enviar datos a la nube.
- Atención al cliente en japonés con privacidad: al ejecutarse localmente con KV cache de 4096 tokens, puede gestionar conversaciones multiturno de varias intervenciones sin exponer datos del usuario a servicios externos, adecuado para sectores con requisitos de privacidad.
- Autocompletado y generación de texto en aplicaciones móviles japonesas: el archivo int4 de 906 MB cabe en el almacenamiento de un teléfono y se ejecuta en GPU con 50,5 tok/s, lo que permite integrar generación de texto en apps nativas sin dependencia de API.
- Demos web en navegador con WebGPU: el archivo `sarashina2.2-1b-instruct-v0.1_int4.litertlm` (904 MB) se carga desde la rama `web` del repositorio en la demo de chat de LiteRT-LM y se ejecuta con WebGPU, útil para prototipos y validación rápida sin instalación.
- Procesamiento de texto japonés en edge computing (kioscos, dispositivos IoT, equipos industriales): el modelo puede ejecutarse en CPU con 13,5 tok/s de decode y prefill de 84-168 tok/s, suficiente para tareas de resumen o clasificación de texto en entornos sin GPU dedicada.
- Traducción y asistencia bilingüe japonés-inglés en aplicaciones de viaje o productividad: el modelo ha superado pruebas de traducción inglés-japonés y japonés-inglés en el harness del autor (8/8 en inglés y japonés en int8 e int4), por lo que puede integrarse en apps de traducción offline.
- Evaluación y benchmarking de runtimes on-device: el repositorio incluye mediciones reproducibles en Galaxy S26, Pixel 11 Pro y Mac Studio M4 Max, lo que lo convierte en una referencia útil para comparar rendimiento de LiteRT-LM frente a otras soluciones de inferencia en dispositivo.

## Benchmarks y rendimiento

El autor publica resultados de un harness propio de JCommonsenseQA (JGLUE v1.3 valid, primeras 100 preguntas, greedy) que solo es comparable dentro de ese mismo harness y no con los scores oficiales de JGLUE:

| Configuración | Aciertos |
|---|---|
| PyTorch bf16 (referencia, MPS) | 75/100 |
| LiteRT int8 (CPU) | 76/100 |
| LiteRT int4 block-32 (CPU) | 77/100 |

Resultados oficiales del modelo base publicados en la model card de SB Intuitions:

| Benchmark | Resultado |
|---|---|
| Elyza-tasks-100 | 2,88 |
| Japanese MT Bench | 5,09 |

Rendimiento medido en dispositivo (LiteRT-LM, archivos anteriores al 2026-12-14):

| Dispositivo | Backend | Prefill (1024 tok) | Decode | TTFT |
|---|---|---:|---:|---:|
| Galaxy S26 | GPU (int8) | 714 tok/s | 37,8 tok/s | no disponible |
| Galaxy S26 | GPU (int4) | no disponible | 50,5 tok/s | no disponible |
| Galaxy S26 | GPU (int4, archivo previo) | 592 tok/s | 27,4 tok/s | 580 ms |
| Galaxy S26 | CPU (int4, archivo previo) | 84 tok/s | 13,5 tok/s | 3,90 s |
| Galaxy S26 | GPU (int8, archivo previo) | 586 tok/s | 23,7 tok/s | 590 ms |
| Galaxy S26 | CPU (int8, archivo previo) | 168 tok/s | 13,3 tok/s | 1,99 s |
| Mac Studio M4 Max | GPU (int4, archivo previo) | 3578 tok/s | 159,4 tok/s | 88 ms |
| Mac Studio M4 Max | GPU (int8, archivo previo) | 3554 tok/s | 146,4 tok/s | 90 ms |

En Galaxy S26 y Pixel 11 Pro con LiteRT-LM v0.19.0, los 12 grafos (11 de prefill y 1 de decode) se delegaron completamente a LITERT_CL (prefill_2 a 1024: 1087/1087 nodos; prefill_1: 968/968; decode: 998/998), sin retorno a XNNPack.

## Requisitos de hardware

- VRAM/memoria: el archivo int8 ocupa 1.506 MB y el int4 906 MB; el pico de memoria del proceso (`VmHWM`) no se detalla en la información disponible, pero ambos caben en la memoria de un smartphone moderno.
- GPU recomendadas: Adreno de Galaxy S26 (SM-S942Q) y GPU de Pixel 11 Pro con delegación total a LITERT_CL; Apple M4 Max para escritorio. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPU integradas de móviles de gama alta (Galaxy S26, Pixel 11 Pro) y en Apple M4 Max; no hay datos para GPUs de escritorio dedicadas.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm run` con `--backend gpu` o CPU), Google AI Edge Gallery en Android, y demo web con WebGPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.litertlm`.
- Latencia y throughput: en Galaxy S26 GPU, TTFT de 580-590 ms y decode de 23,7-50,5 tok/s según cuantización y versión de archivo; en CPU, TTFT de 1,99-3,90 s y decode de 13,3-13,5 tok/s; en Mac Studio M4 Max GPU, TTFT de 88-90 ms y decode de 146,4-159,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sarashina2.2-1b-instruct-v0.1 (LiteRT-LM) | 1B denso | 4096 tok (KV cache) | ja, en | MIT | Hugging Face, formato `.litertlm` |
| sbintuitions/sarashina2.2-1b-instruct-v0.1 (base) | 1B denso | no disponible | ja, en | MIT | Hugging Face, safetensors |
| Otras alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de la misma categoría (LLM japonés de 1B on-device) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo LLM de 1B parámetros, puede generar respuestas incorrectas o inventadas; en las pruebas del autor el modelo base bf16 falla en un ítem de rima en inglés (responde "merci" en lugar de la palabra esperada), lo que indica limitaciones en tareas lingüísticas finas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al estar entrenado principalmente en japonés e inglés, su cobertura cultural y lingüística fuera de esos idiomas es limitada.
- Limitaciones de contexto: el runtime fija un máximo de 4096 tokens de KV cache; conversaciones más largas requerirían truncado o resumen.
- Limitaciones de idioma: solo japonés e inglés; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base pertenece a SB Intuitions y conviene revisar los términos del modelo original.
- Caveats para producción: el formato `.litertlm` solo es compatible con el runtime LiteRT-LM; no hay soporte documentado para servidores de inferencia estándar (vLLM, TGI). El modelo no dispone de modo de razonamiento ni de tool calling, por lo que no es adecuado para agentes que requieran esas capacidades. La cuantización int4 en CPU puede duplicar el tiempo de prefill respecto a int8, y en GPU móvil el int4 puede introducir respuestas con palabras previas incorrectas antes de la respuesta esperada (observado en la prueba de "thank you" en francés).
- El harness de JCommonsenseQA es propio del autor y no es comparable con los scores oficiales de JGLUE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/sarashina2.2-1b-instruct-v0.1
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/sarashina2.2-1b-instruct-v0.1
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Registro de mediciones edge-compat (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-1b-instruct-v0.1-int4/CARD.md
- Registro de mediciones edge-compat (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-1b-instruct-v0.1-int8/CARD.md
