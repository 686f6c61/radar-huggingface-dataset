# BobClawblaw/Ling-3.2-flash-DFlash2

## Resumen

Ling-3.2-flash-DFlash2 es un borrador (drafter) de decodificación especulativa basado en difusión por bloques, desarrollado por BobClawblaw como adaptador sobre el modelo base inclusionAI/Ling-3.2-flash. No es un modelo generativo independiente: su función es proponer bloques de hasta 8 tokens que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribución de salida. Emplea una arquitectura de 5 capas estilo Qwen3 con atención bidireccional GQA, convolución dinámica agrupada y un selector de candidatos de rango 256.

El modelo se distribuye en formato safetensors BF16 (81 tensores, 2,18 GiB) bajo la librería tensorfold, con soporte para TensorFold Metal 4 en Apple Silicon y para SGLang. Su relevancia radica en que permite aceleraciones verificadas de hasta 2,53× en decodificación sobre el objetivo cuantizado a 3 bits por peso (3bpw-mcg-sw4) en un Apple M5 Ultra, manteniendo paridad exacta en modo greedy. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas bidireccional estilo Qwen3 (GQA) con convolución dinámica agrupada y selector de candidatos; difusión por bloques |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no debe inferirse el tamaño a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el drafter; el modelo objetivo Ling-3.2-flash tiene 72 capas, hidden_size 4096 y vocab_size 157184 |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el autor reporta evaluación con pesos cuantizados `q4_all` en Metal |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 81 tensores, 2,18 GiB) + config.json + dflash.py + dflash2.py |

## Arquitectura y entrenamiento

El drafter tiene 5 capas con 32 cabezas de consulta y 8 de clave/valor (head_dim 128), intermediate_size 12288 y block_size 8 (7 tokens borrador por bloque). Toma residuos post-decodificador de las capas [1, 18, 35, 52, 70] del objetivo, los concatena (5 × 4096 = 20480) y los proyecta mediante `fc` y `hidden_norm`. Incluye convolución dinámica con kernel 2 y grupo 16, y un `CandidateSelector` de rango 256 con top_k 16 y mask_token_id 156894.

El entrenamiento de Fase 3 se realizó con destilación on-policy sobre 3.902 rollouts en Metal del objetivo 3bpw-mcg-sw4, totalizando 3.538.817 tokens balanceados entre general, código, matemáticas/razonamiento y uso de herramientas, con modo thinking activado y desactivado (75 % greedy T=0.0, 25 % muestreado T=0.8). Los logits del profesor se extrajeron con `TFLING2` topk=64 y logsumexp exacto sobre el vocabulario completo. Se optimizó 3 épocas en MLX FP32 (1.463 pasos, ventana 4096, kl_alpha=0.5, gamma=4.0, selector_alpha=1.0, l2sp=0.02, ema=0.99), partiendo del campeón de Fase 2, y se promovió mediante un model soup verificado en held-out con ponderación 0,35 × Fase 2 + 0,65 × Fase 3.

## Capacidades

- Generación especulativa de bloques de 7 tokens borrador por bloque de 8, con verificación paralela en el modelo objetivo.
- Compatible con decodificación greedy exacta (paridad SHA verificada 4/4) y con muestreo (T=0.8 y T=1.0).
- Soporte de modo thinking on/off en el objetivo, con entrenamiento que cubre ambos regímenes.
- Cobertura de dominios: prosa general, código, razonamiento/matemáticas, uso de herramientas y salidas estructuradas.
- Integración con TensorFold Metal 4 (flag `--drafter`) y con SGLang (`DFlash2DraftModel`).
- Persistencia de instantáneas KV de 1024 filas para reanudación de prefijos largos (6,5K tokens).
- Decodificación especulativa concurrente con batching (c=2).
- No dispone de capacidades de visión, audio ni tool calling propias: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: desplegar el drafter junto a Ling-3.2-flash cuantizado a 3bpw en un M5 Ultra para pasar de 37,7 a 95,3 tokens/s en decodificación especulativa (2,53×).
- Servicio de código en producción: con 107,8 tok/s en código especulativo y paridad exacta en greedy, es adecuado para completado de código y generación en pipelines de CI/CD donde la latencia importa.
- Razonamiento matemático interactivo: el modo thinking del objetivo se beneficia del drafter (93,2 tok/s wall en T=0.8 con thinking), útil en tutores o asistentes de resolución paso a paso.
- Salidas estructuradas (JSON, listas, plantillas): el drafter alcanza 112,5 tok/s en estructuradas y 12/12 de paridad estructurada, apto para extracción de datos y generación de informes.
- Reanudación de conversaciones con prefijo largo: las instantáneas KV persistentes de 1024 filas permiten reanudar contextos de 6,5K tokens a 65,5 tok/s en el segundo turno, útil en atención al cliente multi-turno.
- Agentes de múltiples pasos: el entrenamiento incluye tool-use y el harness valida una tarea agéntica de 45,7 s, por lo que encaja en bucles de agente con llamadas a herramientas.
- Servicio concurrente con batching: con c=2 se obtienen 98,2 tok/s agregados, adecuado para servidores con varias peticiones simultáneas.

## Benchmarks y rendimiento

Aceptación en held-out (283 secuencias on-policy 3bpw-mcg-sw4, block_size 8):

