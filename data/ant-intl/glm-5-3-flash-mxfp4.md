# ant-intl/GLM-5.3-Flash-MXFP4

## Resumen

GLM-5.3-Flash-MXFP4 es una versión cuantizada en precisión mixta del modelo GLM-5.3-Flash-BF16, desarrollado originalmente por Z.ai (zai-org) y cuantizado por Ant International. El modelo combina pesos MXFP4 en los expertos enrutados con FP8 en determinadas proyecciones de MLP y atención, manteniendo el resto de parámetros en su precisión original, con un total de 165.496.249.182 parámetros (~165,5 mil millones). El objetivo es reducir el coste de memoria y aumentar el throughput de inferencia sin degradar de forma apreciable la calidad respecto a los checkpoints oficiales BF16 y FP8.

La relevancia de esta variante radica en su eficiencia de despliegue: según la model card, en 4 GPU H200 con cargas de 4K de entrada y 1K de salida, el throughput de salida es entre un 8,85 % y un 10,16 % superior al modelo FP8 oficial, con una latencia por token (TPOT) entre un 8,89 % y un 13,09 % menor. Los pesos ocupan aproximadamente 169,66 GiB, lo que permite servirlo en 4 GPU H200 con paralelismo de tensor y de expertos (TP4/EP4).

