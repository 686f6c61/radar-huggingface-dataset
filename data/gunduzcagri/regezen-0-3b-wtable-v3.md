# gunduzcagri/ReGeZen-0.3B-WTable-v3

## Resumen

ReGeZen-0.3B-WTable-v3 es un modelo de lenguaje de 330 millones de parámetros activos desarrollado por gunduzcagri, construido sobre el backbone ReGeZen-0.3B-v2 (304,14M parámetros, 24 capas, atención GQA con 16 cabezas de consulta y 4 de clave/valor, RoPE, RMSNorm y SwiGLU). Su rasgo diferencial no es el tamaño, sino la arquitectura de memoria modular: permite acoplar y desacoplar cartuchos de conocimiento externos (ficheros `.wtable`) y capas de edición instantánea (`.edit`) sin ningún entrenamiento en GPU.

El modelo resuelve el problema de la actualización de conocimiento en modelos pequeños y congelados: en lugar de reentrenar o hacer fine-tuning, inyecta dominios especializados (medicina, derecho y finanzas, código, enciclopedia, turco general) mediante un motor de 18 canales que fusiona representaciones n-gram, skip-gram, de similitud coseno, PMI conceptual y reglas. El backbone permanece congelado al 100 % durante todo el proceso, lo que el autor presenta como garantía de cero olvido catastrófico.

Es relevante ahora porque ofrece un patrón alternativo a RAG y a los adaptadores clásicos (LoRA) para despliegues de bajo coste: un modelo de 660 MB en bfloat16 que corre en una RTX 4060 Ti y que expone una API compatible con OpenAI junto con una interfaz web para montar cartuchos en caliente. La longitud de contexto del backbone es de 32.768 tokens con un tokenizador BPE específico de turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (backbone ReGeZen-0.3B-v2: GQA 16Q/4KV, RoPE, RMSNorm, SwiGLU) + EngramBlock tras la capa 4 + HitAwareGatedFusion en logits + EditLayer externa |
| Parametros totales | 330,00M activos (304,14M backbone + 25,86M modulos WTable) |
| Parametros activos | 330,00M (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos distribuidos en bfloat16) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, bfloat16, ~660 MB); cartuchos `.wtable` de 128 MB (LITE); no compatible con GGUF |

## Arquitectura y entrenamiento

El backbone es un transformer decoder de 24 capas con atención GQA (16 cabezas de consulta, 4 de clave/valor), RoPE, RMSNorm y SwiGLU, con un tokenizador BPE de 32.768 tokens orientado al turco. Sobre él se añaden dos módulos: un `EngramBlock` situado después de la capa 4, que combina 18 canales de Top-16 candidatos de embedding mediante un cuello de botella SwiGLU y una compuerta inicializada a cero; y una `HitAwareGatedFusion` que opera sobre los logits de salida, fusionando 19 pesos (backbone + 18 canales) con un `scatter_add_` disperso tolerante a fallos. Los 18 canales se organizan en una ruta tensorial fija de forma `(B, T, 18, 16)`: 5 n-gramas, 3 skip-gramas, 2 de sinónimos por coseno, 2 de PMI conceptual, 2 de reglas y 4 canales dinámicos in-context, con una latencia de búsqueda nativa en C de 0,015 ms.

El entrenamiento del backbone no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). La innovación central es el mecanismo de adaptación sin entrenamiento: los cartuchos `.wtable` y la `EditLayer` externa permiten incorporar hechos nuevos en un solo paso hacia delante, con un coste de aproximadamente 17-19 ms por hecho, inyectando +1,5 en el logit correspondiente cuando la similitud coseno alcanza 0,93 o más. El autor afirma que el backbone se mantiene congelado al 100 % durante todo el proceso, con cero pérdida de información respecto a la versión v2.

## Capacidades

- Generación de texto en turco e inglés sobre el backbone congelado.
- Razonamiento matemático básico y resolución de ecuaciones (el ejemplo de la model card resuelve `3x + 11 = 35` con etiquetas think).
- Generación de código y respuesta a preguntas técnicas, con un dominio de código que parte de una perplejidad notablemente baja (3,50 sin cartucho).
- Adaptación de dominio en caliente mediante cartuchos `.wtable` montables y desmontables sin recargar el modelo.
- Inyección de hechos en tiempo de ejecución mediante `EditLayer` (endpoint REST `/v1/wtable/edit`).
- API compatible con OpenAI (`/v1/chat/completions`) servida por `serve_wtable.py`.
- Interfaz web local para montar y desmontar cartuchos en vivo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistencia jurídica y fiscal en turco: montar el cartucho `law_finance_lite.wtable` permite responder consultas sobre protocolos y legislación vigente con una reducción de perplejidad del 15,57 % en el dominio y una mejora de 2,68 puntos en Top-1, sin reentrenar el modelo.
- Documentación médica y sanitaria: el cartucho `medicine_lite.wtable` baja la perplejidad de términos raros o técnicos de 144,8 a 121,9 (+15,78 %), útil para resúmenes de informes o FAQ clínicas en turco.
- Actualización normativa continua: usar el endpoint `/v1/wtable/edit` para inyectar un cambio legislativo concreto (por ejemplo, un nuevo límite de exención fiscal) en unos 18 ms, sin parar el servicio ni recompilar el modelo.
- Prototipado de asistentes sectoriales de bajo coste: al caber en una RTX 4060 Ti de 16 GB y exponer una API OpenAI-compatible, sirve para validar productos de chat verticales antes de invertir en modelos mayores.
- Generación de código en turco: el dominio de código parte de la perplejidad más baja de la tabla (3,50 → 3,37 con cartucho), lo que lo hace apto para autocompletado y explicación de fragmentos en entornos de desarrollo locales.
- Investigación sobre memorias externas y edición de conocimiento: la arquitectura de canales y la `EditLayer` permiten experimentar con inyección de hechos y medir olvido catastrófico con un coste de GPU mínimo.
- Educación y divulgación en turco: el cartucho de enciclopedia mejora la perplejidad un 10,53 % y el Top-1 en 2,28 puntos, adecuado para sistemas de preguntas y respuestas divulgativas.

