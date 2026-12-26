# litert-community/sarashina2.2-1b-instruct-v0.1

## Resumen

sarashina2.2-1b-instruct-v0.1 es un modelo de lenguaje conversacional de 1.000 millones de parámetros (1,1B) desarrollado por SB Intuitions y orientado al japonés. litert-community publica esta conversión al formato `.litertlm` para el runtime LiteRT-LM de Google, pensado para ejecución on-device en smartphones y ordenadores personales sin conexión a internet.

El modelo base es un transformer denso de tipo Llama con 24 capas, dimensión oculta de 1792, atención con GQA 16:8 y un vocabulario de 102.400 tokens sin embeddings atados. Se ofrece en dos cuantizaciones: int8 dinámica (1.506 MB) e int4 blockwise de bloque 32 con OCTAV en capas lineales y embeddings en int8 (906 MB). La ventana de contexto no está indicada de forma explícita en la información disponible.

Su relevancia radica en que permite ejecutar un modelo japonés con licencia MIT en dispositivos de consumo con tasas de decodificación medidas de hasta 50,5 tok/s en GPU de smartphone (Galaxy S26, LiteRT-LM v0.19.0, int4) y 159,4 tok/s en un Mac Studio M4 Max, lo que abre el despliegue de asistentes en japonés sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (24 capas, hidden 1792, GQA 16:8, vocabulario 102.400 untied) |
| Parametros totales | 1,1B (según el identificador 1b) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinámica (capas lineales y embeddings); int4 blockwise-32 con OCTAV (capas lineales) + embeddings int8 |
| Idiomas soportados | Japonés y inglés |
| Licencia | MIT |
| Formato de pesos | .litertlm (LiteRT-LM); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base, sbintuitions/sarashina2.2-1b-instruct-v0.1, es un transformer causal denso de arquitectura Llama con 24 capas, dimensión oculta 1792, atención por grupos de consulta con proporción 16:8 y vocabulario de 102.400 tokens sin atar embeddings. Ha sido preentrenado y ajustado con instrucciones por SB Intuitions específicamente para japonés. No incluye canal de razonamiento (reasoning), por lo que se comporta como un modelo de chat de propósito general sin modo de pensamiento. Los detalles concretos del dataset de entrenamiento, el número de tokens y las técnicas de alineación (RLHF, DPO) no están disponibles en la información proporcionada.

La conversión realizada por litert-community transforma el modelo mediante litert-torch al formato `.litertlm`, optimizado para el runtime LiteRT-LM de Google. La variante int4 aplica cuantización blockwise con tamaño de bloque 32 y OCTAV en las capas lineales, manteniendo los embeddings en int8, mientras que la int8 usa cuantización dinámica en capas lineales y embeddings. La delegación de operaciones al backend GPU (LITERT_CL) se verificó con todos los grafos completamente delegados: 1066/1066 nodos en prefill, 947/947 en prefill_1 y 975/975 en decode en Galaxy S26 con LiteRT-LM 0.16.0; en versiones posteriores, 1087/1087 y 998/998 sobre 12 grafos.

## Capacidades

- Generación de texto y conversación multi-turno en japonés e inglés, con calidad evaluada en Elyza-tasks-100 (2,88) y Japanese MT-Bench (5,09) según la ficha oficial del modelo base.
- Comprensión lectora en japonés: en JCommonsenseQA (JGLUE v1.3 valid, primeras 100 preguntas) alcanza 76/100 en int8 CPU, frente a 75/100 del modelo bf16 de referencia.
- Conocimiento lingüístico y cultural japonés: capitales, cálculo, antónimos, días de la semana, traducción japonés-inglés, comparación de decimales y geografía japonesa, con 8/8 aciertos en el conjunto de pruebas propio del autor en sus variantes int8 e int4 (CPU y GPU).
- Procesamiento de japonés con vocabulario amplio (102.400 tokens), incluyendo correcta tokenización y generación de secuencias con emojis y caracteres CJK raros como 𠮷 o ☔ sin caracteres de reemplazo (U+FFFD) en streaming token a token.
- No dispone de modo de razonamiento explícito (no tiene etiquetas think ni canal separado de pensamiento), ni de capacidades de visión, audio o tool calling, según la información disponible.
- No se indica soporte de function calling ni de comportamiento agente.

