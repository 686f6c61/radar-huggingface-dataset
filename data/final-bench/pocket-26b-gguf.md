# FINAL-Bench/POCKET-26B-GGUF

## Resumen

POCKET-26B-GGUF es una cuantización en formato GGUF del modelo google/gemma-4-26B-A4B-it, publicada por FINAL-Bench (VIDRAFT). Se trata de un transformer de arquitectura mixture-of-experts (MoE) con 25.233 millones de parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, derivado de la familia Gemma 4 de Google. El objetivo declarado es el despliegue on-device: inferencia local en CPU, móvil y equipos de gama consumer, con builds de 11 GB y 17 GB (Q4_K_M) que caben en GPUs de 16-24 GB.

El modelo se presenta como "Korean-tuned", es decir, un ajuste orientado al coreano, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La relevancia actual reside en la combinación de una arquitectura MoE de bajo cómputo activo con cuantizaciones agresivas (incluida Q2_K recomendada por el autor) que permiten ejecutar un modelo de 25B en hardware modesto mediante llama.cpp, Ollama o LM Studio.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), derivado de Gemma 4 |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | Aproximadamente 4B por token (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; Q4_K_M (16,8 GB) y Q2_K (11 GB) mencionadas; build de 17 GB; imatrix |
| Idiomas soportados | Coreano (ajuste declarado) y multilingüe (tag multilingual); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, un transformer con capas de mezcla de expertos (MoE) que activa aproximadamente 4.000 millones de parámetros por token sobre un total de 25,2B. Esta configuración reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño, lo que hace viable la inferencia en CPU y en GPUs consumer. El checkpoint de partida es la versión instruct (sufijo -it) de Gemma 4, por lo que ya incorpora el ajuste de instrucciones y conversación del modelo original.

Sobre el proceso de entrenamiento del modelo base no se proporcionan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El autor declara un ajuste específico para coreano ("Korean-tuned"), sin detallar el corpus ni el método. La cuantización se ha realizado con llama.cpp e incluye el uso de imatrix, una técnica de calibración que mejora la calidad de las cuantizaciones de baja precisión. No se documentan innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la propia arquitectura MoE del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a asistencia local.
- Razonamiento y respuesta a instrucciones, heredados del checkpoint instruct de Gemma 4.
- Capacidades multilingües declaradas mediante el tag multilingual, con ajuste específico para coreano.
- Ejecución en CPU pura y en dispositivos de borde (tags cpu, edge, mobile, on-device).
- Compatibilidad con endpoints y herramientas del ecosistema llama.cpp: Ollama, LM Studio y llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de texto local sin conexión: el modelo puede ejecutarse íntegramente en un portátil o equipo de sobremesa mediante llama.cpp u Ollama, sin enviar datos a la nube, gracias a sus builds de 11-17 GB y a la arquitectura MoE de bajo cómputo activo.
- Asistencia en coreano: el ajuste declarado para coreano lo hace adecuado para tareas de redacción, resumen y conversación en ese idioma en entornos donde no se dispone de servicios cloud.
- Prototipado rápido en GPU consumer: con Q4_K_M (16,8 GB) cabe en una GPU de 24 GB (RTX 4090, RTX 3090) y permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Despliegue en dispositivos de borde: los tags mobile y edge sugieren su uso en aplicaciones móviles o embebidas con llama.cpp, donde el tamaño reducido de la cuantización Q2_K (11 GB) y la baja activación por token reducen los requisitos de memoria.
- Integración en herramientas de escritorio: al ser compatible con LM Studio y Ollama, se puede incorporar como backend local en editores, asistentes de escritorio o plugins que consuman una API compatible con OpenAI.
- Evaluación y experimentación con MoE cuantizados: útil para investigadores que quieran medir el impacto de cuantizaciones agresivas (Q2_K, Q4_K_M) sobre un MoE de 25B en tareas conversacionales y multilingües.
- Filtrado y generación de contenido en pipelines locales: puede usarse como clasificador o generador de texto en procesos batch que se ejecuten en CPU, aprovechando el bajo coste por token de la activación MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye tablas de rendimiento de otros modelos de la familia (Darwin-180B-RSI-R3, POCKET-27B-Pi) y referencias a SuperCLUE, pero no se aportan métricas propias de POCKET-26B-GGUF (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: aproximadamente 11 GB para la build Q2_K y 16,8 GB para Q4_K_M; el repo completo ocupa 27,9 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M con margen; GPUs de 16 GB para Q2_K o builds intermedias.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más según la cuantización; la build de 11 GB amplía el rango a GPUs de 12 GB.
- CPU: el autor declara explícitamente una opción CPU-only, viable gracias a los ~4B parámetros activos por token.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| POCKET-26B-GGUF | 25,2B | ~4B | no disponible | Apache 2.0 | GGUF | Cuantización de Gemma 4, ajuste coreano |
| google/gemma-4-26B-A4B-it | 25,2B | ~4B | no disponible | no disponible en esta ficha | safetensors (original) | Modelo base instruct; referencia de calidad sin cuantizar |
| POCKET-27B-Pi-GGUF (FINAL-Bench) | no disponible | no disponible | no disponible | no disponible | GGUF (16,5 GB) | Especialista en código del mismo autor; 29 tareas resueltas en Terminal-Bench 2.1 frente a 19 de POCKET-27B |
| POCKET-35B-GGUF (FINAL-Bench) | no disponible | no disponible | no disponible | no disponible | GGUF | Build de mayor tamaño del mismo autor |

La comparación con alternativas de otros desarrolladores (por ejemplo, MoE cuantizados de Qwen o Mixtral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como todo modelo generativo, puede producir información incorrecta con apariencia de veracidad; no se documentan evaluaciones de fidelidad.
- Sesgos: no se dispone de información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que impide planificar usos con ventanas largas.
- Idiomas: el ajuste declarado es para coreano; el rendimiento en castellano u otros idiomas no está verificado y la lista completa de idiomas no está disponible.
- Cuantización agresiva: la build Q2_K (11 GB) puede degradar la calidad respecto al modelo original; el autor la recomienda, pero no aporta métricas comparativas de calidad por cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-26B-A4B-it, cuya licencia no se detalla en esta información.
- Procedencia: la model card incluye promociones cruzadas de otros modelos del mismo autor y referencias a benchmarks de terceros (SuperCLUE) que no evalúan este modelo; no deben interpretarse como evidencia de rendimiento de POCKET-26B-GGUF.
- Producción: sin datos de latencia, throughput ni benchmarks, la idoneidad para cargas en producción no está validada.

## Enlaces

- Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- Archivos del modelo: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF/tree/main
- Guía de instalación del autor: https://vidraft.net/p/pocket.html?model=pocket_26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- POCKET-35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-27B-Pi: https://huggingface.co/FINAL-Bench/POCKET-27B-Pi-GGUF
- POCKET-27B: https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF
- POCKET-Darwin-180B: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- Darwin-180B-RSI-R3: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Leaderboard SuperCLUE: https://www.superclueai.com/homepage
