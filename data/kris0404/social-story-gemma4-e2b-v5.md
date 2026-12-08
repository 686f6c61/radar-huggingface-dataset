# Kris0404/social-story-gemma4-e2b-v5

## Resumen

Mystoria on-device Social Story model v5 es un ajuste fino de `google/gemma-4-E2B-it` orientado a la generacion de Social Stories en primera persona para ninos autistas, siguiendo los criterios de Carol Gray Social Stories 10.4. Lo desarrolla Kris Yu (Mystoria) con entrenamiento ejecutado por YnnJ456, y esta pensado para ejecutarse integramente en dispositivo dentro de la app iOS Mystoria, sin llamadas a servidor.

El modelo parte del Gemma 4 E2B instructivo, del que se ha eliminado la torre de vision y la de audio para quedarse en un modelo puramente de texto. Sobre esa base se aplico un LoRA r16 con supervision sobre 9.025 historias filtradas por reglas y por juez, seguido de rejection sampling on-policy y DPO balanceado por longitud con 2.908 pares. El resultado se convierte a MLX y se cuantiza en precision mixta de 6 bits, con un peso final de 3,453 GB.

La relevancia practica esta en el nicho: no es un modelo generalista, sino un generador de un formato muy concreto (JSON con titulo y 8 a 12 paginas) a partir de un perfil infantil de diez campos. El contrato de prompt es estricto y el modelo esta verificado contra `mlx-swift-lm` 3.31.3, lo que lo convierte en una pieza de produccion dentro de una app real mas que en un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 4 E2B (texto unicamente; torres de vision y audio eliminadas) |
| Parametros totales | 4.647.449.891 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona prompts de ~1.000 tokens en la app y `sliding_window` en la configuracion) |
| Tipos de cuantizacion | MLX affine: capas lineales 6-bit g64, token embedding 8-bit g64, tabla de embedding por capa 4-bit g32, `per_layer_model_projection` en fp16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 3,453 GB; incluye `chat_template.jinja` y `config.json` |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Gemma 4 E2B instructivo en su variante de texto, con atencion de ventana deslizante y tipos de capa diferenciados (`layer_types`, `sliding_window`, `rope_parameters`), y con atencion de KV compartida en la version MLX. La extraccion de las torres de vision y audio reduce el modelo a generacion de texto puro. La cuantizacion es mixta y por capa: las lineales van a 6 bits con grupo de 64, el embedding de tokens a 8 bits, la tabla de embedding por capa a 4 bits con grupo de 32, y la proyeccion por capa se mantiene en fp16.

El entrenamiento consta de tres fases: un LoRA de rango 16 con supervision fina sobre 9.025 historias filtradas por reglas y por juez; rejection sampling on-policy; y DPO balanceado por longitud sobre 2.908 pares. El adaptador resultante (`adapter_e2b_dpo1`, sha256 `152889a5...`) se convierte a MLX y se cuantiza. Un detalle tecnico relevante es el layout de `config.json`: las claves de texto se duplican a proposito en `text_config` y en el nivel superior porque `mlx-swift-lm` 3.31.x decodifica la configuracion desde el nivel superior, y un layout con las claves solo dentro de `text_config` hace que el modelo Swift caiga a `partial_rotary_factor 1.0` en las capas de atencion completa, degradando silenciosamente la salida con prompts largos.

## Capacidades

- Generacion de Social Stories en primera persona con estructura JSON fija: `{"title": ..., "pages": [{"page_number": n, "text": ...}]}` de 8 a 12 paginas.
- Cumplimiento de los criterios de Carol Gray Social Stories 10.4 a partir de un perfil de diez campos (nombre, edad, nivel de lenguaje L1-L4, notas de comunicacion, nivel de apoyo, intereses, situacion, conducta objetivo, tipo de historia, personas y acompanantes).
- Generacion de texto conversacional en ingles con el contrato de prompt estricto del servicio (`student-v5-2026-09`).
- Inferencia on-device en iOS/iPadOS mediante MLX y `mlx-swift-lm`, con streaming por `AsyncStream`.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio: esas capacidades se eliminaron con las torres correspondientes.
- No dispone de modo thinking ni de capacidades multilingues mas alla del ingles.

## Casos de uso

- Generacion de borradores de Social Stories en la app Mystoria: el modelo recibe el perfil del nino y devuelve una historia estructurada de 8 a 12 paginas que el cuidador revisa y edita antes de usarla. Es su caso de uso disenado y el unico soportado oficialmente.
- Preparacion de visitas medicas o dentales: con la situacion y la conducta objetivo en el perfil, el modelo redacta una historia que anticipa el evento paso a paso, adecuada porque el formato de paginas encaja con la lectura guiada por un adulto.
- Anticipacion de rutinas escolares: para cambios de aula, recreos o transiciones, el modelo adapta el nivel de lenguaje (L1-L4) y el nivel de apoyo indicados en el perfil, generando texto ajustado a la comprension del nino.
- Trabajo de conductas objetivo concretas: el campo de conducta objetivo permite pedir historias centradas en esperar el turno, pedir ayuda o tolerar cambios, con el tono descriptivo en primera persona que exige la metodologia.
- Despliegue en dispositivos de 8 GB o mas sin conectividad: al ejecutarse en local con un pico de memoria de 4,27 GB sobre el prompt real mas una historia, sirve en entornos sin red o con requisitos de privacidad estrictos sobre datos de menores.
- Iteracion rapida de contenido por parte de cuidadores: el modelo permite generar varias versiones de una misma historia cambiando intereses o personas del perfil, y el comprobador de reglas de la app marca como "needs review" los borradores que incumplen algun criterio.
- Validacion de pipelines de generacion asistida en investigacion sobre tecnologia de apoyo: el modelo y su evaluacion con juez GPT y 11 comprobaciones de reglas sirven como referencia reproducible para estudiar calidad de texto generado en dominios sensibles.