## Casos de uso

- Asistente de chat en japonés integrado en aplicaciones móviles Android: ejecutando el archivo int4 (906 MB) con LiteRT-LM sobre GPU (Adreno), el modelo genera a 27,4-50,5 tok/s según versión, con latencia al primer token de 580-590 ms en Galaxy S26, apto para experiencias conversacionales fluidas sin conexión.
- Traducción y contextualización japonés-inglés en dispositivos sin red: el modelo maneja ambos idiomas con tokenizador validado y genera traducciones de frases cotidianas en la misma inferencia on-device.
- Atención al cliente en japonés con privacidad de datos: al ejecutarse en GPU o CPU locales, los datos del usuario no abandonan el dispositivo, cumpliendo requisitos de privacidad para despliegues en comercio electrónico o soporte técnico en Japón.
- Cubierta informativa y respuestas a preguntas de cultura general japonesa: su conocimiento en geografía, días de la semana, antónimos y preguntas de sentido común (76/100 en JCommonsenseQA) permite construir bots informativos de bajo coste para administraciones locales o guías turísticas.
- Ejecución de prototipos en portátiles sin GPU dedicada: la variante int8 (1.506 MB) corre en CPU de Mac Studio M4 Max a 146,4 tok/s de decodificación, lo que permite desarrolladores japoneses con hardware modesto validar aplicaciones sin costes de nube.
- Chat integrado en web mediante WebGPU: la demo oficial de LiteRT-LM carga el archivo int4 (904 MB) en navegador, útil para proporcionar un asistente japonés embebido en sitios web sin infraestructura de backend.
- Herramientas educativas bilingües: con 8/8 aciertos en pruebas de cálculo, comparación numérica y traducción, puede servir como base para aplicaciones de refuerzo escolar en japonés e inglés.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Elyza-tasks-100 | 2,88 | Resultado oficial del modelo base, presentado en la ficha |
| Japanese MT-Bench | 5,09 | Resultado oficial del modelo base |
| JCommonsenseQA (JGLUE v1.3 valid, 100 preguntas, greedy) | 76/100 (int8 CPU LiteRT) frente a 75/100 (PyTorch bf16, MPS) | Harness propio del autor; no comparable con JGLUE oficial |
| Conjunto 8 preguntas en inglés (ejecución comparativa) | int8 CPU 8/8, int8 GPU 8/8, int4 CPU 8/8, int4 GPU 8/8 | En Mac M4 Max con litert-lm 0.16; referencia bf16 8/8 |
| Conjunto 8 preguntas en japonés (ejecución comparativa) | int8 CPU 8/8, int8 GPU 8/8, int4 CPU 8/8, int4 GPU 8/8 | Referencia bf16 7/8; fallo por "merci" en rima heredado del modelo base |
| Tokens por segundo (Galaxy S26, GPU, LiteRT-LM v0.19.0) | int4: 50,5 tok/s; int8: 37,8 tok/s | Datos de 2026-12-14, antes de la reescritura de archivos |
| Prefill en Galaxy S26 (GPU, v0.19.0) | 714 tok/s | Para 1.024 tokens |
| Decode en Mac Studio M4 Max GPU (0.16.0) | int4: 159,4 tok/s; int8: 146,4 tok/s | TTFT de 88-90 ms |

No se han publicado resultados de benchmarks adicionales en la información disponible. Los números de JCommonsenseQA provienen de un harness propio y solo son comparables dentro de ese harness.

## Requisitos de hardware

