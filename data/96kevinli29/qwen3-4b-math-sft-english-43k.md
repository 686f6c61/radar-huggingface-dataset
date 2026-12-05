# 96kevinli29/Qwen3-4B-Math-SFT-English-43k

## Resumen

Qwen3-4B-Math-SFT-English-43k es un ajuste fino supervisado (SFT) de Qwen3-4B, el modelo denso de 4.000 millones de parametros de la familia Qwen3 de Alibaba. Lo desarrolla el investigador 96kevinli29 como parte del trabajo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104), y su proposito no es ser un modelo de produccion, sino servir como **control experimental** en ingles para aislar el efecto del idioma en el ajuste fino sobre razonamiento matematico.

El modelo se entrena con 43.218 trazas de razonamiento en ingles extraidas de OpenR1-Math-220k, con los mismos hiperparametros, volumen de datos y checkpoint que su gemelo multilingue (Qwen3-4B-Multilingual-Reasoning-SFT). La diferencia entre ambos es unicamente el idioma de las trazas, lo que permite atribuir cambios de rendimiento a la mezcla de idiomas y no a otros factores.

Su relevancia es metodologica: demuestra que el SFT multilingue degrada la precision de respuesta frente al modelo base (71,7% frente a 80,4% en ingles), y que el ajuste solo en ingles reproduce casi exactamente esa degradacion (71,6%). Es decir, el problema no es la mezcla de idiomas, sino el propio proceso de SFT sobre este dataset. No esta pensado para desplegarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen3), denso |
| Parametros totales | 4.411.424.256 (4,41 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en entrenamiento; contexto nativo de Qwen3-4B (no confirmado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors en bfloat16; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (entrenado solo en ingles; conserva capacidades multilingues residuales del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso con atencion causal estandar y modo de razonamiento explicito (thinking) activable mediante plantilla de chat. El ajuste es de parametros completos (full-parameter), no LoRA: se entrena toda la red con el trainer SFT de verl sobre FSDP, en precision bfloat16, con AdamW (lr 2e-5 con decaimiento coseno hasta 0,1x, warmup ratio 0,01, weight decay 0,1), batch de 16 trazas y contexto de hasta 32.768 tokens, durante 2 epocas, con gradient clipping de 1,0. El hardware empleado fue una A100-40GB en el cluster MeluXina (LuxProvide).

La funcion de perdida es entropia cruzada a nivel de token sobre la respuesta completa, incluyendo la traza de razonamiento. El dataset son las versiones en ingles de los mismos 43.218 problemas de OpenR1-Math-220k usados en el modelo multilingue, de modo que el unico factor que cambia entre ambos checkpoints es el idioma de las trazas. No hay RLHF ni DPO: es SFT puro. El modelo conserva la plantilla de chat de Qwen3 con thinking activado y las etiquetas think para delimitar el razonamiento.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso (chain-of-thought) en ingles.
- Modo thinking de Qwen3: el razonamiento se emite dentro de las etiquetas think antes de la respuesta final.
- Resolucion de problemas de competicion (AIME, AMC) con presupuesto de hasta 24.576 tokens de generacion.
- Generacion con muestreo multiple (evaluado con 16 muestras por problema a temperatura 0,7).
- Conversacion multi-turno mediante plantilla de chat estandar de Qwen3.
- Capacidades residuales del modelo base (codigo, conocimiento general, multilingueismo) no verificadas especificamente en este checkpoint.
- Soporte de tool calling y function calling: heredado del base Qwen3, no validado en este ajuste.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion disponible.

## Casos de uso

- **Control experimental en investigacion sobre multilingueismo**: replicar el diseno del paper para medir cuanto de la degradacion del SFT multilingue se debe al idioma frente a otros factores, usando este checkpoint como referencia en ingles.
- **Ablacion de datasets de razonamiento**: comparar el efecto de entrenar con trazas en un solo idioma frente a mezclas, manteniendo constantes volumen, batch y epocas.
- **Evaluacion de transferencia de idioma**: medir si un modelo afinado solo en ingles conserva la capacidad de resolver problemas planteados en espanol, frances o arabe (segun el paper, la precision cae a 0,0% en la metrica J@1 por no responder en el idioma solicitado).
- **Banco de pruebas de robustez de razonamiento matematico**: usar sus trazas como baseline para estudiar tasas de finalizacion (2,9% sin terminar en ingles, 22,7% en ruso) y comportamiento de parada.
- **Generacion de datos sinteticos de matematicas en ingles**: producir soluciones paso a paso para aumentar datasets de entrenamiento, aceptando la perdida de precision frente al base (71,6% frente a 80,4%).
- **Reproducibilidad de resultados academicos**: verificar los numeros del paper con el mismo checkpoint, semilla y configuracion de evaluacion publicados.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 AIME-2026 y 40 AMC-2023) por idioma, del dataset Multilingual-Math-Reasoning-Eval, con 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. J@1 mide respuesta correcta, en el idioma solicitado y terminada; J@16 aplica el mismo criterio con 16 muestras.

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B base | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 71,6% | 99,9% | 2,9% | 71,6% | 92,9% | 80,4% | 71,7% |
| Chino | 62,9% | 100,0% | 10,6% | 62,9% | 84,3% | 73,8% | 57,3% |
| Espanol | 69,2% | 0,0% | 2,2% | 0,0% | 0,0% | 0,1% | 64,6% |
| Frances | 69,6% | 0,0% | 0,7% | 0,0% | 0,0% | 0,0% | 64,6% |
| Arabe | 68,8% | 0,0% | 2,6% | 0,0% | 0,0% | 0,0% | 53,6% |
| Ruso | 56,1% | 99,5% | 22,7% | 54,3% | 80,0% | 69,1% | 61,2% |

Lectura clave: en espanol, frances y arabe el modelo acierta la respuesta (69,2%, 69,6% y 68,8%) pero nunca responde en el idioma pedido, por lo que la metrica J@1 cae a 0,0%. El SFT en ingles reproduce casi exactamente la degradacion del SFT multilingue en ingles (71,6% frente a 71,7%), lo que descarta la mezcla de idiomas como causa principal.

## Requisitos de hardware

- **VRAM en bfloat16**: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para inferencia con contexto moderado y 24 GB o mas para contextos largos (hasta 32.768 tokens).
- **VRAM en cuantizacion de 8 bits**: alrededor de 5 GB de pesos; no se publican GGUF oficiales, pero puede cuantizarse de forma comunitaria con llama.cpp o bitsandbytes.
- **GPU recomendadas**: A100-40GB u H100 para entrenamiento o inferencia con contexto completo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto largo; RTX 4080/4070 Ti (16 GB) viables con cuantizacion.
- **Cabe en GPU de consumo**: si, en RTX 4090, 3090, 4080 y tarjetas de 12 GB o mas con cuantizacion.
- **Despliegue**: transformers 4.x y 5.x (confirmado por el autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan verificados en la model card.
- **Latencia y throughput**: no disponibles. El autor usa 24.576 tokens de generacion por muestra, lo que implica latencias altas en modo thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 ingles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-English-43k (este) | 4,41 mil M | 32.768 (entrenamiento) | 71,6% | Apache 2.0 | Hugging Face, 280 descargas |
| Qwen3-4B (base) | 4,41 mil M | no confirmado en la info | 80,4% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41 mil M | 32.768 (entrenamiento) | 71,7% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,41 mil M | 32.768 (entrenamiento) | no disponible | Apache 2.0 | Hugging Face |

Frente al base, este checkpoint pierde 8,8 puntos de precision en ingles. Frente al multilingue, la diferencia es de 0,1 puntos, dentro del ruido experimental. Ninguno de los tres supera al base en la metrica reportada.

## Limitaciones y advertencias

- **Checkpoint de control, no de produccion**: una sola semilla, datos solo en ingles y solo matematicas. El propio autor recomienda usar Qwen3-4B-Multilingual-Reasoning-SFT o el base para construir encima.
- **No corrige el idioma del razonamiento**: en espanol, frances y arabe genera la respuesta en ingles, lo que invalida cualquier uso que exija salida en el idioma del usuario.
- **Degradacion respecto al base**: pierde 8,8 puntos de J@1 en ingles; no debe asumirse que el ajuste mejora el rendimiento.
- **Alucinacion**: riesgo estandar de los modelos generativos en razonamiento matematico; no se reportan tasas especificas de alucinacion.
- **Contexto**: ventana de entrenamiento de 32.768 tokens; problemas que requieran mas contexto o generaciones mas largas pueden truncarse.
- **Idiomas**: aunque el base es multilingue, este ajuste solo se valido en ingles; el rendimiento en otros idiomas no esta medido salvo en la tabla de evaluacion.
- **Licencia**: Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B conviene revisar las condiciones del modelo base.
- **Sesgos**: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Dataset de entrenamiento multilingue: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-43k
- Dataset fuente: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en ingles a 10K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Controles por idioma a 10K: chino (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k), espanol (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k), frances (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k), arabe (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k), ruso (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k)
- Framework de entrenamiento: https://github.com/volcengine/verl
