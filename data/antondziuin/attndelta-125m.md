# AntonDziuin/AttnDelta-125M

## Resumen

AttnDelta-125M es un modelo de lenguaje causal hibrido de 132,21 millones de parametros (93,58 M no pertenecientes a embeddings) desarrollado por AntonDziuin y publicado bajo licencia Apache-2.0. Combina una atencion lineal de tipo Complex Kimi Delta Attention (CKDA) con atencion global RNoPE Qwen con compuertas en una proporcion 3:1, junto con una topologia de residuales denominada Block Attention Residuals (N=8) y convoluciones Canon-C. El modelo se ha entrenado desde cero sobre 250,1 millones de tokens del subconjunto sample-10BT de HuggingFaceFW/fineweb-edu.

El objetivo del trabajo no es competir en capacidad bruta, sino servir como estudio empirico controlado sobre topologias de residuales y atencion hibrida en la escala de 125 M de parametros. El autor publica un estudio completo de 15 configuraciones sobre 3 semillas y 7 checkpoints en BF16 safetensors sin pickle, lo que permite reproducir y auditar cada variante. La relevancia actual reside en la evidencia de extrapolacion de contexto: el modelo mantiene una perplejidad estable hasta 16K tokens y resiste hasta 32K sin colapso, mientras que una linea base transformer con RoPE se degrada casi 10x en el mismo regimen.

Arquitectonicamente es un transformer hibrido con 12 capas (9 de CKDA y 3 de atencion global en las capas 3, 7 y 11), d_model de 768, 12 cabezas y head_dim de 64. El contexto de entrenamiento es de 2.048 tokens, aunque el diseno apunta explicitamente a la extrapolacion mas alla de esa ventana. Es un modelo solo para ingles, sin ajuste por instrucciones ni alineamiento RLHF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AttnDeltaModel hibrido: 3:1 Complex Kimi Delta Attention (CKDA) + atencion global RNoPE Qwen con compuertas, Block Attention Residuals (N=8), Canon-C |
| Parametros totales | 132.208.812 (93.575.340 no-embedding + 38.633.472 de tok_emb/lm_head atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; evaluado hasta 16K y sondeado a 32K |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, sin pickle, con embeddings atados deduplicados) |

## Arquitectura y entrenamiento

El modelo es un transformer causal hibrido de 12 capas y 768 dimensiones. Nueve de las capas emplean Complex Kimi Delta Attention, un mecanismo de atencion lineal con estado recurrente y convolucion corta ShortConv (k=4), mientras que las capas 3, 7 y 11 usan atencion global RNoPE Qwen con compuertas de salida. La topologia de residuales es Block Attention Residuals con N=8 bloques de profundidad, que permite una decodificacion de flujo unico en O(D). Antes de la FFN SwiGLU se aplica una convolucion Canon-C (k=4). El tokenizador es GPT-2 BPE via tiktoken con vocabulario ampliado a 50.304.

El entrenamiento se realizo desde cero sobre 250,1 millones de tokens de fineweb-edu (sample-10BT), durante 1.908 pasos con seq_len de 2.048. Se uso el optimizador PolarExpressNorMuon (muon_lr=0.018, adam_lr=6e-4, qk_clip_tau=100.0, sin disparos de clipping, weight decay coseno) con un schedule WSD de cooldown 1 - sqrt(prog). El estudio compara cuatro brazos hibridos con topologias de residuales distintas (block_attnres_kda, static4hc_kda, f3_kda_rnope, mhc_kda) y una linea base de atencion pura con RoPE (e0_baseline, 123,61 M), todos ellos parametrizados dentro del 0,10 % salvo la linea base, que omite las compuertas de baja dimension de KDA, las compuertas de salida Qwen y las convoluciones Canon-C.

## Capacidades

- Generacion de texto causal en ingles, sin ajuste por instrucciones.
- Modelado de lenguaje y estimacion de perplejidad, que es el uso principal documentado.
- Extrapolacion de contexto: mantiene perplejidad estable hasta 16K tokens y resiste hasta 32K sin colapso, muy por encima de los 2.048 tokens de entrenamiento.
- Decodificacion eficiente con estado recurrente gracias a las capas CKDA y a la topologia Block Attention Residuals de flujo unico en O(D).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- El repositorio incluye kernels Triton propios y una suite de evaluacion en el repositorio de GitHub del autor.

## Casos de uso

- Investigacion sobre atencion lineal e hibrida: el modelo sirve como punto de partida reproducible para estudiar CKDA, atencion RNoPE y topologias de residuales a escala de 125 M, con 15 configuraciones y 3 semillas ya evaluadas.
- Evaluacion de extrapolacion de contexto: util para experimentos que necesiten medir perplejidad a 4K, 8K, 16K y 32K con un modelo que no colapsa, comparandolo contra lineas base con RoPE.
- Base para fine-tuning en tareas de ingles: al ser un modelo pequeno (132 M) y con licencia Apache-2.0, se puede adaptar a clasificacion, resumen o generacion de dominio especifico con recursos modestos.
- Prototipado de decodificacion eficiente: las capas CKDA y la decodificacion O(D) permiten experimentar con inferencia de estado recurrente y comparar latencia frente a atencion cuadratica.
- Benchmarking de kernels Triton: el repositorio incluye kernels propios, por lo que es util para validar implementaciones de atencion lineal y convoluciones sobre GPU.
- Educacion y divulgacion: su tamano y su documentacion detallada lo hacen adecuado para explicar arquitecturas hibridas y residuales en cursos o articulos tecnicos.
- Generacion de texto de bajo coste en ingles: para tareas no criticas donde el coste computacional importa mas que la calidad puntera.

## Benchmarks y rendimiento

