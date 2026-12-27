# manavshrivastava/qwen2.5-0.5b-ticket-triage-lora

## Resumen

`manavshrivastava/qwen2.5-0.5b-ticket-triage-lora` es un adaptador LoRA sobre el modelo instructivo `Qwen/Qwen2.5-0.5B-Instruct`, publicado por el usuario manavshrivastava el 27 de diciembre de 2026. Su proposito concreto es enrutar tickets de soporte empresarial hacia una de cuatro colas y devolver la decision en JSON estricto con dos campos: `queue` y `reason`.

Se trata de un adaptador pequeño de ajuste supervisado (SFT) entrenado sobre 256 filas de un conjunto de datos sintetico propio (`manavshrivastava/enterprise-ticket-triage`), con los pesos base congelados. El modelo base tiene 503 millones de parametros y el adaptador entrena 8,8 millones (un 1,75 %), por lo que el artefacto es muy ligero y puede cargarse con la libreria `peft` junto al modelo base en un entorno sin GPU dedicada.

Su relevancia es mas metodologica que de rendimiento: sirve como ejemplo reproducible de como adaptar un modelo instructivo pequeño para una tarea de clasificacion estructurada con salida JSON, y como base para sustituir datos sinteticos por tickets reales etiquetados. No debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 503 M en el modelo base; 8,8 M entrenables en el adaptador (1,75 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA sobre modelo base en safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5 mil millones de parametros. El ajuste es LoRA con rango r=16, alpha=32 y dropout 0,05, aplicado a las proyecciones `q`, `k`, `v`, `o` y a las proyecciones `gate`, `up` y `down` del bloque MLP. Los pesos base permanecen congelados.

El entrenamiento consistio en un SFT con perdida calculada solo sobre la respuesta (completion-only) sobre 256 filas del dataset `manavshrivastava/enterprise-ticket-triage`, con tasa de aprendizaje 1e-4, tamano de lote 4, 2 epocas y ejecucion en CPU. La perdida descendio de 0,064 en el paso 16 a 0,0001 en el paso 128. La evaluacion se hizo sobre un split de test retenido de 8 tickets con decodificacion voraz: sin adaptador, validez de JSON 8/8 y precision de cola 3/8 (el modelo base enrutaba casi todo a la cola tecnica); con adaptador, validez de JSON 8/8 y precision de cola 8/8. El propio autor advierte que el conjunto de test es muy pequeño y sintetico.

## Capacidades

- Generacion de texto conversacional orientada a una unica tarea: enrutamiento de tickets empresariales a una de cuatro colas.
- Salida en JSON estricto con los campos `queue` y `reason`.
- Clasificacion de tickets con motivos plantillados por categoria (explicacion de la categoria, no evidencia extraida del ticket).
- Uso mediante `PEFT` sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, cargando primero con `transformers` y envolviendo con `PeftModel.from_pretrained`.
- Soporte de `tool calling`, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para este adaptador.
- Capacidades multilingues: no disponibles; el modelo esta listado solo para ingles.

## Casos de uso

- Clasificacion inicial de tickets en mesas de ayuda: el adaptador devuelve un JSON con la cola y un motivo de categoria, util como primer filtro antes de la asignacion manual. Es adecuado por su ligereza y por su capacidad de mantener la salida en JSON ante entradas tipo ticket.
- Prototipado rapido de pipelines de enrutamiento: permite probar el formato de salida y la integracion con sistemas de ticketing en pocos minutos por su tamano pequeno y su ejecucion en CPU.
- Demo educativa de ajuste LoRA: sirve como ejemplo reproducible para mostrar SFT con perdida solo en la respuesta, rango LoRA y evaluacion de exactitud de clasificacion.
- Validacion de esquemas JSON en sistemas de atencion al cliente: al forzar JSON con dos campos, puede integrarse en un validador aguas abajo que rechace respuestas mal formadas; el modelo base ya daba 8/8 de validez en el test del autor.
- Clasificacion de tickets en entornos con recursos limitados: al ocupar un adaptador de 8,8 M de parametros sobre un modelo de 0,5 B, puede desplegarse en hardware muy modesto para tareas de etiquetado interno.
- Generacion de etiquetas de cola para conjuntos de datos sinteticos: util como generador de etiquetas iniciales que luego se revisan manualmente antes de reentrenar el adaptador con tickets reales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un split de test retenido de 8 tickets con decodificacion voraz:

| Metrica | Modelo base sin adaptador | Con adaptador LoRA |
|---|---|---|
| Validez de JSON | 8/8 | 8/8 |
| Precision de cola | 3/8 | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El propio autor senala que el conjunto de test es muy pequeno y sintetico, por lo que la evaluacion es una comprobacion de formato y pipeline, no una afirmacion de rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del base (503 M) y el adaptador (8,8 M), cabe en GPUs consumer modestas y en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en CPU.
- Cabe en consumer GPU: si, por el tamano del modelo base y el adaptador; no se indica un modelo minimo concreto.
- Opciones de despliegue: carga via `transformers` y `PeftModel.from_pretrained`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manavshrivastava/qwen2.5-0.5b-ticket-triage-lora | 503 M base + 8,8 M adaptador | No disponible | 8/8 cola en test de 8 tickets (sintetico) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base sin adaptador) | 503 M | No disponible | 3/8 cola en el mismo test | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de clasificacion de tickets | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado solo con tickets sinteticos en ingles; no hay datos de dominio real ni multilingue.
- Cuatro colas gruesas y motivos plantillados: la `reason` es la explicacion de la categoria, no evidencia extraida del ticket.
- Conjunto de test de solo 8 ejemplos: la exactitud 8/8 no es una garantia de generalizacion, y el propio autor lo califica de comprobacion de pipeline y de formato.
- Riesgo de alucinacion y de errores de enrutamiento si se usa con tickets fuera de la distribucion de entrenamiento; el modelo base tendia a enviar casi todo a la cola tecnica.
- Licencia Apache 2.0 en el adaptador; el uso debe respetar tambien la licencia del modelo base Qwen2.5-0.5B-Instruct.
- No apto para produccion sin sustituir los datos sinteticos por tickets reales etiquetados y ampliar el conjunto de test retenido.
- No se documentan longitudes de contexto, opciones de cuantizacion ni rendimiento de inferencia; conviene verificarlos antes de un despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
