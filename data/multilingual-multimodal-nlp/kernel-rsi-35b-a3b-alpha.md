# Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha

## Resumen
Kernel-RSI-35B-A3B-Alpha es un checkpoint fusionado por pesos (weight merge) publicado por Multilingual-Multimodal-NLP sobre el modelo base Qwen3.6-35B-A3B. Se ha construido mediante interpolación lineal en FP32 entre el checkpoint ajustado por SFT (Step 500, conocido como Alpha) al 40 % y el modelo base oficial al 60 %, con el objetivo de reducir la degradación observada en la generación y validación de kernels Triton de GPU asistida por herramientas. La arquitectura es qwen3_5_moe, con 35.107.181.936 parámetros totales en formato BF16 (pesos de ~70,2 GB en 16 shards safetensors) y soporte multimodal image-text-to-text. Contexto máximo de la evaluación: 262.144 tokens, con 65.536 tokens de salida máxima.

El modelo está pensado para agentes de código especializados en optimización de kernels (ATen, cuBLAS, Triton, vLLM 0.13) que operan en horizontes largos y usan tool calling. La carta recomienda servirlo con vLLM usando `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`, y reporta 167/210 tareas verificadas y 140/210 pasadas en la suite completa KernelGenBench con el arnés harnesv15 (4 h de presupuesto efectivo). Es relevante porque muestra que anclar de vuelta al modelo base un SFT sobre iteraciones recupera fiabilidad de envío (de 30,00 % a 66,67 % de aciertos finales frente al padre Alpha), aunque el modelo NO es una evaluación independiente: el padre SFT se entrenó sobre trayectorias del test set oficial (testset_training=true), por lo que sus cifras son reproducción, no generalización.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE; según metadatos `architectures` del checkpoint) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible en los metadatos proporcionados |
| Longitud de contexto | 262.144 tokens (usado en la evaluación KernelGenBench); 65.536 tokens de salida máxima; longitud nativa del base no confirmada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; sin variantes GGUF/4-bit publicadas) |
| Idiomas soportados | no disponible (el autor no declara listado de idiomas) |
| Licencia | Apache 2.0 (declarada en la card y en la config del modelo) |
| Formato de pesos | safetensors (16 shards, 70.214.494.520 bytes; BF16/F32) |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Relacion con base | merge (lineal FP32: 0.40×Alpha + 0.60×Base) |
| Dtype expuesto | BF16 (cast de vuelta tras interpolación FP32) |
| Libreria requerida | transformers >= versión con soporte `qwen3_5_moe` (config exportada registra 5.16.0), PyTorch, Accelerate |
| Tamano del repo | 140,4 GB |
| Descargas / likes (metadatos) | 129 / 1 |
| Fecha de creacion | 2026-12-10 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento
El checkpoint no es un entrenamiento nuevo desde cero, sino una fusión de pesos entre dos modelos: el SFT de referencia (`Kernel-RSI-35B-A3B-Alpha`, Step 500) y el base oficial `Qwen/Qwen3.6-35B-A3B`. La construcción, por tensor, es una interpolación lineal en FP32 con cast al dtype original: `theta_merged = 0.40 * theta_Alpha_Step500 + 0.60 * theta_Qwen3.6-35B-A3B`. El proceso afecta a 1.026 tensores en total (617 modificados, 409 idénticos), sin NaN ni Inf. La norma L2 del desplazamiento de pesos frente al base es 13,0631 (0,54 % relativo) y frente a Alpha Step 500 es 20,0584. La arquitectura, processor y plantilla de chat son idénticas a las del base (`qwen3_5_moe`).

El padre SFT se entrenó con fine-tuning completo sobre 8.120 filas procedentes de 6.548 sesiones de profesor generadas a partir del test set oficial de KernelGenBench (`testset_training=true`). Esa decisión introduce una advertencia clave: la evaluación sobre KernelGenBench 210 heredada por el merge no es una medida de generalización independiente (`independent_generalization=false`). El autor indica además que el anclaje al base corrige la sobreiteración del SFT puro (Alpha perdió 44 tareas que había verificado antes del envío final), lo que explica el aumento de 105 → 167 tareas verificadas y de 30 % a 66,67 % de aciertos finales. El contexto y el formato de salida (262.144/65.536 tokens) y el parámetro `autocompact_pct=75` se usan en el arnés de evaluación, no como especificación propia del modelo.

## Capacidades
- Generación de código de bajo nivel: kernels Triton de GPU, kernels ATen y llamadas a cuBLAS, orientado a optimización de rendimiento.
- Tool calling / function calling: la card indica servir con vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Razonamiento con etiquetas think: soporte de "thinking mode" declarado mediante el parser de razonamiento `qwen3` en vLLM.
- Agentes multi-paso: el modelo está diseñado y evaluado como agente de horizontes largos (hasta 4 h efectivas / 6 h de reloj, con comandos de herramienta).
- Multimodalidad: pipeline `image-text-to-text` (entrada de imagen + texto) heredada del base Qwen3.6-35B-A3B.
- Multilingüe: no disponible (no se declara lista de idiomas).
- Ajuste de precisión numérica: el autor reporta medianas de speedup y precisiones verificadas en las suites; no se declara validación de corrección numérica formal más allá del criterio del arnés.

