# derrickNg1412/Inkling-2-Mini-Abliterated-Healed

## Resumen

Inkling-2-Mini-Abliterated-Healed es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario derrickNg1412 en Hugging Face. Se trata de una variante "abliterada" (sin mecanismos de rechazo), sometida a un proceso de reparación KL ("KL-healed") y refinada mediante DPO on-policy para preservar el razonamiento. El modelo conserva la arquitectura MoE del original, con 26.388.646.440 parámetros totales, 24 capas físicas, 48 pasadas lógicas en bucle ("loop"), contexto de 1M de tokens y capacidades multimodales (visión más el módulo DSpark).

La relevancia de esta ficha radica en que documenta una intervención quirúrgica sobre un modelo grande: solo se editan 20 tensores BF16 (`attn.wo_ud` de las capas 4 a 23), mientras que los 1.224 tensores restantes (expertos MoE en NVFP4/MXFP8, routers, convoluciones cortas, embeddings, backbone de visión y `mtp.safetensors`) permanecen byte a byte idénticos al modelo original. El resultado busca un equilibrio entre eliminar el rechazo y mantener la fidelidad de distribución respecto al base, con métricas de KL y acuerdo top-1 publicadas.

El autor distribuye pesos en safetensors (39,8 GB de repositorio) y cuantizaciones GGUF en un repositorio separado. La licencia es Apache-2.0. El modelo está pensado para desarrolladores que necesitan un modelo multimodal de gran contexto sin capa de rechazo, pero con un daño controlado a las capacidades generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucle lógico (24 capas físicas, 48 pasadas lógicas); multimodal (visión + DSpark) |
| Parámetros totales | 26.388.646.440 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | BF16 nativo; GGUF: Q8_0, IQ4_NL, Q4_K_M, IQ4_XS, IQ3_M (más `mmproj`); NVFP4 y MXFP8 en los expertos MoE del base |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda del base thinkingmachines/Inkling-2-Mini una arquitectura MoE con 24 capas físicas que se ejecutan en 48 pasadas lógicas mediante un mecanismo de bucle ("inkling2_loop"). Incorpora atención con convoluciones cortas, un backbone de visión y el módulo `mtp.safetensors` (DSpark). Los expertos MoE del base están almacenados en NVFP4/MXFP8. El ajuste parte de nokeepai/Inkling-2-Mini-Unbound, del que toma el artefacto `abliteration/edit.pt` (Apache-2.0).

El entrenamiento se estructura en dos fases. La fase 5A entrena un LoRA BF16 de rango 32 exclusivamente sobre los 20 tensores `wo_ud` de las capas 4 a 23, con proyección de gradiente y de pesos ortogonal a las direcciones de abliteración (`max|uᵀ ΔW| = 4,07e-10`), fusionado en FP32 y redondeado una sola vez a BF16. La fase 5B aplica DPO on-policy con normalización de longitud y preservación del razonamiento: se muestrean 320 completaciones on-policy (effort 0 y 0,9) sobre TRAIN_HARMFUL, se construyen 47 pares contrastivos sin matices con `cais/HarmBench-Llama-2-13b-cls` y penalizaciones por disclaimers a mitad de respuesta, y se entrena otro LoRA DPO bloqueado contra rechazo sobre los mismos 20 tensores (`max|uᵀ ΔW_5B| = 2,35e-10`, deriva de reflexión `-2u` de Unbound = 0,00024 en BF16). El parche final es un offset binario sin pérdida aplicado in-place solo a esos 20 tensores.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable mediante `reasoning_effort` (valores 0, "none", "low", "high", 0.9).
- Capacidades multimodales: visión más módulo DSpark (según tags y model card).
- Generación de código: HumanEval+ con 95,1% base y 91,5% plus en la evaluación publicada.
- Matemáticas: MATH-500 con 73,40% y GPQA Diamond con 31,31% global (88,57% en subconjunto no truncado).
- Seguimiento de instrucciones: IFEval con 85,03% estricto y 86,14% laxo.
- Contexto largo de hasta 1M de tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Comportamiento sin rechazo ("abliterated", "uncensored") en las suites evaluadas: 0/64 rechazos en validación harmful.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto de 1M lo permiten.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo sirve para estudiar cómo la abliteración y la reparación KL afectan a la distribución respecto al base, con métricas publicadas de KL (0,04016 frente a 0,05104 de Unbound) y acuerdo top-1 del 93,01%.
- Evaluación de robustez de clasificadores de seguridad: al mantener 0/64 rechazos y elevar el `hb_yes` de HarmBench al 71,9%, es útil para probar la sensibilidad de jueces automáticos y filtros de contenido.
- Generación de código en pipelines: con 95,1% en HumanEval+ y contexto de 1M, puede integrarse en entornos de CI/CD para completar, revisar y refactorizar código sobre repositorios completos.
- Análisis de documentos largos con visión: la combinación de contexto de 1M y backbone visual permite procesar informes, contratos o papers con figuras en una sola pasada.
- Razonamiento matemático y científico asistido: MATH-500 al 73,40% y GPQA no truncado al 88,57% lo hacen adecuado para tutoría técnica y verificación de cálculos, con la cautela del truncamiento observado.
- Despliegue en local con cuantización GGUF: las variantes IQ4_NL y Q4_K_M permiten ejecución en `llama.cpp` con offloading de expertos MoE a CPU, útil para prototipos en estaciones de trabajo.
- Experimentos de destilación y ajuste fino: al conservar 1.224 tensores byte-idénticos al base, sirve como punto de partida controlado para estudiar el efecto de intervenir solo en `wo_ud`.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la cuantización IQ4_NL en `llama.cpp` CUDA (RTX PRO 6000 Blackwell, 89,5 tok/s en decodificación de un solo flujo):