Perplejidad de validacion con ventana fija (131.072 tokens identicos, media ± desviacion sobre 3 semillas):

| Armazon | Parametros (M) | 1K PPL | 2K PPL | 4K PPL | 8K PPL | 16K PPL |
|---|---:|---:|---:|---:|---:|---:|
| AttnDelta-125M (block_attnres_kda) | 132,21 | 34,16 ± 0,18 | 32,95 ± 0,18 | 32,90 ± 0,16 | 34,99 ± 0,48 | 38,17 ± 1,15 |
| static4hc_kda | 132,17 | 34,55 ± 0,25 | 33,30 ± 0,25 | 33,28 ± 0,19 | 35,16 ± 0,06 | 38,20 ± 0,42 |
| f3_kda_rnope | 132,17 | 35,04 ± 0,33 | 33,83 ± 0,31 | 33,73 ± 0,21 | 36,02 ± 1,16 | 39,55 ± 2,28 |
| mhc_kda | 132,30 | 35,21 ± 0,32 | 33,98 ± 0,31 | 33,86 ± 0,23 | 36,39 ± 0,42 | 40,42 ± 1,19 |
| e0_baseline (RoPE Transformer) | 123,61 | 35,73 ± 0,10 | 34,53 ± 0,10 | 34,94 ± 0,05 | 39,59 ± 0,30 | 114,85 ± 33,71 |

Sonda adicional a 32K (una sola semilla, seed 44, 4 x 32.768 tokens): block_attnres_kda mantiene 39,600 PPL y static4hc_kda 39,262 PPL, mientras que e0_baseline colapsa a 385,069 PPL (casi 10x peor).

Significacion pareada de block_attnres_kda frente a las lineas base (n=3 semillas, t de Student pareada bilateral):

| Comparacion | 2K | 4K | 8K | 16K |
|---|---|---|---|---|
| vs. e0_baseline | -1,582 ± 0,167 (p=0,0037) | -2,036 ± 0,116 (p=0,0011) | -4,602 ± 0,775 (p=0,0093) | -76,681 ± 33,339 (p=0,0576) |
| vs. f3_kda_rnope | -0,879 ± 0,177 (p=0,0133) | -0,826 ± 0,062 (p=0,0019) | no disponible | -1,381 ± 2,165 (p=0,3842) |
| vs. mhc_kda | -1,025 ± 0,452 (p=0,0592) | -0,957 ± 0,363 (p=0,0448) | -1,402 ± 0,097 (p=0,0016) | -2,247 ± 0,214 (p=0,0030) |
| vs. static4hc_kda | -0,350 ± 0,164 (p=0,0664) | -0,378 ± 0,117 (p=0,0302) | no disponible | -0,028 ± 0,773 (p=0,9551) |

No se han publicado resultados en benchmarks estandar de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas publicadas son exclusivamente de perplejidad.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 265 MB solo para los pesos (132,2 M x 2 bytes); con cache de estado recurrente y activaciones, el consumo real es mayor pero sigue siendo muy bajo.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 de 12 GB o superior es mas que suficiente. En entornos profesionales, A100 o H100 no son necesarios y solo aportarian velocidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM. Tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo PyTorch con safetensors, se puede cargar con transformers o directamente con PyTorch. El autor publica kernels Triton en su repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AttnDelta-125M | 132,21 M | 2.048 en entrenamiento; 16K-32K evaluado | Hibrido CKDA + RNoPE, Block Attention Residuals | Apache-2.0 | Hugging Face + GitHub |
| e0_baseline (mismo estudio) | 123,61 M | 2.048 en entrenamiento; colapsa a 16K-32K | Transformer con RoPE | Apache-2.0 | Dentro del repo del autor |
| GPT-2 small | 124 M | 1.024 | Transformer con RoPE | MIT | Hugging Face |
| SmolLM-135M | 135 M | 2.048 | Transformer denso | Apache-2.0 | Hugging Face |

La comparacion con GPT-2 small y SmolLM-135M es de categoria y tamano, no de rendimiento en tareas: no se han publicado resultados de benchmarks estandar para AttnDelta-125M que permitan una comparacion directa. Frente a la linea base del propio estudio, AttnDelta-125M gana en perplejidad a 2K, 4K y 8K, y la diferencia se dispara a 16K y 32K.

## Limitaciones y advertencias

- Modelo entrenado solo con 250,1 millones de tokens, muy por debajo de lo habitual en modelos de su tamano; la calidad en tareas reales sera limitada.
- No esta ajustado por instrucciones ni alineado con RLHF/DPO: no sirve como asistente conversacional directo sin fine-tuning.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- El contexto de entrenamiento es de 2.048 tokens; aunque la extrapolacion a 16K y 32K es prometedora en perplejidad, no hay evidencia de calidad en tareas generativas a esas longitudes.
- Riesgo de alucinacion alto por el bajo volumen de entrenamiento y la ausencia de alineamiento.
- Sesgos conocidos: no documentados, pero al entrenar sobre fineweb-edu se heredan los sesgos del corpus web filtrado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no ha sido evaluado en produccion ni cuenta con garantias de calidad.
- Las metricas de significacion se basan en n=3 semillas, con potencia estadistica limitada; el propio autor advierte que el test de Wilcoxon tiene un p-valor minimo posible de 0,25 con esa muestra.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ni pesos cuantizados, lo que limita su despliegue en infraestructura estandar.
- El checkpoint principal y las variantes estan pensados como material de investigacion, no como modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AntonDziuin/AttnDelta-125M
- Repositorio GitHub (codigo, kernels Triton y suite de evaluacion): https://github.com/antondziuin/AttnDelta
- Log crudo de la sonda a 32K: https://github.com/antondziuin/AttnDelta/blob/main/results/bonus_32k_ppl.json
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
