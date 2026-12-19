# jeweled/inkling-2-next

## Resumen

Inkling 2 Next es un ajuste fino (finetune) del modelo base `thinkingmachines/Inkling-2-Small`, publicado por el usuario `jeweled` en Hugging Face bajo licencia Apache 2.0. El modelo adapta una arquitectura Mixture-of-Experts (MoE) híbrida de atención local y global con 594B parámetros totales y aproximadamente 17B parámetros activos por visita de capa, orientándose a razonamiento verificable en demostración de teoremas en Lean 4, descompilación binaria, auditoría de seguridad, criptografía, ingeniería de kernels y tareas cuantitativas.

La propuesta técnica combina dos mecanismos composables sobre los expertos MoE cuantizados congelados: un adaptador de atención unificado de rango 64 en BF16 (`MT2`) refinado mediante Weight-Space Programming (`WSP v2`), y un bucle recurrente nativo de cuatro pasadas (`D512`) sobre las 24 capas intermedias L12–L35, acoplado mediante compuertas de mensaje residual por bloques y actualizaciones LoRA de rango 16 en atención y expertos. El modelo está pensado para la competición White Circle Halo (`ft-inkling` track) y declara soporte de entrada imagen-texto a texto, con idiomas inglés y chino.

Su relevancia radica en que demuestra una estrategia de post-entrenamiento que evita la deriva de recuantización sobre pesos NVFP4/MXFP8 congelados, consolidando toda la línea de SFT y RL verificable en un único adaptador de atención en lugar de mantener varios adaptadores en tiempo de ejecución, lo que reduce interferencias entre adaptadores y simplifica el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts híbrido local/global con bucle recurrente (looped transformer) de profundidad recurrente sobre L12–L35 |
| Parametros totales | 594B (modelo base `Inkling-2-Small`) |
| Parametros activos | Aproximadamente 17B por visita de capa |
| Longitud de contexto | No disponible (la lista MTP cubre 32.768 tokens, pero no se especifica la ventana de contexto de atención) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (bloques 1x16 en L0–L39) y MXFP8 (bloques de fila 1x32 en L40–L47); adaptadores en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 202,6 GB |
| Modelo base | thinkingmachines/Inkling-2-Small (finetune) |
| Capas | 48 capas (L0–L47), `hidden_size = 4.608` |
| Expertos | 384 expertos por capa, enrutamiento `top-8` con sigmoide, `n_shared_experts = 0`, `route_scale = 8.0` |
| Adaptador de atencion | Rango 64 BF16, `lora_alpha = 32`, escala 0.5, 576 tensores, 150.208.512 parámetros |
| LoRA de atencion y expertos (D512) | Rango 16 BF16, 480 tensores (29.294.592 parámetros) y 192 tensores EP (4.756.340.736 parámetros) |
| Recurrencia entre pasadas | 289 tensores BF16 de mensaje, 113.688.576 parámetros en L12–L35 |
| Visitas efectivas de capa | 48 (T=1) en base y WSP v2; 120 (T=4 sobre L12–L35) en la variante D512 |
| Decodificacion especulativa | Borrador MTP de 5 capas |

## Arquitectura y entrenamiento

El backbone `Inkling-2-Small` es un transformer MoE híbrido de 48 capas con `hidden_size = 4.608`. Cuarenta capas usan atención de ventana deslizante y ocho capas usan atención global en las posiciones L5, L11, L17, L23, L29, L35, L41 y L47. Ocho grupos de Block Attention Residual de 6 capas (`n_layers_per_attn_res_block = 6`) permiten que las capas profundas atiendan directamente sobre estados ocultos normalizados a nivel de bloque. Cada capa enruta tokens entre 384 expertos con enrutamiento sigmoide `top-8`, sin expertos compartidos y con `route_scale = 8.0`. Los expertos enrutados usan bloques nativos NVFP4 `1x16` en L0–L39 y bloques de fila MXFP8 `1x32` en L40–L47. Un borrador de Multi-Token Prediction de 5 capas cubre una lista corta de 32.768 tokens ordenada por frecuencia.

El post-entrenamiento se organiza en una línea secuencial verificable. Primero, `stack-r64` consolida SFT agéntico multi-turno, trazas con rejection sampling y etapas de RL verificable en un único par de factores SVD de rango 64, entrenado con `Dr.GRPO` sin sesgo de longitud, conformación de ventajas `ExPPO` y CISPO, `Clip-Higher` asimétrico e importance sampling truncado sobre entornos de ejecución contenerizados. Después, `decomp-final` añade calentamiento supervisado de trayectorias y tres etapas de RL verificable sobre 81 familias de optimización binaria, ISA, ABI y ofuscación, evaluadas mediante compilación en C y equivalencia diferencial de E/S frente a binarios despojados. Finalmente, `MT2` (`decomp-lean-web3-mt2-final`, prefijo SHA-256 `45e81117b1bce`) añade reparación multi-turno de pruebas Lean 4 con compilador en el bucle, sin escapes `sorry` ni `axiom`, junto con auditoría de contratos inteligentes, reproducción de exploits y verificación de parches.

La innovación destacable es la separación entre pesos MoE congelados y adaptación de bajo rango: los expertos NVFP4/MXFP8 permanecen intactos con cero error de recuantización, mientras que la adaptación se concentra en un adaptador de atención de rango 64 plegado estáticamente (`WSP v2`) y en LoRA de rango 16 más mensajes de recurrencia entre pasadas (`D512`). El despliegue recomendado descarga solo `combined-v1` y `whitehalo` junto al base fijado; la actualización de 10,85 GB usa un cargador de inferencia de texto EP8 y cuatro pasadas por las capas 12–35.

## Capacidades

