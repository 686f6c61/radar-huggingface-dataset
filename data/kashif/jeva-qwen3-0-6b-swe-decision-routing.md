# kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing

## Resumen

Jeva-Qwen3-0.6B-SWE-Decision-Routing es un adaptador LoRA de enrutamiento de modelos publicado por el usuario kashif sobre el encoder de texto de Qwen3.5-0.8B. No es un modelo generativo: su función es puntuar un conjunto de clasificadores candidatos a partir de una pregunta y ejemplos de comportamiento previo de cada clasificador, devolviendo una distribución de probabilidad sobre ellos. El problema que resuelve es la selección automática de experto (model routing) en pipelines donde varios clasificadores compiten por responder una consulta del dataset SWE-Decision.

El adaptador se entrenó con 1.500 actualizaciones LoRA (6.000 ejemplos) sobre el subconjunto de routing de uchicagobooth/SWE-Decision, partiendo de un modelo Jeva entrenado previamente con 1.000 actualizaciones solo de cabeza. La cabeza de decisión usa mean pooling de anchura 768, una capa y ocho cabezas; el LoRA tiene rango 64, alpha 128 y dropout 0,05.

Es relevante porque demuestra un caso de uso poco habitual de los adaptadores PEFT: en lugar de generar texto, transformar las características del encoder congelado en puntuaciones de enrutamiento calibradas. Aunque el nombre del repositorio hace referencia a la versión anterior Qwen3-0.6B, esta revisión requiere el encoder de Qwen3.5-0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64, alpha 128, dropout 0,05) sobre encoder de texto Qwen3.5-0.8B congelado; cabeza de decisión Jeva con mean pooling de anchura 768, 1 capa y 8 cabezas |
| Parametros totales | no disponible (adaptador LoRA; el encoder base Qwen3.5-0.8B está congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT; tarea FEATURE_EXTRACTION) |

## Arquitectura y entrenamiento

El modelo combina un encoder de texto congelado (Qwen3.5-0.8B, cargado con `dtype=torch.float32` y `attn_implementation="sdpa"`) con un adaptador LoRA de rango 64, alpha 128 y dropout 0,05, más unas proyecciones y una cabeza de decisión Jeva (`JevaForDecision`). La cabeza aplica mean pooling sobre las características del encoder con anchura 768, una capa y ocho cabezas de atención, y produce logits que se normalizan con softmax para obtener una distribución sobre los candidatos en el orden de `criteria`.

El entrenamiento se realizó en dos fases sobre el subconjunto de routing de SWE-Decision. La primera fase comprende 1.000 actualizaciones LoRA con 4.000 filas en streaming, usando AdamW con learning rates pico de 1e-4 para LoRA y 1e-5 para proyecciones y cabeza, y recorte global de gradiente de 1,0. La segunda fase continúa durante 500 actualizaciones con 2.000 filas adicionales muestreadas de 24 shards, con un nuevo esquema AdamW de 100 pasos de warmup y learning rates pico de 2e-5 para LoRA y 2e-6 para proyecciones y cabeza. Ambas fases usan objetivos soft y cuatro filas por actualización del optimizador; cada estado y candidato se codifica por separado a longitud completa. El adaptador se inicializó a partir de un modelo Jeva entrenado con 1.000 actualizaciones solo de cabeza.

## Capacidades

- Enrutamiento entre clasificadores candidatos: devuelve una distribución de probabilidad sobre los candidatos a partir de una pregunta y descripciones de cada clasificador.
- Puntuación por ejemplos de comportamiento: el prompt incluye ejemplos de lo que hace cada clasificador (instrucciones de tipo `choice` con `criteria` por candidato).
- Soporte de múltiples candidatos por consulta: los datos de validación cubren configuraciones con 2, 4 y 8 candidatos.
- No genera respuestas al contenido de la pregunta: solo emite probabilidades de enrutamiento.
- Salida compatible con PEFT (`PeftModel`) y `JevaForDecision`, con el procesador `JevaProcessor`.
- Sin capacidades multilingües declaradas, sin tool calling, sin modo de razonamiento ni visión.

## Casos de uso

- Enrutamiento de consultas de cálculo frente a otras disciplinas: dados dos candidatos especializados (por ejemplo,将它 uno fuerte en cálculo y otro en historia), el modelo asigna mayor probabilidad al candidato adecuado para la pregunta.
- Despacho en pipelines de clasificadores especializados: en un sistema con 4 u 8 clasificadores, se usa la salida softmax para seleccionar o ponderar el experto que responde.
- Evaluación de routers de modelos en investigación: sirve como referencia reproducible con métricas de acuerdo y calibración (cross-entropy y Brier) sobre el dataset SWE-Decision.
- Selección de modelo en arquitecturas multi-agente: una capa de orquestación puede invocar este adaptador antes de llamar al modelo final, reduciendo coste frente a ejecutar todos los candidatos.
- Experimentos de alineación de preferencias en routing: gracias a los objetivos soft y las métricas de calibración, permite estudiar cómo evoluciona la confianza del router con el número de actualizaciones LoRA.
- Prototipado con PEFT y Transformers: sirve como ejemplo de integración de una cabeza de decisión Jeva sobre un encoder congelado, útil como plantilla para otros dominios.

