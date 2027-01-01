# abooka8/ITER-5-Qwen3-4B-v0.1

## Resumen

ITER-5 × Qwen3-4B v0.1 es un prototipo de investigación publicado por el usuario abooka8 en Hugging Face. Se trata de una adaptación arquitectónica del modelo Qwen3-4B (4.022.468.096 parámetros) a un diseño de transformer con profundidad en bucle ('looped transformer'): un núcleo compartido de 24 capas se aplica entre 1 y 4 veces (K = 1..4), con 8 capas previas y 4 posteriores, manteniéndose dentro de un presupuesto de 5.000 millones de parámetros.

El checkpoint publicado es la versión 'donor-embedding': los pesos de Qwen3-4B se han mapeado 1:1 a la nueva topología, con 4.045.897.728 parámetros totales y la maquinaria de bucle (adaptadores de rango 32, vectores de condicionamiento, puertas de mezcla y anclaje) sin entrenar. Con K = 1 reproduce exactamente al modelo donante (discrepancia máxima de logits de 2,3e-5 en fp32, concordancia top-1 del 100 %). Con K = 2..4 la salida es indefinida, ya que los componentes del bucle no han sido entrenados.

El interés actual es metodológico, no práctico: sirve como banco de pruebas para medir si el aumento de profundidad en bucle aporta ventajas frente a un modelo de la misma capacidad activa. La evaluación presentada por el autor concluye que no hay ventaja demostrada del bucle: la segunda pasada equivale a añadir capacidad de adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad en bucle (looped transformer); 8 capas pre + núcleo compartido de 24 capas × K (K = 1..4) + 4 capas post; anchura 2560; atención con 32 cabezas Q × 128 (4096) y 8 cabezas KV; FFN SwiGLU de 9728; RMSNorm eps 1e-6 con q/k RMSNorm; RoPE por pares adyacentes con theta = 1e6 |
| Parametros totales | 4.045.897.728 (Qwen3-4B donante: 4.022.468.096; los 23,4 M adicionales son piezas del bucle sin entrenar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32/safetensors) |
| Idiomas soportados | no disponible en la model card (heredados de Qwen3-4B; la evaluación incluye EN FineWeb-EDU y RU Wikipedia) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch); tamaño del repo: 8,8 GB |

## Arquitectura y entrenamiento

Arquitectura 'looped-depth' en la que un núcleo compartido de 24 capas se ejecuta K veces, con adaptadores de rango 32 por bucle, vectores de condicionamiento (10 × 2560), puertas de mezcla (3 × 2560), mezcla de anclaje y una puerta de atención (2,95 M de parámetros, deshabilitada). El mapeo desde Qwen3-4B se realiza en `qwen3_embed.py`: las 36 capas del donante se reparten en `pre.0-7`, `core.0-23` y `post.0-3`; las matrices `qkv.weight` se concatenan como [q_proj | k_proj | v_proj] y las filas q/k se permutan por cabeza con P = [0,64,1,65,…,63,127] para convertir el RoPE rotate-half de HF al RoPE por pares adyacentes usado por ITER-5, con la misma permutación aplicada a `q_norm`/`k_norm`. El FFN mapea `up` = [gate_proj; up_proj], y `emb` = embed_tokens con LM head atado.

El entrenamiento documentado se limita a adaptadores de bucle con el núcleo de Qwen3-4B congelado: 20,48 M de parámetros entrenables (20,45 M de adaptadores de rango 32 sobre `o_proj` en las 24 capas del núcleo × 4 bucles + 33 K de `cond`/`blend`) sobre 4,046 B totales. Evaluación emparejada con lotes de 64, secuencia 512, semilla 123, NLL sobre holdouts de EN FineWeb-EDU y RU Wikipedia, con valor crítico t de Student bilateral de 1,998 (n = 64, df = 63). La conclusión del autor es que no se demuestra ventaja del bucle a igual capacidad activa: la segunda pasada equivale a capacidad de adaptación extra; `k2gate` frente a `k1` a 3 K y 4,5 K pasos no es significativo (|t| < 1,998) y `k1 r64` iguala en EN y supera ligeramente en RU a igual presupuesto de adaptadores (10,22 M). Con adaptadores anchos (rango 32 sobre qkv/o/up/down), `wide_k2` (76,3 M) es significativamente peor que el control `wide_k1r64` de igual capacidad (+0,0038, t = +7,47).

