# KC-Informatics/Rook-26B

## Resumen

Rook-26B es una variante podada del modelo Gemma 4 26B-A4B-it de Google, publicada por KC-Informatics. Se trata de un transformer de arquitectura mixture-of-experts (MoE) en el que cada capa contiene 128 redes especialistas y un router que selecciona 8 de ellas por token. El autor aplicó la técnica REAP (router-weighted expert activation pruning, arXiv:2510.13999) para eliminar los 20 especialistas menos utilizados de cada una de las 30 capas, dejando 108 especialistas por capa sin ningún reentrenamiento posterior.

El modelo parte del checkpoint cuantizado en FP8 dinámico de Red Hat AI (`RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic`), que a su vez deriva de `google/gemma-4-26B-A4B-it`. El resultado es un artefacto de 25,1 GB frente a los 28,6 GB del original (3,6 GB menos) y con 22.974.008.310 parámetros totales según los safetensors. Al mantener la selección de 8 especialistas por token, la velocidad de inferencia se mantiene prácticamente igual: 128 tokens por segundo frente a 131 del original en una A100 de 40 GB sin modelo borrador.

La relevancia de esta ficha radica en que documenta un caso de podado de MoE sin fine-tuning sobre un modelo multimodal (image-text-to-text) y con licencia Gemma, además de incluir un helper (`nudge.py`) para forzar la conclusión cuando el modelo agota su presupuesto de razonamiento. Es un ejemplo útil para evaluar si el podado de especialistas es una vía viable de reducción de tamaño en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal, base Gemma 4 26B-A4B-it |
| Parametros totales | 22.974.008.310 (22,97 B) |
| Parametros activos | 8 especialistas de 108 por capa (arquitectura A4B del modelo base; activos no disponibles en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinámico (checkpoint de partida); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 30 capas, cada una con 128 especialistas y un router que activa 8 por token. Rook-26B reduce ese número a 108 especialistas por capa tras aplicar REAP una sola vez con un ratio del 15 %. La saliencia de cada especialista se calculó como el producto del peso del router por la norma de la salida del especialista, medida sobre 16 prompts de calibración variados. Las listas de especialistas eliminados por capa están en `reap_prune_meta.json`. No hubo ningún tipo de entrenamiento, fine-tuning, RLHF ni DPO tras el podado: la atención, las capas compartidas y los pesos de visión quedan intactos respecto al checkpoint FP8 de Red Hat AI.

La innovación técnica principal es precisamente la ausencia de reentrenamiento: el podado se aplica sobre un checkpoint ya cuantizado en FP8 y el `num_experts` del config se ajusta a 108. El modelo conserva la naturaleza multimodal image-text-to-text del Gemma 4 original y mantiene el modo de razonamiento (thinking mode) con etiquetas think, tal como se deduce del uso de `--reasoning-parser gemma4` en el comando de vLLM. El autor incluye además `nudge.py`, un proxy (Apache 2.0) que detecta cuando el modelo agota su presupuesto de pensamiento sin responder y le pide una conclusión; según la model card, pasa de 119 a 132 aciertos sobre 180 preguntas.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) y parser específico `gemma4` en vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del Gemma 4 base.
- Tool calling y function calling: el comando de despliegue habilita `--enable-auto-tool-choice` y `--tool-call-parser gemma4`.
- Razonamiento multi-paso y seguimiento estricto de instrucciones (28 de 30 en IFEval según el autor).
- Capacidades matemáticas y de código (15 de 30 en AIME 2026 y 25 de 40 en LiveCodeBench v6).
- Manejo de documentos largos (12 de 20 en AA-LCR).
- Capacidades multilingües: la model card solo declara inglés (`en`).

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con tool calling habilitado en vLLM, lo que permite consultar sistemas internos (pedidos, estado de cuenta) sin salir del bucle conversacional. Su rendimiento en IFEval (28/30) indica un seguimiento fiable de políticas de respuesta.
- **Generación de código en producción**: con 25/40 en LiveCodeBench v6 y soporte de function calling, puede integrarse en pipelines de CI/CD para sugerir parches, generar tests o invocar herramientas de build mediante el parser `gemma4`.
- **Asistente de razonamiento con documentos largos**: los 12/20 en AA-LCR permiten usarlo en resúmenes y preguntas sobre informes extensos, aunque conviene validar la calidad en el dominio concreto antes de desplegarlo.
- **Automatización de tareas con agentes**: el modo de pensamiento y el helper `nudge.py` permiten construir agentes multi-paso que concluyan cuando se agota el presupuesto de razonamiento, evitando respuestas truncadas.
- **Análisis de imágenes en flujos documentales**: al conservar los pesos de visión del Gemma 4, puede extraer texto y estructura de capturas, formularios o diagramas en un pipeline image-text-to-text.
- **Despliegue en hardware de 40 GB**: el tamaño reducido (25,1 GB) y la cuantización FP8 permiten servirlo en una A100 de 40 GB con `--gpu-memory-utilization 0.90`, lo que abarata el coste frente al original de 28,6 GB.
- **Evaluación comparativa de podado de MoE**: útil como caso de estudio para equipos que quieran medir la pérdida de calidad al eliminar especialistas sin reentrenar, con los scripts de evaluación del autor como referencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 180 preguntas públicas, un intento por pregunta y corrección automática:

