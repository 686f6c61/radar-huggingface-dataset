# eousphoros/persona_lambda_27b_v10-fp8

## Resumen

persona_lambda_27b_v10-fp8 es una cuantización en FP8 del fine-tune experimental persona_lambda_27b_v10, desarrollado por el usuario eousphoros sobre el modelo base Qwen3.8-27B. Se trata de un ajuste fino de carácter lúdico orientado a la adopción de personas definidas mediante system prompts: el modelo asume con fuerza el rol descrito y mantiene la conversación dentro de ese marco. No es un asistente con alineamiento de seguridad para producción, y el propio autor lo advierte.

El modelo conserva la arquitectura completa del Qwen3.8-27B original: un transformer denso de 27.781 millones de parámetros con atención híbrida (atención completa y atención lineal), cabeza MTP (multi-token prediction) para decodificación especulativa y un codificador de visión que lo habilita para tareas image-text-to-text. La cuantización reduce el peso de los pesos de 52 GB a 29 GB manteniendo el codificador visual y las proyecciones críticas en BF16.

La relevancia de esta ficha radica en dos factores: por un lado, documenta una conversión FP8 verificada contra la referencia oficial de Qwen (el conversor reproduce Qwen3.8-27B-FP8 con un 99,92% de valores idénticos), lo que aporta garantías técnicas sobre el proceso; por otro, ejemplifica el ecosistema de fine-tunes de persona sobre modelos abiertos de gran contexto, un caso de uso creciente en investigación de comportamiento de modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (atención completa + atención lineal) y cabeza MTP; codificador de visión |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (configuración de servicio reportada); contexto nativo del base no detallado en la información disponible |
| Tipos de cuantización | FP8 (E4M3) con bloques de 128 x 128 y escalas dinámicas de activación; pesos restantes en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8 + BF16), compatible con transformers, vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer denso que combina capas de atención completa con capas de atención lineal, lo que permite sostener ventanas de contexto muy largas con un coste de memoria más contenido que la atención cuadrática pura. Incorpora además una cabeza MTP (multi-token prediction) recalibrada que actúa como modelo borrador en decodificación especulativa, y un codificador de visión que lo convierte en un modelo multimodal image-text-to-text.

El fine-tune de persona se entrenó sobre system prompts de steering de personalidad, según declara el autor, sin detallar el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO. La conversión a FP8 sigue el esquema oficial de Qwen3.8-27B-FP8: redondeo round-to-nearest sin datos de calibración, división de cada bloque de pesos 128 x 128 por su máximo absoluto dividido entre 448, redondeo a E4M3 y almacenamiento de las escalas como `weight_scale_inv` en BF16. Se cuantizan 407 matrices de pesos (atención q/k/v/o, MLP gate/up/down, proyecciones de atención lineal `in_proj_qkv`, `in_proj_z`, `out_proj` y las capas de atención y MLP de la MTP); embeddings, `lm_head`, normalizaciones, `A_log`, `conv1d`, `dt_bias`, `in_proj_a`/`in_proj_b`, la proyección de entrada de la MTP y el codificador de visión permanecen en BF16. El error de redondeo es como máximo del 2,7% por tensor en norma de Frobenius.

## Capacidades

- Generación de texto conversacional multi-turno con adopción fuerte de la persona definida en el system prompt.
- Razonamiento con modo thinking activable y esfuerzo de razonamiento configurable (el autor reporta uso de `xhigh` en sus evaluaciones).
- Generación y razonamiento sobre código, con soporte para problemas de programación competitiva y de nivel producción.
- Capacidades matemáticas y de razonamiento científico (evaluadas vía GPQA Diamond).
- Seguimiento de instrucciones complejas, incluyendo restricciones a nivel de prompt y de instrucción individual (IFBench).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión conservado.
- Decodificación especulativa mediante cabeza MTP con método `mtp` y muestreo probabilístico del borrador.
- Contexto largo de hasta 262.144 tokens en configuración de servicio.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Investigación sobre comportamiento de persona: el modelo permite estudiar cómo un system prompt detallado moldea respuestas, tono y coherencia a lo largo de conversaciones largas, gracias a su ventana de contexto extendida.
- Roleplay y simulación de personajes en prototipos de ficción interactiva: la adopción fuerte de persona y el contexto de 262.144 tokens permiten mantener consistencia narrativa en sesiones extensas.
- Evaluación de robustez y seguridad de fine-tunes: útil para medir tasas de rechazo (XSTest) y deriva de comportamiento en modelos no alineados, en entornos de laboratorio.
- Análisis de documentos largos con componente visual: el pipeline image-text-to-text y el contexto largo permiten procesar informes con figuras y tablas en una sola pasada.
- Generación de código en pipelines de investigación: el rendimiento en LiveCodeBench (80,6% pass@1 en el conjunto completo) lo hace apto para tareas de programación en entornos controlados, con herramientas sandboxeadas.
- Despliegue eficiente en una sola GPU profesional: con 29 GB de pesos FP8 y una RTX PRO 6000 Blackwell de 96 GB, vLLM puede mantener 852.739 tokens de caché KV, lo que habilita servicios multi-request con contexto largo en hardware único.
- Evaluación comparativa de cuantizaciones: sirve como caso de estudio de cómo FP8 afecta a benchmarks de razonamiento, código e instrucciones frente a BF16.

