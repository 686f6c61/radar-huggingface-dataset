# Devanshh19/adaption_v5_train

## Resumen

`Devanshh19/adaption_v5_train` es un adaptador LoRA (PEFT) entrenado mediante Supervised Fine-Tuning (SFT) sobre el modelo base `Qwen/Qwen3.5-9B`, con 9.000 millones de parámetros. Lo desarrolla el usuario Devanshh19 utilizando la plataforma AutoScientist de Adaption Labs, y forma parte del proyecto LogiDoc-IN, una familia de adaptadores orientados a la extracción estructurada de información de documentos de transporte de mercancías indios y a la validación de cumplimiento fiscal (GST y E-Way Bill).

El adaptador convierte texto OCR ruidoso procedente de documentos de transporte por carretera (lorry receipts, bilties, facturas GTA, contratos de alquiler de vehículos y e-way bills) en un objeto JSON estricto de 22 campos acompañado de 7 indicadores deterministas de cumplimiento. El entrenamiento se realizó sobre 15.679 filas de datos adaptados con una distribución por dominio de corporate-business (54%), legal (38%) y transportation (9%).

Es relevante porque demuestra un caso de uso práctico de adaptación eficiente en parámetros (PEFT) para un nicho muy concreto: permite ejecutar el modelo íntegramente en local sobre una GPU de portátil de 6 GB (RTX 3050) con cuantización Q4_K_M GGUF, con un coste de API de 0 dólares por documento y sin enviar facturas sensibles a servicios en la nube. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B (modelo base); rango LoRA r=32, alpha=64 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificado en la model card; el proyecto LogiDoc-IN menciona Q4_K_M GGUF para despliegue |
| Idiomas soportados | No disponibles (el proyecto menciona datos multilingües en variantes augmentadas) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | peft |
| Tamano del repositorio | 0,3 GB |
| Modulos entrenados | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |

## Arquitectura y entrenamiento

El adaptador se construye sobre el transformer `Qwen/Qwen3.5-9B` mediante LoRA con rango 32, alpha 64 y dropout 0, aplicado a los módulos de proyección de atención (q_proj, k_proj, v_proj, o_proj) y de las capas feed-forward (gate_proj, up_proj, down_proj). El entrenamiento es SFT en formato de chat (`data_format: chat`), con 2 épocas, batch size máximo, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0, max_grad_norm 1 y min_lr_ratio 0,1. Se realizaron 5 evaluaciones durante el entrenamiento y `train_on_inputs` está desactivado.

Los datos de entrenamiento constan de 15.679 filas adaptadas con distribución por dominio: corporate-business 54%, legal 38% y transportation 9%. No se especifica el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; el pipeline documentado es exclusivamente SFT mediante AutoScientist de Adaption Labs (Visualize → Expand → AutoScientist). No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento sobre documentos estructurados y semiestructurados.
- Extracción de información a JSON estricto de 22 campos a partir de texto OCR ruidoso.
- Generación de 7 indicadores deterministas de cumplimiento GST / E-Way-Bill (OK / FLAG).
- Detección de errores concretos: typos en GSTIN, números de vehículo inválidos, e-way bills ausentes, tipo de impuesto incorrecto (IGST frente a CGST+SGST) y errores aritméticos tributarios.
- Soporte de conversación en formato chat (el adaptador se entrenó con `data_format: chat`).
- Capacidad multilingüe: no confirmada en la model card; las variantes augmentadas del proyecto mencionan datos multilingües, pero no se detalla qué idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: la evaluación del proyecto LogiDoc-IN se realizó con thinking desactivado, lo que sugiere que el modelo base lo soporta, pero no se documenta como capacidad del adaptador.

## Casos de uso

- Extracción automática de datos de lorry receipts y bilties: el adaptador toma el texto OCR de un recibo de transporte y devuelve un JSON de 22 campos con los datos del transportista, vehículo, carga, importes y fechas, eliminando la introducción manual en el back-office de pequeñas empresas de transporte indias.
- Validación de cumplimiento GST en facturas GTA: el modelo genera los 7 indicadores OK/FLAG que señalan GSTIN mal formados, tipos de impuesto incorrectos (IGST frente a CGST+SGST) o errores aritméticos, permitiendo filtrar facturas antes de su contabilización.
- Verificación de e-way bills: el adaptador comprueba la presencia y coherencia de la e-way bill asociada a cada envío y marca como FLAG los documentos que la omiten, un control obligatorio para el transporte por carretera en India.
- Procesamiento offline en oficinas con conectividad limitada: al ejecutarse en una GPU de portátil de 6 GB (RTX 3050) en Q4_K_M GGUF con ~19 segundos por documento, permite procesar facturas sensibles sin enviar datos a servicios en la nube.
- Automatización de back-office para operadores de transporte pequeños: el modelo puede integrarse en un pipeline local que recibe lotes de documentos escaneados, aplica OCR y produce JSON validado más indicadores de cumplimiento, reduciendo el trabajo manual diario.
- Auditoría y control de calidad documental: los indicadores deterministas permiten construir informes de incidencias por transportista o por tipo de error, útiles para revisiones internas o para justificar correcciones ante clientes.
- Integración en sistemas de gestión de flotas: el JSON de 22 campos puede volcarse directamente a bases de datos o ERP para conciliación de pagos, control de peajes y seguimiento de envíos.

## Benchmarks y rendimiento

