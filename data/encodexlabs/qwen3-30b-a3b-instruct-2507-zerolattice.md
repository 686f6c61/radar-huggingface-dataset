# EncodexLabs/Qwen3-30B-A3B-Instruct-2507-ZeroLattice

## Resumen

EncodexLabs/Qwen3-30B-A3B-Instruct-2507-ZeroLattice es un repositorio de recetas de cuantizacion y prueba de fidelidad de distribucion, no un paquete de pesos listo para servir. Lo publica EncodexLabs y se apoya en el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507, un MoE de Qwen con 30.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del modelo base. El repositorio demuestra que el motor ZeroLattice, escrito en C++20 para sm_120a (Blackwell, RTX 5090) y sin dependencias de PyTorch, traslada sus recetas a arquitecturas MoE de atencion densa.

La relevancia practica esta en las cifras declaradas: la receta Sub9 reduce el peso a 8,63 GB (2,06 bits por peso en el MoE) frente a los 18,56 GB de Q4_K_M, con un lastKL de 0,1751 frente a 0,7055 de UD-IQ1_S y una tasa de coincidencia Top-1 del 90,6 % frente al 62,5 %. La ultima actualizacion del repositorio data del 30 de diciembre de 2026. El tamano del repositorio es 0,0 GB porque solo contiene ficheros JSON, llms.txt y documentacion, sin shards de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de atencion densa (modelo base Qwen3-30B-A3B); motor ZeroLattice con adaptador de modelo del ~10 % |
| Parametros totales | 30B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | No disponible en esta ficha; el modelo base Qwen3-30B-A3B-Instruct-2507 declara 262.144 tokens nativos, ampliables; la receta KV es S5b_CausalSnap_50_20_K8V4 |
| Tipos de cuantizacion | Sub9 (e8_2b, 2,0625 bpw en el MoE) y Flagship (TriaPrima e8_2b+nvfp4, 2,6338 bpw); curacion LDLQ+H4; KV cache de 2 bits con K8V4 |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (licencia propia de EncodexLabs) con licencia comercial dual Apache-2.0 |
| Formato de pesos | No se distribuyen pesos en este repositorio; solo qwen3_30b_recipes.json, llms.txt y documentacion. El formato objetivo del motor es safetensors puro (segun el modelo hermano de 95B del mismo autor) |

## Arquitectura y entrenamiento

ZeroLattice no es un modelo nuevo: es un formato de cuantizacion y un runtime. La receta se aplica al modelo base Qwen3-30B-A3B-Instruct-2507, que combina atencion estandar con Mezcla de Expertos. El perfil activo por token es de 3B parametros sobre 30B totales, lo que permite una inferencia mucho mas barata que un denso equivalente. El KV cache se cuantiza a 2 bits con un esquema causal snap (S5b_CausalSnap_50_20_K8V4) y se recomienda un muestreo adaptativo con top-p 0,9.

No se documentan en la informacion disponible datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO para este modulo. El proceso de cuantizacion se resume en dos mecanismos: resta de error con LDLQ y una etapa de curacion de capas (H4) que recupera parte de la perdida de fidelidad. La prueba tecnica consiste en demostrar que el adaptador de modelo (~10 % del codigo del motor) permite portar las recetas a MoE de atencion densa. El runtime en produccion esta escrito en C++20 sin PyTorch y compilado para sm_120a; las cifras de throughput publicadas corresponden al runner de referencia en Python/Triton, anterior al port a C++.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-30B-A3B-Instruct-2507.
- Capacidad de cuantizacion extrema con fidelidad medida frente a BF16: lastKL 0,1751 (Sub9) y coincidencia Top-1 del 90,6 %.
- Despliegue en una sola GPU de consumo: 8,63 GB (Sub9) y 10,70 GB (Flagship) frente a 18,56 GB de Q4_K_M.
- Motor sin PyTorch (C++20, sm_120a) con soporte de compilacion nativa para RTX 5090.
- Carga de recetas y resumenes legibles por maquinas (qwen3_30b_recipes.json, llms.txt) para agentes de codigo y pipelines de reproducibilidad.
- Cuantizacion de KV cache a 2 bits y muestreo adaptativo top-p 0,9 en las recetas.
- Soporte de tool calling, agentes y capacidades multilingues: no disponibles como caracteristica verificada de este modulo (heredables del modelo base, pero sin evaluacion publicada aqui).

