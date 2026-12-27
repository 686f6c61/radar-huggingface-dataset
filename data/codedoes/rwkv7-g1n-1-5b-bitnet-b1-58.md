# CodeDoes/RWKV7-G1n-1.5B-BitNet-b1.58

## Resumen

RWKV7-G1n-1.5B-BitNet-b1.58 es una variante cuantizada en ternario (1,58 bits) del modelo base RWKV7-G1n-1.5B-20261212, publicada por el usuario CodeDoes en Hugging Face. El modelo aplica entrenamiento consciente de la cuantizacion (QAT, quantization-aware training) sobre el esquema BitNet b1.58 con activaciones de 8 bits (W1.58A8), reduciendo las seis proyecciones grandes de cada una de las 24 capas a pesos ternarios {-1, 0, 1} con una escala absmean por tensor. Del total de 1.528M parametros, 1.208M (79,1%) pasan a representarse en ternario.

El objetivo es reducir la huella de memoria y el coste de inferencia del modelo RWKV7 de 1.500 millones de parametros, manteniendo una perplejidad razonable tras 1.220 pasos de ajuste (9,99M tokens de fineweb-edu) sobre hardware de consumo (una RTX 5090). El modelo conserva la longitud de contexto de 65.536 tokens del checkpoint base y se distribuye bajo licencia Apache 2.0.

La relevancia radica en que demuestra un flujo completo y reproducible de QAT ternario aplicado a la arquitectura RWKV7 (recurrencia WKV7 mediante chunked-scan diferenciable), con artefacto de codigos int8 + escalas y script de de-cuantizacion incluidos. La perplejidad final en la rebanada de evaluacion (8.192 tokens de fineweb-edu) es 27,18, frente a 11,660 del modelo base en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (recurrencia lineal WKV7 con chunked-scan diferenciable) |
| Parametros totales | 1.528M (1.528 millones) |
| Parametros activos | no disponible (no es MoE) |
| Parametros cuantizados | 1.208M en ternario (79,1%) |
| Longitud de contexto | 65.536 tokens (segun el checkpoint base `rwkv7-g1n-1.5b-20261212-ctx65536.pth`) |
| Tipos de cuantizacion | Ternario 1,58 bits (W1.58) con activaciones int8 por fila (A8); esquema W1.58A8 / BitNet b1.58 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (artefacto ternario `model_ternary.pt`) y `.pth` (checkpoint de-cuantizado en bf16, layout canonico RWKV7) |

## Arquitectura y entrenamiento

El modelo parte de RWKV7-G1n-1.5B-20261212, un modelo recurrente RWKV7 de 1.500 millones de parametros con 24 capas (proyecciones atencion/FFN de 2048 y 8192 dimensiones respectivamente). La cuantizacion se aplica a seis proyecciones por capa: receptance/key/value de atencion apiladas en un tensor 3×2048×2048, output de atencion (2048×2048), key de FFN (2048×8192) y value de FFN (8192×2048). Los pesos se representan en ternario {-1, 0, 1} con cuantizacion absmean por tensor: `s = 1/mean|w|`, `q = round(w·s).clamp(-1,1)`, y el peso vivo es `q/s`, con la escala recalculada en cada forward. Las activaciones se cuantizan a int8 por fila (`s = 127/amax`, `round(x·s).clamp(-128,127)/s`). El resto de parametros (LoRA v/w/a, compuertas g1/g2, desplazamientos x-mix, normas, embedding y head) permanecen congelados en bf16.

El entrenamiento usa estimadores straight-through, AdamW (β 0.9, 0.95, weight decay 0.01), learning rate 2e-5 con 50 pasos de calentamiento y decaimiento coseno, pesos maestros en fp32, y un batch de 16×512 = 8.192 tokens por paso. El presupuesto total es de 1.220 pasos (9,99M tokens de fineweb-edu) sobre una RTX 5090 (~5,2 s por paso) con checkpointing de activaciones por capa. La recurrencia emplea un chunked-scan WKV7 diferenciable validado frente al kernel Triton `wkv7` del motor roco (error relativo forward 3,7e-9; gradientes frente a diferencias finitas en fp64 1,7e-5).

## Capacidades

- Generacion de texto y modelado del lenguaje en contexto largo (hasta 65.536 tokens).
- Razonamiento autoregresivo apoyado en la recurrencia RWKV7 (estado recurrente lineal, sin atencion cuadratica).
- Capacidad de ejecucion con pesos ternarios (1,58 bits) y activaciones int8, pensada para reducir la huella de memoria y los requisitos de ancho de banda.
- De-cuantizacion trivial a un checkpoint RWKV7 estandar en bf16 mediante los codigos int8 y escalas por tensor proporcionados.
- Herramientas de entrenamiento y codigo reproducibles incluidos (`qat_g1l.py`, `wkv7_scan.py`, `qat_data.py`).
- Modelo base reentrenable o extensible con fine-tuning adicional sobre el checkpoint de-cuantizado.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de vision, audio o multimodalidad: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Experimentacion academica en cuantizacion ternaria: el modelo sirve como referencia reproducible de QAT W1.58A8 sobre RWKV7, con log de entrenamiento (`log.jsonl`), scripts de entrenamiento y script de de-cuantizacion que permiten replicar o extender el pipeline.
- Investigacion en modelos recurrentes de contexto largo: el checkpoint base soporta 65.536 tokens, util para estudiar el comportamiento de RWKV7 en tareas con dependencias largas tras cuantizar.
- Generacion de texto en entornos con restricciones de memoria: al representar el 79,1% de los parametros en ternario, el artefacto permite explorar despliegues en dispositivos con presupuesto de memoria reducido (el tamano total del repo es de 6,7 GB, pero los codigos ternarios reducen significativamente el almacenamiento de las proyecciones grandes).
- Validacion de kernels y motores de inferencia: el codigo de cuantizacion y de-cuantizacion incluido permite probar kernels ternarios o int8 en motores tipo roco/Triton frente a la referencia bf16.
- Fine-tuning con LoRA sobre el modelo de-cuantizado: dado que las matrices LoRA, normas, embedding y head permanecen en bf16, el modelo admite ajuste ligero posterior sobre el checkpoint de-cuantizado en layout canonico RWKV7.
- Evaluacion de perplejidad con datos held-out: el repo incluye la perplejidad sobre una rebanada fija de 8.192 tokens de fineweb-edu, util como bancada de comparacion para distintas estrategias de cuantizacion.

