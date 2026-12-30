# f1rediablo/minigolfo-machado-s101

## Resumen
minigolfo-machado-s101 es un modelo de lenguaje causal de arquitectura híbrida con mezcla de expertos (MoE) desarrollado por el usuario f1rediablo dentro del proyecto Parámetro Minigolfo. Cuenta con 330,43 millones de parámetros totales y 25,90 millones activos, entrenado sobre un prefijo secuencial estricto de 1,888 millones de tokens (shards 0+1+2+3, sin repetición ni barajado) con un presupuesto computacional de 2,9342e17 FLOPs.

El modelo destaca por una combinación inusual de técnicas: atención desacoplada con GQA, MoE-48 top-3 con experto compartido, memoria léxica `lex_v5` con ocho tablas coprimas de 262k × 96 y PLE de bajo rango, recuperación contextual ROSA en dos profundidades y un router adaptativo de 10 ramas. Su evaluación reporta un BPB ponderado de 0,9393 bajo la métrica v1.2 (ck_100), con desglose por idioma: ES 0,8592, CA 0,9302, GL 0,9842 y EU 1,0638.

Su relevancia radica en ser un experimento reproducible de escala pequeña con innovaciones de arquitectura poco habituales (Spline-KAN compartida, Canon-A/C, ValueRes v0, XSA, GatedAttn y Domain Annealing en dos fases) publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención desacoplada (14L × d=320, GQA 4/2, head_dim=64), MoE-48 top-3 + experto compartido, U-Net skips por canal, Canon-A/C (k=4), ValueRes v0, XSA y GatedAttn |
| Parametros totales | 330,43 M |
| Parametros activos | 25,90 M |
| Longitud de contexto | No disponible en la model card (evaluación a `max_length=1000`) |
| Tipos de cuantizacion | No disponible (pesos en BF16 según referencia a `F.grouped_mm` BF16) |
| Idiomas soportados | No disponible en metadatos; los benchmarks cubren ES, CA, GL y EU |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El tronco emplea 14 capas con dimensión d=320 y atención desacoplada: atención interna con Q=256 y KV=128 (GQA 4/2, head_dim=64), cabeza LM completa de 320 a 16.384 y skips tipo U-Net por canal. A esto se suman módulos Canon-A/C (k=4), ValueRes v0, XSA y GatedAttn. La capa MoE combina un experto compartido de 448 con puerta aprendida y 48 expertos de 256 con top-3 en las 14 capas, más una Spline-KAN C1 de 7 nudos compartida por capa, con balanceo dual (gamma=0,005 al 90 % más aux_loss=0,005) y `F.grouped_mm` en BF16 compilado.

La memoria léxica `lex_v5` usa 8 tablas coprimas de 262k × 96 con decodificación UTF-8 ByteLevel y PLE de rango 32 en todas las capas, cubriendo bigramas y trigramas crudos y canónicos (2g/3g/4g), skip-bigramas (t-2, t), bigramas de sufijo morfológico de 3 caracteres y prefijo+sufijo morfológico. Incluye recuperación contextual en dos profundidades (ROSA crudo hasta 6-grama en capa 0 y ROSA canónico/crudo en capa 7 inyectando h_{j+1}), un puntero neuronal multicapa de 4 cabezas (4×32=128) con 32 buckets de distancia y null-key, y una salida adaptativa v5 de 10 ramas con descuento absoluto aprendido D_k y 14 estadísticas al router. El entrenamiento usa NorMuon V4 (NS=5/NS=3, B=128, 14.750 pasos, 7,72 PF de optimizador), WSD 1-sqrt al 40 % con floor=0,005, EMA 0,002 y Domain Annealing en dos fases (0,60/0,50/1,60) → (0,85/0,70/2,80) con global_rw_norm. Los datos de entrenamiento corresponden a un prefijo secuencial de 1,888 M tokens sin repetición ni barajado; no se detalla composición ni uso de RLHF/DPO.