## Casos de uso

- Despliegue local en una RTX 5090 de un MoE de 30B con calidad cercana a BF16: usar la receta Flagship (10,70 GB, 2,63 bpw) para ejecutar el modelo en sm_120a con 68/82 aciertos en la suite interna de regresion, dentro de una sola tarjeta de consumo.
- Evaluacion de calidad de cuantizacion antes de adoptarla en produccion: cargar qwen3_30b_recipes.json y comparar lastKL y coincidencia Top-1 frente a BF16 y frente a Q4_K_M/UD-IQ1_S en el propio conjunto de validacion.
- Servicio de generacion de texto con presupuesto de VRAM muy ajustado: usar Sub9 (8,63 GB) como sustituto de un modelo de 14B al mantener 90,6 % de coincidencia Top-1 con el modelo BF16, a costa de un throughput menor (98,8 tok/s en el runner de referencia).
- Contexto muy largo con KV cache de 2 bits: escenarios de recuperacion y resumen de documentos extensos donde el coste de VRAM del KV cache es el cuello de botella, aprovechando la receta causal snap con K8V4.
- Integracion en agentes y pipelines de codigo: el repositorio publica llms.txt y JSON con cifras verificadas para que agentes de codificacion consuman recetas y parametros sin parsear prosa.
- Reproducibilidad de investigacion: el paper (arXiv 2612.23892) y el DOI en Zenodo permiten citar y reproducir las cifras de fidelidad frente a llama.cpp, con el caveat de que la suite /82 no es ciega.
- Prototipado de adaptadores sobre el motor ZeroLattice: usar la guia docs/MODEL_ADAPTATION_GUIDE.md como plantilla para portar otros MoE de atencion densa al runtime C++20.

## Benchmarks y rendimiento

| Sistema (Qwen3-30B-A3B-Instruct-2507) | Huella (GB) | bpw MoE | lastKL | Top-1 | Regresion /82 | Throughput (tok/s) |
|---|---|---|---|---|---|---|
| BF16 teacher (offload en 2 niveles) | 61,07 | 16,00 | 0,0000 | 100,0 % | 70/82 | 1,4 |
| llama.cpp Q4_K_M (-fa on) | 18,56 | no disponible | 0,0306 | 93,8 % | 69/82 | 348,8 |
| llama.cpp UD-IQ1_S (-fa on) | 9,05 | no disponible | 0,7055 | 62,5 % | 60/82 | 349,1 |
| ZeroLattice Sub9 (e8_2b, LDLQ+H4) | 8,63 | 2,06 | 0,1751 | 90,6 % | 65/82 | 98,8 (Py/Triton) |
| ZeroLattice Flagship (TriaPrima, LDLQ+H4) | 10,70 | 2,63 | 0,1794 | 87,5 % | 68/82 | 86,0 (Py/Triton) |

Notas metodologicas declaradas por el autor: lastKL y Top-1 se miden frente al modelo BF16 sin tocar pesos (sin calibracion a posteriori). La suite /82 es interna, con 16/82 elementos solapados con el desarrollo, no un leaderboard ciego. El throughput de las recetas de Qwen3 corresponde al runner de referencia Python/Triton, previo al port al runtime C++20 sm_120a. No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 8,63 GB en Sub9 (2,06 bpw en MoE) y 10,70 GB en Flagship (2,63 bpw), ambos mas el KV cache cuantizado a 2 bits (K8V4); Q4_K_M requiere 18,56 GB y BF16 61,07 GB.
- GPU recomendada: RTX 5090 (compute capability sm_120a) es el objetivo de compilacion del runtime C++20; no se documentan compilaciones para otras arquitecturas.
- Cabe en GPU de consumo: si, en RTX 5090; no hay datos de ejecucion en tarjetas con menos VRAM o sin soporte sm_120a.
- Motores de despliegue: runtime ZeroLattice C++20 sin PyTorch; la comparativa con llama.cpp usa llama.cpp con -fa on como referencia, pero no se confirma soporte de carga directa de las recetas ZeroLattice en llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput declarados: 98,8 tok/s (Sub9) y 86,0 tok/s (Flagship) en el runner de referencia Python/Triton; no hay cifras publicadas del runtime C++20. Como referencia, llama.cpp alcanza 348,8 tok/s (Q4_K_M) y 349,1 tok/s (UD-IQ1_S) en el mismo equipo.