## Capacidades

- Capacidad equivalente a Qwen3-4B en la configuración K = 1 (reproducción exacta del donante: concordancia top-1 del 100 % en fp32 sobre CPU y en fp16 sobre V100, con generación greedy de 32 tokens idéntica).
- Generación de texto en el pipeline `text-generation`.
- No hay capacidades adicionales verificadas atribuibles al mecanismo de bucle: con K = 2..4 la salida es indefinida porque los adaptadores y puertas no están entrenados.
- No hay soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Soporte multilingüe no declarado en la model card; el autor evalúa NLL en inglés y ruso.

## Casos de uso

- Reproducción y verificación de un modelo base: en K = 1 la salida coincide con Qwen3-4B (max |Δlogit| = 2,3e-5), por lo que puede usarse para validar que el mapeo de pesos y el RoPE permutado son correctos antes de entrenar el bucle.
- Investigación sobre profundidad recurrente: sirve como banco de pruebas controlado para estudios que comparen K = 1, 2 y 4 con adaptadores congelados o entrenados, usando el protocolo de NLL emparejada (n = 64) documentado por el autor.
- Pruebas de ablación de componentes del bucle: las ablaciones publicadas (`blend=0` +0,0306; `delta1=0` +0,0263; `cond=0` +0,0002) permiten reproducir y ampliar estudios sobre el papel de las puertas de mezcla y el condicionamiento.
- Experimentos de eficiencia de parámetros: comparar adaptadores estrechos (solo `o_proj`, 20,48 M) frente a anchos (qkv/o/up/down, 152,6 M) bajo el mismo presupuesto, reutilizando los checkpoints de `adapters/`.
- Base de partida para entrenamiento posterior: al estar el núcleo donante congelado y con los adaptadores cargables mediante `load_state_dict(..., strict=False)`, es un punto de partida para experimentos de ajuste con adaptadores sobre Qwen3-4B.
- Docencia y divulgación sobre arquitecturas recurrentes: el repositorio incluye el script de mapeo `qwen3_embed.py` y un `verification.json` con la comprobación fp16 en V100, útiles como material didáctico.
- Inferencia convencional con Qwen3-4B: en K = 1 el modelo puede ejecutar las mismas tareas de texto que el donante, aunque para uso de producción conviene usar directamente Qwen3-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son la NLL de evaluación emparejada en EN FineWeb-EDU y RU Wikipedia (lotes de 64, secuencia 512, semilla 123; menor es mejor), con núcleo congelado y adaptadores de bucle entrenados:

| Checkpoint | K | EN NLL | RU NLL |
|---|---:|---:|---:|
| `base` | 1 | 2,7748 | 1,9740 |
| `smoke` | 2 | 2,5770 | 1,7691 |
| `k1 r32@1500` | 1 | 2,5361 | 1,7298 |
| `k1 r32@3000` | 1 | 2,5243 | 1,7182 |
| `k1 r32@4500` | 1 | 2,5187 | 1,7137 |
| `k1 r64@1500` | 1 | 2,5339 | 1,7265 |
| `k2fresh@1500` | 2 | 2,5337 | 1,7277 |
| `k2cont@1600` | 2 | 2,5339 | 1,7275 |
| `k2gate@3100` | 2 | 2,5232 | 1,7183 |
| `k2gate@4600` | 2 | 2,5177 | 1,7118 |
| `k4@800` | 4 | 2,5421 | 1,7381 |
| `k4gate@1600` | 4 | 2,5323 | 1,7279 |
| `k2onk1` | 2 | 2,5329 | 1,7263 |

Diferencias emparejadas (n = 64, t_crit = 1,998; referencia `k1` = `k1 r32@1500`): `k2fresh − k1` = −0,0024 (t = −5,33, EN); `k4gate − k1` = −0,0038 (t = −3,02, EN); `k2onk1 − k1` = −0,0032 (t = −4,59, EN); `k1r64 − k1` = −0,0023 (t = −5,02, EN); `k1r64 − k2fresh` = +0,0001 (t = 0,22, EN) / −0,0012 (t = −2,33, RU); `k2gate@3100 − k1@3000` = −0,0011 (t = −0,74, EN); `k2gate@4600 − k1@4500` = −0,0010 (t = −1,03, EN).

