# litert-community/sarashina2.2-1b-instruct-v0.1

## Resumen

`sarashina2.2-1b-instruct-v0.1` en formato LiteRT-LM es la conversión cuantizada del modelo japonés de SB Intuitions `sbintuitions/sarashina2.2-1b-instruct-v0.1`, publicada por la comunidad `litert-community` para ejecutarse en dispositivos con el runtime LiteRT-LM de Google. Se trata de un modelo denso de tipo Llama de 1.000 millones de parámetros (24 capas, hidden 1792, GQA 16:8, vocabulario de 102.400 tokens sin pesos atados) entrenado específicamente para japonés e inglés, con licencia MIT.

El objetivo es claro: llevar un chatbot japonés funcional a teléfonos y ordenadores domésticos sin conexión a red. El repositorio distribuye dos ficheros `.litertlm`: uno en int8 dinámico (1.506 MB) y otro en int4 blockwise-32 con OCTAV (906 MB). En una Galaxy S26 con GPU, el int8 alcanza 37,8 tok/s de generación y 714 tok/s de prefill (LiteRT-LM v0.19.0); el int4 llega a 50,5 tok/s en el mismo dispositivo.

Su relevancia actual radica en que demuestra que un modelo japonés de 1B puede ejecutarse íntegramente en un SoC móvil con delegación total de operadores a la GPU (1066/1066 nodos en LITERT_CL), y en que el autor documenta exhaustivamente tanto los rendimientos en dispositivo como las limitaciones conocidas de las cuantizaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (24 capas, hidden 1792, GQA 16:8) |
| Parámetros totales | 1B (aproximado; no se detalla cifra exacta) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; el autor advierte de fallos de calidad en GPU por encima de ~2.048 tokens de prompt |
| Tipos de cuantización | int8 dinámico (capas lineales y embeddings) e int4 blockwise-32 + OCTAV (capas lineales; embeddings en int8) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Modelo base | sbintuitions/sarashina2.2-1b-instruct-v0.1 |
| Tamaño de ficheros | int8: 1.506 MB; int4: 906 MB |
| Biblioteca | litert-lm |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de estilo Llama con 24 capas, dimensión de modelo 1792 y atención con consultas agrupadas (GQA) en proporción 16:8. El vocabulario contiene 102.400 tokens con embeddings y cabeza de salida no atados, algo poco habitual en modelos de este tamaño y orientado a cubrir de forma más eficiente el japonés y los emojis. No dispone de canal de razonamiento (*thinking*); el autor indica que las etiquetas think no existen en este modelo.

Los detalles de entrenamiento (número de tokens, composición del dataset, si hubo RLHF, DPO o SFT) no están disponibles en la ficha del repositorio de conversión. Se indica que el modelo base pasó por preentrenamiento y entrenamiento por instrucciones en SB Intuitions con foco en japonés. La conversión a LiteRT-LM emplea `litert-torch` (commit `bf0d0e8` para int4) y aplica cuantización dinámica int8 o int4 blockwise-32 con técnica OCTAV en capas lineales. El autor recomienda int8 como opción por defecto (JCQA 76 frente a 75 del bf16 de referencia, y 8/8 en las pruebas en inglés y japonés), reservando int4 para GPU o restricciones de almacenamiento.

## Capacidades

- Generación de texto y chat en japonés e inglés, en formato multiturno.
- Instrucciones generales: cálculo, geografía, sinónimos/antónimos, días de la semana, traducciones, multiplicaciones y comparaciones decimales (verificadas en las pruebas 8/8 mencionadas).
- Capacidades multilingües limitadas a japonés e inglés.
- Sin modo de razonamiento explícito ni canal de pensamiento.
- Sin soporte confirmado de tool calling, function calling ni uso agente en esta conversión.
- Sin visión, audio ni modalidades adicionales.
- Correcta manipulación de emojis y variantes CJK (verificado con U+FFFD ausente en streaming para "😀", "𠮷", "☔").

## Casos de uso

