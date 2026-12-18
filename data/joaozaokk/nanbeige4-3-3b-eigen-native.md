# JoaoZaokk/Nanbeige4.3-3B-Eigen-Native

## Resumen

Nanbeige4.3-3B-Eigen-Native es un adaptador de destilación nativa (Eigen Native Transfer) desarrollado por el usuario JoaoZaokk sobre el modelo base Nanbeige/Nanbeige4.3-3B. Su objetivo es internalizar en los pesos del modelo base los puntos de cierre de razonamiento de un profesor auxiliar denominado Cassandra, de modo que el modelo pueda cerrar correctamente sus cadenas de razonamiento sin necesidad de mecanismos externos de guiado en tiempo de inferencia.

Según la model card del autor, el proceso consistió en una pasada de destilación sobre GPU NVIDIA A100-SXM4-40GB durante 307,7 segundos, con 62 pasos de optimizador y 365.520 tokens de entrenamiento. El autor reporta mejoras de +13,05 puntos porcentuales en precisión SOLO a 3 semillas (50,6% → 63,6%), +27,50 pp de retención en GSM8K-80 (51,2% → 78,8%) y una reducción del 27,8% en tokens de pensamiento (932,9 → 673,5).

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado para inglés y chino. Es relevante como ejemplo de técnica de destilación de comportamiento de razonamiento sobre un modelo de 3B parámetros, aunque el propio autor advierte que los pesos fusionados completos aún no están subidos (`hf_model_ready: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B) con adaptación por transferencia nativa de pesos |
| Parametros totales | 4.169,8 M (según model card) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos BF16 fusionados pendientes de subida (`hf_model_ready: false`); adaptadores LoRA auxiliares en `.pt`; cabeza Cassandra en `cassandra_head.pt` |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige/Nanbeige4.3-3B (4.169,8 M de parámetros, con `close_tok_id = 166104`) y aplica una técnica denominada Eigen Native Transfer (Cassandra-to-Weights). El profesor Cassandra es una cabeza MLP de 2 capas en FP32 (`net.0`, `net.1`, `net.4`, 6,35 MB) que toma activaciones ocultas de las capas 10 y 16 (`l50_idx = 10`, `l75_idx = 16`, `in_dim = 6144`) y predice el cierre de razonamiento, con un AUROC de validación cruzada de 0,9986 sobre 3.360 muestras.

El entrenamiento de transferencia nativa (`arm2_native_distill_gen1`) se ejecutó durante 2 épocas, 62 pasos de optimizador, acumulación de gradiente 8, learning rate 6e-6 y 365.520 tokens, con pesos de pérdida `focal_close_weight = 12.0`, `lambda_c2h = 0.60`, `lambda_unlik = 0.15` y `kl_beta = 0.06`. La convergencia reportada incluye `mean_ce = 0.5216`, `close_nll` de 0,2271 a 0,0006, `mean_c2h = 4.7175`, `mean_unlik = 3.4863` y `mean_kl_k3 = 0.1207`. La cosecha on-policy (`gen1_harvest`, 3.765,2 s) generó 240 prompts de entrenamiento con 146 positivos limpios SOLO, 44 desbloqueados por Cassandra, 13 desbloqueados persistentes, 64 negativos de balbuceo y 38 positivos de replay GSM8K.

Se incluyen además dos adaptadores LoRA auxiliares de investigación: `nanbeige43_44L_multidomain_grpo.pt` (r=16, α=32, 616 tensores BF16) y `nanbeige43_flashnext_opd_lora.pt` (308 tensores BF16).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think) y cierre natural de cadenas de razonamiento.
- Resolución de problemas matemáticos (evaluado en MATH-500 y GSM8K).
- Generación de código (evaluado en HumanEval).
- Capacidad de razonamiento multi-ronda persistente (hasta 3 rondas, con 89,2% de acierto en el conjunto evaluado).
- Integración con el ecosistema transformers y endpoints compatibles.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio.

## Casos de uso

- Generación de código asistida: el modelo reporta 132/180 en HumanEval en modo SOLO y 157/180 con Cassandra activado, lo que lo hace utilizable para autocompletado y generación de funciones en entornos de desarrollo con supervisión humana.
- Resolución de problemas matemáticos de nivel escolar y competitivo: los resultados en MATH-500 (97/180 SOLO, 103/180 con Cassandra) y GSM8K-80 (78,8% de retención) lo sitúan como candidato para tutores automáticos de matemáticas en inglés y chino.
- Investigación en destilación de razonamiento: el repositorio incluye la cabeza Cassandra, manifiestos y reportes completos, lo que permite reproducir y extender la técnica de transferencia nativa de cierres de razonamiento.
- Evaluación de técnicas de reducción de tokens de pensamiento: la reducción del 27,8% en tokens de pensamiento (932,9 → 673,5) es útil para estudiar eficiencia en cadenas de razonamiento largas.
- Prototipado de agentes de razonamiento multi-ronda: el modo persistente de 3 rondas alcanza 107/120 (89,2%) en el conjunto evaluado, adecuado para tareas que requieren refinamiento iterativo.
- Base para fine-tuning adicional: al ser un adaptador sobre un modelo de 3B con licencia Apache 2.0, sirve como punto de partida para ajustes específicos de dominio en inglés o chino.

## Benchmarks y rendimiento

Los datos provienen de `reports/native_distill_nanbeige43_3b_native.json`, con split ciego `HumanEval-60 + MATH-500-60` × Greedy + 3 semillas [42, 137, 2026] (N=360 por brazo) y retención GSM8K-80, ejecutado en NVIDIA A100-SXM4-40GB.

| Brazo | Cassandra en inferencia | Greedy (N=120) | 3 semillas (N=360) [IC 95% Wilson] | HE (180) | MATH (180) | Tokens de pensamiento medios | Cierre natural | GSM8K-80 |
|---|---|---:|---|---:|---:|---:|---:|---:|
| `0_Base_SOLO` | OFF | 63/120 (52,5%) | 182/360 (50,6%, [45,4%, 55,7%]) | 102/180 | 80/180 | 932,9 | 68,3% | 41/80 (51,2%) |
| `0B_Base_With_Cassandra` | ON (adaptive) | 83/120 (69,2%) | 256/360 (71,1%, [66,2%, 75,5%]) | 162/180 | 94/180 | 785,1 | 58,9% | — |
| `2_NativeDistill_Gen1_SOLO` | OFF | 78/120 (65,0%) | 229/360 (63,6%, [58,5%, 68,4%]) | 132/180 | 97/180 | 673,5 | 80,0% | 63/80 (78,8%) |
| `2B_NativeDistill_Gen1_Cass` | ON (adaptive) | 90/120 (75,0%) | 260/360 (72,2%, [67,4%, 76,6%]) | 157/180 | 103/180 | 581,6 | 75,3% | — |

Modo persistente de 3 rondas (`2C_NativeDistill_Gen1_Pers3`, N=120): 107/120 (89,2%, [82,3%, 93,6%]), HumanEval 58/60 (96,7%), MATH-500 49/60 (81,7%), curva de rondas [90, 101, 107], 169 rollouts totales, 9,21 s/tarea.

Adaptadores auxiliares (resultados honestos reportados por el autor):

| Archivo | Método | Resultado medido | Caveat |
|---|---|---|---|
| `cassandra_head.pt` | Cabeza de cierre Gen1 (L10 + L16, 6144-d) | cv_auroc 0,9986; eleva Base SOLO 50,6% → 71,1% y Gen1 SOLO 63,6% → 72,2% | Requiere hooks en capas 10 y 16 |
| `nanbeige43_44L_multidomain_grpo.pt` | LoRA multi-dominio (r=16, α=32) | GPQA+AIME (N=26): 22/26 (84,6%) | Regresó frente al base sin tope (25/26, 96,2%) |
| `nanbeige43_flashnext_opd_lora.pt` | LoRA OPD FlashNext | Val NLL 1,116 → 0,607 | En eval hard 2048: 3/18 → 2/18 (regresó) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.169,8 M de parámetros, en BF16 requeriría aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB (estimación orientativa, no confirmada en la información).
- GPU utilizada en entrenamiento: NVIDIA A100-SXM4-40GB (307,7 s para la pasada de destilación).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación; no se especifican recomendaciones para inferencia.
- Encaje en GPU de consumo: no confirmado, aunque por tamaño (3B) es plausible en tarjetas con 8 GB o más en cuantización.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7,58 s/tarea en `0_Base_SOLO`, 6,07 s/tarea en `2B_NativeDistill_Gen1_Cass` y 9,21 s/tarea en modo persistente de 3 rondas (medidos en A100-40GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Eigen-Native | 4.169,8 M | No disponible | 63,6% en HE+MATH (SOLO, N=360); 78,8% GSM8K-80 | Apache 2.0 | Pesos fusionados pendientes (`hf_model_ready: false`) |
| Nanbeige/Nanbeige4.3-3B (base) | 4.169,8 M | No disponible | 50,6% en HE+MATH (SOLO, N=360); 51,2% GSM8K-80 | No disponible en la información | Disponible en Hugging Face |
| Alternativas de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye comparativas con otros modelos de 3B parámetros fuera de la familia Nanbeige.

## Limitaciones y advertencias

- Los pesos fusionados completos en BF16 no están subidos en el momento de la información (`hf_model_ready: false`); solo están disponibles la cabeza Cassandra, el manifiesto, el reporte de benchmarks y dos adaptadores LoRA auxiliares.
- Los adaptadores auxiliares muestran regresiones documentadas por el autor: el LoRA multi-dominio GRPO bajó de 25/26 a 22/26 en GPQA+AIME, y el LoRA FlashNext OPD bajó de 3/18 a 2/18 en evaluación hard.
- La cabeza Cassandra requiere hooks en las capas 10 y 16 del modelo para funcionar; sin ellos, el modelo opera en modo SOLO con menor rendimiento.
- Riesgo de alucinación: no se documenta evaluación específica de alucinación; el autor reporta 64 negativos de balbuceo en la cosecha de entrenamiento.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- Longitud de contexto no disponible; puede afectar a tareas que requieran ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la información, lo que indica ausencia de validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3-3B debe verificarse por separado.
- Los benchmarks reportados son de autor, con N=360 por brazo y 3 semillas; no hay replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/Nanbeige4.3-3B-Eigen-Native
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Reporte de benchmarks: `reports/native_distill_nanbeige43_3b_native.json` (incluido en el repositorio)
- Reporte Stage 6: `reports/stage6_salad_official_uncapped.md` (incluido en el repositorio)
- No se han encontrado papers, blogs, repositorios externos ni demos adicionales en la información disponible.
