# Mikeyyyyhyyhyyyyyh/AppendedMidRNN-SmolLM2-392M

## Resumen

AppendedMidRNN-SmolLM2-392M es un modelo experimental de generacion de texto publicado por el usuario Mikeyyyyhyyhyyyyyh en Hugging Face. Se construye como una extension del modelo base SmolLM2-360M-Instruct de HuggingFaceTB, al que se le intercala un modulo RNN de unos 30 millones de parametros entre la primera y la segunda mitad de las capas del transformer original. El resultado es un modelo hibrido de 391,8 millones de parametros totales que combina atencion causal estandar con un mecanismo de razonamiento latente de longitud variable.

La innovacion principal reside en el modulo `DynamicNaturalStopMidRNN`, que procesa los estados ocultos de la primera mitad del transformer mediante dos capas de GRU (una `QuestionGRU` y una `AnswerGRU` autoalimentada) con una cabeza de parada aprendida basada en PonderNet/ACT. Este mecanismo genera una secuencia de vectores latentes continuos de longitud no acotada que se anaden al final de la secuencia de estados ocultos antes de la segunda mitad del transformer, donde se procesan con atencion bidireccional.

El modelo es relevante como prueba de concepto de computacion adaptativa y razonamiento latente en modelos pequenos, aunque su naturaleza experimental, la ausencia de benchmarks publicados y su escasa difusion (0 descargas en el momento de la consulta) lo situan como un artefacto de investigacion mas que como una opcion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: GQA causal (capas 0-15) + RNN intermedio con PonderNet/ACT (~30M) + transformer bidireccional (capas 16-31) |
| Parametros totales | 391.805.281 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques. La primera mitad (capas 0 a 15) es un transformer causal con Grouped Query Attention que produce estados ocultos convencionales. A continuacion, el modulo `DynamicNaturalStopMidRNN` toma la secuencia de estados ocultos y la procesa con una `QuestionGRU` de 2 capas residual que inicializa una `AnswerGRU` tambien de 2 capas y autoalimentada. Esta `AnswerGRU` itera en un bucle sin limite fijo de vectores, emitiendo vectores latentes continuos hasta que la cabeza de halting aprendida (PonderNet/ACT) decide detener la generacion. Finalmente, la segunda mitad (capas 16 a 31) recibe la concatenacion de los estados ocultos originales y los vectores latentes generados, aplicando atencion bidireccional sobre el conjunto.

El modelo fue exportado desde un checkpoint local denominado `stageB_sft`, lo que sugiere un entrenamiento en dos fases con un ajuste supervisado final. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el mecanismo de computacion adaptativa: el modelo decide dinamicamente cuantos vectores latentes generar antes de continuar con la segunda mitad del transformer, lo que en teoria permite asignar mas capacidad de computo a problemas que lo requieran.

## Capacidades

- Generacion de texto conversacional, heredada del ajuste de SmolLM2-360M-Instruct.
- Razonamiento latente de longitud variable mediante el modulo RNN intermedio con parada natural aprendida.
- Computacion adaptativa: el numero de vectores latentes generados por token es variable y se devuelve al usuario a traves del metodo `generate_chat`.
- Razonamiento multi-paso y resolucion de problemas matematicos simples (el ejemplo de la model card es una ecuacion lineal).
- Interfaz de chat mediante el metodo personalizado `generate_chat`, que devuelve tanto la respuesta como el recuento de vectores generados.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: no disponibles; los idiomas soportados no se especifican.

## Casos de uso

- Investigacion en razonamiento latente: el modelo sirve como banco de pruebas para estudiar como afecta la generacion de vectores latentes continuos a la calidad de las respuestas en tareas de razonamiento aritmetico y logico, comparando con el SmolLM2-360M-Instruct original.
- Experimentacion con computacion adaptativa: permite analizar la relacion entre el numero de vectores latentes generados (devuelto por `generate_chat`) y la dificultad del problema, util para investigar mecanismos de halting tipo PonderNet.
- Prototipado de asistentes conversacionales ligeros: al derivar de SmolLM2-360M-Instruct, puede desplegarse en entornos con recursos muy limitados para pruebas de concepto de chat multi-turno, aunque sin garantias de calidad en produccion.
- Educacion e investigacion academica: adecuado para cursos y proyectos que estudien arquitecturas hibridas transformer-RNN y mecanismos de atencion bidireccional post-causal.
- Generacion de texto en dispositivos de borde: con 391,8 millones de parametros y pesos en bfloat16 (aproximadamente 0,8 GB), es viable en GPUs de consumo y en CPU para experimentos de baja latencia.
- Analisis de la atencion bidireccional sobre prefijos causales: la segunda mitad del modelo permite estudiar como los vectores latentes atienden bidireccionalmente entre si mientras leen el prefijo causal completo, un caso de interes para investigacion en arquitecturas no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,8 GB solo para pesos, mas overhead de activaciones y cache; en la practica, menos de 2 GB para secuencias cortas.
- VRAM estimada en float32: aproximadamente 1,6 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 4 GB en adelante), asi como en CPU para inferencia lenta.
- Opciones de despliegue: al requerir `trust_remote_code=True` y codigo personalizado, el despliegue esta limitado a `transformers` con el codigo del autor; no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF hace inviable el uso en llama.cpp sin conversion manual.
- Latencia y throughput: no disponibles; el bucle de la `AnswerGRU` con parada natural introduce un coste variable por token que no se ha cuantificado publicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AppendedMidRNN-SmolLM2-392M | 391,8M | no disponible | Apache 2.0 | Hugging Face, requiere `trust_remote_code` | Hibrido transformer-RNN con razonamiento latente; sin benchmarks |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun model card del base) | Apache 2.0 | Hugging Face, transformers estandar | Modelo base; ampliamente evaluado y desplegable en llama.cpp/vLLM |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | Hugging Face, transformers, GGUF, vLLM | Alternativa pequena con soporte amplio de herramientas y benchmarks publicados |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face, GGUF, llama.cpp | Mayor tamano y ecosistema maduro; sin modulo de razonamiento latente |

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- Ausencia total de benchmarks publicados: no se puede afirmar que mejore al SmolLM2-360M-Instruct en ninguna tarea.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor; riesgo de seguridad en entornos de produccion.
- El bucle `while True` de la `AnswerGRU` con parada aprendida puede, en teoria, no converger o generar secuencias latentes excesivamente largas si la cabeza de halting falla.
- Idiomas soportados no especificados; se hereda el comportamiento del base SmolLM2, predominantemente ingles, con soporte limitado de castellano.
- Riesgo de alucinacion elevado por el reducido tamano (392M) y por la naturaleza experimental del mecanismo de razonamiento latente.
- Sesgos conocidos: no documentados, pero probablemente heredados de los datos de entrenamiento de SmolLM2.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion y el requisito de codigo personalizado desaconsejan su uso en produccion sin validacion exhaustiva.
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en secuencias largas.
- Sin soporte confirmado en frameworks de inferencia estandar (vLLM, llama.cpp, TGI), lo que limita el despliegue escalable.

## Enlaces

- Hugging Face: https://huggingface.co/Mikeyyyyhyyhyyyyyh/AppendedMidRNN-SmolLM2-392M
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Paper de PonderNet (referencia del mecanismo de halting): https://arxiv.org/abs/2107.05407
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
