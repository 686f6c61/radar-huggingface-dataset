# minimodels-ai/minimodels-fusion

## Resumen

Minimodels Fusion es un checkpoint de decisión fusionado de 31B desarrollado por minimodels-ai, construido a partir de dos modelos base: MachinePulseAI/karpo-decision-31B (derivado de google/gemma-4-31B-it) y PelaAI/KnowLine-31B-Gen2. El modelo resuelve tareas de clasificación y decisión estructurada mediante una cabeza de lectura (readout) y temperaturas de calibración específicas (T = 1.5 para choice, noul y score), sirviéndose a través de un servidor de inferencia propio denominado Minimodels Skyfall.

La relevancia actual del modelo radica en su rendimiento en el suite público Decision Index 0.3 (140.620 filas), donde obtiene un balanced_skill de 75.14 y un balanced_raw de 81.01, con cobertura del 100% sobre 43 benchmarks en 5 áreas. Con 31.273 millones de parámetros en pesos completos y un contexto máximo indicado de 49.152, se posiciona como una alternativa especializada para sistemas de decisión automatizada de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (checkpoint fusionado con cabeza de decisión readout) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 49.152 (MAX_LEN indicado en el servidor Skyfall) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (readout.safetensors incluido) |

## Arquitectura y entrenamiento

Minimodels Fusion es un checkpoint de decisión fusionado (fused 31B decision checkpoint) que integra componentes de MachinePulseAI/karpo-decision-31B, construido sobre google/gemma-4-31B-it, y de PelaAI/KnowLine-31B-Gen2. La arquitectura base es un transformer derivado de Gemma 4 con una cabeza de lectura de decisión y una configuración de calibración específica (T = {choice: 1.5, noul: 1.5, score: 1.5}) guardada en configs/calibration.json.

El modelo incorpora atención global con online-softmax por bloques (tiled) para entradas superiores a 12.288 tokens (bloques de 128×1024 para nk > 24.576), lo que actúa como innovación técnica destacada para mantener la fiabilidad en contexto largo: 999/1.000 llamadas exitosas en la muestra serial de 1.000 llamadas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; estos datos se consideran no disponibles. La calibración proporcionada reporta un Brier de 0.0626 y una NLL de 0.1406 sobre 7.476 preguntas evaluadas.

## Capacidades

- Clasificación de texto y decisión estructurada (pipeline text-classification), con salidas calibradas de choice, noul y score.
- Evaluación sobre 5 áreas (tools, retrieval, language, arts, knowledge) y 43 benchmarks.
- Contexto de hasta 49.152 tokens gracias a la atención global con online-softmax por bloques.
- Razonamiento multi-paso orientado a decisiones, según el Decision Index 0.3 public suite.
- Capacidad de decisión en tareas de herramientas (tools) con 88.70% de skill y 90.19% raw.
- Capacidad de recuperación (retrieval) con 77.04% de skill y 81.46% raw.
- Capacidades lingüísticas (language) con 77.06% de skill y 84.05% raw.
- No se documentan capacidades de visión, audio, tool calling ni agentes de forma explícita en la información disponible.

## Casos de uso

- Clasificación de documentos en pipelines de producción: usar la cabeza de decisión y las salidas calibradas (T = 1.5) para asignar etiquetas fiables con probabilidades interpretables en procesos de triaje documental.
- Sistemas de enrutamiento de consultas: aprovechar el contexto de 49.152 tokens para recibir conversaciones o documentos largos y decidir la siguiente acción o especialista destino.
- Evaluación automática de calidad de respuestas: emplear la modalidad de score calibrado para puntuar salidas de otros modelos y construir un evaluador interno con baja varianza (NLL 0.1406, Brier 0.0626).
- Selección entre candidatos en RAG: integrar el modelo como decisor final tras la recuperación, usando el área retrieval (77.04% skill) para ordenar y filtrar fragmentos recuperados.
- Investigación sobre calibración y fiabilidad: utilizar la muestra de 1.000 llamadas y los datos de NLL/Brier como base reproducible para estudios de calibración en modelos de 31B.
- Automatización de preguntas de opción múltiple: la muestra de 7.476 preguntas graduadas con 84.54% de precisión soporta su uso como evaluador o generador de respuestas en entornos de benchmark.
- Despliegue en infraestructura Blackwell: usar el servidor Skyfall en contenedor con endpoint POST /v1/systemone para servicios con requisitos de latencia p50 de 125,72 ms en la suite completa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Index 0.3 Public (balanced_skill) | 75.14 |
| Balanced Raw | 81.01 |
| Breadth Skill | 74.75 |
| Completados | 140.178 puntuables (100% de cobertura, 0 errores) |
| Precisión en muestra de 1.000 llamadas | 6.320 / 7.476 (84.54%) |
| NLL | 0.1406 |
| Brier | 0.0626 |
| Fiabilidad (muestra 1.000 llamadas) | 999 / 1.000 (99.9%) |
| Latencia p50 (suite completa, mix GCP/Vast/HF RTX PRO 6000) | 125,72 ms |
| Latencia p80 / p95 / p99 / media (suite completa) | 396,04 ms / 1.000,01 ms / 3.696,22 ms / 384,63 ms |
| Latencia p50 (muestra 1.000 llamadas) | 166,3 ms |
| Latencia p80 / p95 / media (muestra 1.000 llamadas) | 888,3 ms / 3.548,1 ms / 737,8 ms |