| Prueba | Rook-26B | Gemma 4 26B Heretic (4-bit comunidad) | DeepSeek V4.1 Flash (671B) |
|---|---:|---:|---:|
| Ciencia (GPQA Diamond, 60) | 47 | 32 | 55 |
| Matemáticas (AIME 2026, 30) | 15 | 16 | 27 |
| Código (LiveCodeBench v6, 40) | 25 | 20 | 29 |
| Instrucciones (IFEval, 30) | 28 | 25 | 26 |
| Documentos largos (AA-LCR, 20) | 12 | 6 | 17 |
| **Total (180)** | **127** | **99** | **154** |

Comparación directa pregunta a pregunta frente al build 4-bit de la comunidad: Rook acertó 39 que el otro falló, y el otro acertó 11 que Rook falló (test exacto pareado, p = 0,0001). Velocidad: 128 tokens/s en A100 de 40 GB sin modelo borrador, frente a 131 tokens/s del Gemma 4 26B FP8 original. El helper `nudge.py` eleva el total de 119 a 132 aciertos sobre 180 en el modelo Crow (variante hermana), según la model card.

## Requisitos de hardware

- **VRAM estimada**: el repo pesa 25,1 GB en FP8; con overhead de KV cache y activaciones, se recomienda al menos 40 GB para `--gpu-memory-utilization 0.90`.
- **GPU recomendadas**: A100 40 GB (validada por el autor), H100 80 GB para mayor margen de contexto y concurrencia.
- **Consumer GPU**: no cabe en GPUs de consumo de 24 GB (RTX 4090) en FP8 sin cuantización adicional; sería necesario un build GGUF/4-bit no publicado por el autor.
- **Despliegue**: vLLM 0.34 o superior con `--trust-remote-code`, `--reasoning-parser gemma4`, `--enable-auto-tool-choice` y `--tool-call-parser gemma4`. Compatible con transformers y con endpoints compatibles (tag `endpoints_compatible`).
- **Latencia y throughput**: 128 tokens/s en A100 40 GB sin modelo borrador, según el autor.
- **Helper opcional**: `nudge.py` se ejecuta como proxy en un puerto aparte (`python nudge.py --upstream http://127.0.0.1:8000 --port 8001`) y la aplicación apunta a `http://127.0.0.1:8001/v1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Especialistas/capa | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rook-26B | 22,97 B | 108 (8 activos) | no disponible | Gemma | Hugging Face, FP8 |
| Gemma 4 26B-A4B-it (FP8, Red Hat AI) | ~26 B | 128 (8 activos) | no disponible | Gemma | Hugging Face, FP8 |
| Gemma 4 26B Heretic (4-bit comunidad) | ~26 B | 128 (8 activos) | no disponible | Gemma | Hugging Face, 4-bit |
| DeepSeek V4.1 Flash | 671 B | no disponible | no disponible | no disponible | API en la nube |

Rook-26B ocupa un punto intermedio: es un 12 % más pequeño que el Gemma 4 26B FP8 original, rinde mejor que el build 4-bit de la comunidad en el conjunto de 180 preguntas (127 frente a 99) y queda por debajo de DeepSeek V4.1 Flash (154), un modelo 29 veces mayor servido en la nube. La comparación con el original FP8 no se publica en la model card más allá del tamaño y la velocidad.

## Limitaciones y advertencias

- **Pérdida de calidad por podado**: se eliminan 20 especialistas por capa sin reentrenar; la model card no reporta la comparación directa contra el Gemma 4 26B FP8 original en las 180 preguntas, solo contra el build 4-bit de la comunidad.
- **Idioma**: solo se declara inglés (`en`); el rendimiento en castellano no está evaluado y no debe asumirse.
- **Contexto**: la longitud de contexto no se especifica en la información disponible; conviene consultar el config del modelo base antes de diseñar flujos con documentos largos.
- **Riesgo de alucinación**: no se documentan evaluaciones de factualidad ni de sesgos; los resultados en GPQA Diamond (47/60) y AA-LCR (12/20) sugieren margen de error apreciable en dominios especializados.
- **Licencia**: Gemma Terms of Use, con las restricciones de uso comercial y de redistribución que impone Google; revisar antes de desplegar en producción.
- **Dependencia de vLLM 0.34+**: el despliegue recomendado exige una versión reciente y `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- **Evaluación limitada**: 180 preguntas, un intento cada una, corrección automática y prompts de calibración reducidos (16); los resultados tienen intervalos de confianza amplios y no sustituyen una evaluación en el dominio objetivo.
- **Sin fine-tuning**: no se ha adaptado a dominios concretos; el comportamiento en tareas especializadas dependerá del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KC-Informatics/Rook-26B
- Modelo base cuantizado: https://huggingface.co/RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper REAP: https://arxiv.org/abs/2510.13999
- Licencia Gemma: https://ai.google.dev/gemma/terms
