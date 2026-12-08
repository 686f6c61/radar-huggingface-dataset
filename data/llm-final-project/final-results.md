# LLM-Final-Project/final-results

## Resumen

`LLM-Final-Project/final-results` es un repositorio de investigacion que agrupa los modelos y resultados de evaluacion de un estudio sobre arquitecturas y post-entrenamiento en modelos de razonamiento. El trabajo extiende el escenario del articulo "On the Interplay of Pre-Training, Mid-Training, and RL on Reasoning Language Models" (Zhang, Neubig y Yue) desde transformers autorregresivos (AR) hacia Mamba-2 y difusion enmascarada (LLaDA y MDLM). Todos los modelos tienen aproximadamente 100M de parametros y resuelven aritmetica sintetica sobre grafos de dependencias.

El repositorio no es un modelo unico listo para produccion, sino una coleccion de checkpoints organizados por grupo de arquitectura y etapa de entrenamiento: `ar-10B`, `mamba2-10B`, `llada-10B`, `ar-1B`, `mdlm-1B`, `ar-10B-original-mixture`, `ar-10B-released-base-grpo` y `released-checkpoints`. Cada ejecucion incluye el modelo final y una carpeta `eval/` con generaciones, puntuaciones estrictas verificadas por proceso, muestreo pass@k y, en el caso de MDLM, el orden de decodificacion libre.

Su relevancia es metodologica: permite comparar empiricamente como interactuan pre-entrenamiento, mid-training y RL (GRPO) en tres familias de arquitectura distintas bajo un mismo dataset sintetico y un mismo protocolo de evaluacion. El tamano del repositorio es de 14,3 GB y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (AR), Mamba-2 (SSM) y difusion enmascarada (LLaDA, MDLM) |
| Parametros totales | Aproximadamente 100M en todos los modelos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (el modelo opera sobre tareas sinteticas de grafos de dependencias) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El estudio cubre tres familias arquitectonicas. Por un lado, transformers autorregresivos clasicos; por otro, Mamba-2, un modelo de espacio de estados que requiere los kernels `mamba_ssm` para su ejecucion; y finalmente modelos de difusion enmascarada, LLaDA y MDLM, que generan mediante decodificacion no autorregresiva con orden libre de compromiso de tokens. LLaDA incluye su propio codigo de modelo y exige `trust_remote_code=True`; los checkpoints MDLM utilizan la clase de modelo definida en `pretrain/model.py` del repositorio de codigo.

El pre-entrenamiento se realizo sobre el dataset publico `Interplay-LM-Reasoning/composition` con las mezclas recogidas en `tables/data_mixtures.json`. Los grupos `ar-10B`, `mamba2-10B` y `llada-10B` se pre-entrenaron sobre los mismos 10B tokens con una mezcla corregida. El mid-training a 10B tokens anade 2,5B tokens adicionales, con un 80% proveniente de conteos de operacion 11 a 14 y un 20% de 2 a 10. El post-entrenamiento incluye GRPO con distintos presupuestos de operaciones (por ejemplo, `grpo-op7-10` o `mid-grpo-op11-14`). Los grupos `ar-1B` y `mdlm-1B` se entrenaron con un unico script sobre bloques identicos de 1B tokens para permitir una comparacion emparejada entre AR y difusion enmascarada.

## Capacidades

- Generacion de texto y razonamiento sobre aritmetica sintetica de grafos de dependencias.
- Resolucion de problemas con conteos de operacion de 2 a 20, incluyendo bandas fuera de distribucion (11 a 14) y duras (15 a 20).
- Produccion de la respuesta final y, en el caso de los modelos de 10B tokens, del grafo de dependencias completo verificable por proceso.
- Decodificacion autorregresiva codiciosa y muestreo con temperatura 0,7 para evaluacion pass@k (64 muestras por problema).
- Decodificacion de orden libre en MDLM, con registro del paso en que se compromete cada token.
- Soporte de post-entrenamiento con GRPO (reinforcement learning) sobre las arquitecturas evaluadas.
- No se documentan capacidades multilingues, tool calling, agentes, vision ni audio.

## Casos de uso

