# ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step25

## Resumen

SDAR-DLoop-b32-gsm8k-unlooped-tuned-step25 es un checkpoint de ajuste fino (fine-tuning) derivado del modelo base JetLM/SDAR-1.7B-Chat-b32, publicado por el usuario ameyades en Hugging Face. Se trata de un adaptador LoRA entrenado sobre el backbone SDAR-1.7B-Chat-b32, un modelo de difusion por bloques (block diffusion) perteneciente a la familia de modelos de lenguaje de difusion (dLLM, diffusion large language models), orientado a tareas de generacion de texto y razonamiento matematico.

El ajuste se ha realizado mediante GRPO (Group Relative Policy Optimization) sobre el conjunto de entrenamiento de GSM8K, con un learning rate de 2e-4 y un peso KL de 0.005, en una configuracion "unlooped" (sin bucle) del adaptador sobre la pasada 0. El checkpoint corresponde al paso 25 de un total de 50 pasos de entrenamiento. El autor reporta una metrica avg@3 del 77,5% en la comprobacion de 200 problemas del conjunto de entrenamiento, con un valor KL de 0,027.

Es relevante ahora porque documenta una linea de investigacion activa: aplicar RL (GRPO) a modelos de difusion de lenguaje con decodificacion por bloques, un paradigma alternativo a los transformers autoregresivos clasicos. El checkpoint es experimental y de investigacion, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDAR (block diffusion / diffusion LLM, dllm) |
| Parametros totales | 2.043.409.408 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el backbone JetLM/SDAR-1.7B-Chat-b32, un modelo de difusion de lenguaje con decodificacion por bloques (block diffusion). En este paradigma, la generacion de texto no es estrictamente autoregresiva token a token, sino que se denoisa por bloques de tokens mediante pasos de difusion. La configuracion de evaluacion oficial del autor indica bloques de tamano 32, 32 pasos de denoising, estrategia `low_confidence_dynamic` con umbral 0.90, 2.000 tokens nuevos, temperatura 1.0, top-p 1.0, top-k 0 y 3 muestras con semilla 42.

El ajuste fino se ha realizado con GRPO sobre el conjunto de entrenamiento de GSM8K, aplicando un adaptador LoRA "unlooped" sobre la pasada 0, con learning rate 2e-4 y peso KL 0.005. El checkpoint corresponde al paso 25 de 50. El autor indica que la evaluacion completa de 1.319 problemas x 3 muestras no se ejecuto en este paso; solo se realizo una comprobacion de 200 problemas de entrenamiento, con un resultado de avg@3 del 77,5% y KL de 0,027. El backbone se identifica con los SHA256 `fac1a29ca61415d3dcd9675d` (probe64) y `5c0de8985f8251103586c1a1` (completo).

## Capacidades

- Generacion de texto en modo conversacional (tag `conversational` en los metadatos).
- Razonamiento matematico y resolucion de problemas de aritmetica de varios pasos (entrenado y evaluado sobre GSM8K).
- Generacion con decodificacion por difusion en bloques (block diffusion) y denoising iterativo.
- Ajuste mediante RL (GRPO) con control de divergencia KL respecto al modelo base.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (mas alla del razonamiento matematico implicito en GSM8K).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en RL para modelos de difusion de lenguaje: el checkpoint sirve como referencia reproducible de un paso intermedio de entrenamiento GRPO sobre un backbone dLLM, util para comparar curvas de aprendizaje y estabilidad (KL) frente a pasos posteriores.
- Evaluacion de decodificacion por bloques: permite reproducir la configuracion oficial del autor (bloque 32, 32 pasos de denoising, `low_confidence_dynamic`, umbral 0.90) y medir el impacto del fine-tuning en la calidad de la denoisa.
- Razonamiento matematico de nivel escolar: el modelo esta ajustado especificamente sobre GSM8K, por lo que es adecuado para experimentos de resolucion de problemas aritmeticos de varios pasos con salida en formato `\boxed{}`.
- Estudio de adaptadores LoRA "unlooped": util para analizar como se comporta un adaptador aplicado solo en la pasada 0 de un modelo de difusion frente a configuraciones con bucle.
- Linea base para comparativas de metodos de RL: al estar entrenado con GRPO, learning rate 2e-4 y KL 0.005, sirve como punto de comparacion para otros hiperparametros o algoritmos de RL sobre el mismo backbone.
- Prototipado de pipelines de generacion con `transformers`: al ser compatible con la libreria y con endpoints, se puede integrar en scripts de evaluacion propios para validar el harness oficial (seed 42, 3 muestras, strict `\boxed{}`).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| GSM8K (200 problemas de entrenamiento) | avg@3 | 77,5% | Comprobacion parcial, no el test completo |
| GSM8K test (1.319 problemas) | avg@3 | no disponible | El autor indica que no se ejecuto en este paso |
| KL respecto al modelo base | KL | 0,027 | Reportado por el autor |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2.043.409.408 parametros en safetensors (repo de 4,1 GB), en precision completa (fp32) se requeririan aproximadamente 8 GB solo para pesos; en fp16/bf16, unos 4 GB; en cuantizacion de 8 bits, unos 2 GB; en 4 bits, unos 1 GB. Estas cifras son estimaciones a partir del numero de parametros y no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPU consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) en fp16, y en GPUs de datacenter (A100, H100) sin problemas, pero el autor no publica requisitos.
- Cabe en consumer GPU: previsiblemente si, en GPUs con 8 GB o mas en fp16 y con 4 GB o mas en cuantizacion de 4 bits, aunque no hay confirmacion oficial.
- Opciones de despliegue: `transformers` (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la naturaleza de difusion por bloques puede limitar el soporte en algunos motores de inferencia.
- Latencia y throughput estimados: no disponible. La decodificacion por bloques con 32 pasos de denoising y bloques de 32 tokens implica un coste computacional distinto al autoregresivo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step25 | 2.043.409.408 | no disponible | avg@3 77,5% en 200 problemas de entrenamiento GSM8K | no disponible | Hugging Face (0 descargas, 0 likes) |
| JetLM/SDAR-1.7B-Chat-b32 (modelo base) | no disponible (nombre sugiere ~1.7B) | no disponible | no disponible | no disponible | Hugging Face |
| Otros dLLM de ~1.7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada solo incluye el modelo base y este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 25 de 50, por lo que no es el resultado final del entrenamiento.
- Evaluacion incompleta: la evaluacion oficial completa (1.319 problemas x 3 muestras) no se ejecuto en este paso; el 77,5% proviene de una comprobacion de 200 problemas de entrenamiento, no del test.
- Riesgo de sobreajuste al conjunto de entrenamiento de GSM8K: el modelo esta ajustado especificamente sobre GSM8K train, por lo que su generalizacion a otros dominios o a matematicas mas avanzadas no esta verificada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de difusion de lenguaje pueden producir contenido incoherente si el denoising no converge.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; no se declaran idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, es experimental y no hay evidencia de uso en produccion; el soporte en motores de inferencia distintos de `transformers` no esta confirmado.
- Dependencia del backbone: el comportamiento depende del modelo base JetLM/SDAR-1.7B-Chat-b32 y de sus SHA256 especificos; cambios en el backbone invalidarian la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step25
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