## Casos de uso
- Generación de kernels Triton para operadores ATen: dado un operador de PyTorch y el código de referencia, el modelo propone un kernel Triton y lo verifica con tool calls; encaja porque la evaluación reporta 85,5 % de tareas ATen verificadas en el merge.
- Aceleración de operaciones BLAS: sustitución de llamadas cuBLAS por kernels optimizados en escenarios de cuello de botella computacional; la suite cuBLAS reporta 94,0 % de tareas verificadas.
- Integración en pipelines de inferencia con vLLM: optimización de kernels de la propia vLLM 0.13 con el parser de herramientas `qwen3_coder` habilitado.
- Agentes de optimización autónomos con verificación iterativa: pipelines que compilan, ejecutan tests y reintentan; el merge mantiene 167/210 tareas verificadas, frente a 107/210 de Alpha, lo que reduce fallos de envío final.
- Investigación en fusión de pesos (merge/linear interpolation): reproducción de experimentos con pesos intermedios, chequeos de integridad y comparación con el base; el repo incluye `CHECKSUMS.json` y `TRAINING_PROVENANCE.json`.
- Generación de código de bajo nivel asistida por imagen-texto: por ejemplo, a partir de capturas de perfiles o de diagramas de operadores, con el pipeline `image-text-to-text` del base.
- Evaluación de fiabilidad de checkpoints: uso del arnés harnesv15 para medir diferencia entre "verificado en iteración" y "pasado en envío final", un protocolo útil para auditar SFT sobre tests.
- Fine-tuning posterior (SFT/DPO) sobre dominio de kernel: partir del merge como inicialización más estable que el SFT puro por sobreiteración.

## Benchmarks y rendimiento
Evaluación end-to-end sobre KernelGenBench completo (210 tareas: 110 ATen, 50 cuBLAS, 50 vLLM 0.13), arnés `harnesv15` (commit `4c41b71`), 4 h de presupuesto efectivo / 6 h de reloj, contexto 262.144, salida máxima 65.536, `autocompact_pct=75`.

| Modelo | Concurrencia y velocidad | ATen (110) | cuBLAS (50) | vLLM 0.13 (50) | Verificadas / 210 | Finales / 210 | Speedup mediano (≥1× / máx.) | Generalización independiente |
|---|---|---:|---:|---:|---:|---:|---|---|
| Qwen3.6-35B-A3B (Base, 4h) | 112-way (4×TP4), 14,9 tok/s/pet. | 57 (51,8 %) | 33 (66,0 %) | 16 (32,0 %) | 106/210 (50,48 %) | 104/210 (49,52 %) | 0,495× (15 / 4,25×) | Sí |
| Kernel-RSI-35B-A3B-Alpha (Step 500, 4h) | 96-way (4×TP2), 24,3 tok/s/pet. | 53 (48,2 %) | 38 (76,0 %) | 16 (32,0 %) | 107/210 (50,95 %) | 63/210 (30,00 %) | 0,404× (5 / 3,40×) | No (`testset_training=true`) |
| Merge 0.4×Alpha + 0.6×Base (4h) | 48-way (2×TP4), 29,9 tok/s/pet. | 94 (85,5 %) | 47 (94,0 %) | 26 (52,0 %) | 167/210 (79,52 %) | 140/210 (66,67 %) | 0,458× (15 / 4,76×) | No (`testset_training=true`) |

Observaciones del autor:
- Sensibilidad al throughput: a 9,1 tok/s/pet. (210-way, 5h), los mismos pesos obtuvieron 144/210 verificadas y 114/210 finales. Mantener ≥ 20–30 tok/s/pet. es importante para evaluaciones de kernel agent de horizonte largo.
- El merge supera a ambos padres en +60 y +61 tareas finales, respectivamente.
- No se publican MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada: al menos ~70,2 GB en BF16 para los pesos, más KV cache y overhead de activaciones (la card advierte de "provision sufficient accelerator memory for approximately 70.2 GB of BF16 weights plus runtime KV cache").
- Configuraciones usadas en la evaluación: 2×TP4 (8 aceleradores) a 48-way y 4×TP4 (16 aceleradores) a 112-way, con 29,9 tok/s por petición en el merge.
- GPU recomendadas: para BF16 completo se necesitan nodos multi-GPU grandes (H100/H200, A100 80 GB). Individualmente, H100 80 GB no contiene 70,2 GB + KV sin tensor parallelism; con 2×H100 (TP2) o 4×A100 80 GB es viable.
- ¿Cabe en consumer GPU? No en BF16 con VRAM estándar (RTX 4090 24 GB, 5090 32 GB). Con cuantización 4-bit hipotética (~18–20 GB de pesos) podría entrar, pero el autor no publica variantes cuantizadas ni GGUF; no disponible como dato oficial.
- Despliegue: vLLM recomendado (`--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`), tensor parallel TP2/TP4. Transformers + Accelerate con `AutoModelForImageTextToText` y `device_map="auto"` como alternativa. llama.cpp/Ollama no son compatibles por defecto dado que no hay artefactos GGUF publicados.
- Latencia y throughput: 29,9 tok/s/pet. a 48-way (2×TP4) en la configuración del merge; 14,9 tok/s/pet. del base a 112-way; 24,3 tok/s/pet. de Alpha a 96-way. No se informa latencia por token en solitario.

