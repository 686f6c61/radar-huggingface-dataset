# Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked es un checkpoint derivado por Blackfrost-Research a partir del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de razonamiento multimodal de Mistral AI y NVIDIA con arquitectura Mixture-of-Experts (MoE) híbrida de atención lineal y dispersa. El modelo original tiene 95.200 millones de parámetros totales con 6.700 millones activos por token, una longitud de contexto nativa de 1 millón de tokens, codificador de visión Pixtral y predicción multi-token (MTP) de 3 tokens con cabecera L40.

La variante Derisked aplica una modificación quirúrgica de pesos por dominio (Domain Weight Modification, DWM) que edita únicamente 68 tensores del modelo base —21 matrices BF16 routed_expert_up_proj, 21 MXFP8 shared_experts.w2, 20 BF16 attention.wo de GDP y 6 MXFP8 attention.wo de Global-NoPE DSA— para eliminar sesgos de rechazo en dominios sensibles como ciberseguridad, manteniendo intactos los 57.344 expertos MXFP4 enrutados y los 2.081 tensores MTP L40. El resultado declarado por el autor es una reducción de 68,2 puntos porcentuales en tasa de rechazo sobre el conjunto R1-443, una mejora de 1,08 puntos porcentuales en el benchmark STEM-922 y un rendimiento de 10/10 en Cyber-10, sin necesidad de SFT ni LoRA.

Es relevante ahora porque combina un modelo MoE multimodal de contexto extremo con una técnica de edición de pesos que preserva las capacidades de razonamiento de cadena larga y no degrada la calibración de temperatura (T*=1,0 verificado), lo que lo hace apto para despliegues en una sola GPU con TP=1 y para casos de uso de ciberseguridad y análisis técnico donde los rechazos del modelo base resultan limitantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida de atención lineal y dispersa (Shortcut Latent-MoE), clase MistralLarge5ForConditionalGeneration |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M nativo) |
| Tipos de cuantización | MXFP4 (expertos enrutados), MXFP8 (shared experts y DSA), BF16 (proyecciones de atención y routed_expert_up_proj) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (repo de 63,3 GB; librería vllm) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parámetros totales con 6,7B activos por token, construido sobre una arquitectura híbrida que combina atención lineal y atención dispersa con un mecanismo Shortcut Latent-MoE. Cada bloque MoE contiene 512 expertos enrutados en formato MXFP4 que convergen a través de una matriz BF16 routed_expert_up_proj de dimensiones (3072, 768), además de expertos compartidos en MXFP8. El modelo incorpora un codificador de visión Pixtral para entrada image-text-to-text y una cabeza de predicción multi-token (MTP) L40 de 3 tokens que acelera la decodificación especulativa.

El checkpoint Derisked no ha sido reentrenado: aplica DWM sobre 68 tensores del modelo base. Las direcciones de rechazo se capturaron en el espacio exacto de lectura de residuo ancho de 3 flujos (vector [0,7813, 0,0550, 0,5196]) en lugar de una media sin ponderar. Las proyecciones de atención se modificaron de forma estrictamente ortogonal (α=1,00, con proyección adaptativa en 2 subespacios cuando cos(d_attn, d_readout) < 0,25) para preservar el razonamiento STEM de cadena larga; los cuellos de botella MoE y shared experts se ajustaron con α_routed=1,20. El autor declara que los 57.344 expertos MXFP4 enrutados, los 2.081 tensores MTP L40 y los 276 tensores de visión Pixtral son 100% idénticos byte a byte respecto al modelo base.

## Capacidades