- Asistente de chat offline en teléfono: con 906-1.506 MB de pesos, el usuario puede tener un chatbot japonés persistente sin red, gestionando un turno medio en cientos de milisegundos con GPU (TTFT 580 ms en Galaxy S26 GPU).
- Aplicación móvil de soporte al cliente en japonés: la ventana de contexto práctica (~2.000 tokens) cubre conversaciones cortas; para charlas más largas el propio autor recomienda migrar a CPU.
- Traducción japonés-inglés de frases cortas en apps de mensajería: el modelo mantiene calidad en traducciones cotidianas (verificadas en pruebas 8/8).
- Procesamiento local de mensajes en dispositivos con política de privacidad estricta: sin envío de datos a terceros, el modelo es adecuado cuando el contenido no puede salir del dispositivo.
- Prototipado y pruebas de integración de LiteRT-LM: utilizable por desarrolladores que investiguen despliegue de modelos en Android/iOS/Web (el demo web con WebGPU carga el fichero int4).
- Evaluación de cuantización int8 vs int4 en GPU/CPU: el autor proporciona métricas de tok/s, TTFT y delegación de operadores que permiten hacer comparativas reproducibles.
- Experimentación con asistentes educativos locales en japonés (por ejemplo, cálculo y trivia geográfica), donde el coste cero y la latencia baja anualizan la ausencia de modo razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales (MMLU, HumanEval, GSM8K) en la información disponible. Se aportan las siguientes evaluaciones cuantitativas documentadas por el autor:

| Modelo | Prueba | Resultado |
|---|---|---|
| sarashina2.2-1b-instruct-v0.1 (base) | Elyza-tasks-100 | 2,88 |
| sarashina2.2-1b-instruct-v0.1 (base) | Japanese MT Bench | 5,09 |
| int8 LiteRT-LM (pre-escritura) | JCQA | 76 (vs bf16 75) |
| int4 LiteRT-LM (pre-escritura) | JCQA | 77 |
| int8 LiteRT-LM | Pruebas de 8 preguntas EN/JA | 8/8 y 8/8 (CPU y GPU) |
| int4 LiteRT-LM | Pruebas de 8 preguntas EN/JA (pre-escritura) | 8/8 y 8/8 (CPU y GPU) |
| int4 (post reescritura, 2026-11-15) | 8 preguntas EN, Mac GPU | 8/8 |
| int4 (post reescritura) | 8 preguntas EN, Mac CPU 1 hilo | 7/8 (falla la traducción francesa de "thank you") |
| bf16 PyTorch referencia | 8 preguntas EN/JA | 8/8 EN, 7/8 JA |

Rendimiento en dispositivo (LiteRT-LM v0.19.0, antes de 2026-12-14):

| Dispositivo / Réplica | Cuantización | Decode | Prefill | TTFT |
|---|---|---|---|---|
| Galaxy S26 · GPU | int8 | 37,8 tok/s | 714 tok/s | no disponible |
| Galaxy S26 · GPU | int4 | 50,5 tok/s | no disponible | no disponible |
| Galaxy S26 · GPU | int8 (v0.16.0) | 23,7 tok/s | 586 tok/s | 590 ms |
| Galaxy S26 · GPU | int4 (v0.16.0) | 27,4 tok/s | 592 tok/s | 580 ms |
| Galaxy S26 · CPU | int8 (v0.16.0) | 13,3 tok/s | 168 tok/s | 1,99 s |
| Galaxy S26 · CPU | int4 (v0.16.0) | 13,5 tok/s | 84 tok/s | 3,90 s |
| Mac Studio M4 Max · GPU | int8 (v0.16.0) | 146,4 tok/s | 3.554 tok/s | 90 ms |
| Mac Studio M4 Max · GPU | int4 (v0.16.0) | 159,4 tok/s | 3.578 tok/s | 88 ms |

## Requisitos de hardware

