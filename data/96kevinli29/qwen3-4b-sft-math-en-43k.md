# 96kevinli29/Qwen3-4B-SFT-Math-en-43k

## Resumen

Qwen3-4B-Math-SFT-English-43k es un ajuste fino supervisado (SFT) de Qwen3-4B, el modelo denso de 4.400 millones de parametros de Alibaba Qwen, publicado por el investigador 96kevinli29 como parte de un estudio sobre razonamiento multilingue. El modelo se entrena sobre las versiones originales en ingles de 43.218 problemas matematicos del dataset OpenR1-Math-220k, con el objetivo de servir como control monolingue (solo ingles) frente a una variante entrenada con las mismas trazas traducidas a seis idiomas. La hipotesis que se evalua es si la mezcla de idiomas durante el post-entrenamiento degrada la precision de las respuestas.

El modelo conserva la arquitectura transformer causal densa de Qwen3-4B, con 4.411.424.256 parametros totales y pesos en safetensors (repo de 8,8 GB), y mantiene el modo de razonamiento con etiquetas think activado mediante la plantilla de chat de Qwen3. La relevancia practica es acotada: no es un modelo pensado para produccion, sino un artefacto experimental que permite aislar el efecto del idioma de las trazas de razonamiento sobre el rendimiento final. El autor recomienda explicitamente usar la variante multilingue (Qwen3-4B-Multilingual-Reasoning-SFT) si se busca un modelo sobre el que construir.

