# devin-lai/Qwen4-35B-A3B-mlx

## Resumen

Qwen4-35B-A3B-mlx es una conversión comunitaria a formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, optimizado para ejecutarse en Apple Silicon mediante el framework MLX. El autor de la conversión es el usuario devin-lai, que publica tres variantes cuantizadas con distintos compromisos entre tamaño y fidelidad numérica.

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware de consumo Apple (chips M-series) sin GPU dedicada, manteniendo una ventana de contexto publicitada amplia y capacidades multimodales (se conservan los tensores de visión, aunque las mediciones publicadas son solo de texto). Es relevante porque demuestra que un MoE de 35B puede alcanzar velocidades de generación superiores a 100 tokens/s en un Mac con 64 GiB de memoria unificada, algo impensable hace pocos años para modelos de esta escala.

La ficha se basa exclusivamente en la model card del repositorio y en los metadatos de Hugging Face. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y la release se describe como "en progreso", con pesos todavía en proceso de subida. No se dispone de información sobre arquitectura interna detallada, dataset de entrenamiento ni benchmarks de tareas estándar más allá de las mediciones de rendimiento y fidelidad numérica aportadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, según tags del repo; detalles internos no disponibles |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | ~3B (3.000 millones) por token |
| Longitud de contexto | Ventana publicitada amplia (la card menciona "full advertised context window"); valor exacto no disponible |
| Tipos de cuantización | Q4 Fast (4-bit calibrado), Q4 Balanced (4-bit), Mixed 3/4-bit (experimental) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (pesos cuantizados para MLX-LM); no se distribuyen safetensors ni GGUF en este repo |
| Tamaño de pesos | Q4 Fast: 32,24 GB; Q4 Balanced: 33,56 GB; Mixed 3/4-bit: 29,47 GB |
| Librería | mlx (MLX-LM) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base es un Mixture-of-Experts con 35B parámetros totales y ~3B activos, pero la model card no detalla el número de expertos, la estrategia de enrutamiento, el número de capas ni la dimensión oculta. Tampoco se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o similares. Estos datos corresponden al modelo original de Qwen y no están reproducidos en esta conversión comunitaria.

Lo que sí documenta el autor es el proceso de conversión y cuantización: tres variantes con calibración distinta (Q4 Fast, Q4 Balanced y Mixed 3/4-bit), cada una con sus propias tablas de n-gramas y tokenizer. Se conservan los tensores de visión del modelo original, aunque las mediciones publicadas evalúan únicamente texto. La card menciona también el uso de decodificación especulativa mediante "Inco's Qwen4 DFlash2", descargado por separado, y del motor "Splash 1.8.0" con activaciones automáticas/A8 y n-gramas en streaming, que son los que producen las cifras de rendimiento reportadas (no el MLX-LM estándar).

## Capacidades

- Generación de texto en inglés y chino, según los idiomas declarados en el repo.
- Razonamiento y respuesta conversacional multi-turno (pipeline text-generation).
- Capacidades multimodales: los tensores de visión se conservan en la conversión, aunque no se han publicado mediciones de rendimiento ni precisión sobre imagen.
- Soporte de tool calling y function calling: la card referencia la plantilla de compatibilidad de tokenizer de Qwen, que documenta diferencias en el orden de resultados de herramientas, lo que implica que el modelo base soporta este tipo de interacción.
- Modo de razonamiento ("reasoning off" aparece en la configuración de benchmarks), lo que sugiere que el modelo base dispone de un modo de razonamiento activable; no se detalla su comportamiento en esta conversión.
- Ejecución en Apple Silicon mediante MLX, con soporte de decodificación especulativa (DFlash2) y motores alternativos (Splash, oMLX).

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y completar código en inglés y chino con una velocidad de ~140 tokens/s en un M5 Pro, lo que permite iterar en un IDE sin depender de la nube ni enviar código propietario a terceros.
- Procesamiento de documentos largos en el dispositivo: con una ventana de contexto amplia y 32K tokens medidos sin degradación grave de throughput (2.694 tok/s de prefill), es adecuado para resumir contratos, informes o documentación técnica manteniendo los datos en local.
- Atención al cliente bilingüe (en/zh): conversaciones multi-turno con contexto largo para empresas que operan en mercados anglófonos y chinos, desplegando el modelo en un Mac Studio o MacBook Pro con 64 GiB.
- Automatización de agentes con tool calling: integración en flujos que requieren llamadas a funciones (APIs, bases de datos) gracias al soporte de function calling heredado del modelo base, con la cautela de las diferencias de tokenizer documentadas para resultados de herramientas.
- Prototipado e investigación en MLX: sirve como banco de pruebas para estudiar el impacto de la cuantización 4-bit y 3/4-bit mixta en un MoE de 35B, con datos de divergencia KL y perplejidad publicados por el autor.
- Generación de contenido bilingüe en estaciones de trabajo sin GPU: redacción, traducción y resumen en inglés y chino en equipos Apple, aprovechando la memoria unificada para mantener el modelo residente.
- Evaluación de decodificación especulativa: útil para investigadores que quieran reproducir o comparar el rendimiento de DFlash2 y Splash frente a MLX-LM estándar en hardware Apple.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un Apple M5 Pro (16 núcleos GPU, 64 GiB, macOS 27.0.1), con Q4 Fast, Splash 1.8.0 y DFlash2, tres ensayos en caliente por punto, 256 tokens generados, greedy, razonamiento desactivado, solo texto y sin reutilización de caché de prefijo:

