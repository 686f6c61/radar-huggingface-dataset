# Devanshh19/adaption_v7_complete_sft_jsonl

## Resumen

`Devanshh19/adaption_v7_complete_sft_jsonl` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, un modelo MoE de 35.000 millones de parámetros totales con 3.000 millones activos. Lo desarrolla el usuario Devanshh19 con la plataforma AutoScientist de Adaption Labs, y forma parte de la familia LogiDoc-IN, orientada a la extracción estructurada de datos de documentos de transporte de mercancías por carretera en la India y a la validación de cumplimiento de GST y e-way bills.

El adaptador convierte texto OCR ruidoso de documentos logísticos indios (lorry receipts, facturas GTA, contratos de alquiler de vehículos, e-way bills) en un objeto JSON estricto de 22 campos más 7 indicadores deterministas de cumplimiento fiscal. Se entrenó con 14.155 filas de datos adaptados, con una distribución de dominios del 85 % en corporate-business y del 15 % en transportation, y se distribuye como adaptador LoRA de 0,1 GB que debe combinarse con el modelo base.

Su relevancia radica en que demuestra un caso de uso vertical muy específico: un adaptador pequeño sobre un MoE grande que compite con modelos mucho mayores en una tarea de extracción estructurada y validación normativa, con despliegue offline posible en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.6-35B-A3B (MoE, transformer) |
| Parametros totales | 35B en el modelo base; el adaptador LoRA es de 0,1 GB |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (bitsandbytes); el modelo base admite GGUF Q4_K_M segun la model card |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT en formato chat sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, una arquitectura MoE con 35B parámetros totales y 3B activos. Los hiperparámetros registrados en la configuración de AutoScientist son: LoRA con r=64, alpha=128, dropout=0, módulos entrenables `q_proj`, `k_proj`, `v_proj` y `o_proj`, 2 épocas, batch size 8, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0, max_grad_norm 1, min_lr_ratio 0,1 y `train_on_inputs=false`.

El conjunto de entrenamiento consta de 14.155 filas de datos adaptados con distribución 85 % corporate-business y 15 % transportation, generadas mediante el flujo Visualize → Expand → AutoScientist de Adaption Labs. La evaluación se realizó sobre un conjunto de test held-out in-distribution y un conjunto de test específico de dominio para medir generalización. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la distribución por dominio.

## Capacidades

- Extracción estructurada: convierte texto OCR ruidoso de documentos de transporte indio en un JSON estricto de 22 campos.
- Validación de cumplimiento: genera 7 indicadores deterministas OK/FLAG sobre GST y e-way bills (GSTIN, números de vehículo, e-way bills ausentes, tipo de impuesto IGST vs. CGST+SGST, errores aritméticos).
- Procesamiento de documentos logísticos: lorry receipts (LR/bilties), facturas de GTA, facturas de alquiler de equipos y vehículos, e-way bills.
- Generación de texto y conversación en formato chat (heredadas del modelo base).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.
- Modo thinking: la evaluación se realizó con thinking desactivado; no se documenta soporte explícito.

## Casos de uso

- Automatización de back-office para transportistas indios: el adaptador procesa lorry receipts y facturas GTA para extraer los 22 campos estructurados, eliminando la revisión manual de documentos en pequeños operadores de transporte por carretera.
- Validación de cumplimiento fiscal: genera los 7 indicadores OK/FLAG para detectar errores de GSTIN, números de vehículo inválidos, e-way bills ausentes y errores de tipo de impuesto antes de la presentación.
- Despliegue offline en hardware de consumo: el modelo base en cuantización Q4_K_M GGUF puede ejecutarse en una GPU de portátil de 6 GB (RTX 3050), permitiendo que facturas sensibles no salgan de la oficina del transportista.
- Procesamiento de documentos con OCR ruidoso: el adaptador está entrenado para tolerar texto OCR de baja calidad, un escenario habitual en documentos escaneados de transporte.
- Integración en pipelines de contabilidad: el JSON de salida estricto de 22 campos puede alimentar sistemas de contabilidad o ERP sin postprocesado complejo.
- Evaluación de generalización a layouts no vistos: el adaptador muestra un 90,8 % de exact-match en `realhold_v3_fixed` con 120 layouts no vistos, lo que lo hace adecuado para documentos con formatos variables.
- Clasificación y enrutamiento de documentos: los dominios corporate-business y transportation permiten usar el adaptador para enrutar documentos hacia flujos específicos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la familia LogiDoc-IN, evaluada en precisión completa BF16 con temperatura 0 y thinking desactivado, sobre 1.386 documentos y con coincidencia exacta de 22 campos (un solo dígito, null o flag incorrecto invalida el documento).

