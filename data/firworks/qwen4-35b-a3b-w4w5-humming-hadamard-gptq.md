# Firworks/Qwen4-35B-A3B-W4W5-Humming-Hadamard-GPTQ

## Resumen

Qwen4-35B-A3B-W4W5-Humming-Hadamard-GPTQ es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Firworks bajo licencia Apache 2.0. Se trata de un modelo MoE (Mixture of Experts) multimodal de tipo image-text-to-text que combina una columna vertebral densa en BF16 intacta con expertos enrutados cuantizados a precision mixta uint5/uint4 mediante la tecnica Humming con rotacion online de Walsh-Hadamard y GPTQ secuencial por experto.

El objetivo de esta publicacion es reducir el peso en GPU del backbone de texto de 70,08 GB a 24,35 GB (una reduccion del 65,3%, es decir, 2,88 veces mas pequeno) manteniendo una divergencia KL muy contenida respecto al modelo BF16. Es relevante porque demuestra que es posible ejecutar un modelo MoE de ~35B parametros totales y ~3B activos en una unica GPU de 24 GB con vLLM 0.36.0, obteniendo segun el autor 1,38 veces mas velocidad de generacion que el modelo BF16 y una retencion del 92,6% en pruebas de matemmaticas.

La arquitectura del modelo base es un transformer hibrido MoE que alterna 30 capas recurrentes Gated DeltaNet (lineal) con 10 capas QSA (self-attention) mas un encoder visual de 27 capas ViT. El pipeline declarado es image-text-to-text, con soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 30 capas Gated DeltaNet (linear_attn) y 10 capas QSA (self_attn) + encoder visual ViT de 27 capas |
| Parametros totales | 29.090.523.795 (metadatos Hub, modelo cuantizado); el modelo base se denomina Qwen4-35B-A3B |
| Parametros activos | ~3B (segun nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta W4A16 / W5A16: expertos enrutados L00-L17 en uint5 g128; L18-L39 en uint4 g64; activaciones BF16; backbone denso, vision, embeddings, MTP y PLE/Engram en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, 42.346 tensores); cuantizacion empaquetada Humming en INT32 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseno MoE hibrido con 40 capas de decodificador: 30 capas recurrentes Gated DeltaNet y 10 capas QSA con indexadores, ademas de routers MoE (`mlp.gate`), expertos compartidos y 4-stream hyper-connections. Incluye una torre visual (`model.visual`, 27 capas ViT mas merger), una capa MTP (Multi-Token Prediction) y una tabla PLE/Engram de n-gramas de 40,96 GB que se descarga a CPU.

La cuantizacion fue desarrollada por Firworks sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB). La calibracion utilizo 262.144 tokens (`128 x 2.048`) combinando trazas de razonamiento y codigo generadas por Qwen4-35B-A3B BF16 (90.112 tokens, 34%) y datos balanced de 7 dominios `inference-optimization/RazorCal` (172.032 tokens, 66%) cubriendo Coding, Math, Science STEM, Chinese-STEM, Instruction Following, Tool Calling y World Knowledge. Se perfilo cada una de las 40 capas para sensibilidad KL, detectando hasta 25 veces mas sensibilidad en las capas tempranas (L00-L17) por cascadas de routing MoE y del indexador QSA, lo que motivo usar uint5 en esas capas y uint4 en las posteriores. Cada experto se cuantizo con GPTQ secuencial Full-Hessian con propagacion de error, shrinkage Empirical-Bayes para expertos poco frecuentes y clipping MSE-aware por grupo; la rotacion Walsh-Hadamard usa `hadamard_block_size=128`. Todos los tensores empaquetados superaron una verificacion bit-exacta con diferencia relativa maxima de 0,001664.