## Comparativa con modelos similares

| Sistema | Parametros | Huella | Contexto | lastKL | Top-1 | Licencia / disponibilidad |
|---|---|---|---|---|---|---|
| ZeroLattice Qwen3-30B-A3B Sub9 | 30B totales / 3B activos | 8,63 GB | KV 2 bits (K8V4) | 0,1751 | 90,6 % | MITNC-1.0 + MITNC-1.0; solo recetas, sin pesos |
| llama.cpp UD-IQ1_S de Qwen3-30B-A3B | 30B / 3B | 9,05 GB | no disponible | 0,7055 | 62,5 % | Licencia del modelo base; pesos disponibles |
| llama.cpp Q4_K_M de Qwen3-30B-A3B | 30B / 3B | 18,56 GB | no disponible | 0,0306 | 93,8 % | Licencia del modelo base; pesos disponibles |
| BF16 Qwen3-30B-A3B | 30B / 3B | 61,07 GB | no disponible | 0,0000 | 100,0 % | Licencia del modelo base; pesos disponibles |
| ZeroLattice NemoChonk-Nano-95B-A7B (modelo hermano) | 95B / 7B activos | 26,79 GiB safetensors + 0,495 GiB MTP-3 | hasta 2,0M en residencia | no disponible | no disponible | MITNC-1.0; pesos disponibles |

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo recetas y prueba de distribucion; no se puede servir directamente con `transformers`, vLLM ni Ollama sin descargar y ejecutar el motor ZeroLattice por separado.
- El runtime nativo esta compilado para sm_120a (RTX 5090); no se han documentado compilaciones o validaciones para A100, H100 u otras tarjetas.
- La suite /82 es interna, con 16/82 elementos solapados con desarrollo; las cifras de fidelidad (lastKL, Top-1) no son un leaderboard ciego y no sustituyen benchmarks publicos como MMLU, HumanEval o GSM8K, que no aparecen en la informacion disponible.
- El throughput publicado es del runner Python/Triton, no del runtime C++20; puede diferir del rendimiento real en produccion.
- La licencia MITNC-1.0 es propia del autor y distinta de las licencias permisivas habituales; el uso comercial requiere acogerse a la licencia dual Apache-2.0 del proyecto ZeroLattice y revisar los terminos en el enlace de licencia.
- La cuantizacion a 2 bits introduce degradacion medida: 90,6 % de coincidencia Top-1 (Sub9) y 87,5 % (Flagship) frente a BF16, con riesgo de mayor alucinacion en tareas sensibles.
- No hay datos sobre sesgos, evaluaciones multilingues ni capacidades de tool calling publicadas para este modulo; cualquier uso en atencion al cliente o generacion de codigo en produccion deberia validarse con evaluacion propia.
- No se documentan requisitos de memoria para contextos largos con el KV cache cuantizado, ni el impacto de K8V4 en tareas de recuperacion.

## Enlaces

- Hugging Face: https://huggingface.co/EncodexLabs/Qwen3-30B-A3B-Instruct-2507-ZeroLattice
- Paper (arXiv 2612.23892): https://arxiv.org/abs/2612.23892
- Repositorio GitHub ZeroLattice: https://github.com/EncodexLabs/ZeroLattice
- Release v1.0.0: https://github.com/EncodexLabs/ZeroLattice/releases/tag/v1.0.0
- Licencia MITNC-1.0: https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE
- Licencia comercial dual Apache-2.0: https://github.com/EncodexLabs/ZeroLattice/blob/main/COMMERCIAL_LICENSE.md
- Guia de adaptacion de modelos: https://github.com/EncodexLabs/ZeroLattice/blob/main/docs/MODEL_ADAPTATION_GUIDE.md
- Paper en PDF: https://github.com/EncodexLabs/ZeroLattice/blob/main/paper/ZeroLattice_Paper.pdf
- DOI Zenodo: https://doi.org/10.5281/zenodo.25685994
- Modelo hermano NemoChonk-Nano-95B-A7B: https://huggingface.co/EncodexLabs/NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw
- Modelo base Qwen3-30B-A3B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
