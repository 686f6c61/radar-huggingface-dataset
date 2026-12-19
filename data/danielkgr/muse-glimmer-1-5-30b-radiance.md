# Danielkgr/Muse-Glimmer-1.5-30B-Radiance

## Resumen

Muse-Glimmer-1.5-30B-Radiance es una conversión comunitaria cuantizada del modelo multimodal de Meta Superintelligence Labs Muse-Glimmer-1.5-30B, empaquetada en el formato RAD2 para el motor de inferencia Radiance. El paquete integra en un único archivo el modelo objetivo en BF16 (torre de visión incluida), el tokenizador y el asistente de decodificación especulativa DFlash2, lo que permite acelerar la generación sin infraestructura adicional.

La conversión aplica cuantización IQ8R a las proyecciones del transformer y mantiene la cabeza de salida en int8 sin rotación, mientras que el asistente DFlash2 usa proyecciones IQ8R y una cabeza de borrador de 2 bits. El pack ocupa 34,04 GiB y está pensado para despliegues en GPU AMD Radeon AI PRO R9700 con Radiance 2.10.0 o superior.

Su relevancia radica en que ofrece una vía práctica de servir un modelo de 30B con visión y contexto de 262.144 tokens en hardware de gama profesional con 32 GiB de VRAM por tarjeta, manteniendo una fidelidad de predicción del 97,67% respecto al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión BF16 y decodificación especulativa DFlash2 integrada |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración medida) |
| Tipos de cuantizacion | IQ8R en proyecciones del transformer; cabeza de salida int8 sin rotación; cabeza de borrador DFlash2 de 2 bits; KV cache i8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso del modelo original incluida) |
| Formato de pesos | RAD2 (formato nativo de Radiance); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, un transformer multimodal con torre de visión que procesa entradas de imagen, texto y vídeo. Esta conversión no reentrena el modelo: toma el checkpoint BF16 y lo cuantiza a IQ8R para el motor Radiance, añadiendo el asistente DFlash2 como borrador de decodificación especulativa. La plantilla Jinja se adaptó para la implementación de Radiance y para desactivar el modo de razonamiento (etiquetas think) en peticiones de chat simples.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. La innovación técnica destacable de esta conversión es la integración de target y drafter en un solo archivo RAD2, con decodificación especulativa activada por defecto (límite de propuestas de 15 en las mediciones publicadas). Esta versión carece de la ruta de pooling espacial de vídeo introducida en Muse 1.5.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Comprensión de imágenes: identificación de objetos y colores en imágenes estáticas.
- Comprensión de vídeo: identificación de orden temporal de eventos en clips cortos (sin pooling espacial de vídeo).
- Razonamiento matemático básico (multiplicaciones verificadas en las pruebas del autor).
- Uso de herramientas (tool calling): una sesión de coding con herramientas resolvió la tarea pese a cuatro errores de ejecución; una prueba de streaming entregó una llamada a herramienta completa.
- Recuperación en contexto largo: un prompt conjunto de 254.305 tokens recuperó tres hechos clave situados al 10%, 50% y 90% de profundidad.
- Decodificación especulativa integrada mediante DFlash2 (tasa de aceptación del 28,63% en las mediciones).
- Modo de razonamiento desactivable en chat simple mediante la plantilla adaptada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Sesiones de programación agéntica: el modelo mantiene una sesión de 94.901 tokens con uso de herramientas y resuelve la tarea en 104,28 s sobre dos R9700, gracias al contexto de 262.144 tokens y a la decodificación especulativa.
- Asistentes de chat multi-turno con contexto largo: los prompts de retorno tienen una mediana de 1,27 s en nueve turnos, adecuado para conversaciones extensas con historial persistente.
- Análisis de documentos extensos con recuperación: prompts de más de 250.000 tokens recuperan hechos distribuidos a lo largo de todo el contexto, útil para auditoría de contratos o bases de código completas.
- Descripción y clasificación de imágenes: la torre de visión BF16 permite tareas de image-text-to-text como etiquetado, control de calidad visual o accesibilidad.
- Análisis de clips de vídeo cortos: identificación de secuencias temporales de eventos en vídeo para monitorización o resumen.
- Despliegue en infraestructura AMD: el formato RAD2 y el soporte TP2 permiten servir el modelo en dos Radeon AI PRO R9700 con 26,3 GiB de VRAM pico por tarjeta.
- Evaluación de cuantización en pipelines de investigación: los datos de fidelidad (97,67% de acuerdo con BF16, perplejidad 6,457 frente a 6,446) sirven como referencia para validar conversiones IQ8R.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en dos Radeon AI PRO R9700 (Radiance 2.10.0, TP2 exacto, KV i8, contexto de 262.144 tokens, ocho slots, lotes de 2.048 tokens, límite de propuestas DFlash2 de 15, PCIe 4.0 x16 y x4):

