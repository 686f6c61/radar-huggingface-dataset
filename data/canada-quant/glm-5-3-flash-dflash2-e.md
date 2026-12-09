# canada-quant/GLM-5.3-Flash-DFlash2-E

## Resumen

GLM-5.3-Flash-DFlash2-E es un modelo borrador (draft model) de decodificación especulativa por difusión de bloques, entrenado por el usuario independiente canada-quant para acelerar la inferencia de GLM-5.3-Flash, el modelo de lenguaje de zai-org. No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo la latencia por token generado sin alterar la distribución de salida del modelo grande. Se entrenó específicamente contra la cuantización INT4 del propio autor (GLM-5.3-Flash-W4A16-MTP), lo que lo hace especialmente adecuado para despliegues con pesos de 4 bits.

Técnicamente es un DFlash2DraftModel con backbone de estilo Qwen3: 8 capas decoder con atención completa, dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas KV, con 9 tomas (taps) de estados ocultos del modelo objetivo en las capas [5, 9, 14, 19, 24, 28, 33, 38, 42]. Usa un tamaño de bloque de 8, lo que se traduce en K=7 tokens especulativos por paso, y un selector entrenado de rango 256 con top_k 16 más una convolución dinámica agrupada. El checkpoint en bf16 ocupa 6,2 GB y el repo declara 3.111.069.696 parámetros totales en safetensors.

Su relevancia es doble: por un lado, demuestra que un drafter de decodificación especulativa puede entrenarse de forma completamente reproducible con datos autogenerados y licencia Apache-2.0, sin depender de pesos o trazas de terceros; por otro, ofrece un perfil de aceptación que se reproduce con fidelidad entre hardware DGX Spark (SM121) y H200 (diferencia de +0,3 %), lo que facilita portar el mismo contrato de servicio entre entornos. El autor lo adoptó como drafter de referencia en su stack de 2× DGX Spark el 15 de septiembre de 2026, aunque fue superado por sus propias versiones -F y -G en fechas posteriores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 block-diffusion drafter (backbone estilo Qwen3, 8 capas decoder con atención completa) |
| Parámetros totales | 3.111.069.696 (safetensors); ~1,84B parámetros del drafter según model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones máximas |
| Tipos de cuantización | bf16 (checkpoint publicado); entrenado contra objetivo W4A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo es un drafter de difusión de bloques DFlash2 con un backbone de 8 capas decoder de atención completa (sin ventana deslizante), dimensión oculta 4096, dimensión intermedia 12288, 32 cabezas de atención y 8 cabezas KV con head_dim 128. Se alimenta de 9 taps de estados ocultos del modelo objetivo en capas intermedias y finales, y emplea un selector de rango 256 con top_k 16 junto con una convolución dinámica agrupada (kernel 2, grupo 16); tanto el selector como la convolución están entrenados y verificados contra el checkpoint publicado (3 tensores de selector y 32 de convolución). Incluye un mask embedding aprendible servido como `mask_embedding.pt` con mask_token_id 154856, y el checkpoint expone `embed_tokens` y `lm_head` sin atar para carga autónoma.

El entrenamiento partió de un warm-start sobre el drafter previo del autor (dflash2DF2, linaje L8T9, tercera ronda de refinamiento) y utilizó 350.260 muestras autogeneradas (`selfgen_v13`) durante 35.021 pasos con learning rate 1e-4. Los prompts provienen de conjuntos públicos de instrucciones (ultrachat_200k, OpenR1-Math-220k, OpenCodeReasoning/OpenCodeInstruct, evol-codealpaca-v1), pero todas las completaciones fueron regeneradas por el propio modelo objetivo con modo thinking activado; no se usaron salidas de modelos de terceros ni el drafter de referencia incoai como entrada de entrenamiento. El repo incluye `PROVENANCE.txt` con el registro literal del entrenamiento.

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens candidatos por paso (bloque de 8) que el modelo objetivo verifica, acelerando la generación sin cambiar la distribución final.
- Integración con vLLM mediante el método `dflash` y configuración `num_speculative_tokens: 7`.
- Compatibilidad con objetivos cuantizados W4A16 (entrenado contra GLM-5.3-Flash-W4A16-MTP) y con BF16 GLM-5.3-Flash.
- Perfil de aceptación por posición publicado: 0,744 · 0,545 · 0,405 · 0,306 · 0,237 · 0,185 · 0,147 para K=7 en concurrencia 16.
- Portabilidad entre hardware: aceptación reproducible entre SM121 (DGX Spark) y H200 con desviación de +0,3 %.
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependen del modelo objetivo GLM-5.3-Flash.
- Capacidades multilingües: no disponible (dependen del modelo objetivo).

## Casos de uso

- Aceleración de inferencia en producción con GLM-5.3-Flash: desplegar el drafter junto al modelo objetivo en vLLM para reducir la latencia por token en cargas interactivas, aprovechando la aceptación media de 3,57 tokens por paso en concurrencia 16.
- Servicio en clústeres de DGX Spark: el stack SM121 del autor incluye imagen vLLM precompilada y launcher de un comando, con el drafter montado en tiempo de ejecución para cambiar de versión sin recompilar.
- Despliegue en H200 con TP=4: el perfil de aceptación medido en H200 (3,568 en c16) permite planificar capacidad y throughput con datos reales del mismo contrato de servicio.
- Evaluación de técnicas de decodificación especulativa: sirve como referencia reproducible (Apache-2.0, datos y procedencia publicados) para comparar variantes de drafters sobre el mismo objetivo cuantizado.
- Sustitución directa de drafters en pipelines existentes: al mantener el mismo contrato (`num_speculative_tokens: 7`), se puede cambiar la ruta del modelo sin tocar la configuración de servicio.
- Investigación sobre destilación y generación de datos sintéticos: el registro de procedencia y el esquema de datos autogenerados permiten replicar el entrenamiento con otros objetivos o presupuestos de cómputo.
- Optimización de coste por token en inferencia de código y matemáticas: los prompts de entrenamiento incluyen OpenCodeReasoning y OpenR1-Math, por lo que la aceptación es especialmente relevante en cargas de generación de código y razonamiento.