Segun el autor, la cuantizacion reduce la divergencia KL en WikiText-2 un 21,4% (0,06688 frente a 0,08514 de un uint4 g64 RTN uniforme), en Code+Math un 33,1% (0,04147 frente a 0,06199) y en contexto largo 4K un 32,0% (0,05066 frente a 0,07450). La perplejidad verificada en WikiText-2 (16.376 tokens) es de 6,0620 (BF16: 6,0138, +0,80%, 90,55% top-1); en Code+Math held-out (8.188 tokens) es 1,6339 (BF16: 1,6295, +0,27%, 96,46% top-1); en contexto 4K (16.380 tokens) es 3,3772 (BF16: 3,3878, 95,49% top-1).

## Capacidades

- Generacion de texto y razonamiento general adquiridos del modelo base Qwen4-35B-A3B.
- Generacion de codigo y resolucion de problemas matematicos (el autor reporta 16/16 Pass@1 en pruebas de matematicas).
- Vision multimodal: el encoder ViT permite procesar imagenes junto con texto (pipeline image-text-to-text).
- Ejecucion de agentes y multi-step reasoning heredada del modelo base.
- Soporte multilingue limitado a ingles y chino.
- Capa MTP (Multi-Token Prediction) preservada en BF16 para decodificacion especulativa.
- Compatibilidad con vLLM >= 0.34.0 y kernels HummingIndexedExperts / HummingGroupedExperts para GPUs Turing (sm_75), Ampere (sm_80/sm_86), Ada (sm_89), Hopper (sm_90) y Blackwell (sm_100/sm_120).
- Los metadatos y el entrenamiento del modelo base incluyen tool calling segun el dataset de calibracion (dominio Tool Calling).

## Casos de uso

- Inferencia local en GPU de 24 GB: el modelo cuantizado cabe en una RTX 4090 o similar (23,68 GiB cargados en vLLM incluyendo vision, o menos con `--language-model-only`), lo que permite desplegar un MoE de 35B en hardware consumer.
- Servicio de generacion de codigo en produccion: con vLLM 0.36.0 el autor mide 1.072,2 tokens/s, 1,38 veces mas rapido que BF16, adecuado para autocompletado y pipelines de CI/CD con llamadas a herramientas.
- Atencion con soporte de imagenes: la torre visual en BF16 permite tareas de image-text-to-text como descripcion de capturas, extraccion de datos de documentos o asistencia visual sin perder el encoder.
- Razonamiento matematico y STEM: la calibracion incluyo dominios de Math y Science STEM y el autor reporta 100% Pass@1 en pruebas de matematicas, util para tutoria o resolucion de problemas.
- Despliegue de bajo coste en edge o servidores modestos: la reduccion del 65,3% del peso permite servir el modelo en GPUs Ampere o Ada (A10, L4, RTX 3090/4090) con kernels Humming nativos en vLLM.
- Experimentacion en investigacion de cuantizacion: las capas uint5/uint4 con rotacion Walsh-Hadamard y GPTQ secuencial sirven como referencia reproducible para estudios de sensibilidad por capa en MoE.
- Asistente multilingue en ingles y chino: el modelo base soporta ambos idiomas, adecuado para aplicaciones bilingues de generacion y resumen.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia BF16 | Notas |
|---|---|---|---|
| WikiText-2 perplejidad (16.376 tokens) | 6,0620 | 6,0138 (+0,80%) | 90,55% top-1 |
| Code+Math held-out perplejidad (8.188 tokens) | 1,6339 | 1,6295 (+0,27%) | 96,46% top-1 |
| Contexto largo 4K perplejidad (16.380 tokens) | 3,3772 | 3,3878 (95,49% top-1) | - |
| WikiText-2 KL divergence | 0,06688 | 0,08514 (uint4 g64 RTN) | -21,4% |
| Code+Math KL divergence | 0,04147 | 0,06199 (uint4 g64 RTN) | -33,1% |
| Contexto largo 4K KL divergence | 0,05066 | 0,07450 (uint4 g64 RTN) | -32,0% |
| Math Pass@1 | 16/16 (100%) | - | Verificado en vLLM 0.36.0 |
| Overall (26/32) | 92,6% retencion BF16 | 25/27 | Relacion de tokens mediana 1,045x, 0 bucles/truncamientos |
| Velocidad de generacion | 1.072,2 tok/s | BF16 (1,38x mas lento) | Medido en vLLM 0.36.0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia: pesos de texto en GPU 24,35 GB (22,68 GiB); texto + vision 25,24 GB (23,68 GiB cargados en vLLM 0.36.0); requiere descargar la tabla PLE/Engram de 40,96 GB en CPU.
- En GPUs de 24 GB: el autor recomienda `--language-model-only` para ganar margen de cache KV.
- GPUs compatibles: Turing sm_75, Ampere sm_80/sm_86, Ada sm_89, Hopper sm_90 y Blackwell sm_100/sm_120.
- Despliegue recomendado: vLLM >= 0.34.0 con kernels Humming nativos (HummingIndexedExperts / HummingGroupedExperts). La libreria transformers se declara en los metadatos, aunque la cuantizacion esta pensada para vLLM.
- Latencia y throughput reportados: 1.072,2 tokens/s en vLLM 0.36.0, 1,38 veces mas rapido que BF16, con 1,045x relacion mediana de tokens.
- Calibracion y verificacion se realizaron en una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB, aunque la inferencia es viable en consumer GPUs de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Precision/quantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Firworks/Qwen4-35B-A3B-W4W5-Humming-Hadamard-GPTQ | 29.090.523.795 (27B? metadatos) | Mixta W4/W5 Humming + GPTQ, backbone BF16 | no disponible | Apache 2.0 | Hugging Face, repo de 67,9 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | BF16 (~70,08 GB texto) | no disponible | Apache 2.0 | Hugging Face |
| uint4 g64 RTN uniforme (referencia del autor) | sobre el mismo base | INT4 uniforme con RTN | no disponible | Apache 2.0 (heredada) | referencia experimental |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; los unicos puntos de comparacion documentados son el propio modelo base BF16 y la referencia uint4 g64 RTN uniforme descrita por el autor.