| Modelo | realhold_v2 (120 docs ciegos) | realhold_v3_fixed (120 layouts no vistos) | real_sanity_6 (6 layouts reales) | logidoc_bench_v1 (1.140 docs estrés) |
|---|---|---|---|---|
| LogiDoc-IN-9B (v5_9b_s1) | 83,3 % / 97,5 % | 82,5 % / 95,8 % | 100,0 % / 100,0 % | 92,3 % / 99,6 % |
| LogiDoc-IN-35B-A3B-v7 (este adaptador) | 82,5 % / 95,8 % | 83,3 % / 90,8 % | 100,0 % / 100,0 % | 92,7 % / 99,4 % (macro) |
| LogiDoc-IN-35B-A3B-v5 | 75,0 % / 90,8 % | 90,0 % / 95,8 % | 100,0 % / 100,0 % | no disponible |

Los valores se presentan como modelo solo / con Rules v2. En la model card también se indica una win rate del 31 % frente al modelo base en el dominio corporate-business, lo que sugiere que el adaptador no supera de forma consistente al base en ese dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35B parámetros totales y 3B activos; en BF16 requiere aproximadamente 70 GB, en 4-bit (bitsandbytes) alrededor de 18-20 GB, y en GGUF Q4_K_M aproximadamente 20 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) para 4-bit o Q4_K_M; el modelo base en Q4_K_M puede ejecutarse en una GPU de portátil de 6 GB según la model card (RTX 3050, ~19 s/documento), aunque con rendimiento limitado.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M en GPUs de 6 GB o superiores, según la model card.
- Opciones de despliegue: transformers + peft + accelerate (según el ejemplo de la model card), vLLM, llama.cpp y Ollama para el modelo base en GGUF; TGI no documentado para el adaptador.
- Latencia y throughput estimados: ~19 s/documento en RTX 3050 con Q4_K_M GGUF según la model card; no se proporcionan cifras de throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | realhold_v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LogiDoc-IN-35B-A3B-v7 (este adaptador) | Qwen3.6-35B-A3B | 35B (3B activos) | no disponible | 95,8 % con Rules v2 | other | Hugging Face |
| LogiDoc-IN-9B (v5_9b_s1) | Qwen3.5-9B | 9B | no disponible | 97,5 % con Rules v2 | no disponible | Hugging Face |
| LogiDoc-IN-35B-A3B-v5 | Qwen3.6-35B-A3B | 35B (3B activos) | no disponible | 90,8 % con Rules v2 | no disponible | Hugging Face |
| LogiDoc-IN-4B (v5_aug_4b) | Qwen3.5-4B | 4B | no disponible | 67,5 % con Rules v2 | no disponible | Hugging Face |

La model card menciona comparaciones frente a Gemma 4 31B, Qwen3.8-27B (non-thinking) y Gemma 4 26B-A4B, pero no se proporcionan sus cifras en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador está entrenado específicamente para documentos de transporte indio y cumplimiento GST; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: la evaluación con coincidencia exacta de 22 campos muestra tasas de fallo del 4,2 % al 9,2 % en los conjuntos ciegos, por lo que en producción conviene aplicar validación adicional (Rules v2) y revisión humana en casos flag.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada. El modelo está orientado a documentos en inglés indio.
- Restricciones de licencia: licencia "other", sin términos de uso comercial especificados en la información disponible; es necesario consultar la licencia del modelo base Qwen3.6-35B-A3B y del adaptador antes de uso comercial.
- Caveats para producción: el adaptador requiere el modelo base completo (35B) para funcionar; no es un modelo autónomo. La win rate del 31 % frente al base en corporate-business indica que el adaptador no siempre mejora al modelo base en ese dominio. La evaluación se realizó con thinking desactivado, y no se documenta el comportamiento con thinking activado.

## Enlaces

- Hugging Face: https://huggingface.co/Devanshh19/adaption_v7_complete_sft_jsonl
- Demo interactiva LogiDoc-IN: https://devanshhjalan19.github.io/logidoc-in/
- Adaption Labs: https://adaptionlabs.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
