# MubitLabs/banyan-evalgen

## Resumen

Banyan EvalGen es un repositorio de investigación publicado por MubitLabs que acompaña a un estudio sobre la generación automática de conjuntos de test de casos límite (edge cases) para clasificadores de verificación de políticas. El objetivo es producir casos cuyas etiquetas sean correctas y cuyos hechos se sitúen cerca de una frontera de política, de modo que sirvan para evaluar de forma fiable al clasificador Banyan Sapling, un modelo MoE de 23B parámetros. El repositorio no contiene un modelo único, sino dos generadores construidos sobre la columna vertebral podada de Sapling (Qwen3-30B-A3B recortado a 96 de 128 expertos por capa, ~23B parámetros) más los conjuntos de benchmark resultantes y el código del pipeline.

El hallazgo principal del trabajo es que el mejor generador no es el backbone podado, sino el modelo abierto gpt-oss-120b en su versión estándar, y que la mayor mejora proviene del auto-filtrado en inferencia: cada caso se relee tres veces en contextos frescos y se etiqueta sin acceso a la etiqueta pretendida, conservándose solo cuando los tres votos coinciden. Este filtro eleva la validez, según el juez Claude Sonnet 5.5, del 80% al 96% (±3) reteniendo el 59% de los casos.

El interés actual del repositorio es metodológico y práctico: documenta con detalle fases de poda, destilación, SFT y DPO, y publica conjuntos de test listos para usar (124 casos edge, 292 casos válidos y 300 casos donde Sapling falla) junto con el informe completo en PDF y el log de ejecución de cada fase.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-30B-A3B podado a 96 de 128 expertos por capa); el generador recomendado externo es gpt-oss-120b |
| Parámetros totales | ~23B en el backbone podado; gpt-oss-120b en el generador recomendado |
| Parámetros activos | no disponible (el modelo base Qwen3-30B-A3B es MoE con activación parcial; el número activo tras la poda no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos del backbone se publican en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (backbone bf16, ~47 GB); adaptador LoRA r=32 en formato PEFT |

## Arquitectura y entrenamiento

El backbone generador es Qwen3-30B-A3B-Instruct-2507 recortado a la rebanada de expertos que usa Banyan Sapling (96 de 128 expertos por capa), lo que reduce el modelo a aproximadamente 23B parámetros. La poda por sí sola degrada la generación: la rebanada de expertos conserva el 91% de los casos "facts-first" frente al 30B original, y una fase de "healing" mediante destilación desde el modelo completo de 30B recupera hasta el 99%. Sobre ese backbone curado se entrena un adaptador LoRA (r=32) con SFT sobre los aciertos de puntos débiles de Sapling, dando lugar al mejor generador del backbone.

El pipeline completo incluye fases de poda, destilación, SFT y DPO, documentadas en `evalgen/FINETUNE_STATUS.md` y en `PRUNE_PLAN.md`. La innovación central no es arquitectónica sino de inferencia: el auto-filtrado por votación (3 lecturas independientes en contextos frescos, sin acceso a la etiqueta pretendida) y una prueba de frontera adicional en cada voto. El informe señala que el ajuste fino de gpt-oss-120b sobre sus propias salidas juzgadas no aporta ganancia fiable, mientras que subir su esfuerzo de razonamiento sí mejora la validez en 6,6 puntos (±4,2) y la tasa de acierto en puntos débiles en 3,8 puntos (±3,0).

## Capacidades

- Generación de casos de test sintéticos para clasificadores de verificación de políticas, con etiquetas y hechos cercanos a la frontera de la política.
- Auto-verificación por votación múltiple: relectura del caso en contextos independientes y descarte si los votos no coinciden.
- Prueba de frontera integrada en cada voto para distinguir casos válidos de casos válidos y genuinamente límite.
- Detección de puntos débiles: generación de casos que hacen errar al clasificador bajo evaluación.
- Taxonomía de edge cases y mutación de casos dentro del paquete Python `evalgen`.
- Juicio con modelo separado (`--judge` / `--judge-url`) para verificación cruzada de etiquetas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada del modelo; el pipeline sí ejecuta un flujo multi-fase.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de razonamiento configurable en el generador externo gpt-oss-120b (`reasoning_effort=high`), que mejora la validez de los casos generados.

## Casos de uso

- Evaluación de clasificadores de políticas: generar conjuntos de test con etiquetas verificadas para medir la precisión real de un clasificador de cumplimiento normativo, usando el filtro de 3 votos para garantizar validez alta (96% ±3).
- Auditoría de fronteras de decisión: producir casos que se sitúan justo en el límite de una política (por ejemplo, contenido permitido frente a prohibido) para detectar si el clasificador distingue matices; el filtro de frontera retiene el 25% de los casos con un 77% ±7 de casos válidos y límite.
- Detección de puntos débiles en producción: usar `benchmarks/sapling_weakspots.jsonl` (300 casos donde Sapling falla, con sus predicciones) para priorizar mejoras del clasificador o para regresión antes de desplegar una nueva versión.
- Construcción de datasets sintéticos etiquetados: el pipeline `edgegen.py` genera `kept.jsonl` (casos que pasan todos los votos) y `all.jsonl` (todos los casos con sus votos), reutilizables como datos de entrenamiento o validación en dominios de verificación de políticas.
- Investigación en destilación y poda de MoE: el repositorio documenta el recorte de 128 a 96 expertos y la recuperación por destilación (91% a 99% de retención), útil como referencia para comprimir modelos MoE sin perder calidad generativa.
- Verificación cruzada con juez externo: configurar un modelo juez distinto del generador (`--judge`) para medir la calidad de etiquetas de forma independiente, tal como se hizo con Claude Sonnet 5.5 en el estudio.
- Despliegue de generadores auto-filtrados en pipelines de CI: servir gpt-oss-120b con vLLM en un puerto dedicado y ejecutar `edgegen.py` como paso de generación de tests antes de validar un clasificador actualizado.

## Benchmarks y rendimiento

Resultados del generador sobre políticas reservadas (held-out), con validez juzgada por Claude Sonnet 5.5:

| Generador | Retenido | Válidos | Válidos y edge case |
|---|---|---|---|
| gpt-oss-120b, razonamiento por defecto | 100% | 74% | — |
| gpt-oss-120b, `reasoning_effort=high` | 100% | 80% | — |
| + auto-chequeo de 3 votos (P9) | 59% | 96% ±3 | — |
| + prueba de frontera en cada voto (P10, por defecto) | 25% | 91% ±5 | 77% ±7 (84% sin sondas de paráfrasis) |

Retención del generador sobre backbone Sapling (96 expertos) frente al 30B original:

| Configuración | Casos facts-first retenidos |
|---|---|
| Solo rebanada de expertos | 91% |
| Rebanada + healing por destilación | 99% |

Tasa de acierto en puntos débiles (proporción de casos generados que hacen errar a Sapling, P6): base 24B 11,7%; task-tuned 24B (sft3) 15,4%; gpt-oss-120b 14,8%.

Rendimiento de Banyan Sapling sobre los conjuntos publicados: 37,9% de precisión en los 95 casos edge confirmados por Claude y 30,6% en los 144 casos válidos confirmados. El clasificador etiqueta casi todos los casos como `insufficient_information` (acierta los 31 casos edge de ese tipo, 5 de 29 violaciones y 0 de 35 soportados), y su estado calibrado es `unsure` en todos los casos.

## Requisitos de hardware

- El backbone podado se publica en bf16 con ~47 GB, por lo que la inferencia completa requiere al menos una GPU de 48 GB (A100 80GB, H100 80GB, L40S 48GB) o reparto en varias GPU con `device_map="auto"`.
- El generador recomendado, gpt-oss-120b, es considerablemente mayor; su servicio con vLLM requiere hardware de clase servidor con memoria agregada suficiente para el modelo completo (no se detalla en la información disponible).
- En GPU de consumo: el backbone de ~23B en bf16 no cabe en tarjetas de 24 GB; con cuantización a 8 o 4 bits podría caber en RTX 4090 (24 GB) o RTX 3090, aunque no se documentan recetas de cuantización en el repositorio.
- Opciones de despliegue: vLLM para gpt-oss-120b (`vllm serve openai/gpt-oss-120b --port 8011`); Transformers con PEFT para el backbone y el adaptador LoRA; descarga previa con `hf download MubitLabs/banyan-evalgen --include "models/*"`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Función en el estudio | Disponibilidad |
|---|---|---|---|---|---|
| Banyan EvalGen (backbone podado + LoRA) | ~23B (MoE, 96/128 expertos) | no disponible | apache-2.0 | Generador de casos sobre backbone de Sapling; mejor backbone tras healing y SFT | Hugging Face (este repo) |
| gpt-oss-120b | 120B (MoE) | no disponible | no disponible en la información | Generador recomendado; mejor validez sin ajuste fino | `openai/gpt-oss-120b` |
| Banyan Sapling | 23B (MoE) | no disponible | no disponible en la información | Clasificador bajo evaluación | `MubitLabs/banyan-sapling` |
| Qwen3-30B-A3B-Instruct-2507 | 30B (MoE, 128 expertos) | no disponible | no disponible en la información | Modelo padre del backbone | no disponible en esta información |

## Limitaciones y advertencias

- El repositorio es material de investigación, no un modelo listo para producción: incluye pesos, adaptadores, código y benchmarks, pero no una API de inferencia estable.
- El modelo solo soporta inglés; cualquier uso en otros idiomas queda fuera de lo validado.
- La validez de las etiquetas se midió con un juez externo (Claude Sonnet 5.5); no se documenta una validación humana independiente, por lo que la calidad reportada depende del juez utilizado.
- El ajuste fino de gpt-oss-120b sobre sus propias salidas juzgadas no produjo ganancia fiable, lo que sugiere cuidado al reentrenar generadores con datos auto-etiquetados.
- El filtro de 3 votos descarta el 41% de los casos y el filtro de frontera retiene solo el 25%, con un coste de inferencia triple por caso generado.
- Banyan Sapling muestra un sesgo claro hacia la etiqueta `insufficient_information` y estado `unsure` en todos los casos, lo que limita su utilidad como clasificador calibrado en los conjuntos publicados.
- Riesgo de alucinación en los casos generados: el propio estudio mide que entre el 4% y el 20% de los casos no superan la validación según el filtro aplicado.
- Licencia apache-2.0 para los artefactos del repositorio; las licencias de gpt-oss-120b, Qwen3-30B-A3B y banyan-sapling deben verificarse por separado antes de uso comercial.
- No se documentan longitudes de contexto ni recetas de cuantización, lo que complica planificar el despliegue en hardware limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MubitLabs/banyan-evalgen
- Clasificador bajo evaluación: https://huggingface.co/MubitLabs/banyan-sapling
- Generador recomendado: https://huggingface.co/openai/gpt-oss-120b
- Informe completo: `report/report.pdf` (dentro del repositorio)
- Conjuntos de benchmark: `benchmarks/README.md` (dentro del repositorio)
- Log de fases de entrenamiento: `evalgen/FINETUNE_STATUS.md` (dentro del repositorio)
- Plan de poda: `PRUNE_PLAN.md` (dentro del repositorio)