## Benchmarks y rendimiento

Evaluación holdout en H200 con TP=4, 500 prompts no vistos, thinking ON, T=1,0 / top_p 0,95, max_tokens 1024, borradores greedy:

| Métrica (longitud de aceptación / tok/s) | K=7, c16 | K=4, c16 | K=7, c1 |
|---|---|---|---|
| dflash2E (este modelo) | 3,568 / 1277,5 | 3,067 / 1250,4 | 3,585 / 267,2 |
| Referencia incoai (mismo protocolo) | 3,602 | 3,123 | no disponible |

A/B en el mismo rig (2× DGX Spark SM121, TP=2, eager, K=7):

| Celda (aceptación / tok/s) | dflash2DF2 (mejor previo) | dflash2E (este) | Referencia incoai |
|---|---|---|---|
| smoke 20×c1×512 | 3,9464 / 29,35 | 4,0137 / 29,78 | 4,0698 / 31,17 |
| c16 500×16×1024 (primaria) | 3,5020 / 69,33 | 3,5788 / 70,87 | 3,6274 / 72,98 |
| c1 100×1×1024 | 3,5100 / 27,56 | 3,5970 / 28,12 | 3,5760 / 28,97 |

El autor reporta además una comparación posterior en 8× B300: -G 3,676 / -F 3,626 / este drafter 3,561 de aceptación media a K=7 frente a 3,632 de la referencia incoai.

## Requisitos de hardware

- VRAM estimada: el checkpoint bf16 ocupa 6,2 GB; en despliegue se suma a la memoria del modelo objetivo (GLM-5.3-Flash en W4A16 o BF16).
- GPU validadas: H200 con TP=4 (evaluación holdout) y 2× DGX Spark SM121 con TP=2 (A/B y servicio continuo); el autor reporta también mediciones en 8× B300 para las variantes -F y -G.
- GPU de consumo: no hay datos publicados de funcionamiento en RTX 4090 u otras GPU consumer; el tamaño del drafter lo haría viable en memoria, pero el modelo objetivo completo condiciona el despliegue.
- Opciones de despliegue: vLLM con método `dflash`; imagen precompilada `ghcr.io/canada-quant/vllm-glm53-flash-sm121:v2-w4a16-dflash2e` y launcher `launch_dflash2_tp2.sh` para SM121.
- Latencia y throughput: en H200 TP=4, c16, 1277,5 tok/s con K=7 y 1250,4 tok/s con K=4; en c1, 267,2 tok/s. En 2× DGX Spark TP=2, c16, 70,87 tok/s con K=7 y 28,12 tok/s en c1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aceptación K=7 (c16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DFlash2-E (este) | 3,11B (safetensors) | 1.048.576 | 3,5788 (Spark) / 3,568 (H200) | Apache-2.0 | Hugging Face, vLLM |
| canada-quant/GLM-5.3-Flash-DFlash2-F | no disponible | no disponible | 3,626 (8× B300) | Apache-2.0 (presumible, no confirmado) | Hugging Face |
| canada-quant/GLM-5.3-Flash-DFlash2-G | no disponible | no disponible | 3,676 (8× B300) | Apache-2.0 (presumible, no confirmado) | Hugging Face |
| incoai/GLM-5.3-Flash-DFlash2 | no disponible | no disponible | 3,6274 (Spark) / 3,602 (H200) | no disponible | Hugging Face |

Las variantes -F y -G son sustituciones directas del mismo autor con idéntico contrato de servicio; el modelo de incoai es la referencia externa usada en las comparaciones, con mayor aceptación pero licencia no verificada en la información disponible.

## Limitaciones y advertencias

- Modelo superado: el propio autor lo marca como reemplazado por -F (24-09-2026) y -G (25-09-2026); se mantiene como registro histórico de los números publicados.
- No es un modelo generativo autónomo: requiere GLM-5.3-Flash como objetivo y no puede usarse solo para texto, código o razonamiento.
- Rendimiento inferior a la referencia incoai en la celda primaria de throughput c16 (−2,9 % en tok/s) y en la celda smoke, aunque supera en aceptación c1.
- Entrenado contra una cuantización específica (W4A16-MTP); el comportamiento con otros objetivos o cuantizaciones no está documentado.
- Idiomas soportados no disponibles; la cobertura lingüística depende enteramente del modelo objetivo.
- Sesgos y alucinaciones: no evaluados para este drafter; al no alterar la distribución del objetivo, hereda los del modelo base, pero no hay análisis publicado.
- Sin datos de funcionamiento en GPU consumer ni de latencia en configuraciones distintas de las medidas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo objetivo GLM-5.3-Flash tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-E
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantización objetivo: https://huggingface.co/canada-quant/GLM-5.3-Flash-W4A16-MTP
- Versión sucesora -F: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-F
- Versión sucesora -G: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-G
- Drafter de referencia: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Repositorio de serving SM121: https://github.com/canada-quant/vllm-glm53-flash-sm121
- Launcher: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-E/blob/main/launch_dflash2_tp2.sh
- Paper de referencia: arXiv:2602.06036