| Medición | IQ8R |
|---|---:|
| Sesión de coding (94.901 tokens) | Resuelta en 104,28 s |
| Primer prompt | 65,63 s |
| Mediana de prompt de retorno (nueve turnos) | 1,27 s |
| Generación agrupada (1.326 tokens en diez peticiones) | 48,74 tokens/s |
| Mediana de generación por petición | 52,98 tokens/s |
| Tasa de aceptación de propuestas del borrador | 28,63% |
| VRAM pico por tarjeta | 26,33 y 26,28 GiB |

Fidelidad de predicción frente a BF16 (21.646 posiciones retenidas de 11 documentos, prefill offline con TP2 e i8 KV idénticos, sin decodificación especulativa ni medios):

| Métrica | IQ8R | BF16 |
|---|---:|---:|
| Acuerdo con la primera opción de BF16 | 97,67% | referencia |
| Perplejidad | 6,457 | 6,446 |
| KL media (top 512 tokens) | 0,01616 nats | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: aproximadamente 26,3 GiB pico por tarjeta en configuración TP2 con el pack IQ8R de 34,04 GiB y KV cache i8.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (32 GiB) con Radiance 2.10.0; no se documentan pruebas en NVIDIA.
- GPU de consumo: no disponible; el pack de 34,04 GiB no cabe en tarjetas de 24 GiB en una sola unidad.
- Despliegue: exclusivamente Radiance (formato RAD2); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 65,63 s para el primer prompt de una sesión de 94.901 tokens; 48,74 tokens/s agrupados y 52,98 tokens/s de mediana por petición en TP2.
- Comunicación entre tarjetas: PCIe 4.0 x16 y x4 con comunicación host-staged en las mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Radiance (esta conversión) | 30B | 262.144 tokens | Apache 2.0 | RAD2, comunidad |
| Muse-Glimmer-1.5-30B (BF16 original) | 30B | no disponible | Apache 2.0 | safetensors BF16, Meta |
| Muse-Glimmer-1.5-30B-assistant (DFlash2) | no disponible | no disponible | Apache 2.0 | safetensors, Meta |

No se dispone de datos de rendimiento de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; el acuerdo de tokens del 97,67% mide fidelidad de predicción, no exactitud de tareas.
- Las pruebas de seguridad publicadas tienen cobertura estrecha (10/10 y 5/5 en dos escenarios repetidos).
- Esta versión carece del pooling espacial de vídeo de Muse 1.5, lo que limita el análisis de vídeo.
- Solo el pack IQ8R completó la cualificación; dos conversiones experimentales menores se descartaron por fallo de calibración y no tienen resultados válidos.
- La KL media se calculó agrupando la cola tras los 512 tokens principales, lo que puede subestimar la divergencia sobre el vocabulario completo.
- El formato RAD2 limita el despliegue al motor Radiance; no hay pesos GGUF ni safetensors en este repositorio.
- Las mediciones se realizaron en hardware AMD con PCIe asimétrico (x16/x4); el rendimiento en otras configuraciones no está documentado.
- Licencia Apache 2.0, pero se incluye la política de uso del modelo original que debe respetarse.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-Radiance
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Resultados en formato legible por máquina: results.json (incluido en el repositorio)
- Licencia: LICENSE (incluida en el repositorio)
- Política de uso: USAGE_POLICY.md (incluida en el repositorio)