- Almacenamiento: dedicar 906 MB (int4) o 1.506 MB (int8) al fichero del modelo, más overhead del runtime.
- Memoria en ejecución: no se especifica; serán varias centenas de MB adicionales, coherentes con 1B de parámetros en cuantización int8/int4.
- GPU recomendadas: Adreno (Galaxy S26, delegación 1066/1066 nodos en LITERT_CL), Apple M4 Max (Mac Studio) y Pixel 11 Pro. En GPU móviles el throughput es de decenas de tok/s.
- CPU: ejecutable en CPU tanto en Mac como en Galaxy S26, con caída de rendimiento notable en prefill (168 tok/s en int8, 84 tok/s en int4 en Galaxy S26 CPU).
- Cabe holgadamente en cualquier dispositivo consumer moderno, incluidos teléfonos de gama alta y media-alta; no requiere GPU dedicada.
- Opciones de despliegue: LiteRT-LM (Python API, CLI avanzada, runtime Android y WebGPU en navegador mediante el chat de demostración). No está pensado para vLLM, llama.cpp, Ollama ni TGI en formato `.litertlm`; para esos entornos habría que usar el modelo base en otro formato.
- Latencia y throughput: TTFT de 88 ms a 590 ms según dispositivo; decodes de 13 a 159 tok/s.
- Advertencia específica: por encima de ~2.048 tokens de prompt, el autor recomienda usar la ruta CPU para evitar fallos silenciosos de calidad (confusión de números largos o repeticiones).

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada frente a otros modelos de 1B japoneses. Se puede contrastar internamente con su versión base y con otras cuantizaciones:

| Aspecto | sarashina2.2-1b-instruct-v0.1 (base) | LiteRT-LM int8 | LiteRT-LM int4 |
|---|---|---|---|
| Tamaño | bf16, no listado en esta ficha | 1.506 MB | 906 MB |
| Licencia | MIT | MIT | MIT |
| Ejecución en móvil | no directa | sí (GPU/CPU) | sí (GPU/CPU) |
| JCQA (pre-escritura) | 75 | 76 | 77 |
| Decode en Galaxy S26 GPU | no disponible | 37,8 tok/s (v0.19.0) | 50,5 tok/s (v0.19.0) |
| Proximidad a bf16 | referencia | muy alta | muy alta en JCQA, pero con deriva en algunas traducciones |

## Limitaciones y advertencias

- Riesgo de alucinación y errores en idiomas minoritarios: el modelo solo está entrenado para japonés e inglés y las pruebas de traducción en otros idiomas (como francés) fallan en varias cuantizaciones (int4 CPU 1 hilo 7/8).
- Limitación de contexto: ventana práctica de ~2.048 tokens en GPU con el runtime por defecto; por encima el autor documenta confusión de números largos y repeticiones sin error explícito. La solución es ejecutar en CPU, no está claro si int8 evita el problema directamente.
- Sin modo de razonamiento ni soporte documentado de tool calling o uso agente: no es apto para flujos que dependan de llamadas a herramientas.
- Vocabulario fragmentado en emojis: cada emoji puede descomponerse en 4 tokens de bytes, lo que exige streaming tolerante a UTF-8 parcial (verificado por el autor).
- Advertencia de integridad: el fichero int4 fue reemplazado el 2026-12-14; las descargas parciales anteriores deben eliminarse para evitar mezclar versiones. SHA-256 documentado: `6a68623f3e461508c92c436b48a38d5d13b27d177eeb79aebb93b24823a3026d`.
- Licencia MIT con pocas restricciones legales, aunque no se documentan términos de uso responsable ni cláusulas adicionales más allá de la MIT.
- Las pruebas de robustez (8 preguntas EN/JA) son internas y parcialmente hechas sobre ficheros anteriores al reemplazo; no sustituyen a benchmarks públicos.
- Delegación total de operadores a GPU verificada solo en dispositivos específicos (Galaxy S26, Pixel 11 Pro) y versiones concretas del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/sarashina2.2-1b-instruct-v0.1
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- LiteRT-LM (runtime): https://github.com/google-ai-edge/litert-lm
- Demo web (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/sarashina2.2-1b-instruct-v0.1
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-1b-instruct-v0.1-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-1b-instruct-v0.1-int8/CARD.md