## Comparativa con modelos similares
| Modelo | Parametros totales | Contexto | Resultado KernelGenBench (final verificadas) | Licencia | Disponibilidad | Notas |
|---|---|---:|---:|---|---|---|
| **Kernel-RSI-35B-A3B-Alpha (merge 0.4/0.6)** | 35,1 B | 262.144 tokens (config. eval.) | 140/210 (66,67 %) | Apache 2.0 | Hugging Face, repo 140,4 GB | `testset_training=true` |
| Qwen3.6-35B-A3B (base) | 35,1 B | misma familia | 104/210 (49,52 %) | Apache 2.0 | Hugging Face | Evaluado con 112-way, generalización sí |
| Kernel-RSI-35B-A3B-Alpha (Step 500) | 35,1 B | misma familia | 63/210 (30,00 %) | Apache 2.0 | Hugging Face (versión anterior en main) | `testset_training=true` |
| Alternativas de mismo tamaño no evaluadas | — | — | no disponible | — | — | La card no compara con modelos fuera de la familia |

Nota: la familia comparable más directa es el propio base Qwen3.6-35B-A3B; no se aportan datos de otros modelos de ~35 B (p. ej. Qwen3-32B o similares) en la información disponible.

## Limitaciones y advertencias
- **No es una evaluación independiente**: el padre SFT se entrenó con trayectorias del test set oficial de KernelGenBench (`testset_training=true`), por lo que los resultados 167/210 y 140/210 no son generalización válida ni se pueden comparar en igualdad de condiciones con modelos sin contaminación de test.
- **Dependencia del arnés**: las métricas dependen de `harnesv15` (`4c41b71`), que impone 4 h/6 h, 262.144 de contexto y `autocompact_pct=75`; con menor throughput (9,1 tok/s/pet.) cae a 144/210 verificadas y 114/210 finales.
- **Riesgo de alucinación**: no se ha publicado una evaluación de alucinación; en código generado por agentes sin verificación numérica, el riesgo de kernels incorrectos es alto (el autor reporta tasas de fallo de envío no triviales: 27/210 tareas perdidas entre verificación y resultado final).
- **Idiomas**: sin lista declarada de idiomas soportados en el modelo; el checkpoint es de código y multimodal, no hay datos de idiomas.
- **Licencia**: Apache 2.0 heredada del base, pero la inclusión de trayectorias del test set oficial tiene implicaciones de uso académico y de evaluación; las cifras se deben citar con la advertencia de contaminación.
- **Arquitectura y dependencias**: requiere versiones recientes de transformers con soporte `qwen3_5_moe` (la config exportada registra 5.16.0); transformers anteriores fallarán al cargar.
- **Tamaño y despliegue**: 140,4 GB de repo y 70,2 GB de pesos BF16; no cabe en una GPU consumer y no se ofrecen cuantizaciones oficiales.
- **Precisión numérica**: los pesos son BF16 con cast desde FP32; el autor no valida error numérico formal frente a kernel de referencia más allá de las pruebas del arnés.
- **Metadatos inconsistentes**: la card llama al modelo "FlagOS-Coder-V1" en el encabezado (y el ejemplo de código usa `Multilingual-Multimodal-NLP/FlagOS-Coder-v1`), mientras que el ID del Hub es `Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha`. Debe verificarse el ID al descargar.

## Enlaces
- Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Código (GitHub, rama Kernel-RSI): https://github.com/CSJianYang/Industrial-Coder/tree/main/Kernel/Kernel-RSI
- Colección Kernel-RSI: https://huggingface.co/collections/Multilingual-Multimodal-NLP/kernel-rsi-6b18ed1b329e0d1964614547
- Procedencia del entrenamiento y merge: `TRAINING_PROVENANCE.json` (en el repositorio)
- Checksums de archivos: `CHECKSUMS.json` (en el repositorio)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio)
- Arnés de evaluación: harnesv15, commit `4c41b71` (referenciado en la card; sin URL directa en la información proporcionada)
