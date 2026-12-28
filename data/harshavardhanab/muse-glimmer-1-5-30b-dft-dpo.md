# harshavardhanab/Muse-Glimmer-1.5-30B-DFT-DPO

## Resumen

Muse-Glimmer-1.5-30B-DFT-DPO es un modelo multimodal de tipo image-text-to-text de 29.776 millones de parametros, desarrollado por el usuario harshavardhanab como un checkpoint fusionado en BF16 resultado de un post-entrenamiento en dos etapas sobre unsloth/Muse-Glimmer-1.5-30B. La primera etapa aplica Dynamic Fine-Tuning (DFT) con enmascarado de resumenes de pensamiento y auto-replay matematico nativo; la segunda aplica DPO (Direct Preference Optimization) mediante LoRA en BF16 anclado a la etapa 1, con pares de preferencia verificados de codigo, kernels de GPU y seguridad.

El modelo esta especializado en generacion de kernels de GPU en Triton y razonamiento de codigo, logrando un 20,0% en KernelBench L1+L2 (1,5 veces el modelo base) con kernels Triton genuinos y aceleraciones de entre 5,5 y 94,3 veces en un H200, manteniendo un 96,0% en MATH-500 y mejorando 3,4 puntos sobre la base en LiveCodeBench v6. Su relevancia actual radica en que demuestra que un ajuste fino quirurgico con DPO puede mejorar de forma medible tareas de programacion de bajo nivel (kernels) sin degradar el rendimiento matematico, algo poco comun en modelos de 30B.

El modelo se distribuye bajo licencia Apache 2.0, esta orientado al ingles, y su pipeline declarado es image-text-to-text, aunque la model card se centra casi exclusivamente en capacidades de codigo y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 16.384 tokens en despliegue vLLM; entrenamiento DPO con max_length=8192 |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible: la model card solo indica que es un modelo multimodal image-text-to-text de ~29,8B parametros, basado en unsloth/Muse-Glimmer-1.5-30B, con soporte de kernels Triton/CUDA y FlashAttention-2 en el entrenamiento. No se especifican numero de capas, dimension de atencion, tipo de atencion ni detalles del codificador visual.

El entrenamiento consta de dos etapas. La etapa 1 (DFT) aplica Dynamic Fine-Tuning con enmascarado de resumenes de pensamiento y auto-replay matematico nativo, partiendo del modelo base. La etapa 2 (DPO) entrena un LoRA en BF16 con r=32 y alpha=64, con ref_model=None para anclar la divergencia KL directamente a la etapa 1; los pares de preferencia son de codigo, kernels de GPU y seguridad, con longitud emparejada y excluyendo estrictamente SWE-bench Verified. Los hiperparametros fueron beta=0,1, lr=5e-6 con decaimiento coseno y 10% de warmup, adamw_torch_fused, max_length=8192, batch efectivo de 8, 1 epoca (64 pasos en 1 H200 con FlashAttention-2). La precision de recompensa subio de 57,5% a 82,5%, el margen de recompensa paso de +0,17 a +4,48 y la entropia de politica se mantuvo estable (0,105-0,113). El modelo emplea etiquetas think nativas con razonamiento ATEM (to=self).

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Generacion de codigo, con enfasis en codigo de sistemas y kernels de GPU en Triton.
- Generacion de kernels Triton con validacion funcional y aceleracion verificada (torch.allclose con rtol=1e-2, atol=1e-2 en 3 semillas).
- Razonamiento matematico (MATH-500 con exact_match/sympy).
- Capacidades multimodales image-text-to-text segun el pipeline declarado, aunque la model card no detalla tareas de vision.
- Modo de razonamiento con etiquetas think y presupuestos de 8K-16K+ tokens para completar el razonamiento nativo.
- Conocimiento de seguridad/ciberreseguridad (SecBench EN MCQ).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Generacion de kernels Triton para operaciones fusionadas (GEMM, Scale, ResidualAdd, Mish, LogSumExp): el modelo puede producir kernels con validacion numerica y aceleraciones de 5,5 a 94,3 veces en H200, adecuado para equipos que optimizan operadores de deep learning.
- Optimizacion de rendimiento en pipelines de entrenamiento e inferencia: dado su rendimiento en KernelBench L1+L2 (20,0%), sirve para proponer implementaciones alternativas de operadores que luego se validan con tests de correccion.
- Asistencia en programacion competitiva y resolucion de problemas de codigo: con 41,7% en LiveCodeBench v6 y 20,0% en la division Hard, es util como generador de soluciones candidatas en un pipeline con verificador de ejecucion.
- Razonamiento matematico asistido: mantiene 96,0%/92,0% en MATH-500, por lo que puede usarse en tutoria o generacion de soluciones paso a paso con verificacion simbolica.
- Analisis de seguridad y ciberseguridad basica: con 84,0% en SecBench EN MCQ, puede apoyar tareas de clasificacion de preguntas de seguridad en ingles.
- Generacion de codigo con presupuesto de contexto largo: con 8K-16K tokens de ventana, es adecuado para tareas de refactorizacion o generacion de codigo con contexto extenso en un unico paso.
- Evaluacion comparativa de tecnicas de post-entrenamiento: como checkpoint intermedio documentado (Base -> DFT -> DFT+DPO), sirve de referencia reproducible para investigar DPO sobre modelos multimodales de 30B.

## Benchmarks y rendimiento

Todos los modelos se evaluaron con prompts identicos, temperatura 0,6 y verificadores de ejecucion o exact-match, sin jueces LLM.

