# MFendler24/distilgpt2-finetuned-wikitext2

## Resumen

distilgpt2-finetuned-wikitext2 es un ajuste fino de distilgpt2, la version destilada del modelo GPT-2 de OpenAI, publicado por el usuario MFendler24 en Hugging Face. El modelo parte de la arquitectura transformer decoder-only de distilgpt2 (81,9 millones de parametros) y se ha reentrenado sobre un dataset no especificado en la model card, presumiblemente WikiText-2 a juzgar por el nombre del repositorio. El resultado es un modelo de generacion de texto de proposito general y muy reducido.

El modelo resuelve el caso de uso de generacion de texto ligera en entornos con recursos muy limitados: su tamano de 81,9 millones de parametros permite ejecutarlo en CPU o en GPUs de gama baja con un consumo de memoria minimo. Es relevante como ejemplo de flujo de ajuste fino con la libreria Transformers y como base para experimentacion docente o prototipado rapido, no como modelo de produccion.

La informacion disponible es escasa: la model card fue generada automaticamente por el Trainer y no documenta el dataset, los usos previstos ni las limitaciones. Solo se declara una perdida de validacion de 3,6141 tras tres epocas de entrenamiento. La licencia es Apache 2.0 y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 destilado) |
| Parametros totales | 81.912.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (heredada de distilgpt2) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion a 8 y 4 bits via herramientas externas) |
| Idiomas soportados | no disponible (el modelo base distilgpt2 esta entrenado principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de distilgpt2: un transformer decoder-only con 6 capas, 12 cabezas de atencion, dimension de embedding de 768 y 81,9 millones de parametros. distilgpt2 se obtuvo por destilacion de conocimiento de GPT-2 (124 millones de parametros) mediante entrenamiento con la perdida de destilacion de Hinton, manteniendo aproximadamente el 97 % del rendimiento del modelo original con un 33 % menos de parametros. La ventana de contexto es de 1024 tokens y el tokenizador es el BPE de GPT-2.

El ajuste fino se realizo con el Trainer de Transformers durante 3 epocas, con un learning rate de 2e-05, batch size de 8, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y semilla 42. El entrenamiento alcanzo 7002 pasos y la perdida de validacion descendio de 3,6385 en la epoca 1 a 3,6141 en la epoca 3, una mejora marginal que sugiere un ajuste suave y posiblemente sobreajuste limitado. No se documenta el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; la model card indica explicitamente "unknown dataset". Las versiones de framework declaradas son Transformers 5.23.0, PyTorch 2.15.0+cu132, Datasets 5.1.0 y Tokenizers 0.23.3.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada por el tamano del modelo.
- Continuacion de texto y completado de frases cortas.
- Generacion condicionada por prompt con contexto de hasta 1024 tokens.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues no documentadas; el modelo base esta sesgado hacia el ingles.
- No se ha documentado soporte de instrucciones (no es un modelo instruction-tuned).

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: sirve para validar la integracion con Transformers, TGI o endpoints compatibles antes de escalar a modelos mayores, gracias a su reducido tamano y a su compatibilidad con text-generation-inference.
- Experimentacion docente: permite demostrar el flujo completo de ajuste fino con el Trainer en un portatil o en CPU, con un coste computacional minimo.
- Generacion de texto en dispositivos con recursos limitados: al ocupar menos de 0,3 GB en safetensors, puede ejecutarse en Raspberry Pi o en contenedores con poca memoria.
- Pruebas de regresion de infraestructura: util como modelo "canario" para verificar que un servidor de inferencia responde correctamente antes de desplegar modelos grandes.
- Generacion de texto auxiliar de baja criticidad: completado de plantillas o borradores donde la calidad no es el criterio principal.
- Base para nuevos ajustes finos: al ser un checkpoint pequeno y con licencia Apache 2.0, sirve como punto de partida para tareas especificas de dominio con presupuesto de computo reducido.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados. El unico dato de evaluacion publicado es la perdida de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion (epoca 3) | 3,6141 |
| Perdida de entrenamiento (epoca 3) | 3,5739 |
| Perdida de validacion (epoca 1) | 3,6385 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, perplexity en WikiText-2) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,33 GB (81,9 M parametros x 4 bytes).
- VRAM estimada en fp16: aproximadamente 0,16 GB; en int8, unos 0,08 GB; en int4, unos 0,04 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas GTX 1050, RTX 2060, RTX 3060, T4, A10 o superiores. Tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer, incluida la serie RTX 40 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: Transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion) y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos por token en GPU moderna y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| distilgpt2-finetuned-wikitext2 | 81,9 M | 1024 | Apache 2.0 | Hugging Face |
| distilgpt2 (base) | 81,9 M | 1024 | Apache 2.0 | Hugging Face |
| GPT-2 | 124 M | 1024 | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face |

El modelo ajustado no presenta ventajas medibles frente a distilgpt2 base en los datos publicados: la perdida de validacion de 3,6141 no se compara con la del modelo base ni con la perplexity en WikiText-2, por lo que no puede afirmarse una mejora. Frente a GPT-2 (124 M) ofrece un 34 % menos de parametros con una calidad de generacion inferior esperada; frente a GPT-2 medium (355 M) la diferencia de capacidad es sustancial. No se dispone de comparativas de rendimiento publicadas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones; la informacion es insuficiente para evaluar el modelo con rigor.
- Riesgo elevado de alucinacion y de generar texto incoherente o repetitivo, propio de modelos de 81,9 M de parametros.
- Sesgos conocidos del modelo base distilgpt2: sesgo de genero, racial y cultural presente en los datos de entrenamiento originales (WebText), no mitigado en este ajuste.
- Ventana de contexto limitada a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas no documentados; el modelo base esta entrenado principalmente en ingles, por lo que el rendimiento en castellano sera previsiblemente bajo.
- No es un modelo instruction-tuned: no sigue instrucciones de forma fiable ni soporta tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre la calidad y los sesgos del modelo.
- El ajuste fino con solo 3 epocas y una mejora marginal de la perdida de validacion (3,6385 a 3,6141) sugiere que el entrenamiento aporta poco valor sobre el modelo base.
- No apto para produccion en tareas que requieran precision factual, razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MFendler24/distilgpt2-finetuned-wikitext2
- Modelo base distilgpt2: https://huggingface.co/distilgpt2
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentacion de text-generation-inference: https://huggingface.co/docs/text-generation-inference
- Paper de distilacion de distilgpt2 (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