## Limitaciones y advertencias

- La cuantizacion introduce degradaciones minimas pero medibles: +0,80% en perplejidad WikiText-2 y +0,27% en Code+Math frente a BF16, y una retencion global del 92,6% en pruebas de matematicas.
- Riesgo de alucinacion heredado del modelo base Qwen4-35B-A3B; no se han publicado evaluaciones de seguridad ni de tasas de alucinacion en esta ficha.
- Longitud maxima de contexto no disponible en la informacion; la validacion solo cubre hasta 4K tokens.
- Idiomas limitados a ingles y chino; no hay evaluacion documentada en castellano.
- El repositorio pesa 67,9 GB por requisito de descargar la tabla PLE/Engram en BF16 (40,96 GB) a CPU, lo que exige RAM y almacenamiento significativos.
- Dependencia de kernels Humming en vLLM >= 0.34.0; no se garantiza ejecucion en otros runtimes como llama.cpp u Ollama.
- El pipeline declarado es image-text-to-text; el texto suelto requiere la carga del encoder visual o `--language-model-only` en GPUs de 24 GB.
- El autor indica que las capas L00-L17 son hasta 25 veces mas sensibles, por lo que recortar a uint4 uniforme en esas capas empeoraria la calidad.
- Licencia Apache 2.0 permite uso comercial; deben revisarse las condiciones de seguridad del modelo base en su model card original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firworks/Qwen4-35B-A3B-W4W5-Humming-Hadamard-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card original (capacidades, seguridad y licencia Apache 2.0): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion mencionado: `inference-optimization/RazorCal` (referencia en model card, sin URL directa en la informacion)
- Paper o repositorio de Humming, Walsh-Hadamard o GPTQ: no disponible en la informacion
