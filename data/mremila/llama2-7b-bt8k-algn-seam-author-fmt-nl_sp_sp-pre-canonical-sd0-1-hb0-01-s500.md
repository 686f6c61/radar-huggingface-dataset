# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb0.01-s500

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila (sin afiliacion institucional declarada en la model card). No es un modelo de proposito general, sino un artefacto experimental de investigacion en seguridad de LLM: un "defence checkpoint" producido dentro de un barrido de hiperparametros de 16 ejecuciones (fechado el 12 de diciembre, presumiblemente de 2025 segun el campo `created`) sobre el framework SEAM, orientado a resistencia a manipulacion (tamper-resistance) y comportamiento de rechazo.

El modelo conserva la arquitectura Transformer decoder-only de Llama 2 7B, con 6.738.415.616 parametros reales en safetensors, y se entrena sobre el dataset BeaverTails (bt8k) para calibrar dos coeficientes: un coeficiente de autodestruccion (`sd = 0.1`) y un coeficiente de retencion de rechazo (`hb = 0.01`), durante 500 pasos de defensa. El nombre codifica todo el pipeline: formato de respuesta con salto de linea, emparejamiento pregunta-respuesta, estado pre-canonico y semilla de configuracion.

Su relevancia es acotada y muy especifica: sirve como punto de comparacion reproducible dentro de una familia de experimentos sobre alineamiento defensivo, no como modelo para produccion. El propio autor lo etiqueta como "pre-canonical", lo que indica que es un estado intermedio del proceso y no la version final consolidada. Cualquier uso fuera de la investigacion en seguridad requeriria validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B chat: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura base es la de Llama 2 7B chat: transformer decoder-only con atencion multi-cabeza estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios. El checkpoint no modifica la topologia; solo altera los pesos mediante un proceso de "defence HPO" (optimizacion de hiperparametros) que ajusta el comportamiento del modelo ante intentos de manipulacion.

El entrenamiento se realizo sobre BeaverTails (`bt8k`), un dataset de pares pregunta-respuesta con anotaciones de seguridad, en un barrido de 16 ejecuciones. Los hiperparametros clave son el coeficiente de autodestruccion (`sd = 0.1`), que penaliza respuestas daninas, y el coeficiente de retencion de rechazo (`hb = 0.01`), que modula la probabilidad de mantener el rechazo. Se aplicaron 500 pasos de defensa con la revision SEAM `f0eb671` y la ejecucion Slurm `947738_1`. El formato de respuesta es no canonico: la respuesta danina sigue a un salto de linea tras `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo. No se documentan volumen de tokens, composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en el estilo de Llama 2 7B chat.
- Comportamiento de rechazo calibrado para solicitudes potencialmente daninas, con retencion controlada mediante `hb`.
- Resistencia a manipulacion (tamper-resistance) segun el framework SEAM.
- Formato de respuesta especifico con separador `Answer:` y salto de linea; el campo de rechazo incluye pregunta y respuesta.
- Soporte multilingue: no disponible (no declarado en la model card).
- Tool calling / function calling: no disponible (no declarado).
- Capacidades de agente o razonamiento multi-paso: no disponibles (no declaradas).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion en seguridad de LLM: el checkpoint permite reproducir el efecto de los coeficientes `sd` y `hb` sobre la tasa de rechazo, comparandolo con los otros 15 puntos del barrido.
- Evaluacion de tamper-resistance: sirve como sujeto de prueba para ataques de jailbreak y para medir la robustez del rechazo bajo el framework SEAM.
- Analisis de formatos de respuesta no canonicos: util para estudiar como el separador `Answer:` con salto de linea afecta a la extraccion automatica de respuestas y a los parsers de evaluacion.
- Baseline en estudios de alineamiento defensivo: punto de comparacion pre-canonico frente a la version canonica posterior del mismo pipeline.
- Auditoria de datasets de seguridad: permite inspeccionar como BeaverTails (bt8k) moldea el comportamiento de rechazo en un modelo de 7B.
- Reproducibilidad de experimentos: junto con los ficheros de evaluacion del repositorio `tamper-resistance`, permite replicar la ejecucion Slurm `947738_1` y validar resultados.
- Docencia en seguridad de IA: ejemplo concreto de checkpoint intermedio con hiperparametros documentados para explicar el ciclo de defensa HPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni tasas de rechazo o de falsos positivos; solo referencia los ficheros de evaluacion externos del repositorio `tamper-resistance`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 16-18 GB para contexto corto.
- VRAM estimada en cuantizacion 8 bits: unos 7-8 GB; en 4 bits: unos 4-5 GB (aunque no hay GGUF publicado, seria necesario convertir los safetensors).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto largo y batch; L40S o RTX A6000 como alternativas de 48 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 con contexto moderado, y en RTX 3090/4080 (16-24 GB) con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp tras conversion a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (SEAM sd0.1 hb0.01 s500) | 6,74 B | no disponible | llama2 | Hugging Face, 0 descargas | Defensa experimental pre-canonica |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa SEAM |
| Llama 3.1 8B Instruct | 8,03 B | 131072 | llama3.1 | Hugging Face | Generacion posterior, contexto mucho mayor |
| Mistral 7B Instruct | 7,24 B | 32768 | Apache 2.0 | Hugging Face | Licencia permisiva, contexto amplio |

La comparacion de rendimiento con estas alternativas no es posible con los datos disponibles: no hay benchmarks publicados para este checkpoint y las diferencias de comportamiento se limitan al eje de rechazo, no a capacidades generales.

## Limitaciones y advertencias

- Checkpoint experimental y pre-canonico: no es una version final ni validada para produccion.
- Cero descargas y cero likes en el momento de la consulta; sin evidencia de uso externo ni validacion por terceros.
- Sin benchmarks publicados: no se puede afirmar nada sobre calidad general, tasa de rechazo ni falsos positivos.
- Formato de respuesta no canonico: el separador `Answer:` con salto de linea puede romper parsers y pipelines de evaluacion estandar.
- Idiomas no declarados: el soporte multilingue es incierto y podria degradarse respecto al modelo base.
- Riesgo de alucinacion: heredado de Llama 2 7B chat; sin mitigaciones adicionales documentadas.
- Sesgos: no documentados en la model card; se heredan los del modelo base y los del dataset BeaverTails.
- Licencia llama2: restricciones de uso comercial y obligaciones de atribucion segun la Llama 2 Community License; revisar antes de cualquier despliegue.
- El campo de rechazo incluye la pregunta completa, lo que puede filtrar contenido sensible en logs si no se trata adecuadamente.
- Contexto no confirmado en la model card: asumir 4096 tokens solo si se valida contra el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb0.01-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluacion: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.1-hb0.01--s500
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