Ablaciones con `k2gate@3100` (64 lotes, EN): completo 2,5232; `blend=0` 2,5538; `delta1=0` 2,5495; `delta0=0` 2,6543; `cond=0` 2,5234.

Adaptadores anchos (300 pasos, secuencia 1024, acumulación 4, calentamiento más coseno, semilla 0; 64 lotes): `wide_k1` (38,1 M activos) 2,5316 / 1,7213; `wide_k1r64` (76,3 M) 2,5272 / 1,7167; `wide_k2` K = 2 (76,3 M) 2,5310 / 1,7200. Emparejado: `wide_k2 − wide_k1r64` = +0,0038 (t = +7,47); `wide_k2 − wide_k1` = −0,0007 (t = −2,38, no significativo tras Holm); `wide_k1r64 − k1r64` = −0,0067 (t = −4,67).

## Requisitos de hardware

- El repositorio ocupa 8,8 GB; los pesos están en fp32, por lo que la carga completa en memoria requiere en torno a 16 GB (4,046 B × 4 bytes) más las cachés de atención y el overhead del runtime. No es una cifra publicada por el autor, sino derivada del tamaño de pesos en fp32.
- GPU recomendadas: el autor verifica fp16 en una V100; para entrenamiento de adaptadores o inferencia con el núcleo congelado son adecuadas GPU con 16-32 GB (V100 16/32 GB, A10, L4, RTX 4090). Para fp32 completo o entrenamiento amplio, A100 40/80 GB o H100.
- Cabe en GPU de consumo en fp16 (unos 8 GB de pesos) o cuantizado si se generan pesos GGUF, aunque el repositorio no distribuye cuantizaciones.
- Opciones de despliegue: el modelo se carga como PyTorch con `pytorch` y `safetensors`; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, y el diseño de bucle con RoPE permutado probablemente requiere código propio para soportarse en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITER-5 × Qwen3-4B v0.1 (este) | 4,046 B (23,4 M en bucle) | no disponible | En K = 1 idéntico a Qwen3-4B; NLL EN 2,519 / RU 1,714 en adaptadores entrenados | Apache-2.0 | Hugging Face, 193 descargas, 2 likes |
| Qwen3-4B (donante) | 4,022 B | no disponible en la información proporcionada | Base de referencia del mapeo; misma capacidad en K = 1 | Apache-2.0 (heredada) | Hugging Face, repo oficial |
| `wide_k1r64` (adaptador ancho de igual capacidad, 76,3 M) | 4,046 B + 76,3 M activos | no disponible | NLL EN 2,5272 / RU 1,7167; mejor que `wide_k2` en el estudio | Apache-2.0 | `adapters/loop_wide_k1_600.safetensors` |
| `loop_k2_gate_4600` (adaptador de bucle) | 4,046 B + 20,48 M activos | no disponible | NLL EN 2,5177 / RU 1,7118 (mejor checkpoint del autor) | Apache-2.0 | `adapters/loop_k2_gate_4600.safetensors` |

## Limitaciones y advertencias

- Con K = 2..4 la salida es indefinida: los adaptadores de bucle, las puertas de mezcla y el condicionamiento no están entrenados en los pesos publicados. Solo K = 1 es utilizable.
- La evaluación del autor concluye que no hay ventaja demostrada del bucle recurrente frente a modelos de igual capacidad activa; el valor del repositorio es de investigación, no de rendimiento.
- Sesgos conocidos: no documentados, pero al reproducir Qwen3-4B hereda los sesgos del donante.
- Riesgo de alucinación: el habitual en modelos de 4 B sin ajuste específico, sin cambios respecto al donante.
- Limitaciones de contexto e idioma: la model card no declara ni longitud de contexto ni idiomas soportados; la evaluación solo cubre EN FineWeb-EDU y RU Wikipedia.
- Restricciones de licencia: Apache-2.0, sin restricciones documentadas para uso comercial, pero al derivar de Qwen3-4B conviene revisar las condiciones de ese modelo.
- Cualquier reutilización en producción debe evitarse con este v0.1: no hay integración con motores de inferencia y los checkpoints de adaptadores requieren cargarlos manualmente (`load_state_dict(..., strict=False)`) y, en el caso ancho, activar `ITER5_WIDE=1` en `model.py`.
- Nota estadística del autor: con corrección de Holm-Bonferroni (m = 19, α = 0,05) algunas comparaciones no sobreviven, por lo que las conclusiones deben leerse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la información proporcionada.