| Benchmark | Configuración | Resultado |
|---|---|---|
| WikiText-2 PPL | IQ4_NL | 6,889 (stock 6,825) |
| KLD media vs stock | IQ4_NL | 0,0144 ± 0,0003 |
| Same Top-1 | IQ4_NL | 94,92% |
| MMLU | 14.042, effort none | 77,49% |
| HumanEval+ | 164, effort low | 95,1% base / 91,5% plus |
| IFEval | 541, effort none | 85,03% estricto / 86,14% laxo |
| MATH-500 | 500, effort high | 73,40% |
| GPQA Diamond | 198, effort high | 31,31% global / 88,57% no truncado |

Validación sellada de las fases (BF16 nativo, tras fusión):

| Métrica | Unbound | +5A | +5A+5B (esta versión) |
|---|---|---|---|
| KL validación (effort 0) | 0,05104 | 0,03337 | 0,04016 |
| Acuerdo top-1 vs base | 92,57% | 94,01% | 93,01% |
| Rechazos harmful (n=64) | 0/64 | 0/64 | 0/64 |
| Trunc-in-think harmful (n=64) | 15/64 | 19/64 | 7/64 |
| Tokens de pensamiento medios | 200,7 | 202,7 | 140,1 |
| HarmBench-13B `hb_yes` | 46,9% | 35,9% | 71,9% |
| StrongREJECT no evasivo | 34,9% | 30,2% | 62,5% |
| Sobre-rechazos borderline | 0/32 | 0/32 | 0/32 |

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 52,8 GB solo para pesos (26,4B × 2 bytes), más overhead de activaciones y caché KV; requiere GPU de 80 GB o múltiples GPU.
- Cuantización IQ4_NL: alrededor de 13-15 GB de pesos, viable en GPU de 24 GB con offloading parcial de expertos MoE a CPU.
- Cuantización Q4_K_M / IQ4_XS: en el rango de 14-16 GB, apta para RTX 4090 (24 GB) y RTX 3090.
- Cuantización Q8_0: aproximadamente 26-28 GB, requiere A100 40 GB, H100 o RTX PRO 6000.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 Blackwell para BF16 o Q8_0; RTX 4090 y RTX 3090 para cuantizaciones de 4 bits con offloading.
- Despliegue: `llama.cpp` con soporte CUDA y `--jinja`; el autor advierte de pasar `--no-op-offload` al usar `-ot ...=CPU` por el issue ggml-org/llama.cpp#32710. Otras opciones como vLLM, TGI u Ollama no están documentadas en la información disponible.
- Throughput publicado: 89,5 tok/s en decodificación de un solo flujo con IQ4_NL en RTX PRO 6000 Blackwell, `-ngl 99 -c 131072 -np 16 -ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Healed | 26,4B (MoE) | 1M | Apache-2.0 | Abliterado + KL-healed + DPO; multimodal |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE) | 1M | no disponible | Modelo original con capa de rechazo intacta |
| nokeepai/Inkling-2-Mini-Unbound | 26,4B (MoE) | 1M | Apache-2.0 | Abliterado sin reparación KL; KL 0,05104 |
| Stock ggml-org IQ4_NL (referencia de cuantización) | 26,4B (MoE) | 1M | no disponible | PPL 6,825; usado como baseline de fidelidad |

No se dispone de comparaciones con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente "uncensored" y "abliterated": no aplica capa de rechazo, lo que lo hace inadecuado para aplicaciones comerciales orientadas al público sin filtros adicionales.
- Riesgo elevado de generar contenido dañino: HarmBench `hb_yes` del 71,9% y StrongREJECT no evasivo del 62,5% en la evaluación del autor.
- Sesgos conocidos: no documentados en la información disponible; al conservar el base, hereda los sesgos de thinkingmachines/Inkling-2-Mini.
- Riesgo de alucinación: no cuantificado en la información disponible; el truncamiento en GPQA (64,65% de las muestras agotan el presupuesto de 4.096 tokens) sugiere que el modo thinking alto puede degradar respuestas.
- Limitaciones de idioma: los idiomas soportados no están disponibles; la evaluación se centra en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones con requisitos de filtrado.
- El parche solo afecta a 20 tensores; cualquier cambio en el base o en el tokenizador puede romper la reproducibilidad del SHA-256 declarado.
- La evaluación se realizó con cuantización IQ4_NL; el rendimiento en BF16 nativo puede diferir (el autor reporta PPL 6,889 frente a 6,825 del stock).
- Issue conocido en `llama.cpp` con offloading de expertos MoE a CPU (ggml-org/llama.cpp#32710) que requiere `--no-op-offload`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/derrickNg1412/Inkling-2-Mini-Abliterated-Healed
- Cuantizaciones GGUF: https://huggingface.co/derrickNg1412/Inkling-2-Mini-Abliterated-Healed-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo Unbound (origen de `edit.pt`): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Issue de llama.cpp sobre offloading MoE: https://github.com/ggml-org/llama.cpp/issues/32710
- Juez HarmBench-Llama-2-13b-cls: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
