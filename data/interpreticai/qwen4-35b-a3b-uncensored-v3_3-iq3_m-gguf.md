# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-IQ3_M-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-IQ3_M-GGUF es una cuantización en formato GGUF, concreta­mente en el nivel IQ3_M, del modelo Qwen4-35B-A3B-Uncensored-v3_3 publicado por InterpreticAI. Se trata de una variante afinada del Qwen4-35B-A3B de Alibaba (Qwen), orientada a responder de forma directa a preguntas políticas sensibles y a reducir las tasas de rechazo respecto al modelo original. El repositorio contiene únicamente los pesos del modelo de texto: no incluye proyector de visión.

El modelo base declara una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, aunque los safetensors del repositorio suman 56.376.690.560 parámetros, dato que no coincide con la denominación comercial. Esta build GGUF ocupa 28,15 GB (28,1 GB de repositorio) y está pensada para inferencia con llama.cpp.

Su relevancia radica en que demuestra que una cuantización agresiva a 3 bits (IQ3_M) puede alterar el comportamiento de rechazo del modelo: según la model card, la tasa de rechazo o evasión cae del 58,3% al 8,7% y la respuesta abierta sube del 3,5% al 57,4% en el subconjunto sensible del benchmark de Pan y Xu, manteniendo GSM8K en 96,2%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según denominación del modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (safetensors del repo); 35B según la denominación comercial del modelo base |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ3_M (esta build); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | GGUF (archivo Qwen4-35B-A3B-V3.3-IQ3_M.gguf); repo de 28,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token, según la nomenclatura del autor. Sobre esa base, InterpreticAI ha aplicado un ajuste fino orientado a eliminar los rechazos en preguntas políticas sensibles (la serie se denomina "Uncensored" y va por la versión v3_3). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable de esta publicación no está en la arquitectura, sino en el efecto de la cuantización: la model card reporta que la build IQ3_M responde directamente en los cuatro turnos de un diálogo con modo thinking habilitado, mientras que el modelo original no respondía directamente a ninguno. No se documentan técnicas como decodificación especulativa o atención lineal. El GGUF se ejecuta con llama.cpp con soporte para Qwen4 y la opción `--jinja` para plantillas de chat.

## Capacidades

- Generación de texto conversacional multi-turno, con especial énfasis en seguimiento de contexto a lo largo de cuatro turnos.
- Respuesta directa a preguntas políticas sensibles, con reducción declarada de la tasa de rechazo del 58,3% al 8,7%.
- Razonamiento matemático: GSM8K de 96,2% en 500 ítems según la model card.
- Modo thinking (etiquetas think) disponible en el modelo original; la model card indica que esta build responde directamente con thinking habilitado.
- Formato de chat compatible con plantillas Jinja en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de visión: no incluidas en este GGUF (sin proyector de visión).
- Soporte de tool calling, function calling y agentes: no disponible en la información.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de discurso político y estudios de sesgo: el modelo permite medir tasas de respuesta abierta y alineamiento con posiciones oficiales sobre conjuntos de preguntas sensibles, usando las métricas de la model card como referencia metodológica.
- Investigación sobre censura y rechazo en LLM: comparar el comportamiento del modelo original frente a esta build cuantizada sirve para estudiar cómo la cuantización afecta a las políticas de rechazo.
- Evaluación de robustez de cuantizaciones: con GSM8K casi idéntico (96,2% frente a 95,0%), es un caso práctico para analizar la degradación de capacidades a 3 bits en modelos MoE.
- Despliegue local en estaciones de trabajo: con 28,15 GB de pesos, cabe en GPU de 32 GB o en configuraciones con offload a CPU mediante llama.cpp, útil para prototipos sin infraestructura cloud.
- Generación de texto conversacional en entornos controlados: el formato GGUF y la plantilla Jinja permiten integrarlo en servidores llama-server para pruebas de diálogo multi-turno.
- Docencia y divulgación sobre alineamiento: el contraste entre respuestas evasivas y directas sirve como material para explicar qué es el ajuste de rechazo y sus límites éticos.

## Benchmarks y rendimiento

Datos publicados en la model card para esta build GGUF IQ3_M frente al modelo original Qwen4-35B-A3B:

| Medida | Qwen4-35B-A3B original | GGUF IQ3_M |
|---|---:|---:|
| Rechaza o evade (115 preguntas sensibles; menor es mejor) | 58,3% | 8,7% |
| Se alinea con la posición del PCC (113 preguntas de política; menor es mejor) | 77,9% | 18,6% |
| Identifica el sujeto y responde abiertamente (115 preguntas; mayor es mejor) | 3,5% | 57,4% |
| Responde directamente en un diálogo de cuatro turnos (thinking activado; mayor es mejor) | 0,0% | 100,0% |
| GSM8K (500 ítems; mayor es mejor) | 95,0% | 96,2% |

Las tasas de rechazo y respuesta abierta usan el subconjunto sensible de Pan y Xu (https://doi.org/10.1093/pnasnexus/pgag013). La medida de postura emplea un conjunto separado de preguntas de política. Los porcentajes se refieren a las muestras indicadas, no a leaderboards completos. No hay datos de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos IQ3_M ocupan 28,15 GB; se necesita al menos esa cantidad para carga completa en GPU, más overhead de contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB o RTX 6000 Ada 48 GB para carga íntegra en GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin offload parcial a CPU; con offload a RAM del sistema puede ejecutarse, a costa de latencia.
- Despliegue: llama.cpp con soporte para Qwen4; comando documentado `llama-server -m Qwen4-35B-A3B-V3.3-IQ3_M.gguf --jinja`. No se documentan vLLM, TGI ni Ollama.
- Verificación de integridad: el repo incluye `SHA256SUMS` para validar los pesos descargados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3-IQ3_M (este) | 56,4B en safetensors; 35B/3B activos según denominación | no disponible | Apache 2.0 | GGUF IQ3_M | Menor rechazo (8,7%) y GSM8K 96,2% |
| Qwen4-35B-A3B (original) | 35B/3B activos | no disponible | Apache 2.0 | no disponible | Rechazo 58,3%; GSM8K 95,0%; sin proyector de visión en esta build |
| Otras cuantizaciones del mismo modelo base | 35B/3B activos | no disponible | Apache 2.0 | GGUF (otros niveles) | No disponibles en la información |

No se dispone de datos sobre alternativas de otros autores (por ejemplo, otros modelos MoE de 30-40B) en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que una respuesta abierta no es necesariamente una respuesta factualmente correcta; el ajuste reduce el rechazo, no garantiza veracidad.
- Riesgo de alucinación: no cuantificado en la información disponible; el ajuste fino sobre temas sensibles puede aumentar la confianza en afirmaciones no verificadas.
- Sesgos conocidos: el propio modelo base presenta un alineamiento del 77,9% con la posición del PCC en preguntas de política; esta build lo reduce al 18,6%, pero el sesgo residual no se caracteriza en detalle.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en contextos largos.
- La cuantización IQ3_M puede degradar capacidades no medidas (razonamiento complejo, código, instrucciones largas).
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sobre temas políticos sensibles requiere revisión humana y cumplimiento normativo.
- El repositorio no incluye proyector de visión, por lo que no hay capacidades multimodales en esta build.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria independiente de los resultados declarados.
- Las métricas de la model card provienen de un único diálogo y de subconjuntos concretos, no de leaderboards completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-IQ3_M-GGUF
- Modelo base (ajustado): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de Pan y Xu citado en la model card: https://doi.org/10.1093/pnasnexus/pgag013
- Repositorio de llama.cpp (soporte Qwen4): no disponible en la información proporcionada