Desglose por área del Decision Index 0.3:

| Area | Benchmarks (n) | Skill | Raw | Cobertura |
|---|---:|---:|---:|---:|
| tools | 5 | 88.70% | 90.19% | 100.00% |
| retrieval | 6 | 77.04% | 81.46% | 100.00% |
| language | 9 | 77.06% | 84.05% | 100.00% |
| arts | 6 | 67.79% | 80.43% | 100.00% |
| knowledge | 11 | 64.98% | 71.34% | 100.00% |

Comparación declarada por el autor:
- Media en 36 benchmarks frente a karpo-decision-31B: 79.90% vs 79.86% (+0,04 pp).
- Media en 36 benchmarks frente a KnowLine 31B Gen2: 79.90% vs 78.28% (+1,61 pp).

## Requisitos de hardware

- VRAM activa: 57,18 GiB; pico: 68,60 GiB (prompts estándar, según la model card).
- GPU utilizadas en la medición: RTX PRO 6000 (Blackwell, compute_cap == 12.0); la model card indica despliegue sobre RTX Blackwell.
- No cabe en GPU de consumo: los requisitos de 57-68 GiB de VRAM exceden las capacidades de tarjetas como RTX 4090 (24 GiB). Las opciones de consumo no están documentadas.
- Opciones de despliegue: servidor Minimodels Skyfall autónomo, servido dentro de un contenedor Docker.
- Comandos documentados: `docker build --platform linux/amd64 -t minimodels-fusion .` y `docker run --rm --gpus all -p 127.0.0.1:8000:8000 minimodels-fusion`, esperando `GET /health` con `"ready": true` y enviando peticiones a `POST /v1/systemone` en el puerto 8000.
- No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 125,72 ms con mix de proveedores GCP/Vast/HF (suite completa) y p50 de 166,3 ms en una única RTX PRO 6000 con muestra serial de 1.000 llamadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 36 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/minimodels-fusion | 31,27B | 49.152 | 79.90% | Apache 2.0 | Hugging Face (103 descargas) |
| karpo-decision-31B | no disponible | no disponible | 79.86% | no disponible | no disponible |
| PelaAI/KnowLine-31B-Gen2 | no disponible | no disponible | 78.28% | Apache 2.0 | no disponible |
| google/gemma-4-31B-it | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; se recomienda evaluar sesgos propios del modelo base Gemma 4.
- Riesgo de alucinación inherente a modelos de 31B; la calibración reduce la incertidumbre (Brier 0.0626) pero no elimina errores en conocimiento (área knowledge: 64,98% de skill, la más baja del desglose).
- La lista de idiomas soportados figura como no disponible; no se puede asumir cobertura multilingüe.
- El despliegue documentado depende exclusivamente del servidor Skyfall y de Docker sobre RTX Blackwell (compute_cap == 12.0); otras plataformas no están soportadas según la información disponible.
- La atención global con online-softmax por bloques solo entra en funcionamiento para entradas largas (nk > 12.288 y nk > 24.576); en la muestra de 1.000 llamadas se reportó 1 fallo (999/1.000), lo que indica un porcentaje no nulo de errores en contextos largos.
- Aunque la licencia es Apache 2.0, el uso comercial requiere revisar NOTICES.md por las atribuciones de los componentes.
- El modelo está diseñado para clasificación y decisión; no debe asumirse generación libre de texto ni capacidades de visión o audio.
- La model card no documenta cuantizaciones; el despliegue completo requiere 57-68 GiB de VRAM, lo que restringe su uso a infraestructura profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minimodels-ai/minimodels-fusion
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo componente: https://huggingface.co/PelaAI/KnowLine-31B-Gen2
- Gemma base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache 2.0, NOTICES.md y archivo configs/calibration.json: disponibles en el repositorio del modelo en Hugging Face
- Cuenta en X/Twitter: @minimodels-ai
