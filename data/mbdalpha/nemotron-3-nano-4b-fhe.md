# mbdalpha/nemotron-3-nano-4b-fhe

## Resumen

Nemotron-3-Nano-4B-FHE es un ajuste fino del modelo NVIDIA Nemotron-3-Nano-4B-BF16, desarrollado por el usuario mbdalpha para la competición White Circle Halo (pista `ft-nemotron`). El objetivo del modelo es que todas sus operaciones no lineales puedan expresarse como polinomios fijos, de forma que la inferencia completa sea evaluable dentro de un circuito de cifrado homomórfico CKKS. Se trata, por tanto, de un modelo orientado a inferencia sobre datos cifrados, no de un modelo de propósito general competitivo.

El modelo conserva la arquitectura original NemotronH (híbrida Mamba/atención) con 3.973.556.832 parámetros y se distribuye como checkpoint estándar `NemotronHForCausalLM`, por lo que carga y ejecuta en `transformers` con operaciones normales igual que el modelo base. La contribución principal es el post-entrenamiento en Halo 1.3.1 para que el modelo tolere la sustitución de ReLU², SiLU, las normas y las softmax de atención por aproximaciones polinómicas, con circuitos calibrados P1, P2 y P3 de complejidad creciente.

Es relevante ahora porque demuestra que un modelo de 4B puede ejecutarse de extremo a extremo bajo CKKS en GPUs (8× H100, 6,32 s/token en el circuito P3) manteniendo una calidad razonable en tareas de razonamiento, y porque publica los circuitos, el recetario de entrenamiento y las métricas de fidelidad criptográfica de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (híbrida Mamba/atención, 42 capas), checkpoint `NemotronHForCausalLM` |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` (revisión `dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f`), una arquitectura NemotronH híbrida con 42 capas que combina bloques Mamba y bloques de atención. Sobre esa base se aplicó un post-entrenamiento en Halo 1.3.1 mediante `FHECircuitDistillationTrainer`, que hereda de `DistributedTeacherDistillationTrainer` y añade términos de pérdida FHE y un callback de recálculo de circuitos (alpha, micro-lotes ancla, recalibración). El profesor es el modelo base congelado.

El entrenamiento se ejecutó en una H200 durante 2.000 pasos × 16 conversaciones del dataset `mbdalpha/nemotron-4b-fhe-distill`, con 10.330 s de cómputo y un pico de 66,24 GiB asignados. La mitad de los micro-lotes ejecutan el circuito P1 del estudiante tal cual se evalúa (alpha 1, sin clamps) y la otra mitad usan operaciones estándar contra el mismo profesor, para mantener el modelo en texto plano cerca de la base. Optimizador AdamW, lr 1,5e-5 con decaimiento coseno, y recalibración del circuito en los pasos 501, 1001 y 1501. 143 de 16.000 filas de circuito resultaron no finitas y no aportaron gradiente.

Los circuitos publicados (`circuits/p1.json`, `p2.json`, `p3.json`) definen por capa el polinomio que sustituye a cada operación (coeficientes de Chebyshev y dominio), las familias de operaciones que se mantienen exactas y el prefijo público de 5 tokens. P1 polinomiza 43 normas de bloque/finales y 21 normas con compuerta de Mamba (grado 15 más un paso de Newton) y 21 decaimientos de Mamba, manteniendo exactos ReLU², SiLU de Mamba y atención (689 niveles CKKS, 63 refrescos por token). P2 añade ReLU² y SiLU de Mamba en grado 127 (955 niveles, 87 refrescos). P3 añade las 4 softmax de atención con un kernel exp de grado 7, 5 elevaciones al cuadrado y un 1/z de grado 31 con 2 pasos de Newton, sin operaciones exactas (1.191 niveles, 109 refrescos por token).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Nemotron-3-Nano-4B.
- Razonamiento aritmético y de sentido común (GSM8K, ARC-Challenge) con degradación medida bajo circuitos polinómicos.
- Seguimiento de instrucciones (IFEval) tanto con operaciones estándar como bajo circuitos P1-P3.
- Inferencia cifrada de extremo a extremo bajo CKKS: el circuito P3 ejecuta las 42 capas con todas las operaciones no lineales polinómicas, incluidas las 4 softmax de atención.
- Compatibilidad con `transformers` mediante operaciones estándar (se carga y ejecuta como el modelo base).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia sobre datos cifrados en entornos regulados: el circuito P3 permite ejecutar el modelo completo sobre entradas cifradas con CKKS en GPUs, útil cuando el proveedor de cómputo no debe ver los datos del usuario (por ejemplo, análisis de textos clínicos o financieros).
- Evaluación de privacidad diferencial y cifrado homomórfico en investigación: sirve como banco de pruebas reproducible para medir el coste en calidad (composite 67,5 frente a 72,7 de la base) y en latencia (6,32 s/token en 8× H100) de ejecutar un transformer bajo FHE.
- Destilación de circuitos polinómicos: el recetario y los JSON de circuitos permiten replicar el proceso sobre otros modelos de la familia Nemotron o arquitecturas híbridas similares.
- Generación de texto asistida en texto plano: con operaciones estándar mantiene un composite de 70,6, cercano a la base, por lo que puede usarse como modelo de 4B para tareas de razonamiento y respuesta conversacional.
- Benchmarking de motores CKKS (Cheddar, CUDA CKKS): el modelo y sus circuitos sirven para validar fidelidad numérica (KL de 2,0e-8 en P3, 92/92 coincidencias en top-1 en 92 pasos cifrados) de implementaciones de FHE.
- Investigación en competiciones de criptografía aplicada: pensado explícitamente para la pista `ft-nemotron` de White Circle Halo, como referencia para otros participantes.

## Benchmarks y rendimiento

Resultados publicados en la model card (semillas 0-2, greedy, razonamiento desactivado; media ± desviación estándar muestral):

| Modelo / modo | GSM8K | ARC-C | IFEval | fresh_eval_v1 | Composite | Niveles CKKS |
|---|---:|---:|---:|---:|---:|---:|
| Base, operaciones estándar | 90,2 ± 1,3 | 84,0 ± 3,2 | 87,0 ± 1,0 | 29,6 | 72,7 ± 1,3 | - |
| Este modelo, operaciones estándar | 88,7 ± 3,3 | 83,1 ± 3,2 | 81,7 ± 4,0 | 29,2 | 70,6 ± 1,9 | - |
| Este modelo, P1 | 84,5 ± 1,8 | 79,6 ± 2,8 | 80,3 ± 2,1 | 24,8 | 67,3 ± 1,4 | 689 |
| Este modelo, P2 | 84,2 ± 1,0 | 79,6 ± 3,4 | 79,3 ± 3,5 | 25,6 | 67,2 ± 1,4 | 955 |
| Este modelo, P3 (42 capas polinómicas) | 85,2 ± 0,3 | 79,5 ± 3,6 | 79,3 ± 0,6 | 26,0 | 67,5 ± 0,8 | 1191 |
| Base, circuito P1 | 54,3 ± 5,5 | 50,8 ± 0,7 | 35,3 ± 5,5 | 19,2 | 39,9 ± 1,1 | 689 |
| Base, circuito P2 | 53,5 ± 4,1 | 51,3 ± 1,4 | 36,7 ± 3,1 | 20,4 | 40,5 ± 1,2 | 955 |
| Base, circuito P3 (solo semilla 0) | 57,0 | 50,8 | 33,0 | 17,6 | 39,6 | 1191 |

Perplejidad en WikiText-103 con operaciones estándar: 13,88 ± 0,16 (base 13,52 ± 0,17); bajo P1: 14,34 ± 0,19. Bajo P2 y P3, 1 de 64 ventanas en la semilla 2 resultó no finita; en las ventanas finitas, P3 da 14,14 / 14,51 en semillas 0 / 1.

Inferencia cifrada con Cheddar (CUDA CKKS) a N = 2^16 en 8× H100: un token por las 42 capas en 6,32 s/token en caliente (6,49 s con refresco de estado Mamba amortizado), con KL de 2,0e-8 y L2 relativa de 1,95e-4 en la capa 41; 29 de 42 capas cumplen la regla por bloque (máx abs o L2 relativa por debajo de 1e-4). En 92 pasos de decodificación cifrada (52 de prefill y 40 tokens generados, con 9 refrescos de estado SSM cifrado), 92/92 coincidencias en top-1 y top-5 frente a la referencia PyTorch P3, con KL mediana de 9,7e-9 y 6,617 s/token.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explícita; el repo pesa 23,9 GB y el entrenamiento usó 66,24 GiB de pico en una H200.
- GPU recomendadas para inferencia en texto plano: no disponibles en la información proporcionada; por tamaño (4B en BF16) cabría esperar GPUs de 24 GB o superiores, pero no se confirma.
- Inferencia cifrada: 8× H100 para el circuito P3 a N = 2^16 (6,32 s/token).
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` con operaciones estándar; Halo 1.3.1 (imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.1`) para el flujo FHE; Cheddar (CUDA CKKS, MIT) para la evaluación cifrada. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,32 s/token en 8× H100 con P3 cifrado; sin datos de throughput en texto plano.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Composite (evaluación propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-FHE (este) | 3.973.556.832 | no disponible | 70,6 (estándar) / 67,5 (P3) | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA Nemotron-3-Nano-4B-BF16 (base) | 3.973.556.832 | no disponible | 72,7 (estándar) / 39,6 (P3) | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas FHE de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables con post-entrenamiento específico para CKKS en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible bajo circuitos polinómicos: el composite cae de 72,7 (base, operaciones estándar) a 67,5 en P3, con pérdidas especialmente en `fresh_eval_v1` (29,6 a 26,0).
- El circuito P3 requiere 1.191 niveles CKKS y 109 refrescos por token, lo que implica un coste computacional muy alto (8× H100 para 6,32 s/token).
- Bajo P2 y P3, 1 de 64 ventanas de WikiText-103 en la semilla 2 produjo valores no finitos; 143 de 16.000 filas de circuito no fueron finitas durante el entrenamiento.
- Solo 29 de 42 capas cumplen la regla de fidelidad por bloque (máx abs o L2 relativa por debajo de 1e-4) en la inferencia cifrada con P3.
- El modelo está pensado para la competición White Circle Halo; no se documentan evaluaciones fuera de ese marco.
- Idiomas soportados no disponibles; el modelo base es de NVIDIA y puede heredar sus sesgos, pero no se detallan en la información proporcionada.
- Riesgo de alucinación no cuantificado en la model card; aplicable el comportamiento del modelo base.
- Licencia NVIDIA Nemotron Open Model License: conviene revisar sus términos antes de uso comercial, ya que impone condiciones específicas distintas de las licencias permisivas habituales.
- El modelo se distribuye como checkpoint BF16 de 23,9 GB; no se publican versiones cuantizadas GGUF ni AWQ/GPTQ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mbdalpha/nemotron-3-nano-4b-fhe
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de destilación: https://huggingface.co/datasets/mbdalpha/nemotron-4b-fhe-distill
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Competición White Circle Halo: no disponible
- Repositorio de Halo: no disponible
- Cheddar (CUDA CKKS): no disponible
