# maurovidal/parametro-golfo-minigolfo-soap-full-wsd-cwd-s101

## Resumen

Parámetro Golfo — Minigolfo (`s101`) es un modelo de lenguaje causal basado en la arquitectura GPT-NeoX (`GPTNeoXForCausalLM`) con 97.638.912 parámetros, entrenado por el desarrollador `maurovidal` sobre el corpus Minigolfo de 499.968.000 tokens (equivalente a 2,929 × 10¹⁷ FLOPs según la estimación 6ND). Su propósito es servir como referencia reproducible de experimentos de optimización: combina Full Two-Sided SOAP para matrices 2D, Cautious Weight Decay, un calendario WSD con decaimiento `1 - sqrt(t)` y AdamW auxiliar para embeddings y parámetros 1D.

El modelo es relevante dentro de la comunidad open source hispanohablante porque está especializado en las cuatro lenguas peninsulares cooficiales (español, catalán, gallego y euskera) y publica resultados de bits por byte (BPB) por idioma en cinco checkpoints intermedios, lo que permite estudiar la dinámica de entrenamiento y la convergencia por lengua. La licencia Apache 2.0 facilita su reutilización comercial e investigación.

Los pesos se distribuyen en formato safetensors bajo la etiqueta `parametro-golfo`, y el pipeline declarado en Hugging Face es "no disponible". El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 30 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (`GPTNeoXForCausalLM`, transformer causal) |
| Parámetros totales | 97.638.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la implementación `GPTNeoXForCausalLM` sin modificaciones en `baseline/model.py`, con 97.638.912 parámetros. El entrenamiento se realizó sobre 499.968.000 tokens del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`, filas 0..499.999 en orden exacto) con semilla 101.

Las innovaciones se centran en la optimización. Las matrices 2D se entrenan con Full Two-Sided SOAP (`max_precond_dim=4096`, `precondition_frequency=10`, `split_qkv=true`, `betas_soap=(0.95, 0.95)`, `shampoo_beta=0.95`, `lr_2d=2e-3`, `wd_2d=0.1`) combinado con Cautious Weight Decay. El calendario WSD aplica un warmup del 2 %, una meseta estable hasta el 65 % del entrenamiento y un decaimiento `1 - sqrt(t)` hasta 0 en el 35 % final. Los embeddings y parámetros 1D usan AdamW auxiliar (`lr_emb=1.5e-3`, `wd=0.0`; `lr_1d=1e-3`, `betas=(0.8, 0.95)`). Además, se aplicó QK-Clip con `tau=100.0`, que no activó ningún clipping durante la corrida (`max_attn_cs_final=64.84`).

No consta información sobre composición detallada del dataset, preentrenamiento con RLHF o DPO, ni innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto causal autoregresiva en español, catalán, gallego y euskera.
- Modelado de lenguaje de escala reducida (menos de 100 millones de parámetros), orientado a experimentación y fine-tuning.
- Publicación de cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) para analizar convergencia y dinámica de entrenamiento.
- Evaluación multilingüe mediante BPB v1.2 con `prefix_token_id=1` desglosada por idioma.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación de optimizadores: el modelo está diseñado para comparar SOAP full two-sided, Cautious Weight Decay y calendarios WSD frente a configuraciones baseline, gracias a los cinco checkpoints intermedios y a métricas BPB publicadas por idioma.
- Estudio de convergencia multilingüe: los datos de BPB por idioma (por ejemplo, 0,9781 en español frente a 1,2604 en euskera en `ck_100`) permiten analizar desequilibrios de aprendizaje entre lenguas cooficiales y ajustar presupuestos de datos.
- Base para fine-tuning en lenguas minorizadas: al cubrir catalán, gallego y euskera con licencia Apache 2.0, es adecuado como punto de partida para tareas de generación o clasificación en esos idiomas.
- Reproducción de experimentos: el vínculo con el PR #83 de `cervanteslabs/parametro-golfo` (commit `7738f45d169c481bbe553a44ad318fb6f014e076`) y los datos de entrenamiento permiten replicar exactamente la corrida con un presupuesto de cómputo reducido.
- Docencia y prototipado en hardware modesto: con menos de 100 millones de parámetros y un entrenamiento completo de 3,51 horas en una NVIDIA L4, es viable ejecutar experimentos completos en entornos educativos o de validación rápida.
- Evaluación de técnicas de regularización: el registro de QK-Clip sin activaciones (`max_attn_cs_final=64.84`) sirve para estudiar estabilidad de atención en modelos pequeños.

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones BPB v1.2 (`prefix_token_id=1`) por checkpoint e idioma:

| Corte | Tokens | ES | CA | GL | EU | Ponderado |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `ck_010` | 50 M | 1,3340 | 1,5124 | 1,5821 | 1,7502 | 1,5025 |
| `ck_025` | 125 M | 1,1603 | 1,3137 | 1,3777 | 1,5265 | 1,3077 |
| `ck_050` | 250 M | 1,0881 | 1,2199 | 1,2807 | 1,4167 | 1,2187 |
| `ck_075` | 375 M | 1,0180 | 1,1406 | 1,2013 | 1,3241 | 1,1404 |
| `ck_100` | 500 M | 0,9781 | 1,0915 | 1,1508 | 1,2604 | 1,0918 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El entrenamiento completo se ejecutó en 1 × NVIDIA L4 durante 3,51 horas, con 39.603 tokens/s y 13,86 GB de VRAM.
- Con 97,6 millones de parámetros, la inferencia en precisión completa (fp32) ocupa aproximadamente 0,4 GB de memoria para los pesos; en fp16/bf16, unos 0,2 GB. No se publican cifras oficiales de cuantización.
- Cabe en GPUs de consumo ampliamente: cualquier RTX con 4 GB o más es suficiente para inferencia; modelos como RTX 3060, RTX 4060, RTX 4090 o incluso CPU si se cuantiza a 8 bits o menos.
- No se documentan opciones de despliegue ni throughput de inferencia. Al ser GPT-NeoX, es compatible en principio con frameworks estándar de transformers, aunque no consta soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia estimada: no disponible.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la información disponible. Por arquitectura y tamaño (menos de 100 millones de parámetros, transformer causal), la categoría natural sería la de modelos pequeños GPT-NeoX o GPT-2 entrenados en lenguas ibéricas, pero no hay datos de benchmarks ni especificaciones de alternativas en el material facilitado.

## Limitaciones y advertencias

- El modelo tiene menos de 100 millones de parámetros y fue entrenado con 500 millones de tokens: su calidad de generación será limitada en comparación con modelos de mayor escala y puede producir alucinaciones o texto incoherente en usos abiertos.
- El BPB es notablemente peor en euskera (1,2604) que en español (0,9781) en `ck_100`, lo que sugiere un rendimiento desequilibrado entre las cuatro lenguas declaradas.
- No se documenta la longitud de contexto soportada, por lo que no se recomienda su uso en tareas con ventanas largas sin verificación previa.
- No consta información sobre sesgos, filtrado de datos ni moderación de contenido.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio tiene escaso respaldo de la comunidad (0 descargas, 0 likes), por lo que no hay garantías de soporte.
- Es un checkpoint derivado de experimentos de optimización, no un modelo ajustado para instrucciones ni diálogo: no se le conocen capacidades de tool calling ni de seguimiento de instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/maurovidal/parametro-golfo-minigolfo-soap-full-wsd-cwd-s101
- Pull request con el código de entrenamiento: https://github.com/cervanteslabs/parametro-golfo/pull/83
- Dataset de entrenamiento: referencia `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
