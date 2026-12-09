# kvnxiao/swift-qwen3.8-27b-orcarouter-dflash2-nvfp4-ninfer

## Resumen

Swift-Qwen3.8-27B-OrcaRouter-DFlash2-NVFP4-NInfer es un artefacto de inferencia cuantizado derivado de la familia Swift 1.0 de UkisAI, construido sobre Qwen3.8-27B y publicado por el usuario kvnxiao. No se trata de un modelo entrenado desde cero, sino de una conversión al formato propietario `.ninfer` (NInfer v3) de un checkpoint NVFP4/FP8 ya modificado por ajgazin para eliminar la dirección de rechazo (OrcaRouter). El resultado empaqueta en un único fichero de 22,78 GB el modelo de texto, el codificador de visión, la cabeza MTP, un modelo borrador DFlash2 y una cabeza de propuestas indexada de 131.072 tokens.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de decodificación especulativa en producción sobre una GPU de consumo: el autor reporta entre 140 y 280 tokens/s en decodificación con DFlash2 sobre una RTX 5090, frente a unos 80 tokens/s sin especulación. Por otro, ilustra la cadena de derivaciones típica del ecosistema abierto actual (modelo base → fine-tune sin censura → cuantización NVFP4 → conversión de formato), con decisiones de calibración y cuantización que conviene entender antes de desplegar el modelo.

El modelo resuelve generación de texto, razonamiento, código, tool calling y entrada de imagen en un solo artefacto, con licencia Swift Open License 1.0 (no estándar, con avisos Apache 2.0 de Qwen y DFlash2 retenidos). Su adopción es todavía muy limitada (25 descargas, 3 likes) y el soporte depende del runtime NInfer, lo que restringe su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.8-27B, con capas de atención, GDN (gated delta network), MLP y cabeza MTP; componente de visión y borrador DFlash2 |
| Parametros totales | 27B (según el nombre del modelo; el artefacto ocupa 22,78 GB) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 32.768 tokens en la configuración probada (contexto y capacidad KV); máximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (MLP de texto), FP8 E4M3 (atención y GDN, embeddings y cabeza de salida), Q4/Q5/Q6/Q8 (visión), Q8 (MTP y DFlash2), Q4 (cabeza de propuestas), BF16 (tensores directos y proyecciones GDN a/b) |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License 1.0, con avisos Apache 2.0 de Qwen y DFlash2 |
| Formato de pesos | `.ninfer` (NInfer v3), fichero único de 22.783.240.452 bytes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer denso con capas de atención y capas GDN (gated delta network), más un codificador de visión para entrada image-text-to-text. Sobre esa base, UkisAI aplicó el fine-tune Swift 1.0 y ajgazin añadió la edición de dirección de rechazo OrcaRouter antes de cuantizar a NVFP4/FP8 con ModelOpt. La conversión de kvnxiao no realiza entrenamiento ni ablación adicional: solo reempaqueta pesos calibrados, cambia layouts de almacenamiento y recuantiza componentes seleccionados sin una nueva pasada de calibración.

La innovación técnica principal es la decodificación especulativa en dos variantes alternativas. La cabeza MTP integrada propone hasta 3 tokens borrador y se apoya en una cabeza de propuestas que codifica una lista corta de 131.072 tokens en Q4. DFlash2, en cambio, usa un modelo borrador separado (procedente del espejo de z-lab del release de Inco AI) con 7 tokens borrador. Ambas modalidades son excluyentes en inferencia. El artefacto conserva byte a byte el tokenizador, la plantilla de chat, los ajustes de generación y los recursos de visión del origen. Los MLP en NVFP4 permiten la ruta de activaciones A4 de NInfer, pero la capa transformer completa no es de cuatro bits: atención, GDN y cabezas mantienen FP8 o BF16.

## Capacidades

- Generación de texto en prosa, código y razonamiento, con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable (bajo en las pruebas del autor).
- Razonamiento multi-paso y resolución de preguntas de opción múltiple con formato de respuesta final `Answer: X`.
- Tool calling / function calling estructurado; la suite de pruebas incluye una llamada de herramienta meteorológica.
- Conversación multi-turno con contexto de hasta 32.768 tokens en la configuración validada.
- Entrada de imagen (pipeline image-text-to-text) mediante el codificador de visión cuantizado en Q4/Q5/Q6/Q8.
- Decodificación especulativa con MTP (3 tokens borrador) o DFlash2 (7 tokens borrador), seleccionable en tiempo de inferencia.
- Variante sin censura (abliterated): se ha eliminado la dirección de rechazo, por lo que no aplica filtros de rechazo aprendidos.

## Casos de uso

- Asistente de código en local: con 245 tokens/s en decodificación de código en modo DFlash2 sobre una RTX 5090, es viable integrarlo en un IDE o en un pipeline de CI/CD para generación y revisión de parches con contexto de 32K.
- Agente con tool calling: la plantilla de chat preservada y el soporte de llamadas estructuradas permiten construir agentes que consulten APIs, ejecuten comandos o consulten bases de datos en bucles multi-paso.
- Procesamiento de documentos con imagen: al aceptar image-text-to-text, puede extraer información de capturas, diagramas o formularios y combinarla con razonamiento textual en una sola pasada.
- Razonamiento batch de alta calidad: el subconjunto MMLU-Pro del autor (229/280, 81,8 %) con presupuesto de pensamiento de 1.024 tokens lo sitúa como opción para clasificación y QA zero-shot donde la latencia no es crítica.
- Servicio de chat multi-turno autoalojado: con 32K de contexto y caché KV en FP8, cabe en una GPU de consumo de gama alta y evita depender de APIs externas para datos sensibles.
- Investigación sobre decodificación especulativa: el artefacto incluye métricas reproducibles de throughput por modo (sin especulación, MTP, DFlash2) y checksums de receta, útil para comparar estrategias de aceleración.
- Generación creativa sin filtros: la edición OrcaRouter elimina la dirección de rechazo, lo que resulta adecuado para ficción o guiones donde los filtros por defecto estorban, siempre con revisión humana.