## Benchmarks y rendimiento

Unica metrica publicada: perplejidad sobre una rebanada fija de 8.192 tokens de fineweb-edu (16×512, tokenizador G1l WordPiece), la misma para todas las filas.

| Modelo / paso | Tokens vistos | Perplejidad (PPL) |
|---|---:|---:|
| Base bf16 (G1n-1.5B) | — | 11,660 |
| Cuantizado, paso 0 (cambio) | 0 | 371.908,8 |
| Paso 200 | 1,64M | 58,28 |
| Paso 300 | 2,46M | 46,31 |
| Paso 400 | 3,28M | 40,14 |
| Paso 500 | 4,10M | 36,38 |
| Paso 600 | 4,92M | 33,26 |
| Paso 700 | 5,73M | 32,51 |
| Paso 800 | 6,55M | 29,74 |
| Paso 900 | 7,37M | 28,78 |
| Paso 1000 | 8,19M | 27,93 |
| Paso 1100 | 9,01M | 27,28 |
| Paso 1200 | 9,83M | 27,23 |
| Paso 1220 | 9,99M | 27,18 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se han publicado metricas de throughput o latencia de la version ternaria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para la version ternaria. Como referencia, el checkpoint de-cuantizado en bf16 de 1,528M parametros requiere aproximadamente 3 GB solo de pesos; el artefacto ternario reduce el almacenamiento de las seis proyecciones cuantizadas a ~1,208M parametros en codigos int8 {-1,0,1} + escalas por tensor, lo que reduce la huella de esas proyecciones respecto a 16 bits por peso.
- GPU recomendadas: el entrenamiento se realizo en una unica RTX 5090 (~5,2 s por paso con batch 16×512 y checkpointing de activaciones por capa); para inferencia no se especifican requisitos concretos.
- Cabe en GPU de consumo: si, el checkpoint de-cuantizado bf16 de 1,5B cabe en tarjetas consumer con >=6-8 GB de VRAM; no se confirma el rango exacto para la version ternaria.
- Opciones de despliegue: el repo distribuye script de cuantizacion y de-cuantizacion en PyTorch; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles para inferencia; unica referencia de coste: 5,2 s/paso de entrenamiento en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1n-1.5B-BitNet-b1.58 (este) | 1.528M totales (1.208M ternarios) | 65.536 | PPL 27,18 en rebanada fineweb-edu 8k | Apache 2.0 | Hugging Face (CodeDoes) |
| RWKV/RWKV7-G1n-1.5B-20261212 (base) | 1.528M | 65.536 | PPL 11,660 en la misma rebanada | no disponible | Hugging Face (RWKV) |
| Otros modelos BitNet b1.58 de 1-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

Las unicas alternativas comparables documentadas en la informacion disponible son el propio modelo base y el checkpoint de-cuantizado, con las cifras de perplejidad citadas. No se dispone de datos de otros modelos ternarios RWKV7 ni de benchmarks de terceros.

## Limitaciones y advertencias

- Degradacion de calidad: la perplejidad final (27,18) es aproximadamente 2,33 veces la del modelo base en bf16 (11,660) en la rebanada de evaluacion, lo que indica una perdida notable de calidad respecto al original.
- Dependencia del entrenamiento QAT: en el paso 0 (justo tras cambiar a ternario) la perplejidad es 371.908,8; el modelo solo es util con el checkpoint ya reentrenado, no por simple reemplazo de pesos.
- Datos de evaluacion limitados: la unica evaluacion publicada es la perplejidad sobre 8.192 tokens de fineweb-edu; no hay benchmarks de tareas (razonamiento, codigo, etc.) ni evaluaciones multilingues.
- Idiomas soportados no declarados en la ficha del modelo; no se puede asumir cobertura multilingue.
- Repositorio sin descargas ni valoraciones visibles (0 descargas, 0 likes al publicar esta ficha) y sin datos de pipeline/inputs; debe tratarse como artefacto de investigacion.
- Formato no estandar: el artefacto ternario usa shapes `(in, out)` transpuestas respecto al layout Lineal de PyTorch y un esquema de claves (`{i}.rkv`, `{i}.out`, `{i}.fk`, `{i}.fv`) distinto del canonico RWKV7, lo que exige usar la de-cuantizacion incluida antes de cargar en motores estandar.
- Licencia Apache 2.0: uso comercial permitido, pero al derivar del modelo base debe respetarse tambien la licencia del modelo original si aplica (no se especifica en la informacion disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeDoes/RWKV7-G1n-1.5B-BitNet-b1.58
- Modelo base (mirror HF): https://huggingface.co/RWKV/RWKV7-G1n-1.5B-20261212
- Repositorio de pesos base RWKV7-G1n: https://huggingface.co/BlinkDL/rwkv7-g1
