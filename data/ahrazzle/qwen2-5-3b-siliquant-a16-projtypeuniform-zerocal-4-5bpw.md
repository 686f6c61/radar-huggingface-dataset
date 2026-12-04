# ahrazzle/Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw es una versión cuantizada del modelo Qwen2.5-3B de Alibaba Qwen, publicada por ahrazzle (Moissanite Labs / Foundation-0). Aplica una técnica propia de cuantización por retículos denominada SiliQuant, que codifica cada vector de pesos en el retículo A_16 con Extended Hamming [16, 11, 4], empaquetado en bytes mínimos y con escalas almacenadas como bits IEEE-754 exactos. El resultado es un checkpoint de 2,25 GiB que comprime el modelo base aproximadamente 2,55 veces respecto a BF16.

La característica diferencial es que la cuantización es estrictamente zero-calibration: no usa ningún token de calibración ni pase de activaciones. El enrutado es por tipo de proyección: down_proj se cuantiza en el eje sin rotar (A_16 axis-wise) y el resto de proyecciones (q, k, v, o, gate, up) se rotan mediante Block-H4 antes de cuantizar, sin permutaciones en tiempo de ejecución. Esto evita amplificar los outliers del MLP a través de la mezcla de Hadamard.

El modelo es relevante para quienes necesitan desplegar un modelo conversacional de 3B en hardware modesto manteniendo una fidelidad razonable respecto al BF16 original: la model card reporta una perplejidad de 3,217 frente a 3,112 del original en CPython held-out, con un 93,69% de coincidencia top-1. La arquitectura subyacente es un transformer decoder Qwen2 con embeddings atados (tie_word_embeddings=True).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 (qwen2, tie_word_embeddings=True) |
| Parámetros totales | 2.040.730.470 (safetensors); 2.774.532.096 pesos en las 252 capas lineales cuantizadas |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | SiliQuant A_16 Extended Hamming [16, 11, 4], group size g=128, objetivo 4,5 bpw, bitwidth efectivo 5,1744 bpw; cocientes empaquetados en 2, 3 o 4 bits por capa; escalas fp16/fp32 en bits exactos |
| Idiomas soportados | Inglés (según la model card); resto no disponible |
| Licencia | Qwen Research License (heredada de Qwen/Qwen2.5-3B) |
| Formato de pesos | safetensors (siliquant-hf-v1, requiere custom_code con transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-3B, un transformer decoder denso con atención causal estándar y embeddings atados. La intervención de SiliQuant afecta a las 252 capas lineales (q, k, v, o, gate, up, down), que se codifican en el retículo A_16 = 2Z^16 + C_[16,11,4]. Cada vector de pesos se representa mediante bits sistemáticos de Extended Hamming [16, 11, 4] (campo qham11, 0,6875 bpw, que reconstruye las cinco coordenadas de paridad {0, 1, 2, 4, 8}), cocientes empaquetados en el mínimo de bytes por capa (qquot, k_bits en {2, 3, 4}) y tuplas CSR dispersas para desbordamientos (qov_rowptr, qov_col, qov_val). Las escalas de bloque se guardan como patrones de bits enteros IEEE-754 (scales_fp16_bits, colscale_fp32_bits) para evitar la truncación de mantisa de BF16. Embeddings, lm_head, pesos de RMSNorm y sesgos permanecen en bfloat16 sin tocar.

La innovación técnica principal es el enrutado por tipo de proyección sin calibración: down_proj se cuantiza en el eje sin rotar para no amplificar los outliers pesados del MLP mediante la mezcla de Hadamard, mientras que el resto de proyecciones se rotan con Block-H4. No hay corpus de calibración (use_colscale=False, 0 tokens, 0 pases de activaciones) ni permutaciones en runtime. La model card reporta 0 errores de síndrome SECDED sobre 173.408.256 bloques A_16 con max_abs_roundtrip_diff=0.0, lo que indica que la codificación y decodificación de pesos es algebraicamente exacta. No se documenta en la información disponible ningún proceso de RLHF o DPO específico para esta versión; se hereda el del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-3B.
- Razonamiento y matemáticas de nivel medio, condicionado a la pérdida de fidelidad de la cuantización (93,69% de coincidencia top-1 en CPython).
- Generación de código, con la misma caveat de fidelidad respecto al BF16.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en esta versión cuantizada).
- Capacidades multilingües del modelo base, aunque la model card solo declara inglés.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.
- Inferencia con kernels PTX propios para sm_86 (Ampere), con microkernels sin spill (<= 40 registros, 0 B de spill, 0 LDL/STL).

## Casos de uso

- Despliegue conversacional en GPU de consumo: con 2,25 GiB de checkpoint, el modelo cabe holgadamente en una RTX 3060 de 12 GB o una RTX 3080 Laptop de 8 GiB, permitiendo servir un chatbot multi-turno en local sin cuantización adicional.
- Prototipado de asistentes con contexto moderado: útil para iterar sobre prompts y flujos de agente en estaciones de trabajo con una sola GPU, gracias a la reducción de memoria frente al BF16 (2,55 veces menos peso).
- Evaluación de técnicas de cuantización: sirve como referencia reproducible de SiliQuant zero-calibration para comparar perplejidad y divergencia KL frente a otros esquemas (A_16 axis, E_8 + H_8, Block-H4 uniforme) sobre los mismos splits.
- Generación de código en entornos con recursos limitados: adecuado para autocompletado o explicación de fragmentos en IDE, aceptando la pérdida de fidelidad top-1 de aproximadamente 6 puntos respecto al BF16.
- Investigación en eficiencia energética: los kernels PTX documentados (607,9–610,8 Gw/s, 96,0–96,5% de STREAM Triad, 48,96–66,48 W NVML en proyecciones 4096x11008) permiten medir consumo por token en sm_86.
- Fine-tuning ligero o adaptación con LoRA: al mantener embeddings, lm_head y RMSNorm en bfloat16, es posible entrenar adaptadores sobre las capas cuantizadas si el framework lo soporta, aunque requiere validación propia.
- Servicio de bajo throughput en CPU/GPU híbrida: la model card proyecta 219,1–220,2 tok/s y 0,228–0,309 J/token en GPU para el conjunto de kernels, lo que lo hace viable para cargas interactivas ligeras.