## Benchmarks y rendimiento

El autor publica un subconjunto propio de MMLU-Pro (280 preguntas zero-shot, 20 por categoría, selección por ranking SHA-256 fijado, presupuesto de pensamiento de 1.024 tokens, salida máxima de 2.048 tokens, solo DFlash2) y métricas de throughput en una RTX 5090 con contexto de 32K, caché KV FP8 y una petición concurrente.

| Metrica | Modo | Resultado |
|---|---|---|
| MMLU-Pro (subconjunto propio, 280 preguntas) | DFlash2, 7 draft tokens | 229/280 correctas (81,8 %) |
| Decodificación en prosa (tokens/s, mediana) | Sin especulación | 79,96 |
| Decodificación en prosa (tokens/s, mediana) | MTP, 3 draft tokens | 143,25 |
| Decodificación en prosa (tokens/s, mediana) | DFlash2, 7 draft tokens | 140,91 |
| Decodificación en código (tokens/s, mediana) | Sin especulación | 79,87 |
| Decodificación en código (tokens/s, mediana) | MTP, 3 draft tokens | 210,86 |
| Decodificación en código (tokens/s, mediana) | DFlash2, 7 draft tokens | 245,00 |
| Decodificación en razonamiento (tokens/s, mediana) | Sin especulación | 79,85 |
| Decodificación en razonamiento (tokens/s, mediana) | MTP, 3 draft tokens | 210,33 |
| Decodificación en razonamiento (tokens/s, mediana) | DFlash2, 7 draft tokens | 280,26 |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible. El propio autor advierte que sus comprobaciones no establecen equivalencia numérica exacta con el runtime de origen.

## Requisitos de hardware

- VRAM de pico medida en la suite de humo: 23.659 MiB sin especulación, 24.504 MiB con MTP y 25.944 MiB con DFlash2, a 32K de contexto y caché KV FP8.
- GPU validada: una RTX 5090 (32 GB). Es el único hardware con cifras publicadas.
- Cabe en GPU de consumo de gama alta con 32 GB o más; no cabe en tarjetas de 24 GB con este contexto y configuración.
- Para contextos menores y menor concurrencia podría reducirse el consumo, pero no hay mediciones publicadas al respecto.
- Opciones de despliegue: exclusivamente el runtime NInfer v3 (librería `ninfer`); no se mencionan exportaciones a vLLM, llama.cpp, Ollama o TGI.
- Throughput: 140-280 tokens/s en decodificación con especulación y ~80 tokens/s sin ella, según carga y modo.
- Procesamiento de prompt: el autor describe la metodología (secuencias deterministas de 1.024, 8.192 y 16.384 tokens) pero no publica las cifras en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-OrcaRouter-DFlash2-NVFP4-NInfer | 27B | 32.768 (probado) | NVFP4/FP8, `.ninfer` | Swift Open License 1.0 | Solo runtime NInfer; sin censura; especulación MTP y DFlash2 |
| ajgazin/Swift-Qwen3.8-27B-Uncensored-NVFP4 | 27B | no disponible | NVFP4/FP8 | no disponible | Modelo base directo de esta conversión; sin empaquetado NInfer |
| Qwen3.8-27B (original) | 27B | no disponible | BF16 y cuantizaciones estándar | Apache 2.0 (según avisos retenidos) | Modelo de partida, con filtros de rechazo intactos |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | no disponible | Apache 2.0 | Modelo borrador de especulación usado por este artefacto |

No se dispone de datos de benchmarks comparables entre estas variantes en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La licencia Swift Open License 1.0 es no estándar: hay que revisar el fichero LICENSE antes de cualquier uso comercial; retiene avisos Apache 2.0 de Qwen y DFlash2.
- El modelo es abliterated (sin dirección de rechazo): puede producir contenido que otros modelos filtrarían. Requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de veracidad publicadas.
- Idiomas soportados no documentados; la plantilla de chat se hereda del origen sin verificación multilingüe.
- Solo se ha validado a 32.768 tokens de contexto; el comportamiento más allá de esa ventana no está probado.
- Dependencia total del runtime NInfer: no hay pesos en safetensors ni GGUF, lo que impide usar vLLM, llama.cpp u Ollama.
- El autor advierte que la conversión no garantiza equivalencia numérica exacta con el checkpoint de origen; el error L2 relativo de reconstrucción de la cabeza de salida está entre 1,86 % y 2,96 % en las filas muestreadas.
- Las cifras de rendimiento proceden de una única RTX 5090 con una sola petición concurrente; el throughput con concurrencia alta es desconocido.
- El benchmark MMLU-Pro es un subconjunto propio de 280 preguntas, no el conjunto oficial, y solo se ejecutó en modo DFlash2.
- Adopción muy baja (25 descargas) y mantenimiento dependiente de un único autor; no hay garantías de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kvnxiao/swift-qwen3.8-27b-orcarouter-dflash2-nvfp4-ninfer
- Modelo base (ajgazin): https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-NVFP4
- Modelo borrador DFlash2 (z-lab): https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Resultados detallados: RESULTS.md (en el repositorio del modelo)
- Receta de conversión: vendor/swift_nvfp4.py (en el repositorio del modelo)
- Entradas fijadas y checksum: sources.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