| Checkpoint | tau_s (BF16) | tau_s (q4_all) | General | Code | Reasoning | Structured | Aceptación por slot s1..s7 (%) |
|---|---:|---:|---:|---:|---:|---:|---|
| Zero-shot (Ling-3.1-flash-DFlash2) | 4,8778 | — | — | — | — | — | — |
| Fase 2 Champion | 5,1155 | 5,0957 | 3,588 | 5,207 | 6,105 | 5,895 | 88,5 / 78,2 / 69,0 / 62,0 / 55,8 / 50,6 / 45,2 |
| Fase 3 Soup (este repo) | 5,2198 (+0,1043) | 5,2087 (+0,1130) | 3,673 | 5,340 | 6,198 | 6,054 | 89,4 / 79,1 / 69,9 / 63,1 / 56,9 / 51,7 / 46,3 |

En el split original val_3bpw_k64 (32 secuencias), tau_s pasa de 4,1783 a 4,2234 (+0,0451), con aceptación en código de 3,844 a 3,988 (+0,144).

Rendimiento extremo a extremo en 1× Apple M5 Ultra con Metal 4 NAX (objetivo 3bpw-mcg-sw4, TF_LING_BACKBONE=q4_g64_all, prefill 16384 filas, 2,06 ms/bloque, 4,27 tokens/ronda con 59 % de aceptación):

| Métrica | Valor |
|---|---|
| Especulativo medio vs plano | 95,3 vs 37,7 tok/s (2,53×) |
| Prosa / código / estructuradas / listas | 71,1 / 107,8 / 112,5 / 89,7 tok/s |
| Ruler (c=1) | 63,4 / 107,8 / 80,0 / 102,9 (media 88,5) |
| GSM8K / MMLU (c=2) | 60,0 / 49,7 tok/s (49/50 · 48/57) |
| Lógica (off / on) | 10/10 (56,8) · 10/10 (56,5) |
| Visión | 6/6 |
| RAM libre | 43 % |

Muestreo T=0.8 (top_p=0.95, top_k=20): prosa 67,8/62,5, código 80,0, thinking 93,2 tok/s wall. T=1.0: prosa 47,7, relato 49,4, código 66,6, thinking 71,9 tok/s wall. Reanudación con prefijo caliente de 6,5K: turn2_warm 65,5 y cola de recuperación 98,9 tok/s wall (1,27 s para 126 tokens). Concurrente c=2: 98,2 tok/s agregados.

## Requisitos de hardware

- El drafter ocupa 2,18 GiB en BF16; el recuento de parámetros no está verificado y no debe inferirse de él.
- La configuración verificada es Apple Silicon (Apple M5 Ultra) con Metal 4 NAX y TensorFold; el autor indica compatibilidad con SGLang.
- No hay datos de despliegue en GPU NVIDIA (A100, H100, RTX 4090) en la información disponible.
- La memoria total depende del modelo objetivo Ling-3.2-flash (72 capas, hidden 4096), no del drafter.
- Latencia y throughput: 2,06 ms por bloque, 4,27 tokens por ronda con 59 % de aceptación, hasta 112,5 tok/s en salidas estructuradas en M5 Ultra.
- Opciones de despliegue documentadas: TensorFold Metal 4 (`--drafter`) y SGLang (`DFlash2DraftModel`); no se documentan llama.cpp, Ollama ni vLLM.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-DFlash2 (este) | Drafter difusión por bloques, 5 capas | No disponible | tau_s 5,2198; 2,53× vs plano en M5 Ultra | MIT | Hugging Face |
| Ling-3.1-flash-DFlash2 | Drafter difusión por bloques (zero-shot) | No disponible | tau_s 4,8778 | No disponible | Referenciado en la model card |
| Fase 2 Champion (DFlash2) | Drafter difusión por bloques | No disponible | tau_s 5,1155 | No disponible | Referenciado en la model card |
| inclusionAI/Ling-3.2-flash | Modelo objetivo (no drafter) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de comparativas con drafters de otras familias (por ejemplo, EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo inclusionAI/Ling-3.2-flash o su cuantización EXL3 3bpw-mcg-sw4 para funcionar.
- Los resultados de rendimiento se han medido únicamente en Apple M5 Ultra con Metal 4; no hay datos en GPU NVIDIA ni en otros aceleradores.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar VRAM ni tamaño de pesos.
- Idiomas soportados no disponibles; la cobertura lingüística depende del objetivo.
- La aceptación por slot decae del 89,4 % en el primer token al 46,3 % en el séptimo, lo que limita la ganancia en bloques completos.
- El checkpoint está en BF16; el uso con pesos cuantizados `q4_all` se ha validado, pero otras cuantizaciones no están documentadas.
- El rendimiento depende del régimen de muestreo: en T=1.0 la ganancia baja (prosa 47,7 tok/s frente a 67,8 en T=0.8).
- Licencia MIT, sin restricciones comerciales conocidas, pero el uso del modelo objetivo puede tener condiciones propias no detalladas aquí.
- No se documentan sesgos, tasas de alucinación ni límites de contexto específicos del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Cuantización EXL3 3bpw-mcg-sw4: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-3bpw-mcg-sw4
- Repositorio TensorFold (commit): https://github.com/BobClawblaw/TensorFold/commit/0587ea66b8f71930d3cb3b839ee2c063e0de5143
- Receta Apple Silicon: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Telemetría verificada: https://recipes.c21r.com/target/ling-32-flash-exl3-3bpw-mcg-sw4-m5/20261218-031544-quick/
- Tarjeta social: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2/resolve/main/social-card.png