## Benchmarks y rendimiento

Resultados A/B declarados por el autor sobre 5 dominios de validación sin fuga de datos (RTX 4060 Ti 16 GB, BF16):

| Dominio (validación held-out) | PPL sin cartucho | PPL con cartucho PRO | Mejora PPL | PPL términos raros | Top-1 |
|---|---|---|---|---|---|
| Derecho y finanzas | 30,88 | 26,07 | +15,57 % (LITE 25,58) | 120,9 → 91,5 (+24,32 %) | 40,92 % → 43,60 % |
| Enciclopedia (TR) | 36,49 | 32,65 | +10,53 % (LITE 29,61) | 158,3 → 130,8 (+17,33 %) | 38,90 % → 41,18 % |
| Medicina y salud | 35,34 | 31,89 | +9,74 % (LITE 30,34) | 144,8 → 121,9 (+15,78 %) | 39,37 % → 41,26 % |
| Turco general | 38,81 | 35,72 | +7,98 % (LITE 33,82) | 135,5 → 120,7 (+10,94 %) | 36,59 % → 38,35 % |
| Código y tecnología | 3,50 | 3,37 | +3,69 % (LITE 3,30) | 21,9 → 20,5 (+6,62 %) | 67,70 % → 68,27 % |
| Media 5 dominios | — | — | +9,50 % | +15,00 % | 0,000 pérdida v2 |

Comparación en vivo de 20 preguntas (4 sectores, mismo modelo 0,3B):

| Prueba | Sin cartucho | Con cartucho (.wtable + .edit) |
|---|---|---|
| Puntuación general | 2/20 | 20/20 |
| 12 preguntas de protocolos y normativa vigente | 0/12 | 12/12 (18,9 ms/hecho, 0 s de GPU) |
| 6 párrafos de dominio sin fuga | — | −31,9 % PPL medio |
| 2 preguntas de código y matemáticas con etiquetas think | 2/2 | 2/2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el `model.pt` en bfloat16 ocupa ~660 MB; con los cinco cartuchos LITE de 128 MB el conjunto ronda 1,3-1,4 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU de referencia del autor: RTX 4060 Ti de 16 GB en BF16.
- Cabe en cualquier GPU de consumo con al menos 2-4 GB de VRAM libre; no requiere A100 ni H100.
- Despliegue: exclusivamente mediante `serve_wtable.py` (servidor propio con API OpenAI-compatible y web de cartuchos). No es compatible con LM Studio, Ollama ni llama.cpp por su arquitectura no estándar (EngramBlock, HitAwareGatedFusion, EditLayer).
- Latencia: búsqueda nativa en C de 0,015 ms por consulta de canal; inyección de hechos de 17-19 ms por hecho; no se documenta throughput de generación.
- Dependencias: `pip install -r requirements.txt` y arranque con `python serve_wtable.py --port 8000 --cartridge cartridges/medicine_lite.wtable`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Adaptación de dominio |
|---|---|---|---|---|---|
| ReGeZen-0.3B-WTable-v3 | 330M activos | 32.768 | tr, en | Apache 2.0 | Cartuchos `.wtable` + `EditLayer` sin entrenamiento |
| Qwen2.5-0.5B | ~500M | 32.768 | multilingüe | Apache 2.0 | Fine-tuning o RAG |
| SmolLM2-360M | ~360M | 8.192 | en (principalmente) | Apache 2.0 | Fine-tuning o RAG |
| Llama-3.2-1B | ~1.200M | 131.072 | multilingüe | Llama 3.2 Community | Fine-tuning o RAG |

La comparación de rendimiento frente a estos modelos no está disponible en la información proporcionada; el autor solo publica comparativas internas sin cartucho frente a con cartucho.

## Limitaciones y advertencias

- El soporte lingüístico se limita a turco e inglés; el tokenizador está optimizado para turco y el rendimiento en castellano no está documentado.
- No es compatible con el ecosistema GGUF: no funciona en LM Studio, Ollama ni llama.cpp, lo que restringe las opciones de despliegue al servidor propio del repositorio.
- Los benchmarks publicados son internos y A/B contra el propio modelo sin cartucho; no hay evaluación en MMLU, HumanEval ni GSM8K que permita comparar con modelos de tamaño similar.
- El rendimiento en conocimiento general fuera de los cinco dominios cubiertos por los cartuchos no está evaluado; el modelo base de 0,3B tiene capacidad limitada y riesgo de alucinación en preguntas abiertas.
- La inyección de hechos depende de umbrales (coseno ≥ 0,93, +1,5 de logit) que pueden producir falsos positivos o negativos en consultas ambiguas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es de diciembre de 2026; se trata de un proyecto reciente con poca validación externa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud factual en dominios regulados (derecho, medicina, fiscalidad); requiere revisión humana en producción.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento del backbone.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gunduzcagri/ReGeZen-0.3B-WTable-v3
- Repositorio del modelo (incluye `serve_wtable.py`, runtime `regezen_wtable/` y cartuchos en `cartridges/`): https://huggingface.co/gunduzcagri/ReGeZen-0.3B-WTable-v3/tree/main
- Backbone base ReGeZen-0.3B-v2: no disponible
- Paper, blog o demo adicionales: no disponible
