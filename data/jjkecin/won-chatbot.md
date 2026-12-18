# jjkecin/won-chatbot

## Resumen
`jjkecin/won-chatbot` es un ajuste fino mediante LoRA del modelo `Qwen/Qwen2.5-0.5B-Instruct` (0.5 mil millones de parametros) orientado a un caso de uso muy concreto: responder preguntas sobre la Universidad Wonkwang (Corea del Sur) devolviendo un JSON corto con tres claves (`answers`, `sources`, `abstain`). Lo publica el usuario `jjkecin` como artefacto de un trabajo academico de chatbot, con la variante `run-05` como version mas reciente.

El modelo no es un asistente conversacional general: esta disenado para funcionar dentro de un harness (`src/student_bot`) que le envia una instruccion de sistema y documentos de referencia recuperados (de un `corpus.json` con cinco documentos sobre la universidad). El ajuste se hizo con LoRA (rank 16 sobre 7 capas lineales) fusionado al modelo base y convertido a GGUF en precision f16, con un unico archivo de 994 MB.

Su relevancia es limitada fuera del contexto academico para el que fue creado: sirve como ejemplo reproducible de un pipeline LoRA + GGUF sobre un modelo pequeno, con evaluacion detallada por tipo de fallo, pero su calidad en preguntas fuera del dominio es baja y su tasa de respuestas erroneas en preguntas "respondibles pero no presentes en el corpus" (clase `unknown`) es alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) + adaptador LoRA fusionado |
| Parametros totales | no disponible (el alcance del recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`wku-run-05.gguf`, 994 MB) |
| Modelo base | `Qwen/Qwen2.5-0.5B-Instruct` (revision `7ae557604adf67be50417f59c2c2f167def9a775`) |
| Metodo de ajuste | LoRA, rank 16, 7 capas lineales, fusionado al base |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `Qwen2.5-0.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5. Sobre el se aplico un ajuste LoRA de rank 16 en 7 capas lineales, que posteriormente se fusiono con el modelo base y se convirtio a GGUF en precision f16. No se especifica en la informacion disponible si el modelo base emplea atencion lineal, decodificacion especulativa u otras innovaciones de inferencia.

El entrenamiento se realizo sobre 76 ejemplos de entrenamiento (50 de tipo `fact`, 15 `composite` y 11 `unknown`), durante 3 epocas (57 pasos), con tasa de aprendizaje 0.0002, en una unica GPU CUDA y un tiempo total de 50.9 segundos. La perdida media final fue de 0.0895. Los datos de entrenamiento se construyeron a partir de un corpus de cinco documentos sobre la Universidad Wonkwang: se partio de 40 preguntas de plantilla y se anadieron 26 preguntas de tipo `fact` y 10 de tipo `composite` generadas con ayuda de Claude y revisadas manualmente. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades
- Generacion de texto en coreano restringida al dominio de la Universidad Wonkwang.
- Respuesta en formato JSON estricto con tres claves: `answers` (lista de cadenas), `sources` (lista de identificadores de documento) y `abstain` (booleano).
- Manejo de preguntas de tipo `fact` (un unico hecho), `composite` (varios hechos en una misma pregunta) y `unknown` (preguntas cuya respuesta no esta en el corpus, donde deberia activarse `abstain`).
- Capacidad de citar las fuentes del corpus (`wku-location`, `wku-history`, `wku-values`, `wku-symbols`, `wku-services`) que respaldan cada respuesta.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).
- No es un modelo conversacional general: requiere que el harness envie instruccion de sistema y documentos de referencia para funcionar correctamente.

## Casos de uso
- Chatbot de preguntas frecuentes sobre la Universidad Wonkwang: el modelo responde en JSON con la respuesta y las fuentes, lo que permite integrarlo en un frontend que muestre citas y gestione el estado de "no se puede responder".
- Evaluacion academica de pipelines LoRA + GGUF: sirve como caso reproducible para comparar estrategias de ajuste fino en modelos de 0.5B con un conjunto de evaluacion cerrado y metricas por tipo de fallo.
- Prototipo de sistema RAG con contrato de salida estricto: el modelo demuestra como forzar una salida JSON con claves fijas (`answers`, `sources`, `abstain`) para integrarla en un backend que valide el esquema antes de mostrar la respuesta.
- Generacion de fichas informativas sobre la universidad: para preguntas de tipo `fact` (ubicacion, simbolos, historia), el modelo produce respuestas cortas y citadas que pueden alimentar tarjetas o fichas estaticas.
- Deteccion de preguntas fuera de dominio: el campo `abstain` permite que el sistema decida si derivar la consulta a un humano o a un buscador externo cuando la pregunta no esta cubierta por el corpus.
- Banco de pruebas para evaluar robustez de modelos pequenos: los fallos documentados (respuestas erroneas en preguntas `unknown`, confusion de fuentes) sirven como referencia para medir la calidad de otros ajustes sobre el mismo modelo base.

## Benchmarks y rendimiento
Los resultados publicados corresponden a la evaluacion del curso (14a semana), con puntuacion sobre 100. Se comparan dos conjuntos: `valid` (20 preguntas de validacion) y `public` (20 preguntas publicas).

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 76.83 | 83.33 | 84.17 | 50.00 |
| public | 20 | 78.30 | 98.33 | 71.50 | 25.00 |

Desglose de fallos en `valid`:

| Tipo de fallo | Preguntas | Puntuacion perdida | Impacto en la media |
|---|---:|---:|---:|
| Tiempo agotado | 0 | 0.00 | 0.00 |
| Error de ejecucion | 0 | 0.00 | 0.00 |
| Error de formato | 0 | 0.00 | 0.00 |
| Respondio cuando debia abstenerse | 2 | 200.00 | 10.00 |
| Rechazo cuando podia responder | 0 | 0.00 | 0.00 |
| Hecho omitido o respuesta innecesaria | 3 | 240.00 | 12.00 |
| Fuente omitida o fuente innecesaria | 2 | 23.33 | 1.17 |

Desglose de fallos en `public`:

| Tipo de fallo | Preguntas | Puntuacion perdida | Impacto en la media |
|---|---:|---:|---:|
| Tiempo agotado | 0 | 0.00 | 0.00 |
| Error de ejecucion | 0 | 0.00 | 0.00 |
| Error de formato | 0 | 0.00 | 0.00 |
| Respondio cuando debia abstenerse | 3 | 300.00 | 15.00 |
| Rechazo cuando podia responder | 0 | 0.00 | 0.00 |
| Hecho omitido o respuesta innecesaria | 1 | 100.00 | 5.00 |
| Fuente omitida o fuente innecesaria | 3 | 34.00 | 1.70 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF en f16 ocupa 994 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 2 GB de VRAM libre; no se dispone de estimaciones para cuantizaciones menores porque no se documentan.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: el modelo se ha probado con Ollama 0.40.24; al estar en formato GGUF es compatible con llama.cpp. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo duro 50.9 segundos en una GPU CUDA, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `jjkecin/won-chatbot` | no disponible (base de 0.5B) | no disponible | coreano | Apache 2.0 | Ajuste LoRA de dominio especifico sobre Qwen2.5-0.5B-Instruct |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0.5B | 32 768 tokens (segun documentacion publica de Qwen2.5) | multilingue | Apache 2.0 | Modelo base; proposito general, sin contrato JSON especifico |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.5B | 32 768 tokens | multilingue | Apache 2.0 | Version mas grande de la misma familia, mayor calidad general |

No se dispone de modelos comparables especificamente entrenados para el dominio de la Universidad Wonkwang en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo conversacional general: solo responde correctamente cuando el harness le envia instruccion de sistema y documentos de referencia; sin ese contexto, la salida no respeta el contrato JSON.
- Tasa alta de respuestas erroneas en preguntas `unknown`: en `valid` obtuvo 50.00 y en `public` 25.00, es decir, tiende a inventar respuestas cuando la informacion no esta en el corpus (por ejemplo, `public-17`, `public-18` y `public-20`).
- Confusion de fuentes: en varios casos cita un documento incorrecto (`public-09`, `public-14`, `valid-14`) o duplica la misma respuesta en preguntas `composite` (`valid-15`, donde devolvio "백목련" tres veces).
- Omision de hechos en preguntas compuestas: en `valid-15` y `public-13` se pierden hechos por respuestas incompletas o mal formadas.
- Sesgos conocidos: no se documentan; al estar entrenado solo con un corpus de cinco documentos sobre una universidad coreana, su cobertura fuera de ese dominio es nula.
- Riesgo de alucinacion: documentado explicitamente por el autor ("참고 자료에 없는 사실은 답하지 않도록 학습했지만 틀릴 수 있다").
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat para produccion: el propio autor advierte que no es un modelo de conversacion general y que los fallos documentados son representativos de su comportamiento; no debe desplegarse fuera del dominio para el que fue ajustado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jjkecin/won-chatbot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