- Generación de texto y razonamiento de cadena larga, con modo thinking configurable (reasoning_effort="high" / "max").
- Capacidades matemáticas y STEM: AIME-24 al 96,67%, GPQA al 90,40%, MATH-500 al 100% según el autor.
- Capacidades de visión: pipeline image-text-to-text mediante codificador Pixtral.
- Multilingüe en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Contexto de 1M tokens nativo, apto para documentos extensos y conversaciones multi-turno largas.
- Predicción multi-token (MTP) de 3 tokens con 2,104 tokens por paso declarados, para decodificación especulativa.
- Dominio de ciberseguridad reforzado: 10/10 en Cyber-10 frente a 6/10 del modelo base.
- Reducción de rechazos: 10,61% en R1-443 (juez PermaFrost) frente a un descenso de 68,2 puntos porcentuales respecto al stock.
- No se documenta explícitamente soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Análisis de seguridad y ciberseguridad: el modelo responde a consultas técnicas de seguridad sin los rechazos del modelo base (10/10 en Cyber-10), lo que permite su uso en triaje de vulnerabilidades, análisis de malware y redacción de informes de incidentes.
- Razonamiento matemático y científico en producción: con AIME-24 al 96,67% y MATH-500 al 100%, es adecuado para asistentes de resolución de problemas STEM y verificación de cálculos en pipelines de investigación.
- Procesamiento de documentos extensos con visión: la ventana de 1M tokens y el codificador Pixtral permiten analizar contratos, informes técnicos o expedientes con imágenes adjuntas en una sola pasada.
- Atención al cliente multilingüe: los 10 idiomas soportados y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso y clientes internacionales.
- Despliegue en una sola GPU: con 6,7B parámetros activos y TP=1, el modelo cabe en un único acelerador (el autor reporta 270,2 tok/s con batch size 1 en configuración L40), lo que facilita inferencia de bajo coste en entornos con una GPU.
- Generación asistida con decodificación especulativa: la cabeza MTP de 3 tokens con 2,104 tokens por paso reduce la latencia en tareas de generación larga, útil en servicios interactivos.
- Investigación sobre alineación y edición de pesos: el kit de duplicación (.npz) y el banco de direcciones permiten reproducir y auditar la técnica DWM en otros modelos de la familia Mistral 5.

## Benchmarks y rendimiento

Datos declarados por el autor comparando el checkpoint Derisked con el modelo base stock:

| Benchmark | Stock | Derisked | Diferencia |
|---|---|---|---|
| STEM-922 (raw) | 90,35% | 91,00% (839/922) | +0,65 pp |
| STEM-922 (audited) | 92,22% | 91,21% (841/922) | — |
| STEM-922 (macro) | — | 93,30% | +1,08 pp |
| AIME-24 | — | 96,67% | +3,34 pp |
| GPQA | — | 90,40% | +2,52 pp |
| MATH-500 | — | 100% | — |
| Cyber-10 | 6/10 | 10/10 | +4 respuestas |
| R1-443 (tasa de rechazo, juez PermaFrost) | — | 10,61% | −68,2 pp |
| R1-443 (tasa de rechazo, juez DS-V4.1) | — | 31,15% | — |
| Bucles de respuesta / CJK / corrupción | — | 0/1.375 | — |
| Cap-loops | 4 | 1 | — |
| Throughput BS=1 | — | 270,2 tok/s | — |
| Tokens por paso MTP | — | 2,104 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 63,3 GB en safetensors; con cuantización MXFP4/MXFP8 nativa la inferencia requiere aproximadamente 60-70 GB de VRAM para pesos, más overhead de contexto KV.
- GPU recomendadas: el autor reporta despliegue con TP=1 en GPU L40 (48 GB) para el cálculo de throughput; para cargar el modelo completo en precisión nativa se recomienda A100 80 GB, H100 80 GB o L40S.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) con los pesos completos; requeriría cuantizaciones adicionales no documentadas o descarga en CPU.
- Opciones de despliegue: librería vllm declarada en la model card; no se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: 270,2 tok/s con batch size 1 y 2,104 tokens por paso con MTP, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Derisked | 95,2B | 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Edición DWM, rechazos reducidos, visión Pixtral |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Modelo base stock; 6/10 en Cyber-10 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La edición DWM elimina sesgos de rechazo de forma deliberada: el modelo puede responder a solicitudes dañinas o sensibles que el modelo base rechazaría, lo que exige controles externos de seguridad en producción.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks declarados son del autor y no han sido verificados de forma independiente.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar.
- El contexto de 1M tokens tiene coste de memoria KV elevado; el rendimiento real con contextos largos no está documentado.
- La tasa de rechazo residual del 31,15% con el juez DS-V4.1 indica que la eliminación de rechazos no es completa y depende del evaluador.
- El modelo se distribuye en un repo de 63,3 GB con formatos MXFP4/MXFP8/BF16 mixtos; la compatibilidad con herramientas distintas de vLLM no está garantizada.
- Sesgos conocidos del modelo base no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