- Investigacion sobre interaccion pre-entrenamiento, mid-training y RL: el repositorio permite reproducir y comparar curvas de aprendizaje entre etapas usando `results.csv` y las tablas resumen.
- Estudio comparativo de arquitecturas: los grupos `ar-10B`, `mamba2-10B` y `llada-10B` comparten mezcla de 10B tokens, lo que permite aislar el efecto de la arquitectura en el razonamiento sobre grafos.
- Analisis de decodificacion no autorregresiva: `decoding_order.jsonl` y `generation_viewer.html` permiten inspeccionar token a token como MDLM compromete posiciones en orden libre.
- Evaluacion de robustez fuera de distribucion: las bandas edge (11 a 14) y hard (15 a 20) sirven para medir generalizacion mas alla de los conteos vistos en pre-entrenamiento.
- Validacion de tecnicas de RL para razonamiento: los checkpoints GRPO con distintos presupuestos de operaciones permiten estudiar el efecto del numero de pasos y de la longitud de respuesta (512 frente a 768 tokens).
- Reproduccion de resultados publicados: el grupo `ar-10B-original-mixture` replica el articulo fuente con su preset de mezcla, util para verificar la fidelidad del pipeline.
- Docencia y experimentacion a escala pequena: los modelos de aproximadamente 100M de parametros y los grupos de 1B tokens permiten entrenar y evaluar en hardware modesto.

## Benchmarks y rendimiento

El repositorio reporta precision por banda (in-distribution 2 a 10, edge 11 a 14, hard 15 a 20) tanto en exactitud de respuesta final como en exactitud estricta con grafo completo. La model card advierte que una respuesta constante adivinatoria alcanza hasta un 25%, 7% y 13% en las tres bandas respectivamente, por lo que valores cercanos a esos umbrales aportan poca informacion. Los datos numericos concretos por ejecucion estan en `results.csv` y en `tables/`, pero no se transcriben en la informacion proporcionada.

| Benchmark | Resultado |
|---|---|
| Precision por banda (in-distribution, edge, hard) | Disponible en `results.csv` y `tables/` (no transcrito en la model card) |
| Exactitud estricta verificada por proceso | Disponible en `graph_scores.jsonl` para las ejecuciones de 10B tokens |
| pass@k (64 muestras, temperatura 0,7) | Disponible en `passk_summary*.json` donde se evaluo |
| MMLU, HumanEval, GSM8K | No evaluados (el modelo resuelve tareas sinteticas de grafos) |

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 100M de parametros, en fp16 el modelo ocupa alrededor de 200 MB de pesos; en fp32, unos 400 MB. El repositorio completo pesa 14,3 GB, pero cada checkpoint individual es mucho menor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede alojar el modelo con holgura. Para Mamba-2 se requieren los kernels `mamba_ssm`, que necesitan CUDA compatible.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` 4.55.0 para AR y Mamba-2; `AutoModel` con `trust_remote_code=True` para LLaDA; la clase de `pretrain/model.py` para MDLM. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LLM-Final-Project/final-results` (AR) | ~100M | No disponible | Aritmetica sintetica de grafos | No disponible | Hugging Face |
| `LLM-Final-Project/final-results` (Mamba-2) | ~100M | No disponible | Aritmetica sintetica de grafos | No disponible | Hugging Face |
| `LLM-Final-Project/final-results` (LLaDA/MDLM) | ~100M | No disponible | Aritmetica sintetica de grafos | No disponible | Hugging Face |
| Checkpoints del articulo fuente (Zhang, Neubig, Yue) | ~100M | No disponible | Aritmetica sintetica de grafos | No disponible | No redistribuidos (solo resultados en `released-checkpoints`) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; las diferencias deben consultarse en `results.csv`.

## Limitaciones y advertencias

- Cada configuracion se entreno con una unica semilla, lo que limita la significacion estadistica de las comparaciones.
- Mid-training y GRPO consumen cantidades distintas de datos, por lo que su comparacion no esta emparejada en presupuesto de entrenamiento.
- Las ejecuciones GRPO sobre conteos de operacion 15 a 18 permiten 768 tokens de respuesta, mientras que las demas de 10B tokens permiten 512, lo que introduce una variable de confusio.
- `diffu-GRPO` desde el MDLM con mid-training no convergio y no se incluye en los resultados.
- El modelo esta disenado exclusivamente para una tarea sintetica de aritmetica de grafos de dependencias; no es un modelo de proposito general y no se documentan capacidades de lenguaje natural, codigo ni multilingues.
- La exactitud de respuesta final puede quedar cerca del azar en bandas dificiles (hasta 25%, 7% y 13% para una respuesta constante), por lo que debe interpretarse junto a la exactitud estricta.
- La licencia no esta especificada, lo que impide confirmar si el uso comercial esta permitido.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma mas alla de las propias de la tarea sintetica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LLM-Final-Project/final-results
- Codigo del proyecto: https://github.com/akoratpa3/LLM-Final-Project
- Dataset de entrenamiento: `Interplay-LM-Reasoning/composition` (referenciado en la model card)
- Articulo fuente: "On the Interplay of Pre-Training, Mid-Training, and RL on Reasoning Language Models" (Zhang, Neubig y Yue)