El modelo está pensado para despliegue en producción con SGLang, usando decodificación especulativa DFlash2 y el backend MegaMoE de DeepGEMM. Se distribuye bajo licencia MIT y está etiquetado únicamente para inglés, aunque al derivar de un modelo base de gran tamaño su cobertura lingüística real puede ser más amplia (no confirmado en la información disponible).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), capas DSA y componentes de atención lineal/SSM (según flags de despliegue); familia glm5_next |
| Parámetros totales | 165.496.249.182 (~165,5 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (E2M1, escala E8M0 por cada 32 elementos) en expertos enrutados; FP8 E4M3 (bloques 128×128, escalas FP32) en MLP densos de las tres primeras capas, expertos compartidos y 186 matrices DSA; resto en precisión original |
| Idiomas soportados | en (inglés, según etiqueta de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors con compressed-tensors; ~182,2 GB de repositorio (~169,66 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash-BF16 es un transformer con mezcla de expertos que incorpora mecanismos de atención lineal y componentes tipo SSM (los flags de despliegue incluyen `--linear-attn-*` y `--mamba-ssm-dtype`), además de proyecciones DSA (atención dispersa, a juzgar por los backends `flashmla_sparse_q8`). La model card menciona una capa MTP (multi-token prediction) cuyos expertos enrutados también están cuantizados en MXFP4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La cuantización se realizó con LLM Compressor mediante cuantización round-to-nearest (RTN) sin datos de calibración, en formato compressed-tensors. Los expertos enrutados (incluidos los de la capa MTP) usan MXFP4 E2M1 con una escala E8M0 por cada 32 elementos a lo largo de la dimensión de entrada K. Los MLP densos de las tres primeras capas, los expertos compartidos y 186 matrices DSA seleccionadas usan FP8 E4M3 con bloques de 128×128 y escalas FP32. El resto de parámetros conserva la precisión original. En H200, el backend W4A8 MegaMoE almacena los pesos en MXFP4 y los expande a FP8 en tiempo de ejecución para multiplicar con activaciones FP8.

## Capacidades

- Generación de texto y razonamiento: evaluado en GSM8K (95,55 %) y MATH-500 (93,80 %), lo que indica capacidad sólida de razonamiento matemático.
- Generación de código: HumanEval 96,34 % y HumanEval+ 90,24 % en pass@1, con soporte para tareas de programación.
- Conocimiento general: tinyMMLU 88,00 %.
- Modo de razonamiento configurable: la model card usa `reasoning_effort=high` y `reasoning_effort=low`, lo que sugiere un modo de razonamiento con esfuerzo ajustable (etiquetas think).
- Decodificación especulativa: compatible con el modelo borrador DFlash2 (block size 8) para acelerar la inferencia.
- Capacidades multilingües: la model card solo declara inglés; no hay datos de otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia de alto throughput: desplegado con SGLang en 4 GPU H200 con TP4/EP4, el modelo alcanza hasta 4.706 tok/s de salida con concurrencia 32, adecuado para backends de chat a gran escala.
- Razonamiento matemático en producción: con un 93,80 % en MATH-500 en modo `reasoning_effort=high`, sirve para asistentes de resolución de problemas y verificación de cálculos.
- Generación y revisión de código: con HumanEval del 96,34 %, puede integrarse en pipelines de CI/CD para sugerencias de código, generación de tests o revisión automática.
- Reducción de costes frente a FP8/BF16: al mejorar el throughput entre un 8,85 % y un 10,16 % frente a FP8 en el mismo hardware, es adecuado para migrar servicios existentes sin cambiar la infraestructura.
- Despliegue con decodificación especulativa: combinado con DFlash2, reduce el TPOT entre un 8,89 % y un 13,09 %, útil en aplicaciones interactivas sensibles a la latencia.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de MXFP4 + FP8 en calidad y rendimiento frente a BF16 y FP8 en un modelo MoE de ~165 mil millones de parámetros.
- Investigación sobre cuantización sin calibración: al usar RTN sin datos de calibración, es un caso práctico para analizar la robustez de este método en modelos MoE grandes.

## Benchmarks y rendimiento

Resultados de precisión (BF16 con 8 GPU H200; FP8 y MXFP4 con 4 GPU H200; DFlash2 con block size 8; temperature=0, top_p=1):

| Benchmark | BF16 | FP8 | MXFP4 |
|---|---|---|---|
| GSM8K | 96,08 % | 95,55 % | 95,55 % |
| tinyMMLU | 89,00 % | 89,00 % | 88,00 % |
| MATH-500 | 93,80 % | 92,60 % | 93,80 % |
| HumanEval | 95,12 % | 93,90 % | 96,34 % |
| HumanEval+ | 90,85 % | 90,85 % | 90,24 % |

Rendimiento de servicio (4 GPU H200, TP4/EP4, SGLang, entrada ~4096 tokens de ShareGPT, salida 1024 tokens, cache hit 0 %):

| Concurrencia | Precisión | Throughput salida (tok/s) | TTFT medio (ms) | TPOT medio (ms) |
|---|---|---|---|---|
| 1 | FP8 | 561,96 | 185,71 | 1,60 |
| 1 | MXFP4 | 619,05 | 189,26 | 1,43 |
| 8 | FP8 | 2.148,97 | 295,12 | 3,40 |
| 8 | MXFP4 | 2.352,14 | 284,40 | 3,00 |
| 16 | FP8 | 3.059,65 | 456,23 | 4,61 |
| 16 | MXFP4 | 3.330,30 | 448,18 | 4,01 |
| 32 | FP8 | 4.298,78 | 976,57 | 6,21 |
| 32 | MXFP4 | 4.706,08 | 938,49 | 5,66 |

Variación relativa de MXFP4 frente a FP8: throughput +10,16 % (conc. 1), +9,45 % (conc. 8), +8,85 % (conc. 16) y +9,47 % (conc. 32); TPOT entre -8,89 % y -13,09 %.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan ~169,66 GiB, por lo que no cabe en una sola GPU de 80 GB; se requiere un mínimo de 4 GPU H200 (o equivalente) con TP4/EP4.
- GPU recomendadas: 4× H200 (configuración de referencia de la model card). No se documentan otras configuraciones.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, 24 GB) por el tamaño de los pesos; no se dispone de variantes GGUF para llama.cpp/Ollama.
- Opciones de despliegue: SGLang con la rama `glm-np1d` y una build de DeepGEMM que incluya el PR #176; backend `deep_gemm` con `megamoe`, caché KV en FP8 E4M3, SSM en BF16 y decodificación especulativa DFlash2.
- Entorno de referencia: Python 3.12, PyTorch 2.14.1 / CUDA 13.0, FlashInfer 0.7.5.
- Latencia y throughput: con concurrencia 1, TTFT de 189,26 ms y TPOT de 1,43 ms; con concurrencia 32, TTFT de 938,49 ms y TPOT de 5,66 ms (4× H200).
- Nota: el arranque incluye preparación del layout de pesos y captura de CUDA Graph; se requiere compilación JIT si no hay kernels en caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-MXFP4 (este) | ~165,5 mil millones | no disponible | MIT | Hugging Face (ant-intl) | Cuantización mixta MXFP4/FP8; +8,85–10,16 % throughput vs FP8 |
| zai-org/GLM-5.3-Flash-BF16 | no disponible | no disponible | no disponible | Hugging Face (zai-org) | Checkpoint oficial BF16; referencia de calidad |
| zai-org/GLM-5.3-Flash (FP8) | no disponible | no disponible | no disponible | Hugging Face (zai-org) | Checkpoint oficial FP8; base de la comparación de rendimiento |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Contexto: no se documenta la longitud máxima de contexto, lo que impide planificar cargas con ventanas largas.
- Calidad: en tinyMMLU (100 preguntas) la caída es de 1 punto frente a BF16/FP8, y en HumanEval+ de 0,61 puntos frente a BF16; la muestra de tinyMMLU es pequeña y los resultados tienen alta varianza.
- Cuantización sin calibración: el uso de RTN sin datos de calibración puede degradar tareas no evaluadas (razonamiento largo, agentes, tool calling).
- Hardware: requiere 4 GPU H200 y una build específica de SGLang/DeepGEMM; no hay soporte documentado para vLLM, TGI, llama.cpp u Ollama.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes de terceros (SGLang, DeepGEMM, FlashInfer).
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las precauciones habituales en producción.
- Sesgos: no documentados.
- Fiabilidad de los benchmarks: las cifras de rendimiento dependen de la carga y de la longitud de aceptación de la decodificación especulativa, según advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ant-intl/GLM-5.3-Flash-MXFP4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Modelo base FP8: https://huggingface.co/zai-org/GLM-5.3-Flash
- Modelo borrador DFlash2: https://huggingface.co/zai-org/GLM-5.3-Flash-DFlash2
- Rama SGLang glm-np1d: https://github.com/Jzz1943/sglang/tree/glm-np1d
- PR de DeepGEMM #176: https://github.com/sgl-project/DeepGEMM/pull/176