- Generación de texto y razonamiento verificable con modo de pensamiento implícito en la línea de RL (la model card no detalla etiquetas think concretas).
- Demostración de teoremas en Lean 4 con reparación de pruebas multi-turno y compilador en el bucle, sin escapes `sorry` ni `axiom`.
- Descompilación binaria y análisis de ISA, ABI y ofuscación, con verificación por compilación en C y equivalencia diferencial de E/S.
- Auditoría de seguridad de contratos inteligentes (Web3), reproducción de exploits y verificación de parches.
- Criptografía, ingeniería de kernels, tareas cuantitativas, hardware y finanzas, según los conjuntos de entornos RL declarados.
- Capacidad multimodal de entrada imagen-texto a texto (`pipeline_tag: image-text-to-text`).
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa mediante borrador MTP de 5 capas con 6 borradores a batch 1–2.
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Reparación de pruebas Lean 4 en pipelines de verificación formal: el modelo puede iterar con el compilador en el bucle para corregir pruebas que fallan, manteniendo la restricción de cero `sorry` y cero `axiom`, lo que encaja en flujos de CI de proyectos con requisitos de corrección formal.
- Descompilación asistida de binarios propietarios: con entrenamiento sobre 81 familias de optimización, ISA, ABI y ofuscación, puede generar código C candidato y validarlo por compilación y equivalencia diferencial de E/S frente al binario despojado.
- Auditoría de contratos inteligentes: el checkpoint `MT2` cubre auditoría Web3, reproducción de exploits y verificación de parches, adecuado para revisiones previas a despliegue en producción.
- Análisis criptográfico y de seguridad: los entornos RL de criptografía y ciberseguridad permiten tareas de análisis de primitivas y revisión de implementaciones, con la cautela de que el modelo puede alucinar detalles técnicos.
- Ingeniería de kernels y tareas de hardware: los conjuntos `kernel-rl-envs` y `hardware-rl-envs` sugieren uso en optimización de kernels y análisis de bajo nivel, aprovechando el bucle recurrente de cuatro pasadas para razonamiento iterativo.
- Razonamiento matemático y cuantitativo: el modo de cuatro pasadas sobre L12–L35 mejora la precisión en tareas de razonamiento; en MMLU-Pro Computer Science sube de 279/410 (68,0%) en el base a 320/410 (78,0%) con cuatro pasadas.
- Evaluación comparativa de estrategias de post-entrenamiento: el modelo sirve como referencia para investigar consolidación de adaptadores y Weight-Space Programming sobre pesos cuantizados congelados.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| MMLU-Pro Computer Science (410 ítems, zero-shot) | Inkling-2-Small (stock) | 279/410 (68,0%) |
| MMLU-Pro Computer Science (410 ítems, zero-shot) | Inkling 2 Next (cuatro pasadas) | 320/410 (78,0%) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 202,6 GB y la actualización combinada `combined-v1` + `whitehalo` pesa 10,85 GB sobre el base fijado, lo que implica que la inferencia completa requiere hardware de clase servidor.
- GPU recomendadas: el despliegue de referencia usa ocho B300 con el cargador EP8 de inferencia de texto; no se documentan alternativas en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo (RTX 4090 u similares) dado el tamaño de 594B parámetros totales y el repositorio de 202,6 GB.
- Opciones de despliegue: `transformers` con el cargador EP8 de texto descrito en `whitehalo/README.md`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa con borrador MTP de 5 capas y 6 borradores a batch 1–2, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Next | 594B | ~17B por visita de capa | No disponible | Apache 2.0 | Hugging Face (`jeweled/inkling-2-next`) |
| Inkling-2-Small (base) | 594B | ~17B por visita de capa | No disponible | No disponible en la información proporcionada | Hugging Face (`thinkingmachines/Inkling-2-Small`) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es frente a su modelo base: en MMLU-Pro Computer Science, Inkling 2 Next con cuatro pasadas obtiene 320/410 (78,0%) frente a 279/410 (68,0%) del base stock. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se concentra en dominios técnicos (Lean 4, descompilación, Web3, criptografía, kernels, cuantitativo), lo que puede sesgar el comportamiento hacia esos dominios.
- Riesgo de alucinación: relevante en tareas de seguridad, criptografía y auditoría Web3, donde el modelo puede generar análisis plausibles pero incorrectos; la verificación mediante compilador, equivalencia diferencial de E/S o reproducción de exploits mitiga parcialmente el riesgo.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Limitaciones de contexto: la longitud de contexto de atención no está documentada; la lista MTP de 32.768 tokens no equivale a la ventana de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Small` tiene su propia licencia no especificada en la información proporcionada, por lo que conviene verificar la compatibilidad antes de uso comercial.
- El modelo está asociado a la competición White Circle Halo (`ft-inkling` track) y su diseño retira un prototipo anterior de noviembre de 2026 con tabla Engram de 196,6B y mini experto compartido `A5` de `dim = 512`; las cifras de rendimiento dependen de la configuración de cuatro pasadas y del adaptador combinado.
- El despliegue de referencia requiere ocho B300 y un cargador EP8 específico; no hay garantía de funcionamiento en configuraciones alternativas.
- El repositorio es de gran tamaño (202,6 GB) y la descarga debe limitarse a `combined-v1` y `whitehalo` junto al base fijado para evitar descargas innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/jeweled/inkling-2-next
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Guía de despliegue White Halo: https://huggingface.co/jeweled/inkling-2-next/blob/main/whitehalo/README.md
- Directorio `combined-v1`: https://huggingface.co/jeweled/inkling-2-next/tree/main/combined-v1
- Directorio `whitehalo`: https://huggingface.co/jeweled/inkling-2-next/tree/main/whitehalo
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