## Capacidades
- Generación de texto causal en el prefijo de entrenamiento (shards 0+1+2+3).
- Modelado de secuencias con memoria léxica explícita mediante `lex_v5` (bigramas, trigramas, 4-gramas y morfología).
- Recuperación contextual de n-gramas hasta 6-grama con ROSA en capa 0 y capa 7.
- Salida adaptativa con router de 10 ramas y estadísticas de diversidad/entropía (U_k/C_k, H_k).
- Capacidad de modelado de idiomas ES, CA, GL y EU según las métricas BPB reportadas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Evaluación de arquitecturas MoE de baja activación: sirve como banco de pruebas reproducible (330,43 M totales / 25,90 M activos) para medir el efecto de MoE-48 top-3 con experto compartido frente a densos equivalentes.
- Estudio de memorización léxica explícita: la combinación `lex_v5` + PLE permite investigar cuánto aporta la memoria tabular a la perplejidad en lenguas peninsulares.
- Investigación en lenguas minoritarias iberorromances: las métricas por idioma (GL 0,9842, EU 1,0638) ofrecen una línea base para comparar modelos futuros.
- Benchmarking de técnicas de recuperación contextual: ROSA en dos profundidades y puntero neuronal son componentes aislables para experimentos controlados.
- Prototipado educativo: dado su tamaño reducido y licencia Apache 2.0, permite reproducir el pipeline (NorMuon V4, Domain Annealing, WSD) en recursos limitados.
- Análisis de routers adaptativos: las 10 ramas con descuento aprendido y 14 estadísticas permiten estudiar el comportamiento del router antes de escalar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB ponderado v1.2 (ck_100) | 0,9393 |
| BPB ES | 0,8592 |
| BPB CA | 0,9302 |
| BPB GL | 0,9842 |
| BPB EU | 1,0638 |
| Tokens de entrenamiento | 1,888 M (prefijo secuencial) |
| FLOPs de cómputo | 2,9342e17 |
| Pasos de entrenamiento | 14.750 |
| Optimizador | NorMuon V4 (7,72 PF) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de tareas downstream en la información disponible. Solo se reporta la métrica BPB ponderada v1.2 y su desglose por lengua.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 0,66 GB para 330,43 M de parámetros más overhead de KV cache y buffers MoE (estimación; no se publica cifra oficial).
- VRAM estimada tras cuantización a 8 bits: aproximadamente 0,33 GB; a 4 bits: aproximadamente 0,17 GB (estimaciones).
- GPU recomendadas: por tamaño, cabe holgadamente en GPU consumer (RTX 3090, RTX 4090, RTX 4080) y también en soluciones de 8-12 GB; no requiere A100/H100 salvo por rendimiento.
- Opciones de despliegue: probablemente compatible con vLLM, TGI y llama.cpp/Ollama si se induce la topología MoE y KAN, pero no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| f1rediablo/minigolfo-machado-s101 | 330,43 M | 25,90 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría y escala en la información proporcionada.

## Limitaciones y advertencias
- Entrenado sobre un prefijo secuencial estricto de 1,888 M tokens sin repetición ni barajado, lo que implica una cobertura muy acotada del lenguaje real y alto sesgo hacia el orden de los shards 0+1+2+3.
- Longitud de contexto no declarada y evaluación limitada a `max_length=1000`; el comportamiento en secuencias más largas no está validado.
- Riesgo elevado de alucinación y salidas incoherentes fuera del prefijo de entrenamiento; no es adecuado para uso en producción.
- Las métricas BPB se centran en ES, CA, GL y EU; el rendimiento en otros idiomas no está evaluado.
- Arquitectura experimental con componentes (Spline-KAN, Canon-A/C, ValueRes v0, XSA, GatedAttn, router de 10 ramas) que requieren implementación personalizada; la compatibilidad con frameworks de inferencia estándar no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de benchmarks downstream desaconsejan su uso en aplicaciones reales.
- Sin pipelining ni tool calling documentados.

## Enlaces
- Hugging Face: https://huggingface.co/f1rediablo/minigolfo-machado-s101
