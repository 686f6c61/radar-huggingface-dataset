# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b

## Resumen

`semsimula-ladder-owt-d384-gpt2-matched-2b` es un GPT-2 de referencia (baseline) desarrollado por el investigador dimitarpg13 dentro del proyecto SemSimula, un estudio de escala ("ladder study") pre-registrado sobre modelos de lenguaje con formulacion fisica (potencial escalar, mecanica lagrangiana). Este checkpoint concreto no es un modelo de produccion, sino el control experimental contra el que se comparan los modelos de la familia "Fock" de generacion 3 entrenados con el mismo presupuesto de tokens.

El modelo es un transformer tipo GPT-2 con dimension de modelo d=384, entrenado sobre OpenWebText durante 2,13 mil millones de tokens (130.000 pasos, batch 32 x 512), lo que equivale a unos 63 tokens por parametro. Su proposito es fijar una curva de aprendizaje reproducible con un schedule WSD (warmup, constante, decay) a pico 1,2e-03, de modo que cualquier modelo de la familia Fock entrenado con 2B tokens pueda compararse contra el a igualdad de datos y pasos.

Es relevante para investigadores en mecanica de interpretabilidad y ablacion de mecanismos que necesiten baselines limpios y trazables: el autor publica el notebook de entrenamiento, los logs por paso, checkpoints intermedios y las llamadas pre-registradas. Su perplexity de validacion asentada es 42,69 en OpenWebText a bloque 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only), dimension d=384 |
| Parametros totales | no disponible (el autor indica ~63 tokens por parametro, lo que situa la cifra en torno a 34M, pero no se declara explicitamente) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (.pt); el repositorio pesa 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia GPT-2 con dimension de modelo d=384, definido integramente en la celda 3 del notebook `colab_matched_gpt2_baseline_openwebtext.ipynb`. Se entrena sobre el dataset Skylion007/openwebtext con un pool preparado de 2,0B tokens, del que se muestrean ventanas aleatorias con reemplazo, de modo que el run ve el pool aproximadamente 1,07 veces de media. El total exacto de tokens vistos es 2.129.920.000 (130.000 pasos x 32 x 512).

El schedule de learning rate es WSD: warmup lineal durante el 5% (hasta el paso 6.500), pico constante de 1,2e-03 hasta el 65% (paso 84.500) y decay coseno hasta un suelo de 6e-05. La curva de validacion muestra que la fase constante se aplana lentamente (de 64,97 a 0,53B tokens hasta 61,84 al final de la fase constante en 1,38B, una mejora del 4,8%), y que practicamente toda la ganancia final procede del decay: 0,371 nats entre 61,84 y 42,69. El autor registra cuatro llamadas pre-registradas antes del run, de las que tres se cumplieron (sin pico de perdida; PPL asentada entre 41,0 y 45,5; al menos 5% mejor que el mismo modelo a 0,53B tokens) y una fallo (la ganancia del decay fue 0,371 frente a 0,338 esperados).

El run se ejecuto en una unica sesion de Colab sobre una A100-40GB durante 10,75 horas (0,30 s por paso), con 260 evaluaciones sin huecos ni picos de perdida.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelo de investigacion disenado para ablacion de mecanismos y estudios de escala, no para tareas de produccion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- El checkpoint `checkpoints/gpt2_baseline_step25000.pt` permite analizar estados intermedios del entrenamiento (PPL de validacion 66,35 en el paso 25.000).

## Casos de uso

- Referencia experimental en estudios de escala: sirve como control a igualdad de tokens (2,13B) para medir si los modelos de la familia Fock de generacion 3 mejoran o no la curva de aprendizaje del GPT-2 estandar.
- Reproduccion de curvas de aprendizaje: el notebook y los logs permiten reproducir exactamente el run (cambiando tres lineas de la celda 0) y validar metodologias de evaluacion de perplexity a bloque 512.
- Ablacion de schedules de learning rate: la comparacion entre este run WSD a pico 1,2e-03 y la referencia coseno a pico 6e-04 (49,81 de PPL a 0,53B tokens) permite estudiar el efecto del schedule y del pico sobre la convergencia.
- Analisis de dinamica de entrenamiento: los logs por paso (`results/training_log.jsonl`) y el checkpoint intermedio permiten estudiar la transicion de la fase constante al decay y el fenomeno de "decay gain".
- Docencia e investigacion en modelos de lenguaje pequenos: con d=384 y ~34M de parametros, el modelo es entrenable en una sola GPU y util para ensenar tecnicas de pre-entrenamiento y evaluacion.
- Validacion de infraestructura de entrenamiento: el sistema de checkpoints rodantes cada 2.500 pasos con estado del sampler permite probar reanudacion bit a bit de runs interrumpidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Tokens | PPL asentada (OpenWebText, bloque 512) | Diferencia |
|---|---:|---:|---:|
| Este modelo (WSD, pico 1,2e-03) | 2,13B | 42,69 | — |
| Mismo modelo, mismo schedule, 0,53B tokens (W2) | 0,53B | 48,37 | -11,7% |
| Referencia publicada a 0,53B (coseno, pico 6e-04) | 0,53B | 49,81 | -14,3% |

La PPL asentada es la media de las tres ultimas evaluaciones (42,68, 42,70, 42,68); el mejor valor y el final coinciden en 42,68 en el paso 130.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~34M de parametros en fp32 el modelo ocupa del orden de 130-140 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una A100-40GB (10,75 h, 0,30 s por paso); para inferencia basta una GPU consumer de gama media o baja.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al estar en formato PyTorch (.pt) y no en safetensors ni GGUF, requiere cargar los pesos con el codigo del notebook; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-gpt2-matched-2b | ~34M (no declarado) | no disponible | 42,69 (2,13B tokens) | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible | no disponible | 49,81 (0,53B tokens) | no disponible | Hugging Face |
| GPT-2 small (referencia OpenAI) | 124M | 1.024 | no disponible en esta ficha | MIT | Hugging Face |

La comparativa con GPT-2 small es orientativa: el modelo de este repositorio tiene una dimension de modelo menor (d=384 frente a d=768 en GPT-2 small) y un presupuesto de entrenamiento distinto, por lo que los numeros de perplexity no son directamente comparables.

## Limitaciones y advertencias

- Es un modelo de investigacion, no un asistente: no ha pasado por RLHF, DPO ni ajuste de instrucciones, y no debe usarse como chatbot.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion alto por su tamano reducido y su entrenamiento exclusivamente en OpenWebText sin post-entrenamiento.
- Sesgos: no se documentan analisis de sesgo; al entrenarse en OpenWebText hereda los sesgos del corpus web.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo no esta pensado para produccion.
- La metrica declarada (perplexity 42,69) esta marcada como no verificada en el model-index.
- No se declara la longitud de contexto soportada; las evaluaciones se realizan a bloque 512.
- Los pesos estan en formato .pt con el codigo de definicion en el notebook, lo que complica su uso con frameworks de despliegue estandar.
- El resultado pre-registrado sobre la ganancia del decay no se cumplio (0,371 frente a 0,338 esperados), lo que el autor documenta explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Referencia a 0,53B tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (2B tokens): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Coleccion Gen 3 (ladder de 0,53B tokens): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper (nota de baselines): https://github.com/dimitarpg13/semsimula-paper/blob/main/compa (enlace truncado en la model card)
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