## Benchmarks y rendimiento

| Métrica | BF16 referencia | Esta versión | Comparación |
|---|---|---|---|
| CPython held-out PPL | 3,111936 | 3,217156 | 0,034327 KL (-11,02% vs A_16 axis; -6,57% vs E_8 + H_8) |
| CPython top-1 agreement | 100,0% | 93,6888% | Zero calibration (g=128, 5,1744 bpw) |
| WikiText-2 validation PPL | 10,970193 | 11,268631 | 0,046336 KL (-0,75% vs A_16 axis; -3,35% vs Block-H4 uniforme) |
| WikiText-2 top-1 agreement | 100,0% | 89,3836% | Compresión total 2,5529x (2.417.556.599 B) |

| Hardware | Carga | Potencia media | Energía por token | Eficiencia | Estado |
|---|---|---|---|---|---|
| RTX 3080 Laptop (sm_86) | PTX down_proj 4096x11008 (a16_axis) | 48,96 W (NVML) | 0,00370 J/llamada | 270,4 llamadas/J | Telemetría NVML verificada (610,85 Gw/s, 96,48% Triad) |
| RTX 3080 Laptop (sm_86) | PTX down_proj 4096x11008 (block_h4) | 66,48 W (NVML) | 0,00503 J/llamada | 198,8 llamadas/J | Telemetría NVML verificada (607,90 Gw/s, 96,01% Triad) |
| RTX 3080 Laptop (sm_86) | Suma de kernels de proyección Qwen2.5-3B | 48,96–85,92 W | 0,228–0,309 J/token (GPU) | 3,23–4,39 tok/J (GPU) | Proyectado desde kernels sm_86 (219,1–220,2 tok/s, 56→71 °C) |
| RTX 3080 Laptop (8 GiB) | Serving E2E PyTorch siliquant-hf-v1 | No registrado | No registrado | No registrado | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,25 GiB solo para pesos en el checkpoint; con caché KV y overhead de runtime, se estima un uso de 4–6 GiB para contextos moderados (estimación propia, no confirmada por el autor).
- GPU recomendadas: RTX 3080 Laptop (8 GiB, sm_86, la plataforma validada por el autor), RTX 3060 12 GB, RTX 4070/4080, A100 y H100. Los microkernels PTX documentados son específicos de sm_86 (Ampere); otras arquitecturas requerirán el fallback de PyTorch.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6–8 GiB de VRAM.
- Opciones de despliegue: transformers con custom_code (siliquant-hf-v1); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 219,1–220,2 tok/s proyectados en RTX 3080 Laptop para la suma de kernels de proyección; el serving E2E no está registrado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bitwidth | Licencia | Fidelidad vs BF16 |
|---|---|---|---|---|---|
| Qwen2.5-3B (BF16) | 3,09B | 32K (según modelo base) | bfloat16 | Qwen Research | Referencia |
| Qwen2.5-3B-Siliquant A16 (esta versión) | 2,04B (safetensors) | No disponible | safetensors SiliQuant, 5,1744 bpw efectivos | Qwen Research | 93,69% top-1 CPython; 89,38% WikiText-2 |
| Qwen2.5-3B en GGUF Q4_K_M (referencia externa) | ~3B | 32K | GGUF, ~4,5 bpw | Qwen Research | No disponible en esta ficha |
| Qwen2.5-3B en AWQ/GPTQ 4-bit (referencia externa) | ~3B | 32K | safetensors, 4 bpw | Qwen Research | No disponible en esta ficha |

La comparación con GGUF y AWQ/GPTQ es orientativa: no se dispone de métricas de fidelidad de esas variantes en la información proporcionada, por lo que la comparación directa de rendimiento no está disponible.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso comercial; es necesario revisar los términos heredados de Qwen/Qwen2.5-3B antes de cualquier despliegue en producción.
- Pérdida de fidelidad medible: 93,69% de coincidencia top-1 en CPython y 89,38% en WikiText-2 implican que aproximadamente 1 de cada 10 tokens generados difiere del BF16, con impacto acumulativo en tareas de razonamiento largo.
- Riesgo de alucinación heredado del modelo base y potencialmente amplificado por la cuantización en dominios fuera de la distribución de evaluación.
- Idiomas: la model card solo declara inglés; el comportamiento multilingüe no está verificado en esta versión cuantizada.
- Longitud de contexto no documentada para esta versión; no se confirma que se preserve la ventana del modelo base.
- Dependencia de custom_code: requiere transformers con el código de SiliQuant; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de serving.
- Los kernels PTX están optimizados para sm_86 (Ampere); en arquitecturas más nuevas o más antiguas se usará el fallback de PyTorch con rendimiento no documentado.
- El serving E2E en PyTorch no tiene telemetría registrada (potencia, latencia, throughput reales), por lo que las cifras de tok/s son proyecciones a partir de microkernels.
- No se documentan sesgos específicos de esta versión; se heredan los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw
- Colección SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub de SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