Los resultados publicados muestran que el SFT monolingue en ingles reduce la precision respecto al Qwen3-4B original (71,6% frente a 80,4% en ingles, 62,9% frente a 73,8% en chino), y que el modelo sigue razonando en ingles aunque se le planteen problemas en espanol, frances o arabe, con una tasa de entrega en el idioma solicitado del 0,0% en esos tres casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con modo de razonamiento via etiquetas think |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en entrenamiento; contexto nativo de Qwen3-4B (no especificado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bfloat16) |
| Idiomas soportados | en (entrenamiento y evaluacion solo en ingles; el modelo base Qwen3-4B es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer causal denso con atencion estandar y soporte nativo de modo de razonamiento (las trazas aparecen dentro de etiquetas think cuando la plantilla de chat se configura con thinking activado). El ajuste fino es de parametros completos (full-parameter), no LoRA, ejecutado con el trainer SFT de verl sobre FSDP en una A100-40GB del cluster MeluXina (LuxProvide), en precision bfloat16 y con clipping de gradiente de 1,0.

El objetivo de entrenamiento es entropia cruzada a nivel de token sobre la respuesta completa, incluyendo la traza de razonamiento. Se usa AdamW con learning rate 2e-5, decaimiento coseno hasta 0,1x, warmup ratio 0,01 y weight decay 0,1; el batch es de 16 trazas con contexto de hasta 32.768 tokens y se publica el checkpoint de la epoca 2. Los datos son las versiones originales en ingles de los mismos 43.218 problemas fuente que la variante multilingue, de modo que solo cambia el idioma de las trazas; el conjunto de datos base es open-r1/OpenR1-Math-220k. No se aplica RLHF ni DPO en esta fase.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con cadena de pensamiento visible (modo thinking de Qwen3).
- Resolucion de problemas de competicion (AIME, AMC) con presupuesto de generacion de hasta 24.576 tokens.
- Razonamiento en ingles de forma consistente: el 99,9% de las respuestas en ingles se entregan en el idioma solicitado.
- Capacidad multilingue heredada del modelo base, aunque el razonamiento se emite en ingles tambien ante problemas en espanol, frances o arabe (0,0% de respuestas en el idioma pedido en esos casos).
- Soporte de tool calling y function calling: no documentado en la model card; se heredaria, en su caso, del modelo base Qwen3-4B.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Carga con transformers 4.x y 5.x mediante AutoModelForCausalLM.

## Casos de uso

- Control experimental en investigacion sobre razonamiento multilingue: sirve para comparar, con el mismo volumen de datos, batch y checkpoint, el efecto de entrenar solo en ingles frente a entrenar con trazas en seis idiomas; es su proposito principal y el unico para el que el autor lo recomienda.
- Evaluacion de sesgo idiomatico en modelos de razonamiento: permite medir cuanto razonamiento en ingles se filtra cuando se plantean problemas en espanol, frances o arabe, usando el dataset Multilingual-Math-Reasoning-Eval.
- Reproduccion de resultados academicos: al estar asociado al paper arXiv:2609.37104 (AAAI 2027) y publicar el codigo en GitHub, facilita replicar la tabla de resultados con la misma configuracion de decodificacion (temperatura 0,7, 16 muestras, presupuesto de 24.576 tokens).
- Generacion de trazas de razonamiento matematico en ingles para destilacion o anotacion: el modelo produce cadenas de pensamiento largas y verificables en ingles sobre problemas de competicion, utiles como datos sinteticos para otros entrenamientos.
- Banco de pruebas de infraestructura de inferencia: con 4.400 millones de parametros y pesos safetensors de 8,8 GB, es un candidato comodo para validar pipelines con transformers, TGI o verl antes de escalar a modelos mayores.
- Analisis de degradacion por SFT: al compararse contra el Qwen3-4B original (80,4% en ingles) y contra la variante multilingue (71,7%), permite estudiar cuanto rendimiento se pierde por el ajuste supervisado y si el idioma de los datos es la causa.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 de AIME-2026 y 40 de AMC-2023) por idioma, extraidos de Multilingual-Math-Reasoning-Eval, con 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J@1) cuando es correcta, la traza visible esta en el idioma solicitado y termina.

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 71,6% | 99,9% | 2,9% | 71,6% | 92,9% | 80,4% | 71,7% |
| Chino | 62,9% | 100,0% | 10,6% | 62,9% | 84,3% | 73,8% | 57,3% |
| Espanol | 69,2% | 0,0% | 2,2% | 0,0% | 0,0% | 0,1% | 64,6% |
| Frances | 69,6% | 0,0% | 0,7% | 0,0% | 0,0% | 0,0% | 64,6% |
| Arabe | 68,8% | 0,0% | 2,6% | 0,0% | 0,0% | 0,0% | 53,6% |
| Ruso | 56,1% | 99,5% | 22,7% | 54,3% | 80,0% | 69,1% | 61,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,8 GB solo para pesos, mas cache KV; con contexto de 32.768 tokens la huella crece de forma notable, por lo que se recomienda al menos 24 GB para uso comodo con contextos largos.
- GPU recomendadas: A100-40GB (la usada en entrenamiento), H100, L40S o A10G para servicio; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 16 GB; no se publican pesos cuantizados en el repositorio, por lo que habria que generarlos.
- Opciones de despliegue: transformers (4.x y 5.x), text-generation-inference (tag text-generation-inference), endpoints compatibles; llama.cpp, Ollama y vLLM no estan documentados para este checkpoint, aunque al ser safetensors estandar de Qwen3 deberian poder convertirse.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el presupuesto de generacion de 24.576 tokens implica respuestas largas y costosas en tiempo de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 ingles | J@1 espanol | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-English-43k | 4,41B | 32.768 (entrenamiento) | 71,6% | 0,0% | Apache 2.0 | Hugging Face |
| Qwen3-4B (original) | 4,41B | no disponible | 80,4% | 0,1% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B | 32.768 (entrenamiento) | 71,7% | 64,6% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,41B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una sola semilla, datos solo en ingles y solo matematicas; no es un modelo generalista ni esta pensado para produccion.
- No corrige el idioma del razonamiento: ante problemas en espanol, frances o arabe la tasa de respuestas en el idioma solicitado es del 0,0%, por lo que un usuario hispanohablante no puede verificar la traza.
- El SFT degrada la precision respecto al modelo base: 71,6% frente a 80,4% en ingles y 62,9% frente a 73,8% en chino.
- Tasa de respuestas sin terminar elevada en ruso (22,7%) y apreciable en chino (10,6%), lo que indica problemas de terminacion con presupuestos largos.
- Riesgo de alucinacion en pasos intermedios de la cadena de pensamiento: el modelo genera trazas largas y no se documenta verificacion formal de las mismas.
- Sesgos conocidos: no documentados en la model card; al entrenar solo con problemas de competicion en ingles, el dominio y el registro estan muy acotados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda usar la variante multilingue en lugar de este checkpoint.
- El contexto maximo efectivo de inferencia no se especifica; el entrenamiento se limita a 32.768 tokens.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que anade trabajo si se quiere desplegar en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-en-43k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Dataset de entrenamiento multilingue: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-43k
- Dataset base: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Variante multilingue recomendada: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en ingles a 10K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Controles por idioma: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Framework de entrenamiento: https://github.com/volcengine/verl
