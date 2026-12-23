# ExemplumLab/qwen2.5-1.5b-ops-json-distill-v1

## Resumen

`ExemplumLab/qwen2.5-1.5b-ops-json-distill-v1` es un adaptador LoRA (PEFT) de ámbito específico entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct` por ExemplumLab. No es un modelo completo, sino un adaptador de 0,1 GB que debe cargarse sobre el modelo base fijado en la revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.

El adaptador está destilado para cinco flujos estructurados: extracción estructurada, enrutamiento semántico, análisis de logs, recuperación de API HTTP y planificación de tareas. El objetivo es disponer de un único adaptador compacto que cubra los cinco flujos JSON y de uso de herramientas en despliegues locales, siempre que el esquema objetivo y el formato de respuesta se incluyan en el prompt.

La relevancia práctica reside en su tamaño reducido (1,5 mil millones de parámetros en el base, adaptador de 0,1 GB) y en que la model card publica evidencia de evaluación determinista por paquete, con mejoras sustanciales frente al base en los cinco flujos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA PEFT sobre el modelo base |
| Parametros totales | 1,5 mil millones (modelo base); adaptador LoRA de 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (según model card); no se incluyen pesos fusionados, GGUF ni MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer denso de 1,5 mil millones de parámetros. El método declarado es destilación (`distill`) con una receta denominada `ops-json-distill-qwen25-1p5b-v1` y el paquete de entrenamiento `ops-json-distill-basics`.

El conjunto de entrenamiento consta de 2250 ejemplos con 750 de validación (SHA-256 del dataset `95eb3c1c627e071640fe1ddf718fb8f4ab616452ee670f38f1849b3b6c9c64a0`; SHA-256 de validación `0374ca42f1522186a63df99942f32d167e84c1eb05c92324b09529e25965c241`). El calendario de ajuste fino es de 150 pasos con tasa de aprendizaje 0,0001. No se detallan innovaciones técnicas adicionales como decodificación especulativa ni atención lineal. La evaluación se realizó con bf16 y vLLM 0.35.

## Capacidades

- Extracción estructurada de información en JSON a partir de texto, con esquema proporcionado en el prompt.
- Enrutamiento semántico: asignación de consultas a categorías o destinos definidos.
- Análisis y parseo de logs hacia estructuras JSON.
- Recuperación de API HTTP: reconstrucción de llamadas a API a partir de descripciones.
- Planificación de tareas en formato estructurado.
- Generación de texto y uso de herramientas en el ámbito de los cinco flujos anteriores.
- No es un modelo de chat generalista; las capacidades fuera de estos flujos no están garantizadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción estructurada en pipelines de ingestión: el adaptador convierte texto no estructurado en JSON conforme a un esquema dado, lo que permite alimentar bases de datos o colas de eventos sin postprocesado heurístico. Adecuado por su tamaño reducido y su evaluación específica en `structured-extraction` (24/30 frente a 7/30 del base).
- Enrutamiento semántico de consultas: clasificación de peticiones entrantes hacia el destino correcto (equipo, cola, endpoint) mediante un esquema de categorías en el prompt. Es el flujo con mejor resultado (28/30, 93,3 %).
- Parseo de logs en infraestructura: normalización de líneas de log heterogéneas a JSON para su indexación o alertado, con mejora de 7/30 a 24/30 frente al base.
- Reconstrucción de llamadas HTTP: generación de peticiones HTTP estructuradas (método, ruta, cabeceras, cuerpo) a partir de descripciones en lenguaje natural, útil en asistentes de integración y pruebas de API (24/30 frente a 0/30 del base).
- Planificación de tareas en agentes locales: descomposición de objetivos en pasos estructurados para orquestadores ligeros que se ejecutan en hardware modesto (17/30, 56,7 %).
- Despliegue local con un único adaptador: al cubrir los cinco flujos con un solo adaptador de 0,1 GB sobre un base de 1,5B, simplifica el mantenimiento de servicios que necesitan varias tareas JSON sin cargar modelos separados.

## Benchmarks y rendimiento

Evidencia de desarrollo publicada por el autor (conjuntos de 30 casos por paquete; el base corresponde a una repetición emparejada en bf16 con vLLM 0.35):

| Paquete | Versión | Base | Adaptador | Tasa adaptador | p50 base | p50 adaptador |
|---|---|---|---:|---:|---:|---:|
| `structured-extraction` | `2027-01` | 7/30 | 24/30 | 80,0 % | 1880 ms | 2371 ms |
| `semantic-match` | `2027-01` | 8/30 | 28/30 | 93,3 % | 1351 ms | 1289 ms |
| `log-parsing` | `2027-01` | 7/30 | 24/30 | 80,0 % | 1983 ms | 1841 ms |
| `http-api` | `2027-01` | 0/30 | 24/30 | 80,0 % | 2025 ms | 1533 ms |
| `planning` | `2027-01` | 6/30 | 17/30 | 56,7 % | 3128 ms | 1843 ms |

Los cinco paquetes figuran como verificados. La evidencia sellada es solo de recuento y no se incluye en la publicación. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un base de 1,5B en bf16 el peso ronda los 3 GB, más el adaptador de 0,1 GB y la caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en bf16; no se aportan cifras oficiales.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained`); la evaluación se realizó con vLLM 0.35. No se incluyen pesos fusionados, GGUF ni MLX, por lo que llama.cpp u Ollama requerirían fusionar el adaptador previamente.
- Latencia y throughput: p50 por paquete entre 1289 ms y 2371 ms en la evaluación de desarrollo; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ExemplumLab/qwen2.5-1.5b-ops-json-distill-v1` | 1,5B (base) + adaptador LoRA | No disponible | Adaptador JSON/tareas sobre Qwen2.5-1.5B-Instruct | Apache 2.0 | Adaptador PEFT en Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | No disponible en esta ficha | Modelo base instructivo generalista | Apache 2.0 | Pesos completos en Hugging Face |
| Alternativas de 1,5B para JSON estructurado | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el base muestra mejoras de 17 a 24 puntos porcentuales en los cinco paquetes evaluados, a costa de un aumento de latencia p50 en `structured-extraction` (1880 ms a 2371 ms) y mejoras de latencia en el resto. No se dispone de datos de otros adaptadores comparables.

## Limitaciones y advertencias

- Es un adaptador de ámbito de tarea, no un modelo de chat general; su uso fuera de los cinco flujos declarados no está respaldado.
- Las puntuaciones publicadas son mediciones deterministas de paquetes de desarrollo (30 casos cada uno), no afirmaciones de capacidad general; la evidencia sellada no se incluye.
- Es una publicación solo de adaptador: no hay pesos fusionados, GGUF ni MLX en esta versión.
- Requiere el modelo base fijado en la revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306` y su licencia.
- Debe validarse con los propios prompts, esquemas y entorno de ejecución antes de desplegar.
- Riesgo de alucinación en salidas JSON no conforme al esquema si el prompt no incluye el esquema y el formato de respuesta.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, uso comercial permitido sujeto a los términos de la licencia y a la del modelo base.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/qwen2.5-1.5b-ops-json-distill-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