Los resultados publicados corresponden al proyecto LogiDoc-IN (familia de adaptadores que incluye este `v5_train` como base de LogiDoc-IN-9B) y se evaluaron en precisión completa BF16 con temperatura 0 y thinking desactivado, sobre 1.386 documentos en 4 suites, con coincidencia exacta estricta de los 22 campos.

| Modelo | realhold_v2 (120 docs ciegos) | realhold_v3_fixed (120 layouts no vistos) | real_sanity_6 (6 layouts reales) | logidoc_bench_v1 (1.140 docs estrés) |
|---|---|---|---|---|
| LogiDoc-IN-9B (v5_9b_s1) | 83,3% / 97,5% (117/120) | 82,5% / 95,8% (115/120) | 100,0% / 100,0% (6/6) | 92,3% / 99,6% (1.135/1.140) |
| LogiDoc-IN-35B-A3B-v7 | 82,5% / 95,8% (115/120) | 83,3% / 90,8% (109/120) | 100,0% / 100,0% (6/6) | 92,7% / 99,4% (macro) |
| LogiDoc-IN-35B-A3B-v5 | 75,0% / 90,8% (109/120) | 90,0% / 95,8% (115/120) | 100,0% / 100,0% (6/6) | 93,0% / 99,7% (1.137/1.140) |
| LogiDoc-IN-4B (v5_aug_4b) | 67,5% / 75,8% (81/120) | 75,8% / 91/120 | No disponible | No disponible |

El primer valor de cada celda corresponde al modelo sin reglas y el segundo con Rules v2 (`logidoc_validate.py`). La model card del adaptador también reporta una win rate frente al modelo base de 32% en el dominio corporate-business sobre un conjunto de test held-out in-distribution; no se publican win rates para los dominios legal ni transportation.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB en cuantización Q4_K_M GGUF para el modelo base de 9B; en BF16 se requiere alrededor de 18 GB de VRAM (9B × 2 bytes) más overhead de contexto.
- GPU recomendadas: RTX 3050 (6 GB) para Q4_K_M; RTX 4090, A100 o H100 para BF16 y despliegue con mayor contexto o concurrencia.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más en cuantización Q4_K_M (por ejemplo RTX 3050, RTX 3060, RTX 4060). En BF16 requiere GPUs de gama alta o profesionales.
- Opciones de despliegue: llama.cpp/Ollama para GGUF; vLLM y TGI para BF16 con GPU; transformers + PEFT (`merge_and_unload` para fusionar el adaptador y acelerar la inferencia).
- Latencia y throughput estimados: aproximadamente 19 segundos por documento en RTX 3050 con Q4_K_M GGUF según la model card; no se proporcionan cifras de throughput en BF16 ni en GPUs de centro de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (realhold_v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_v5_train / LogiDoc-IN-9B | 9B (base) + LoRA r=32 | No disponible | 83,3% / 97,5% con Rules v2 | other | Hugging Face (adaptador) |
| LogiDoc-IN-35B-A3B-v7 | 35B MoE, 3B activos | No disponible | 82,5% / 95,8% con Rules v2 | No disponible | Proyecto LogiDoc-IN |
| LogiDoc-IN-35B-A3B-v5 | 35B MoE, 3B activos | No disponible | 75,0% / 90,8% con Rules v2 | No disponible | Proyecto LogiDoc-IN |
| LogiDoc-IN-4B | 4B (base) | No disponible | 67,5% / 75,8% con Rules v2 | No disponible | Proyecto LogiDoc-IN |

La model card menciona además comparaciones frente a modelos alojados en la nube (Gemma 4 31B, Qwen3.8-27B non-thinking, Gemma 4 26B-A4B y Qwen3.6-35B-A3B), pero no se proporcionan cifras numéricas de esas comparaciones en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador está especializado en documentos de transporte indios y dominios corporate-business, legal y transportation; su rendimiento fuera de esos dominios no está documentado.
- Riesgo de alucinación: la evaluación exige coincidencia exacta de 22 campos, y los errores en un solo dígito o flag invalidan el documento completo; el modelo puede producir campos plausibles pero incorrectos en OCR muy degradado.
- Limitaciones de contexto e idioma: la longitud de contexto del modelo base no está documentada en la model card; los idiomas soportados no se detallan, aunque el proyecto menciona datos multilingües en variantes augmentadas.
- Restricciones de licencia: la licencia es `other`, por lo que las condiciones de uso comercial deben consultarse en la licencia del modelo base `Qwen/Qwen3.5-9B` y en los términos de Adaption Labs; no se especifican restricciones concretas en la información disponible.
- Dependencia del modelo base: el repositorio solo contiene el adaptador LoRA (0,3 GB); es obligatorio descargar `Qwen/Qwen3.5-9B` para su uso y hay que fusionar los pesos con `merge_and_unload` para acelerar la inferencia.
- Caveat de producción: los benchmarks publicados corresponden al proyecto LogiDoc-IN y a variantes concretas (`v5_9b_s1`); no se garantiza que el adaptador `adaption_v5_train` por sí solo alcance esas cifras sin las reglas deterministas Rules v2.
- Los datos de entrenamiento son mayoritariamente sintéticos (16.100 filas en el proyecto), lo que puede limitar la generalización a documentos reales con formatos muy distintos.

## Enlaces

- Hugging Face: https://huggingface.co/Devanshh19/adaption_v5_train
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Demo interactiva de LogiDoc-IN: https://devanshhjalan19.github.io/logidoc-in/
- Adaption Labs: https://adaptionlabs.ai
