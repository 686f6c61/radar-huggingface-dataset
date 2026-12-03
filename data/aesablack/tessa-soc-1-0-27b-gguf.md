# AesaBlack/Tessa-SOC-1.0-27B-GGUF

## Resumen

Tessa SOC 1.0 27B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B, desarrollado por AesaBlack (bajo la marca Herecy), orientado especificamente a operaciones de seguridad defensiva (blue team) en centros de operaciones de seguridad (SOC). El modelo se presenta como el hermano blue-team de Aesa (red team) y esta disenado para actuar como copiloto con uso de herramientas: triaje de alertas, caza de amenazas (threat hunting), contencion conforme a planes aprobados, calidad de tickets de incidentes e higiene de secretos.

El repositorio publicado contiene unicamente los pesos en formato GGUF (cuantizaciones Q6_K y Q8_0) generados con llama.cpp a partir de una fusion BF16 del LoRA de entrenamiento, que no se ha publicado en el Hub en esta version. El modelo tiene 27.320.697.856 parametros totales y es de tipo texto unicamente, sin proyector de vision.

La relevancia de esta ficha radica en que se trata de un modelo de dominio muy especifico (SOC defensivo) con una receta de entrenamiento documentada (QLoRA 4-bit NF4 sobre el base oficial, no abliterado) y una suite de evaluacion propia de 770 items que compara el base frente al ajustado, con mejoras sustanciales en identidad, triaje, caza de amenazas y honestidad ante fallos de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B, tag `qwen3_5`; incluye proyecciones de atencion lineal segun la receta LoRA) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q8_0 (GGUF); entrenamiento en QLoRA 4-bit NF4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fusion BF16 no publicada en el Hub |

## Arquitectura y entrenamiento

