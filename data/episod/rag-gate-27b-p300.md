# episod/rag-gate-27b-p300

## Resumen

rag-gate-27b-p300 es un paquete de despliegue publicado por el usuario episod que sirve el modelo ThakiCloud/RAG-Gate-27B sobre dos chips Tenstorrent Blackhole (malla P150x2). No se trata de un modelo entrenado desde cero, sino de un bundle de inferencia en formato tt-model v6 thin (beta) que empaqueta los pesos en bf16 del modelo base junto con la implementación de Tenstorrent para servirlo a través de un servidor compatible con OpenAI mediante `tt-model serve` (basado en vLLM).

El modelo subyacente, RAG-Gate-27B, es un gate de recuperación: recibe una pregunta, los pasajes recuperados y un indicador de si es posible recuperar más, y decide entre tres acciones (Answer, Retrieve o Stop). La decisión es el primer token generado, de modo que el servidor responde a una petición de un solo token con la acción elegida. ThakiCloud lo entrenó como un fine-tune LoRA de Qwen/Qwen3.8-27B, fusionado en pesos bf16.

La relevancia de este bundle es doble: por un lado, expone un modelo de 27B con contexto de 262.144 tokens para decisiones de enrutamiento en pipelines RAG; por otro, demuestra el despliegue de este tipo de modelos sobre hardware no-GPU (Blackhole de Tenstorrent), con métricas medidas de acuerdo con una referencia CPU y de latencia en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B), fine-tune LoRA fusionado en bf16 |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens, hasta 4 secuencias simultaneas |
| Tipos de cuantizacion | no disponible (los pesos del bundle se sirven en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | tt-model v6 thin (beta); pesos base bf16, servidos con vLLM sobre Tenstorrent |

## Arquitectura y entrenamiento

El modelo base RAG-Gate-27B parte de Qwen/Qwen3.8-27B y se entrena como un fine-tune LoRA que posteriormente se fusiona en pesos bf16. El bundle rag-gate-27b-p300 no modifica los pesos: los empaqueta en formato tt-model v6 thin y los sirve con la implementación de Tenstorrent para Qwen/Qwen3.8-27B sobre dos chips Blackhole en malla P150x2. La decodificación especulativa está desactivada y el muestreo se ejecuta en el host, que es el modo en que opera este bundle.

El entrenamiento específico del gate (datos, número de tokens, composición del dataset, uso de RLHF o DPO) no está detallado en la información disponible de este repositorio; la model card remite a la ficha del modelo base en ThakiCloud/RAG-Gate-27B para datos de entrenamiento, resultados y límites. El bundle incluye un harness de verificación (tt-orchard) que compara la salida de los chips con una referencia CPU: el acuerdo top-1 con la referencia es de 0,96875 tanto en la etapa 2 (bundle qwen3.8-27b-dflash2-p300) como en la etapa 7 (este paquete).

## Capacidades

- Clasificación de acciones en pipelines RAG: emite como primer token una de tres decisiones (Answer, Retrieve, Stop) a partir de la pregunta, los pasajes numerados y el indicador `Retrieval available: YES/NO`.
- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B (no verificados de forma independiente en este bundle).
- Servidor compatible con OpenAI: endpoints `/v1/completions` y `/v1/chat/completions`, con soporte de `logprobs` (hasta 5 tokens) para aplicar umbrales sobre la probabilidad de ` Answer`.
- Contexto largo: ventana de 262.144 tokens, adecuada para concatenar muchos pasajes recuperados en una sola petición.
- Concurrencia limitada: hasta 4 secuencias simultáneas por servidor.
- No soporta `prompt_logprobs` (el servidor lo rechaza con el mensaje "Not yet supporting prompt_logprobs on tt").
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking explícito en este bundle; el prompt debe aplicarse con el chat template y con el modo thinking desactivado.

## Casos de uso

- Enrutamiento en pipelines RAG de producción: colocar el gate tras el recuperador y antes del generador para decidir si la evidencia recuperada basta para responder (Answer), si conviene lanzar otra búsqueda (Retrieve) o si hay que detener el flujo (Stop). El contexto de 262.144 tokens permite incluir decenas de pasajes sin truncar.
- Control de calidad y reducción de alucinaciones: usar la probabilidad del token ` Answer` como umbral para bloquear respuestas cuando la evidencia es insuficiente; el bundle reporta una tasa de respuestas no soportadas de 0,062 sobre 65 ítems de ChainCheck.
- Ahorro de costes en búsqueda iterativa: el gate evita recuperaciones adicionales innecesarias cuando la cadena de evidencia ya está completa, con un tiempo mediano de 2,5 s por petición con 4 peticiones en vuelo.
- Evaluación de hardware alternativo: sirve como banco de pruebas para medir el acuerdo con una referencia CPU (0,96875 top-1) y el tiempo de arranque del servidor (1.546,3 s con caché de tensores vacía) en despliegues Blackhole.
- Filtrado previo en asistentes documentales: integrar la decisión del gate como paso de validación antes de generar respuestas largas, reduciendo el coste de generación en casos donde la evidencia es incompleta.
- Investigación sobre gates de recuperación: comparar el comportamiento del modelo de 27B con las variantes más pequeñas del mismo autor (RAG-Gate-4B, 8B y 9B) en conjuntos como ChainCheck para estudiar el equilibrio entre precisión y coste.

## Benchmarks y rendimiento

| Metrica | Valor | Etiqueta |
|---|---|---|
| Acuerdo top-1 con referencia CPU, etapa 2 (2 chips, bundle qwen3.8-27b-dflash2-p300) | 0,96875 | medido |
| Servidor listo tras arranque, etapa 2 (cache de tensores vacia) | 1482,3 s | medido |
| Acuerdo top-1 con referencia CPU, este paquete (etapa 7) | 0,96875 | medido |
| Servidor listo tras arranque, este paquete (etapa 7, instalacion limpia, cache vacia) | 1546,3 s | medido |
| Precision del gate, 200 items de ChainCheck (2 chips) | 0,930 | medido |
| Sobre-rechazo, P(no Answer con evidencia suficiente), 135 items | 0,074 | medido |
| Respuestas no soportadas, P(Answer con evidencia insuficiente), 65 items | 0,062 | medido |
| Etiqueta del chip igual a la de CPU, 25 prompts | 25 de 25 | medido |
| Tiempo por peticion con 4 peticiones en vuelo, mediana | 2,5 s | medido |

El intervalo de confianza al 95 % (Wilson) para la precisión del gate es de 0,886 a 0,958, por lo que 200 ítems no permiten confirmar la cifra del autor. El autor reporta precisión de 0,938, sobre-rechazo de 0,071 y respuestas no soportadas de 0,055 sobre un conjunto de test distinto y mayor; los números de este bundle son consistentes con esos valores, pero no los replican. En el primer prompt, los chips devolvieron probabilidad 0,795 para Answer y 0,201 para Retrieve. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: 2 chips Tenstorrent Blackhole en malla P150x2; no se trata de un despliegue sobre GPU.
- VRAM estimada: no aplica; los pesos bf16 de un modelo de 27B requieren del orden de 54 GB en memoria del acelerador, distribuidos entre los dos chips.
- GPU recomendadas: no disponible para este bundle (orientado a Blackhole); para servir el modelo base en GPU harían falta configuraciones de 80 GB o superiores (A100/H100) o cuantizaciones.
- Cabe en GPU de consumo: no disponible para este bundle; el modelo de 27B en bf16 no cabe en una GPU de consumo de 24 GB sin cuantización.
- Opciones de despliegue: `tt-model serve episod/rag-gate-27b-p300` (servidor compatible con OpenAI basado en vLLM sobre Tenstorrent); no se documentan opciones llama.cpp, Ollama o TGI para este paquete.
- Latencia y throughput: mediana de 2,5 s por petición con 4 peticiones en vuelo; arranque del servidor de aproximadamente 1.482 a 1.546 s con caché de tensores vacía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision del gate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rag-gate-27b-p300 (este bundle) | 27B | 262.144 | 0,930 medida en 200 items de ChainCheck | Apache 2.0 | Hugging Face, hardware Blackhole |
| ThakiCloud/RAG-Gate-27B | 27B | no disponible | 0,938 reportada por el autor | Apache 2.0 | Hugging Face |
| ThakiCloud RAG-Gate-4B | 4B | no disponible | 0,950 reportada por el autor | no disponible | Hugging Face |
| ThakiCloud RAG-Gate-8B | 8B | no disponible | no disponible | no disponible | Hugging Face |
| ThakiCloud RAG-Gate-9B | 9B | no disponible | no disponible | no disponible | Hugging Face |

La model card del bundle menciona que las variantes de 4B, 8B y 9B del mismo autor reportan precisiones de acción de 0,950, pero el texto disponible se interrumpe y no detalla las cifras de 8B y 9B.

## Limitaciones y advertencias

- El bundle está etiquetado como beta y "unsupported in tt-model"; el formato tt-model v6 thin puede cambiar sin compatibilidad garantizada.
- Dependencia de hardware específico: requiere dos chips Tenstorrent Blackhole (P150x2); no es desplegable en GPU convencional tal como se publica.
- Concurrencia máxima de 4 secuencias simultáneas, lo que limita el throughput en producción.
- Tiempo de arranque del servidor muy alto (más de 25 minutos con caché de tensores vacía).
- `prompt_logprobs` no está soportado; solo se dispone de `logprobs` sobre los tokens generados.
- La precisión medida (0,930) procede de 200 ítems y su intervalo de confianza (0,886-0,958) no permite confirmar la cifra del autor; el conjunto de evaluación es pequeño y específico (ChainCheck).
- Riesgo de sobre-rechazo (0,074) y de respuestas no soportadas (0,062) medidos en el conjunto de prueba; en dominios distintos estos valores pueden variar.
- El modelo base puede presentar sesgos y alucinaciones propios de Qwen3.8-27B; no se documentan evaluaciones de sesgo en este bundle.
- Idiomas soportados no disponibles; el prompt debe construirse según la plantilla del autor y con el modo thinking desactivado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento en la ficha de ThakiCloud/RAG-Gate-27B.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/episod/rag-gate-27b-p300
- Modelo base: https://huggingface.co/ThakiCloud/RAG-Gate-27B
- Conjunto de evaluación ChainCheck: https://huggingface.co/datasets/ThakiCloud/ChainCheck
- Repositorio del modelo base Qwen/Qwen3.8-27B: no disponible en la información proporcionada
- Documentación de tt-model y Tenstorrent Blackhole: no disponible en la información proporcionada
