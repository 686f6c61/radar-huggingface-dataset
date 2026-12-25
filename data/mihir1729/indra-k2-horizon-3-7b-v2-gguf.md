# Mihir1729/indra-k2-horizon-3.7b-v2-GGUF

## Resumen

Indra K2-Horizon-3.7B v2 (GGUF) es una adaptación cuantizada en formato GGUF del modelo base IFM/K2-Horizon-3.7B, un modelo de 3.700 millones de parámetros orientado a generación de texto. La publica el usuario Mihir1729 y está pensada para su uso dentro de Indra Setu y en flujos de agentes locales con llamadas a herramientas (tool calling) al estilo Hermes. El ajuste se realizó mediante QLoRA de 4 bits sobre el modelo base y se ha calibrado con una matriz de importancia (imatrix) optimizada específicamente para uso agéntico.

Su relevancia radica en que ofrece una variante cuantizada de 3,28 GB que cabe en GPU de consumo (probado en una RTX 3050 de portátil con 6 GB de VRAM a 32.768 tokens de contexto) con un rendimiento agéntico medido superior a cuantizaciones estándar como Q4_K_M sin calibrar. El repositorio incluye además el artefacto de matriz de importancia completa (252 tensores) para reproducir la cuantización.

La ficha se centra en el repositorio GGUF; los parámetros del modelo base se indican solo cuando aparecen en la tarjeta del autor (nombre "3.7B" y arquitectura `k2-horizon` según `llama.cpp`), sin verificar el recuento de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `k2-horizon` (reconocida por `llama.cpp` b13548 o superior); transformer segun modelo base, detalles internos no disponibles |
| Parametros totales | 3.700 millones (segun nombre del modelo base `IFM/K2-Horizon-3.7B`; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejecucion documentada; verificado a 32K en RTX 3050) |
| Tipos de cuantizacion | Cuantizacion mixta con imatrix: `IQ4_XS` en el grueso + `Q6_K` (`attn_output`, `attn_v`, `ffn_down`) + `Q5_K` (`attn_q`, `attn_k`) + `Q8_0` (`output.weight`); tambien `Q4_K_M` estandar sin calibrar |
| Idiomas soportados | Ingles (campo `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `llama.cpp`); tamano de repo 6,7 GB; archivo recomendado 3,28 GB; baseline `Q4_K_M` 2,94 GB |

## Arquitectura y entrenamiento

El modelo parte de `IFM/K2-Horizon-3.7B` (commit `2934d95c436feafc7f31d6185681bc05f0cd08e6`, licencia Apache 2.0). Sobre él se aplicó un ajuste supervisado con QLoRA de 4 bits (`r=16`, `alpha=32`), con 33.914.880 parámetros entrenables, 3 épocas y 129 pasos, `grad_accum=4`, en 2 GPU Kaggle T4. La pérdida de entrenamiento empleó entropía cruzada dispersa solo en el turno del asistente, por fragmentos (`chunked assistant-only sparse cross-entropy`). El entrenamiento duró aproximadamente 69,6 minutos (4.177,8 s), con un pico de VRAM de 10,94 GiB. La pérdida de validación final fue 0,7126, con un mínimo de 0,68486 en el paso 80.

Los datos de entrenamiento consistieron en 3 sesiones reales de agente Hermes y 12 sesiones sintéticas de uso de herramientas (340 ejemplos de entrenamiento y 64 de validación tokenizados con `max_length=3072`). La innovación destacable del repositorio no está en la arquitectura sino en la cuantización: se generó una matriz de importancia (imatrix) de 252/252 tensores con Hessiano en CUDA sobre 60 fragmentos y unos 30.000 tokens agénticos de Indra, que da lugar a una cuantización mixta `IQ4_XS` con precisión selectiva en capas de atención, FFN y salida. El artefacto `imatrix-all36.gguf` (7,95 MB) permite reproducir o recuantizar desde F16.

## Capacidades

- Generación de texto en inglés en formato conversacional.
- Llamadas a herramientas (tool calling / function calling) con formato JSON, configurable mediante `tool_call_format="json"` en la plantilla Jinja.
- Comportamiento agéntico local: en la batería de 28 casos en vivo logra 25/28 (89,3 %) de aprobados, 27/28 (96,4 %) de precisión de herramienta, 0 errores de parseo, 0 violaciones de restricciones negativas y 0 llamadas innecesarias.
- Control de esfuerzo de razonamiento (`reasoning_effort="low"`) y presupuesto de razonamiento desactivable con `--reasoning-budget 0`, pensado para respuestas directas sin cadena de pensamiento visible.
- Integración OpenAI-compatible a través de `llama-server` (`/v1/chat/completions`), compatible con clientes como Indra Setu.
- Texto únicamente: sin visión, audio ni otras modalidades (`supports_vision: false`).
- Multilingüe: no disponible; la ficha declara solo inglés.

## Casos de uso

- Agentes locales con herramientas: ejecutar un agente que decida entre llamadas como `write_file` o `web_search` se beneficia de la calibración agéntica de la cuantización y de la baja tasa de llamadas innecesarias medida (0 en 28 casos).
- Escritorio u portátil con GPU de 6 GB: el archivo de 3,28 GB con caché KV `q4_0` (delta de VRAM de 4.633 MB a 32K) permite servir un agente conversacional de 32K tokens en una RTX 3050 o similar, algo inviable con modelos de mayor tamaño.
- Asistente de automatización de ficheros y scripts: el soporte JSON de tool calling y la temperatura recomendada de 0,2 encajan con tareas deterministas de crear o editar archivos locales a partir de instrucciones en lenguaje natural.
- Backend OpenAI-compatible para prototipos: Indra Setu y otros clientes pueden apuntar a `http://127.0.0.1:8100/v1` con modelo `indra-k2-3.7b-q4km` sin cambiar el código del cliente.
- Flujos de CI/CD o pruebas automáticas de agentes: el reducido tamaño y la ausencia de dependencias de nube permiten empaquetar el GGUF en entornos de integración para validar prompts y herramientas antes de subir a producción.
- Despliegue con presupuesto de razonamiento nulo: tareas de respuesta corta y extracción estructurada donde no interesa effort de razonamiento, configurando `--no-reasoning-preserve` y `reasoning_effort="low"`.
- Investigación sobre cuantización: el repositorio publica la imatrix completa y las métricas de perplejidad por variante, por lo que sirve como base para estudiar el impacto de la calibración en modelos de 3,7B.

## Benchmarks y rendimiento

| Metrica | IQ4_XS mixta (recomendada) | Q4_K_M sin calibrar |
|---|---|---|
| Tamano | 3,28 GB | 2,94 GB |
| Perplejidad agéntica retenida (`c=512`) | 8,1335 ± 0,363 | 8,3511 ± 0,373 |
| Prueba en vivo (28 casos) | 25/28 (89,3 %) | 23/28 (82,1 %) |
| Precisión de herramienta | 27/28 (96,4 %) | 26/28 (92,9 %) |
| Velocidad a 32K | 38,85 tok/s (`q4_0` KV) / 32,21 tok/s (`q8_0` KV) | 29,08 tok/s (`q8_0` KV) |

La perplejidad de la cuantización mixta (8,1335) supera a la de un `Q5_K_M` completo (8,1487) según la tarjeta. En comprobaciones de perplejidad con `c=2048`, la caché KV `q4_0` da 8,2058 frente a 8,1496 con `q8_0`, con un ahorro de unos 610 MB de VRAM a 32K y un 20,6 % más de velocidad. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: la tarjeta reporta un delta de 4.633 MB a 32K con caché KV `q4_0` y 5.243 MB con `q8_0`, sobre el modelo de 3,28 GB; es decir, alrededor de 8 GB totales o menos con `q4_0` a contexto completo.
- GPU recomendadas: probado explícitamente en una RTX 3050 de portátil con 6 GB a 32K; cabe en GPU de consumo de gama media con al menos 6 GB, preferiblemente 8 GB o más.
- Cabe en GPU de consumo: sí, con `-ngl 99` y flash attention activado.
- Opciones de despliegue: `llama-server` de `llama.cpp` (build b13548 o superior obligatoria; builds antiguas fallan con `unknown model architecture: 'k2-horizon'`), con `--jinja`, `--flash-attn on`, `--cache-type-k q4_0` y `--cache-type-v q4_0`. No se documentan otros motores.
- Rendimiento medido: 38,85 tok/s con caché KV `q4_0` y 32,21 tok/s con `q8_0` a 32K de contexto en la GPU de prueba. La latencia no se reporta.
- Configuración de plantilla obligatoria: `LLAMA_ARG_CHAT_TEMPLATE_KWARGS='{"tool_call_format":"json","reasoning_effort":"low"}'`, `--reasoning-budget 0`, `--no-reasoning-preserve` y `--temp 0.2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indra K2-Horizon-3.7B v2 (este) | 3,7B | 32K | 25/28 (89,3 %), PPL 8,1335 | Apache 2.0 | GGUF en Hugging Face |
| Q4_K_M sin calibrar (variante del mismo repo) | 3,7B | 32K | 23/28 (82,1 %), PPL 8,3511 | Apache 2.0 | GGUF en Hugging Face |
| IFM/K2-Horizon-3.7B (base) | 3,7B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos de ~3,7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos de la misma categoría con datos comparables.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay evaluación ni garantía fuera de ese idioma.
- Modalidad: texto únicamente. Para imágenes hay que combinar con un modelo como Qwen2-VL u OCR.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Alucinación: no hay evaluación de alucinación; la perplejidad y la batería agéntica son las únicas métricas publicadas.
- Contexto: 32.768 tokens es la configuración probada; no se documenta el máximo nativo del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los requisitos de la licencia del modelo base, ya que la tarjeta solo la identifica como Apache 2.0.
- Compatibilidad de motor: requiere `llama.cpp` b13548 o superior; no se documenta soporte en vLLM, Ollama o TGI.
- Plantilla: es necesario pasar exactamente los kwargs usados en entrenamiento (`tool_call_format="json"`, `reasoning_effort="low"`); omitirlos puede degradar el comportamiento de tool calling.
- Datos de entrenamiento limitados (15 sesiones, 340 ejemplos), por lo que el ajuste es estrecho y puede no generalizar bien fuera de tareas agénticas parecidas.
- La etiqueta de parámetros del repositorio no está verificada por el autor; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Mihir1729/indra-k2-horizon-3.7b-v2-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Repositorio GitHub de Indra Setu: https://github.com/Artyfowl1710/indra_Origo-Labs
- Sitio del proyecto y demo: https://artyfowl1710.github.io/indra_Origo-Labs/
