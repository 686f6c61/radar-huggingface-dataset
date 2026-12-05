# 96kevinli29/Qwen3-4B-SFT-Math-en-43k

## Resumen

Qwen3-4B-Math-SFT-English-43k es un ajuste fino supervisado (SFT) de Qwen3-4B, desarrollado por 96kevinli29 (Hongyang Li y colaboradores) como checkpoint de control para el articulo "What Does Post-Training Change in Multilingual Reasoning?". El modelo parte de los pesos de Qwen3-4B y se entrena con ajuste completo de parametros sobre las versiones originales en ingles de los mismos 43.218 problemas matematicos que su contraparte multilingue, de modo que la unica variable que cambia entre ambos es el idioma de las trazas de razonamiento.

Su proposito no es ser un modelo de produccion, sino aislar el efecto del idioma en el entrenamiento: si el SFT en seis idiomas degrada la precision, este control en ingles permite comprobar si la mezcla linguistica es la causa. Los resultados muestran que el modelo en ingles alcanza un 71,6% de respuestas correctas frente al 71,7% del modelo multilingue y el 80,4% del Qwen3-4B original, lo que sugiere que la perdida de rendimiento no se explica solo por el idioma de los datos.

Es relevante para investigadores que estudian razonamiento multilingue y post-entrenamiento, no tanto para despliegues practicos: el autor recomienda explicitamente usar Qwen3-4B-Multilingual-Reasoning-SFT si se busca un modelo sobre el que construir. La arquitectura subyacente es la de Qwen3-4B, un transformer causal denso de 4.411 millones de parametros con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32.768 tokens en entrenamiento; ventana nativa de Qwen3-4B |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, compatibles con cuantizacion estandar) |
| Idiomas soportados | en (entrenamiento); razona en ingles incluso ante problemas en espanol, frances o arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B: un transformer causal denso con atencion por grupos de consultas (GQA) y modo de razonamiento explicito mediante etiquetas think en la plantilla de chat. Sobre esa base se aplica un ajuste fino supervisado de parametros completos con el entrenador SFT de verl, usando FSDP y precision bfloat16 sobre una A100-40GB en MeluXina (LuxProvide).

