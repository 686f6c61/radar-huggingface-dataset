# cglab-org/Qwen4-35B-A3B-Q3-warpgrid

## Resumen

Qwen4-35B-A3B-Q3-warpgrid es una cuantización del modelo Qwen4-35B-A3B (arquitectura MoE de la familia Qwen4) realizada por cglab-org para su motor de inferencia propietario `warpgrid`, orientado a Apple Silicon. El checkpoint parte de la versión NVFP4 publicada por RadixArk y aplica un esquema de cuantización mixto: expertos enrutados en `Q3_G32_SYM_FP8` (3,25 bits por peso) y proyecciones densas en NVFP4/FP8. El objetivo declarado es ejecutar un MoE de gran tamaño en Macs con 16 GB de memoria unificada sin thrashing de swap.

El modelo no es un GGUF ni un checkpoint MLX: usa un formato nativo de `warpgrid` con LUT Lloyd-Max simétrica de 8 niveles y escalas FP8 E4M3 por grupos de 32 elementos. Según la model card, mantiene una similitud coseno de 0,9850-0,9865 frente al baseline NVFP4 y supera 5/5 pruebas de tool calling estricto con cero llamadas descartadas.

La relevancia actual es doble: por un lado, demuestra que un MoE de ~47,6 mil millones de parámetros totales puede servirse en hardware de consumo Apple con contexto de 16K; por otro, introduce un formato de cuantización no estándar que obliga a usar el runtime `warpgrid` (v0.7.0), con binarios precompilados disponibles en GitLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 47.582.180.515 (~47,6 B, dato real de safetensors) |
| Parametros activos | ~3 B (según nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 16.384 tokens en M4 de 16 GB; 65.536 tokens en M5 Max |
| Tipos de cuantizacion | Expertos enrutados: Q3_G32_SYM_FP8 (3,25 bpw); proyecciones densas y expertos compartidos: NVFP4 (W4A16) / FP8 (W8A16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con formato nativo `warpgrid` (no GGUF, no MLX) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base RadixArk/Qwen4-35B-A3B-NVFP4, que a su vez pertenece a la familia Qwen4 con arquitectura Mixture-of-Experts. El nombre "A3B" sugiere aproximadamente 3 mil millones de parámetros activos por token, aunque la model card no detalla el número exacto de expertos ni la configuración de enrutamiento. El tag `qwen4_moe` y la mención de "40 capas" con "10.240 expertos enrutados" en el texto de rendimiento indican una arquitectura MoE de grano fino con muchos expertos pequeños distribuidos en 40 capas.

La innovación técnica principal no está en el entrenamiento (no se documentan datos, tokens ni fases de RLHF/DPO) sino en la cuantización. Los expertos enrutados se comprimen a 3 bits por peso mediante una LUT Lloyd-Max simétrica de 8 niveles (±0,151, ±0,453, ±0,755, ±1,000), empaquetados en tres bitplanes con escalas FP8 E4M3 por grupos de 32 elementos, lo que resulta en 3,25 bits por peso. Las proyecciones densas y los expertos compartidos permanecen en NVFP4 o FP8. El cuantizador es `scripts/qwen4/quantize_q3.py` del repositorio `warpgrid`. El runtime usa una política de caché LRU sobre un pool de memoria Metal cableada de 8,47 GiB, lo que permite mantener residentes 7.113 de los 10.240 expertos enrutados (69,5 %) en un Mac mini de 16 GB.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque la model card no detalla evaluaciones de razonamiento.
- Tool calling / function calling: validado explícitamente con 5/5 PASS en pruebas de puertas XML `<tool_call>` estrictas, con cero llamadas descartadas tanto en M5 Max como en M4 de 16 GB.
- Razonamiento multi-paso y uso en agentes: la model card menciona "agentic & tool-call reliability" como criterio de validación de la cuantización.
- Matemáticas y código: incluidos en las pruebas de validación (5/5 PASS en math y coding), sin cifras de benchmark publicadas.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de código en local para desarrolladores con Mac: el modelo puede ejecutarse en un Mac mini M4 de 16 GB a ~13,6-14 tok/s con 16K de contexto, suficiente para autocompletado, revisión de parches y generación de tests sin enviar código a la nube.
- Agentes con tool calling en entornos Apple: la validación 5/5 en puertas XML estrictas y la ausencia de llamadas descartadas lo hacen apto para pipelines de agentes que invocan funciones externas (APIs, shell, bases de datos) en hardware de consumo.
- Prototipado de aplicaciones con contexto medio: con 16K tokens en M4 y 65K en M5 Max, sirve para procesar documentos técnicos, logs o conversaciones multi-turno sin truncar.
- Inferencia de demostración y docencia: el arranque en frío de 2,90 s y el despliegue con un único binario facilitan entornos de laboratorio o aulas con Macs.
- Evaluación de cuantizaciones agresivas: útil para investigadores que quieran medir la degradación de un MoE a 3,25 bpw frente al baseline NVFP4 (coseno 0,9850-0,9865, rel_L2 0,164).
- Servicio local de baja concurrencia: con `--max-slots 1` y 98,7 tok/s en M5 Max, adecuado para asistentes personales o herramientas internas de un solo usuario.
- Procesamiento por lotes en estaciones de trabajo Apple: en M5 Max de 128 GB con 65K de contexto se pueden encadenar tareas de resumen, extracción y clasificación sin GPU dedicada.

## Benchmarks y rendimiento

| Hardware | Contexto | Carga en frío | Decodificación | Puerta de tool calling |
|---|---|---:|---:|---|
| Apple M4 Mac mini (16 GB) | 16.384 | 2,90 s | ~13,6-14 tok/s | 5/5 PASS (0 descartadas) |
| Apple M5 Max (128 GB) | 65.536 | no disponible | 98,7 tok/s | 5/5 PASS (0 descartadas) |

Calidad de cuantización frente al baseline RadixArk/Qwen4-35B-A3B-NVFP4: similitud coseno 0,9850-0,9865; rel_L2 = 0,164. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 36,7 GB en disco; en ejecución, el pool Metal cableado configurado es de 8,47 GiB para expertos enrutados, más las proyecciones densas y el contexto.
- Hardware mínimo validado: Apple M4 Mac mini con 16 GB de memoria unificada, contexto 16K, sin swap.
- Hardware recomendado: Apple M5 Max con 128 GB para contexto 65K y 98,7 tok/s.
- GPU NVIDIA: no disponible; el formato es específico de Metal/Apple Silicon y no se menciona soporte CUDA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el objetivo son Macs de consumo con memoria unificada.
- Opciones de despliegue: exclusivamente el runtime `warpgrid` v0.7.0 (binarios precompilados en GitLab). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: carga en frío 2,90 s en M4 16 GB; decodificación ~13,6-14 tok/s en M4 y 98,7 tok/s en M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q3-warpgrid | ~47,6 B totales / ~3 B activos | 16K-65K | warpgrid nativo | apache-2.0 | Apple Silicon 16 GB+ |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base) | ~47,6 B totales | no disponible | NVFP4 | no disponible | GPU con soporte NVFP4 |
| Cuantizaciones GGUF Q3 equivalentes | mismo modelo base | según runtime | GGUF | según base | CPU/GPU mixto |
| Cuantizaciones MLX del mismo base | mismo modelo base | según runtime | MLX | según base | Apple Silicon |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Formato propietario: solo funciona con `warpgrid` v0.7.0; no es portable a llama.cpp, Ollama, vLLM ni MLX, lo que limita la integración en stacks existentes.
- Cuantización agresiva: 3,25 bpw en expertos enrutados implica pérdida de calidad (coseno ~0,985 frente al baseline); tareas sensibles a precisión numérica pueden degradarse.
- Caché parcial de expertos: en M4 de 16 GB solo el 69,5 % de los expertos está residente; el resto se sirve por LRU, lo que puede añadir latencia variable según el patrón de enrutamiento.
- Contexto limitado en hardware pequeño: 16K tokens en M4 de 16 GB es insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin evaluación.
- Sesgos y alucinaciones: no documentados en la model card; se heredan los del modelo base Qwen4-35B-A3B y los de su entrenamiento, no descrito.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base RadixArk, cuya licencia no se detalla en la información disponible.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; proyecto reciente (diciembre de 2026) con un único mantenedor, lo que implica riesgo de soporte.
- Sin benchmarks estándar publicados: la validación se limita a pruebas internas de tool calling y similitud coseno.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/Qwen4-35B-A3B-Q3-warpgrid
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Web del proyecto warpgrid: https://warpgrid.cglab.com
- Release v0.7.0 y binarios: https://gitlab.com/opensource_cglab/warpgrid/-/releases/v0.7.0