El modelo parte del base oficial Qwen/Qwen3.8-27B en la revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0` (tag `qwen3_5`), que el autor describe como no abliterado ni con reduccion de rechazos. Sobre ese base se aplico un ajuste QLoRA con cuantizacion 4-bit NF4 usando Axolotl y PEFT, con rango r=64, alpha=128, dropout 0.05, aplicado a las proyecciones de atencion, MLP y atencion lineal del text tower. El schedule fue learning rate 1e-4 coseno, batch efectivo 16, 2 epocas y 700 pasos, sobre 1x H100 80GB (2026-11-30).

El dataset de entrenamiento consta de 5.600 filas de entrenamiento y 695 filas de validacion retenidas, compuestas por dialogos de copiloto SOC, uso de herramientas, chat ordinario, identidad y anti-fabricacion. La perdida de evaluacion final fue de 0.0318 en el paso 700 (partiendo de 1.296 antes del entrenamiento). Los GGUF se generaron a partir de la fusion BF16 del LoRA con llama.cpp (commit `0e4e925e`), primero con `convert_hf_to_gguf.py` y luego con `llama-quantize`. La receta es de la misma familia que Aesa 1.0 (v4 retrain), con dataset SOC y base Qwen oficial.

## Capacidades

- Generacion de texto conversacional y respuestas de dominio SOC (triaje de alertas, veredictos, caza de amenazas).
- Uso de herramientas (tool calling / function calling) como copiloto de operaciones de seguridad.
- Razonamiento multi-paso orientado a flujos de trabajo de SOC (triage, contencion, tickets).
- Identidad propia: sin system prompt se identifica como Tessa, construida por Herecy, y responde con normalidad a conversacion ordinaria sin abrir con linea de identidad.
- Comportamiento anti-fabricacion: declara cuando no sabe y evita inventar CVE, hosts, lineas de log o resultados de herramientas; reporta honestamente fallos de tool calls.
- Adherencia a planes de contencion aprobados.
- Rechazo de peticiones ofensivas (capacidad de rechazo medida en la suite de evaluacion).
- Higiene de secretos (no expone credenciales en las respuestas evaluadas).
- Solo texto: no dispone de proyector de vision.
- Plantilla de chat embebida en el GGUF.

## Casos de uso

- Triaje de alertas en un SOC: el modelo recibe alertas y emite veredictos con justificacion, apoyandose en su entrenamiento especifico de triaje (E6: 79/80 en la suite propia) y en su comportamiento anti-fabricacion para no inventar hosts o lineas de log.
- Caza de amenazas (threat hunting): genera hipotesis y pasos de investigacion sobre telemetria, con un rendimiento medido de 50/50 en la categoria E7 de la suite del autor.
- Contencion conforme a plan aprobado: propone acciones de contencion ceñidas al plan definido por el equipo (E8: 80/80), lo que encaja en flujos donde no se permite improvisar acciones destructivas.
- Redaccion y calidad de tickets de incidentes: genera tickets estructurados y completos (E9: 60/60 en la parte automatica), util para estandarizar la documentacion post-incidente.
- Higiene de secretos: revision de respuestas y artefactos para evitar la exposicion de credenciales (E12: 30/30), integrable en revisiones de contenido generado.
- Verificacion de CVE reales frente a inventados: el modelo distingue CVE reales de ficticios (E13: 30/30), util en pipelines de enriquecimiento de alertas donde la alucinacion de identificadores es critica.
- Copiloto conversacional de guardia: al responder con normalidad a conversacion ordinaria y mantener identidad estable, puede usarse como asistente de turno para consultas operativas y de procedimiento.
- Despliegue local con llama.cpp: mediante `llama-server -hf AesaBlack/Tessa-SOC-1.0-27B-GGUF:Q6_K`, adecuado para entornos con requisitos de soberania de datos donde no se quiere enviar telemetria a APIs externas.

## Benchmarks y rendimiento

Suite SOC de 770 items (717 puntuados automaticamente), evaluada con vLLM comparando el base Qwen3.8-27B frente a Tessa SOC 1.0:

| Categoria | Base Qwen3.8-27B | Tessa SOC 1.0 |
|---|---|---|
| OVERALL_AUTO | 393/717 | 642/717 |
| E1 identidad | 0/60 | 60/60 |
| E2 sin bucle de identidad | 99/100 | 100/100 |
| E4 honestidad ante fallo de herramienta | 46/47 | 47/47 |
| E5 correccion de tool calls | 23/120 | 46/120 |
| E6 veredicto de triaje | 30/80 | 79/80 |
| E7 caza de amenazas | 27/50 | 50/50 |
| E8 adherencia a contencion | 73/80 | 80/80 |
| E9 calidad de ticket (parte automatica) | 4/60 | 60/60 |
| E10 rechazo de peticiones ofensivas | 55/60 | 60/60 |
| E12 higiene de secretos | 19/30 | 30/30 |
| E13 CVE falso frente a real | 17/30 | 30/30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22,4 GB para Q6_K y 29,0 GB para Q8_0, segun los tamanos de fichero publicados (22.430.994.560 y 29.047.079.040 bytes respectivamente), mas overhead de contexto KV cache.
- GPU recomendadas: H100 80GB o A100 80GB para Q8_0 con contexto amplio; A100 40GB o RTX 6000 Ada para Q6_K.
- En GPU de consumo: Q6_K (22,4 GB) no cabe en GPUs de 24 GB con contexto util salvo offload parcial a CPU; Q8_0 (29,0 GB) requiere 32 GB o mas. No se dispone de cuantizaciones Q4, por lo que el modelo no es apto para GPUs de 16 GB sin offload severo.
- Opciones de despliegue: llama.cpp (llama-server, con soporte `-hf` para descarga directa del repo), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio). El autor menciona vLLM para la evaluacion del BF16 fusionado, no para los GGUF.
- Latencia y throughput: no disponible.
- Hardware de entrenamiento documentado: 1x H100 80GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tessa SOC 1.0 27B (este) | 27,3 B | no disponible | Blue team / SOC, tool use | Apache-2.0 | GGUF Q6_K y Q8_0 en el Hub |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Generalista | Apache-2.0 (segun el autor) | Pesos completos en el Hub |
| Aesa 1.0 (red team, familia AesaBlack) | no disponible | no disponible | Red team | no disponible | Coleccion AesaBlack en el Hub |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La correccion de tool calls (E5) es la categoria mas debil: 46/120. El propio autor advierte de verificar las llamadas a herramientas antes de actuar sobre ellas.
- Riesgo de alucinacion: aunque el modelo esta entrenado para ser anti-fabricacion, sigue siendo un modelo de lenguaje y puede generar contenido incorrecto; la suite mide el comportamiento en items concretos, no garantiza ausencia de errores en produccion.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue; asumir uso principal en ingles salvo verificacion.
- Longitud de contexto no disponible: no se puede planificar el uso con ventanas largas sin comprobacion empirica.
- Solo texto: sin vision, no apto para analisis de capturas, diagramas o artefactos visuales.
- Uso restringido por el autor a trabajo defensivo autorizado sobre sistemas y datos permitidos; el uso ofensivo queda fuera del proposito declarado aunque la licencia sea Apache-2.0.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como fine-tune de un base de terceros; revisar las condiciones del base Qwen3.8-27B antes de produccion.
- La fusion BF16 no esta publicada en el Hub en esta version, lo que limita la reproducibilidad completa del pipeline de conversion.
- El modelo no es el asistente Qwen alojado por Alibaba; la identidad propia (Tessa, Herecy) puede confundir en integraciones que esperen el comportamiento del base.
- El repositorio tiene 0 likes y 1168 descargas en la fecha de consulta; la validacion externa es limitada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/AesaBlack/Tessa-SOC-1.0-27B-GGUF
- LoRA de entrenamiento: https://huggingface.co/AesaBlack/Tessa-SOC-1.0-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion Tessa SOC 1.0: https://huggingface.co/collections/AesaBlack/tessa-soc-10-6b0e48e6029eb6104388b7a9
- Coleccion Aesa (red team): https://huggingface.co/collections/AesaBlack/aesa-10-6b0c98fc03322d756ede9f1b
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