| Tokens de prompt | Prefill (tok/s) | Generación (tok/s) | TTFT (s) | Pico Metal (GB) |
|---:|---:|---:|---:|---:|
| 512 | 2.787 | 139,71 | 0,184 | 21,75 |
| 4.096 | 3.331 | 136,52 | 1,230 | 22,09 |
| 32.768 | 2.694 | 141,94 | 12,165 | 23,79 |

En una verificación de release con entrenamiento concurrente activo, el mismo paquete midió 112,95 tok/s y 13,57 s de TTFT a 32K.

Fidelidad numérica frente a BF16 original (256 posiciones puntuadas, cuatro prefijos en inglés, Python, chino y JSON):

| Checkpoint y runtime | Divergencia KL ↓ | Acuerdo top-token ↑ | Perplejidad |
|---|---:|---:|---:|
| BF16 original (referencia) | 0 | 100% | 4,3249 |
| Q4 Balanced · MLX upstream | 0,03554 | 92,19% | 4,3100 |
| Q4 Fast · MLX upstream | 0,05376 | 91,41% | 4,2891 |
| Mixed 3/4-bit · MLX upstream | 0,07523 | 89,06% | 4,3692 |
| Q4 Fast · Splash A8 | 0,05385 | 88,67% | 4,2654 |
| Q4 Fast · Splash BF16 | 0,05031 | 91,41% | 4,3148 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El propio autor advierte que la perplejidad sobre una muestra tan pequeña no establece calidad de modelo.

## Requisitos de hardware

- Memoria: el pico de asignación Metal medido es de 21,75 GB a 512 tokens y 23,79 GB a 32K; se recomienda al menos 32 GiB de memoria unificada, y 64 GiB para margen con contexto largo y otras aplicaciones abiertas.
- Hardware validado: Apple M5 Pro con 16 núcleos GPU y 64 GiB. No hay datos publicados para M1, M2, M3, M4 ni para GPUs NVIDIA/AMD.
- No cabe en GPUs de consumo con poca VRAM (RTX 4090 de 24 GB no es suficiente para los 29-34 GB de pesos); está pensado para Apple Silicon con memoria unificada.
- Despliegue: MLX-LM como runtime base; el autor reporta mejor rendimiento con Splash 1.8.0 y decodificación especulativa DFlash2 (descargado aparte). También menciona oMLX como runtime alternativo.
- Throughput estimado: ~140 tok/s de generación y ~2.700-3.300 tok/s de prefill en M5 Pro según las condiciones descritas; TTFT de 0,18 s a 512 tokens y 12,17 s a 32K.
- No se distribuye el código de conversión ni la implementación privada de inferencia; solo pesos, tokenizer, configuración, licencias y assets de medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-mlx (esta ficha) | 35B | ~3B | Amplio (valor exacto no disponible) | Apache-2.0 | MLX, pesos 29-34 GB |
| Qwen4-35B-A3B (original) | 35B | ~3B | Amplio (valor exacto no disponible) | Apache-2.0 | Pesos originales en HF (formato no especificado aquí) |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas para comparar rendimiento con otros modelos de la misma categoría. La comparación se limita al modelo base original, del que esta conversión es una cuantización.

## Limitaciones y advertencias

- Release en progreso: la card indica que los pesos se están subiendo y que los enlaces de descarga aparecerán tras la verificación; el repositorio figura con 0 descargas y tamaño 0.0 GB, por lo que la disponibilidad efectiva de los pesos no está confirmada.
- Solo inglés y chino declarados; no hay soporte multilingüe amplio documentado.
- Las mediciones de rendimiento corresponden a un stack concreto (Q4 Fast + Splash 1.8.0 + DFlash2) y no al MLX-LM estándar; el autor lo advierte explícitamente y no reclama superioridad universal.
- La evaluación de precisión usa solo 256 posiciones y cuatro prefijos; no mide exactitud en tareas reales y la perplejidad más baja en esa muestra no implica mejor calidad.
- Diferencias de tokenizer documentadas por Qwen para cadenas literales de tokens de control dentro de mensajes, cierto orden de resultados de herramientas y máscaras de asistente: no asumir comportamiento idéntico al tokenizer original en esos casos.
- Los tensores de visión se conservan pero no se han medido rendimiento ni precisión multimodal; la ventana de 32K medida no garantiza precisión en toda la ventana publicitada.
- Riesgo de alucinación y sesgos: no documentados en la card; aplican los del modelo base, no evaluados aquí.
- Licencia Apache-2.0 permite uso comercial, pero al ser una conversión comunitaria conviene verificar la procedencia y los hashes por shard incluidos en cada `release-manifest.json`.
- El código de conversión e inferencia privado no se distribuye, lo que dificulta auditar la reproducibilidad completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plantilla de compatibilidad de tokenizer de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/tokenizer-compat/chat_template.jinja
- Decodificación especulativa DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- Splash: https://github.com/incoai/splash