El objetivo es entropia cruzada a nivel de token sobre la respuesta completa, incluyendo el razonamiento. Se usa AdamW con tasa de aprendizaje 2e-5 y decaimiento coseno hasta 0,1x, warmup del 1%, weight decay 0,1 y recorte de gradiente 1,0. El lote es de 16 trazas con contexto de hasta 32.768 tokens, y se publica el epoch 2 (el mismo que el modelo multilingue). Los datos provienen de open-r1/OpenR1-Math-220k, restringidos a las 43.218 trazas en ingles correspondientes a los mismos problemas fuente que la version multilingue, garantizando un control apareado en volumen de datos, tamano de lote y checkpoint. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento matematico con cadena de pensamiento explicita (etiquetas think).
- Resolucion de problemas de competicion (AIME, AMC) con presupuesto de generacion de hasta 24.576 tokens.
- Razonamiento en ingles de forma consistente (99,9% de trazas en ingles en problemas en ingles; 100% en chino y ruso).
- No entrega razonamiento en el idioma solicitado para espanol, frances ni arabe: produce la respuesta en ingles (0,0% "in language" en esos idiomas).
- Soporte de plantilla de chat conversacional de Qwen3 con thinking activado.
- Capacidades multilingues de comprension parcial: responde correctamente a problemas en espanol (69,2%), frances (69,6%) y arabe (68,8%), pero sin adaptar el idioma de la traza.
- No se documentan tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion de control en estudios de razonamiento multilingue: sirve como referencia pareada frente al modelo de seis idiomas para aislar el efecto del idioma de entrenamiento en la precision final.
- Reproduccion de experimentos de post-entrenamiento: el checkpoint corresponde al epoch 2 con hiperparametros documentados, lo que permite replicar la curva de entrenamiento en SFT con verl y FSDP.
- Evaluacion de fidelidad linguistica: util para medir la tasa de "in language" y detectar que el modelo no cambia de idioma aunque se le pida, un fenomeno relevante en sistemas multilingues.
- Generacion de trazas de razonamiento matematico en ingles para destilacion o aumento de datos: el modelo produce cadenas de pensamiento largas y terminadas en el 97,1% de los casos en ingles.
- Benchmarking de modelos de 4B en matematicas de competicion: con 71,6% de respuestas correctas en 70 problemas AIME-2026 y AMC-2023, sirve como linea base para comparar variantes de SFT.
- Analisis de degradacion por SFT: comparar sus 71,6% frente al 80,4% del Qwen3-4B original permite cuantificar cuanto pierde el modelo base tras el ajuste supervisado.
- Estudio de terminacion y presupuesto de tokens: con un 2,9% de respuestas no terminadas en ingles y 22,7% en ruso, es util para analizar el efecto del idioma en la capacidad de cerrar la generacion dentro de un presupuesto fijo.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras cada uno, temperatura 0,7 y presupuesto de 24.576 tokens. J@1 mide la entrega correcta (correcto, en idioma y terminado); J@16 es la metrica pass@16 equivalente.

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 71,6% | 99,9% | 2,9% | 71,6% | 92,9% | 80,4% | 71,7% |
| Chino | 62,9% | 100,0% | 10,6% | 62,9% | 84,3% | 73,8% | 57,3% |
| Espanol | 69,2% | 0,0% | 2,2% | 0,0% | 0,0% | 0,1% | 64,6% |
| Frances | 69,6% | 0,0% | 0,7% | 0,0% | 0,0% | 0,0% | 64,6% |
| Arabe | 68,8% | 0,0% | 2,6% | 0,0% | 0,0% | 0,0% | 53,6% |
| Ruso | 56,1% | 99,5% | 22,7% | 54,3% | 80,0% | 69,1% | 61,2% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,8 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica conviene reservar 12-16 GB.
- En cuantizacion de 8 bits cabe en GPUs de 12 GB; en 4 bits, en GPUs de 8 GB (estimacion estandar para un modelo de 4,4B, no publicada por el autor).
- GPU recomendadas: A100-40GB para entrenamiento (hardware documentado); para inferencia, RTX 4090, RTX 3090, A10G, L4 o A100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) sin problema y en RTX 3060 de 12 GB con cuantizacion.
- Opciones de despliegue: transformers 4.x y 5.x (documentado), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp u Ollama mediante conversion a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. El presupuesto de generacion recomendado es de 24.576 tokens nuevos, lo que implica generaciones largas y coste elevado por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 (ingles) | J@1 (espanol) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-English-43k | 4,4B | 32.768 | 71,6% | 0,0% | Apache 2.0 | Hugging Face |
| Qwen3-4B (original) | 4,4B | 32.768 | 80,4% | 0,1% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B | 32.768 | 71,7% | 64,6% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,4B | 32.768 | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se aportan resultados frente a otros modelos de 4B en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, datos solo en ingles y exclusivamente matematicas; no es un modelo generalista.
- No corrige el idioma del razonamiento: en espanol, frances y arabe entrega 0,0% de trazas en el idioma solicitado, igual que el modelo original.
- Degrada el rendimiento respecto al Qwen3-4B original: 71,6% frente a 80,4% en J@1 en ingles, una perdida de casi 9 puntos.
- Alto porcentaje de respuestas no terminadas en ruso (22,7%) y chino (10,6%), lo que puede provocar generaciones truncadas en produccion.
- Riesgo de alucinacion en razonamiento matematico no cuantificado en la model card; el modelo puede producir cadenas de pensamiento plausibles con resultados incorrectos.
- Sesgos no documentados: no se aporta analisis de sesgos en la informacion disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor recomienda no usarlo como base de producto.
- Requiere el modo thinking activado para reproducir los resultados; desactivarlo altera el comportamiento evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-en-43k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-43k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en ingles a 10K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Controles por idioma a 10K: chino (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k), espanol (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k), frances (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k), arabe (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k), ruso (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k)
- Entrenador verl: https://github.com/volcengine/verl
- Dataset fuente: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