| Benchmark | Dominio | Base | Stage 1 (DFT) | DFT + DPO | DFT+DPO vs Base |
|---|---|---:|---:|---:|---:|
| KernelBench L1+L2 (30 Qs, fast_1.2) | Kernels GPU | 13,3% (4/30) | 16,7% (5/30) | 20,0% (6/30) | +6,7 pts (1,5x) |
| KernelBench Level 1 (15 Qs) | Kernels GPU | 13,3% (2/15) | 20,0% (3/15) | 20,0% (3/15) | +6,7 pts |
| KernelBench Level 2 (15 Qs, ops fusionadas) | Kernels GPU | 13,3% (2/15) | 13,3% (2/15) | 20,0% (3/15) | +6,7 pts |
| LiveCodeBench v6 (60 Qs, pass@1, 8K) | Codigo | 38,3% (23/60) | 43,3% (26/60) | 41,7% (25/60) | +3,4 pts |
| LiveCodeBench v6 Hard (20 Qs) | Codigo dificil | 10,0% (2/20) | 25,0% (5/20) | 20,0% (4/20) | +10,0 pts (2,0x) |
| MATH-500 (exact_match / sympy, 4K) | Matematicas | 96,0% / 92,0% | 96,0% / 92,0% | 96,0% / 92,0% | 0,0 pts (preservado) |
| SecBench EN MCQ (25 Qs, 4K) | Ciberseguridad | 84,0% | 88,0% | 84,0% | 0,0 pts |

Kernels Triton aprobados en KernelBench (H200 inactivo, 3 semillas aleatorias, 10 warmup + 30 ejecuciones cronometradas con eventos CUDA): L1 #1 Square Matrix Multiplication (9,84x), L1 #12 Matmul with Diagonal Matrices (44,54x), L1 #17 Matmul with Transposed B (10,20x, nuevo aprobado por DPO), L2 #14 Gemm + Divide + Sum + Scaling (94,30x), L2 #18 Matmul + Sum + Max + AvgPool + LogSumExp (26,48x), L2 #22 Matmul + Scale + ResidualAdd + Clamp + LogSumExp + Mish (5,52x, nuevo aprobado por DPO).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B parametros x 2 bytes), mas activaciones y cache KV; el tamano del repo es de 59,6 GB.
- GPU recomendadas: H200 (usada en entrenamiento y evaluacion con FlashAttention-2), A100 80GB y H100 80GB para BF16 completo; con cuantizacion a 8 bits o 4 bits (no publicada, pero tecnicamente posible) se reduciria el requisito a ~30 GB o ~15 GB.
- No cabe en GPU consumer en BF16 (una RTX 4090 de 24 GB no es suficiente); requeriria cuantizacion agresiva no documentada.
- Opciones de despliegue: vLLM (comando documentado con --dtype bfloat16 --max-model-len 16384 --trust-remote-code) y Transformers con AutoModelForCausalLM y device_map="auto"; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los unicos datos de rendimiento son las aceleraciones de kernels individuales en H200 (5,5x a 94,3x frente a referencias), no del modelo completo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La unica comparacion documentada es interna a la familia: Base (unsloth/Muse-Glimmer-1.5-30B), Stage 1 (harshavardhanab/Muse-Glimmer-1.5-30B-DFT) y este Stage 2 (DFT+DPO). El autor indica que el modelo companion DFT es el "all-rounder" mas fuerte en codigo, ciberseguridad e instrucciones, mientras que este DFT-DPO es el especialista en kernels de GPU.

| Modelo | Parametros | Contexto | KernelBench L1+L2 | LiveCodeBench v6 | MATH-500 | Licencia |
|---|---|---:|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B (Base) | ~29,8B | no disponible | 13,3% | 38,3% | 96,0%/92,0% | Apache 2.0 |
| Muse-Glimmer-1.5-30B-DFT | ~29,8B | no disponible | 16,7% | 43,3% | 96,0%/92,0% | Apache 2.0 |
| Muse-Glimmer-1.5-30B-DFT-DPO (este) | ~29,8B | 16K en vLLM | 20,0% | 41,7% | 96,0%/92,0% | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo esta entrenado principalmente en ingles, lo que limita su uso en otros idiomas.
- Riesgo de alucinacion: no se reportan tasas; en generacion de kernels, los fallos de sintaxis o de ejecucion son frecuentes (solo el 20,0% de los problemas de KernelBench L1+L2 se resuelven), por lo que toda salida de codigo debe validarse con ejecucion y tests numericos.
- Limitaciones de contexto e idioma: ventana recomendada de 8K-16K tokens; el modelo solo declara soporte de ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; heredada de Muse-Glimmer-1.5-30B.
- Caveats para produccion: el checkpoint es un merge BF16 de 59,6 GB, lo que exige hardware de 80 GB para inferencia completa; no hay cuantizaciones publicadas; el modelo depende de trust_remote_code; la model card recomienda temperatura 0,6, top_p 0,95 y presupuestos de 8K-16K tokens para que el razonamiento nativo con etiquetas think se complete limpiamente; el pipeline declarado es image-text-to-text pero no se documentan capacidades de vision detalladas; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que su validacion externa es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshavardhanab/Muse-Glimmer-1.5-30B-DFT-DPO
- Modelo base DFT: https://huggingface.co/harshavardhanab/Muse-Glimmer-1.5-30B-DFT
- Modelo base original: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