## Benchmarks y rendimiento

Evaluacion sobre 410 prompts de validacion reservados, con juez GPT, comprobacion de JSON, 11 reglas y criterio de aprobacion del juez:

| Decodificacion | Cumplimiento |
|---|---|
| Greedy | 71,7% (294/410; W 113, F 2; JSON 410/410, reglas 409/410) |
| Referencia bf16 (adaptador, vLLM) | 71,5% |
| Mejor build GGUF de 4 bits | 63,9% |

Verificacion en Swift con ejecutable macOS independiente fijado a `mlx-swift-lm` 3.31.3, `mlx-swift` 0.31.3 y `swift-transformers` 1.2.1:

| Metrica | Valor |
|---|---|
| Cumplimiento Swift (120 prompts, greedy) | 85/120 = 70,8% |
| Cumplimiento Python `mlx_lm` (mismos 120 prompts) | 72,5% |
| Historias identicas byte a byte a la salida greedy de Python | 88/120 |
| Pico de memoria MLX (lote de 120 prompts) | 4,40 GB |
| Throughput en M3 Pro | ~40,6 tokens/s |
| Pico de memoria MLX (prompt real + una historia) | 4,27 GB |

## Requisitos de hardware

- Pico de memoria MLX de 4,27 GB con el prompt real y una historia; 4,40 GB en el lote de 120 prompts.
- Pensado para iPhone y iPad con 8 GB de RAM o mas; el tier lite de la app cubre dispositivos de 6 GB.
- Peso del repositorio: 3,5 GB (`model.safetensors` de 3,453 GB).
- Despliegue verificado en `mlx-swift-lm` 3.31.3 con `mlx-swift` 0.31.3 y `swift-transformers` 1.2.1; en Python, `mlx_lm`.
- Throughput medido de aproximadamente 40,6 tokens/s en un Apple M3 Pro.
- No hay datos publicados de despliegue en GPU NVIDIA ni de integracion con vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mystoria social-story-gemma4-e2b-v5 | 4.647.449.891 | no disponible | Social Stories para autismo, on-device MLX 6-bit | Apache 2.0 | Hugging Face, 35 descargas |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Modelo instructivo multimodal generalista | Apache 2.0 (segun la model card del derivado) | Hugging Face |
| Mejor build GGUF de 4 bits del mismo ajuste | no disponible | no disponible | Misma tarea, cuantizacion alternativa | Apache 2.0 | Referenciado en la model card, sin enlace |

No se dispone de datos publicados de benchmarks de otros modelos especializados en Social Stories para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Solo ingles; no hay soporte multilingue.
- Es una ayuda de redaccion para cuidadores: toda historia debe ser revisada y editada por un adulto antes de usarse.
- El modelo puede producir historias que incumplen alguna regla; la app aplica el mismo comprobador y las entrega como "needs review".
- El contrato de prompt es estricto: requiere exactamente el system prompt y la plantilla de usuario de `gemma4_e2b_smoke/deploy/story_service.py` renderizados con el `chat_template.jinja` incluido; desviarse degrada la calidad y el formato JSON.
- El layout de `config.json` es sensible a la version del runtime: con `mlx-swift-lm` 3.31.x, un layout con las claves solo en `text_config` provoca `partial_rotary_factor 1.0` y salidas malformadas con prompts largos. Si se descargo el repositorio antes del 2026-09-15, hay que volver a descargar `config.json`.
- Sin capacidades de vision, audio, tool calling ni agentes; no es adecuado como modelo generalista de asistente.
- Riesgo de alucinacion en detalles del perfil o de la situacion no proporcionados; no se han publicado evaluaciones de sesgo.
- Uso comercial permitido por Apache 2.0, pero el dominio de aplicacion (menores con autismo) exige supervision profesional y revision humana en produccion.
- No se han publicado resultados de sesgos ni de robustez fuera del conjunto de validacion de 410 prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kris0404/social-story-gemma4-e2b-v5
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- `mlx-swift-lm`: https://github.com/ml-explore/mlx-swift-lm
- `mlx-swift`: https://github.com/ml-explore/mlx-swift
- `swift-transformers`: https://github.com/huggingface/swift-transformers
- `mlx_lm` (Python): https://github.com/ml-explore/mlx-lm