- Archivo int4 (906 MB): pensado para GPU de smartphone o Mac; decodificación de 27,4-50,5 tok/s en Galaxy S26 según versión de runtime y archivo; 159,4 tok/s en Mac Studio M4 Max.
- Archivo int8 (1.506 MB): recomendado para uso en CPU dado su equilibrado prefill, 146,4 tok/s de decodificación en Mac M4 Max GPU y 37,8 tok/s en Galaxy S26 GPU; TTFT de 88-90 ms en Mac y 580-590 ms en Galaxy S26.
- Cabe en GPUs de consumo y en numerosos smartphones Android recientes (validado en Galaxy S26 con Adreno y Pixel 11 Pro), con delegación completa al backend GPU vía LiteRT_CL.
- En CPU, el prefill registrado es notablemente más lento: 84-168 tok/s en Galaxy S26 según archivo, con TTFT de 1,99-3,90 s.
- Formato de despliegue exclusivo .litertlm con la librería litert-lm (probado sobre versiones 0.16.x, 0.19.0-0.19.2 y LiteRT-LM v0.19.0). No está disponible en formato GGUF, ni se indica soporte directo en vLLM, llama.cpp u Ollama en la información proporcionada.
- Advertencia de rendimiento: con prompts por encima de aproximadamente 2.048 tokens en GPU con configuración por defecto, el modelo puede mostrar errores silenciosos como repetir caracteres y copiar mal números largos, sin lanzar error; en esos casos se recomienda ejecutar en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad en .litertlm |
|---|---|---|---|---|---|
| sarashina2.2-1b-instruct-v0.1 (este) | 1,1B | No disponible | ja, en | MIT | Sí, int4 e int8 |
| sbintuitions/sarashina2.2-1b-instruct-v0.1 (base) | 1,1B | No disponible | ja, en | MIT | No (transformers) |
| Otros modelos on-device de 1B con LiteRT | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible, aunque al ser un modelo entrenado por SB Intuitions con foco en japonés puede presentar sesgos culturales del corpus de entrenamiento nipón.
- Alucinación: riesgo inherente a un modelo de 1B parámetros; el propio autor advierte de fallos en prompts largos por encima de 2.048 tokens en GPU (repeticiones, mala transcripción numérica).
- Ventana de contexto: no se indica explícitamente en la información disponible; los datos de contexto largo (>2.048 tokens) muestran degradación en GPU con el archivo evaluado.
- Idiomas: soporta exclusivamente japonés e inglés; puede producir respuestas de baja calidad en otros idiomas.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero el modelo base debe ser citado y no se ofrecen garantías.
- Restricción de despliegue: el formato .litertlm está vinculado al runtime LiteRT-LM; no se ha probado en otros stacks (vLLM, llama.cpp, TGI) y puede no ser compatible sin conversión adicional.
- Comportamiento sin razonamiento explícito: al no tener canal de pensamiento, no debe utilizarse para tareas de razonamiento multi-paso complejo que requieran verificación interna.
- Muestras de respuesta limitadas: en el conjunto de 8 preguntas, el archivo int4 en GPU móvil dio respuestas menos precisas en la prueba de la palabra francesa para "thank you" (enumera sinónimos antes de "Merci"), aunque se cuenta como acierto.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/litert-community/sarashina2.2-1b-instruct-v0.1
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- Archivo int4: https://huggingface.co/litert-community/sarashina2.2-1b-instruct-v0.1/blob/main/sarashina2.2-1b-instruct-v0.1_int4.litertlm
- Archivo int8: https://huggingface.co/litert-community/sarashina2.2-1b-instruct-v0.1/blob/main/sarashina2.2-1b-instruct-v0.1_int8.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/sarashina2.2-1b-instruct-v0.1
- Tarjeta edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-1b-instruct-v0.1-int4/CARD.md
- Tarjeta edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-1b-instruct-v0.1-int8/CARD.md