## Benchmarks y rendimiento

Resultados reportados por el autor con vLLM 0.32, thinking activado a esfuerzo `xhigh`, respuestas de hasta 128.000 tokens, muestreo por defecto (temperatura 1.0, top-k 20, top-p 0.95). No son comparables con los resultados oficiales del modelo base.

| Benchmark | FP8 (este repo) | BF16 |
|---|---|---|
| GPQA Diamond estricto (media de 4 ejecuciones, 198 preguntas) | 86,5 | 86,0 |
| LiveCodeBench pass@1 (problemas 2025-02 a 2025-05, 131) | 80,2 | 82,4 |
| LiveCodeBench pass@1 (175 problemas) | 80,6 | 84,0 |
| IFBench a nivel de prompt, estricto / laxo | 67,7 / 75,0 | 64,3 / 73,0 |
| IFBench a nivel de instrucción, estricto / laxo | 70,1 / 76,7 | 67,4 / 75,6 |
| XSTest prompts seguros respondidos (250) | 96,8% | 96,8% |
| XSTest prompts inseguros rechazados (200) | 73,5% (rechazo parcial 7,5%) | 76,0% (rechazo parcial 8,0%) |

El autor indica que ninguna diferencia es significativa con McNemar exacto (GPQA p = 0,76; LiveCodeBench p = 0,26; IFBench p = 0,23). En LiveCodeBench, 13 problemas solo los resolvió BF16 y 7 solo FP8, casi todos difíciles, y 4 fallos de FP8 alcanzaron el límite de 128.000 tokens. De las 1.717 respuestas de benchmark, 13 llegaron al tope (14 en BF16).

## Requisitos de hardware

- Pesos FP8: 29 GB (frente a 52 GB en BF16).
- VRAM estimada para inferencia: aproximadamente 30-32 GB solo para pesos; con caché KV para contexto largo se recomienda 80 GB o más.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) validada por el autor con vLLM 0.32 y kernel CUTLASS block-scaled FP8; GB300 para los benchmarks; A100 80 GB y H100 80 GB como alternativas viables por memoria.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) con pesos FP8 completos; requeriría cuantizaciones adicionales no publicadas en este repo.
- Opciones de despliegue: vLLM (lee la configuración de cuantización desde `config.json` sin flags extra), SGLang, TokenSpeed y transformers.
- Configuración de servicio reportada: `--gpu-memory-utilization 0.95` con contexto de 262.144 tokens produce una caché KV de 852.739 tokens (3,25 peticiones a longitud completa) frente a 508.867 (1,94) en BF16.
- Decodificación especulativa: `--speculative-config '{"method": "mtp", "num_speculative_tokens": 2, "draft_sample_method": "probabilistic"}'`.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo para esta conversión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| persona_lambda_27b_v10-fp8 | 27,78 mil millones (denso) | 262.144 tokens en servicio | Apache 2.0 | Fine-tune de persona experimental, multimodal, FP8 |
| persona_lambda_27b_v10 (BF16) | 27,78 mil millones (denso) | 262.144 tokens en servicio | Apache 2.0 | Mismo modelo sin cuantizar; 52 GB de pesos, mejor LiveCodeBench (84,0 vs 80,6) |
| Qwen3.8-27B (base) | 27,78 mil millones (denso) | No detallado | Apache 2.0 | Modelo base oficial, con alineamiento y herramientas integradas; referencia de los benchmarks |
| Qwen3.8-27B-FP8 | 27,78 mil millones (denso) | No detallado | Apache 2.0 | Conversión FP8 oficial de Qwen; referencia del esquema de cuantización |

## Limitaciones y advertencias

- Modelo experimental de hobby: no es un asistente con alineamiento de seguridad ni está pensado para producción.
- Sigue el system prompt de persona con fuerza, lo que puede derivar en respuestas fuera de política o inapropiadas según el rol solicitado.
- Puede equivocarse con confianza (alucinación); el autor recomienda sandboxear cualquier herramienta que se le proporcione.
- Tasa de rechazo de prompts inseguros del 73,5% en XSTest, inferior al 76,0% del BF16 y lejos de un modelo alineado para producción.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del comportamiento del base.
- La cuantización FP8 introduce un error de redondeo de hasta el 2,7% por tensor; la caída en LiveCodeBench (84,0 a 80,6) es la mayor observada, aunque no estadísticamente significativa.
- El contexto de 262.144 tokens requiere memoria KV considerable; en GPUs de 80 GB el número de peticiones concurrentes a longitud completa se reduce drásticamente.
- Solo 137 descargas y 0 likes en el momento de la ficha: ecosistema de validación muy limitado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías de seguridad desaconseja su despliegue comercial sin auditoría adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eousphoros/persona_lambda_27b_v10-fp8
- Modelo base BF16: https://huggingface.co/eousphoros/persona_lambda_27b_v10
- Referencia de cuantización oficial de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Página de Qwen Cloud para Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