## Benchmarks y rendimiento

| Checkpoint | Actualizaciones LoRA | Acuerdo top-choice | Cross-entropy (nats) | Brier score |
| --- | ---: | ---: | ---: | ---: |
| Versión anterior | 1.000 | 84,38% | 0,63425 | 0,02426 |
| Actual | 1.500 | 84,38% | 0,63477 | 0,02500 |

Resultados sobre 64 filas de validación con dos candidatos.

| Modelo | 2 candidatos | 4 candidatos | 8 candidatos | Acuerdo global | Cross-entropy (nats) | Brier score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen3.5-0.8B solo cabeza | 63,39% | 38,10% | 21,43% | 40,97% | 1,3767 | 0,07128 |
| LoRA paso 400 | 79,17% | 62,50% | 41,67% | 61,11% | 1,3162 | 0,03714 |
| LoRA paso 600 | 76,49% | 61,90% | 40,77% | 59,72% | 1,3141 | 0,03677 |
| LoRA paso 1.000 | 80,06% | 64,58% | 45,83% | 63,49% | 1,3089 | 0,03385 |

La segunda tabla corresponde únicamente a checkpoints anteriores sobre una muestra balanceada de 1.008 filas de validación con 369 preguntas distintas; el adaptador de 1.500 actualizaciones no se ha evaluado sobre esa muestra.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El cargado de referencia usa `dtype=torch.float32` sobre un encoder de 0,8B, lo que implica aproximadamente 3,2 GB solo para los pesos del encoder (más activaciones y la cabeza de decisión).
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos ~4-8 GB de VRAM debería poder cargar el modelo en fp32 o fp16.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de gama media como RTX 3060/4060 con cuantización o en fp16, aunque el autor no lo documenta.
- Opciones de despliegue: Transformers (build con soporte Jeva) y PEFT; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (acuerdo global, 2/4/8 candidatos) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Jeva-Qwen3-0.6B-SWE-Decision-Routing (actual, 1.500 LoRA) | no disponible | no disponible | 84,38% en 2 candidatos (64 filas); sin evaluación en 4/8 | apache-2.0 | Hugging Face |
| Jeva-Qwen3-0.6B-SWE-Decision-Routing (1.000 LoRA) | no disponible | no disponible | 80,06% / 64,58% / 45,83% (1.008 filas) | apache-2.0 | Hugging Face (revisión anterior) |
| Qwen3.5-0.8B cabeza solo | no disponible | no disponible | 63,39% / 38,10% / 21,43% (1.008 filas) | apache-2.0 | Hugging Face |

No se han identificado otros routers comparables en la información disponible.

## Limitaciones y advertencias

- El modelo no genera respuestas: solo produce una distribución de probabilidades sobre candidatos. No debe usarse como sustituto de un modelo de lenguaje.
- Los resultados de validación miden acuerdo de enrutamiento, no precisión downstream de las respuestas ni rendimiento en el test completo.
- Las filas de validación usadas no entrenan abstención: el modelo no está diseñado para rechazar preguntas fuera de distribución.
- El adaptador de 1.500 actualizaciones no ha sido evaluado sobre la muestra balanceada de 1.008 filas; solo sobre 64 filas con dos candidatos, donde el acuerdo no mejora respecto al checkpoint de 1.000 y la loss empeora ligeramente.
- Requiere un build específico de Transformers con soporte Jeva (commit 5c84282 en el fork de kashif) y PEFT 0.21.3.dev0; no funciona con versiones estándar sin ese soporte.
- El nombre del repositorio puede inducir a error: esta revisión exige el encoder Qwen3.5-0.8B, no Qwen3-0.6B.
- Sesgos y comportamiento multilingüe: no documentados.
- Restricciones de licencia: Apache 2.0; el uso comercial está permitido, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing
- Revisión anterior (Qwen3-0.6B): https://huggingface.co/kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing/tree/c07cfc7c24a610293157c2cfa883777551d51e58
- Checkpoint 1.000 LoRA: https://huggingface.co/kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing/tree/64bd4a4d4f33d1aaef6af6652eb285e94a338f0f
- Checkpoint LoRA paso 400: https://huggingface.co/kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing/tree/3591ddcb8e479c086accd6fdb3f1ea31ded2a624
- PR de強化soporte Jeva en Transformers: https://github.com/huggingface/transformers/pull/50614
- Commit de entrenamiento (Transformers): https://github.com/kashif/transformers/commit/5c8428271bbdbb8af9402835bbb8e97ebc6f3dd4
- Dataset: https://huggingface.co/datasets/uchicagobooth/SWE-Decision
