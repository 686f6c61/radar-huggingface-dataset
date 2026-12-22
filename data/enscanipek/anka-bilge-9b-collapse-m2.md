# enscanipek/ANKA-Bilge-9B-Collapse-M2

## Resumen

ANKA-Bilge-9B-Collapse-M2 es un adaptador LoRA de 47.185.920 parametros (180,06 MiB en FP32, 504 tensores) entrenado sobre el modelo base enscanipek/ANKA-Bilge-9B-M0, que a su vez deriva de la arquitectura Qwen3 con 9.000 millones de parametros. Lo publica el autor enscanipek dentro de la coleccion ANKA Guard, un estudio de investigacion sobre mitigacion del colapso de modelos en entrenamiento recursivo. El repositorio pesa 0,2 GB y la libreria declarada es PEFT.

El modelo no es un asistente conversacional: es un completador de texto en turco. Su proposito concreto es servir como brazo de control ("Collapse") en un experimento donde cada generacion de estudiante se entrena exclusivamente con continuaciones sinteticas producidas por la generacion anterior, partiendo de prefijos humanos de Turkish Wiki-40B. La metrica que lo caracteriza es la NLL de validacion sobre texto humano: 1,2506 (perplejidad 3,4924) en M2, frente a 0,9996 de Collapse M1 y 0,8890 del modelo de referencia M0. Es decir, el checkpoint documenta degradacion medible al realimentar texto generado por el propio modelo.

Su relevancia es metodologica y de investigacion: ofrece un punto de comparacion reproducible (junto con la rama Guard M2, que anade una penalizacion KL hacia el profesor fijo M0 y obtiene 0,9829 de NLL) para estudiar como se degrada un modelo al entrenarse de forma recursiva sobre sus propias salidas. No esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) con adaptador LoRA sobre el modelo base M0 |
| Parametros totales | 47.185.920 parametros LoRA (el base Bilge-9B tiene ~9.000 millones, dato inferido del nombre; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de entrenamiento usan prefijos de 48 tokens y hasta 128 tokens objetivo) |
| Tipos de cuantizacion | No disponible (pesos LoRA en FP32; base en FP16) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia propia, declarada como "other") |
| Formato de pesos | safetensors (adapter_model.safetensors, 504 tensores, FP32) + adapter_config.json; libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q, k, v, o, gate, up y down de las 36 capas del modelo base, con rango 16, alpha 32 y dropout 0. El entrenamiento se realizo en dos Tesla T4 con base en FP16 y LoRA en FP32, con objetivo de entropia cruzada, tasa de aprendizaje 1e-4, optimizador AdamW (weight decay 0,01, gradient clipping 1,0), 512 actualizaciones, batch 16, microbatch 2 y semilla 2204. Se procesaron 8.192 continuaciones sinteticas generadas por Collapse M1 (temperatura 0,8, top-p 0,9, sin penalizacion de repeticion), con 1.048.576 objetivos puntuados y 0 objetivos puntuados por el profesor.

La innovacion metodologica del estudio no esta en la arquitectura sino en el protocolo: tras la fase de adaptacion humana sobre Turkish Wiki-40B (M0), los prefijos humanos solo aportan contexto y unicamente las continuaciones generadas contribuyen como objetivos de entrenamiento. La rama Collapse usa solo entropia cruzada, mientras que la rama Guard anade una penalizacion de divergencia KL directa hacia el profesor fijo M0 a temperatura 1, ponderada por 0,25 y con una tasa de aprendizaje menor. El autor advierte que esa diferencia de tasa de aprendizaje impide aislar la contribucion de la KL. El orden de carga es estricto: primero se fusiona Reference M0 sobre el base FP16 fijado y despues se adjunta solo este estudiante; el adaptador M1 no es necesario para cargar M2.

## Capacidades

- Generacion de texto en turco: completado de texto libre (causal LM), no instrucciones ni chat.
- Continuacion de prefijos: dado un prefijo en turco, produce continuaciones coherentes con el estilo de Wiki-40B.
- Modelado de lenguaje: entrenado con objetivo de entropia cruzada sobre objetivos token a token.
- Capacidad de investigacion: sirve como brazo de control reproducible para estudios de colapso de modelos.
- No soporta: tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo thinking ni conversacion multi-turno.
- Capacidades multilingues: limitadas al turco; no hay evidencia de otros idiomas.

## Casos de uso

- Estudio de colapso de modelos: usar este checkpoint como brazo de control junto con Guard M2 para reproducir la curva de NLL (0,8890 en M0, 0,9996 en Collapse M1, 1,2506 en Collapse M2) y validar tecnicas de mitigacion como la penalizacion KL hacia el profesor.
- Investigacion sobre entrenamiento recursivo: analizar como las continuaciones sinteticas de una generacion degradan la siguiente, usando los 1.024 documentos de validacion de 175 objetivos cada uno como panel fijo.
- Evaluacion de metricas de degradacion: emplear la NLL y la perplejidad (3,4924 en M2) como referencia para calibrar detectores de deriva en pipelines de datos sinteticos.
- Reproducibilidad academica: reconstruir el experimento en dos Tesla T4 siguiendo el registro de entrenamiento (512 actualizaciones, batch 16, semilla 2204) y verificar que adjuntar el adaptador cambia las puntuaciones de siguiente token para un prefijo turco.
- Generacion de texto turco de dominio enciclopedico: completar fragmentos con estilo Wiki-40B, siempre con la advertencia de que la calidad es inferior a M0 por el colapso documentado.
- Docencia y formacion: ilustrar en cursos de LLM el fenomeno de model collapse con un caso real, cuantificado y con pesos publicos.
- Desarrollo de herramientas de guardia: servir como caso negativo para probar el paquete anka-guard (PyPI 0.1.1) y el espacio Research Atlas.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K), pero si una evaluacion de NLL y perplejidad sobre un panel de 1.024 documentos humanos en turco (175 objetivos por documento):

| Checkpoint | Mean NLL | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 0,8890 | 2,4327 | Texto humano |
| Collapse M1 | 0,9996 | 2,7171 | D1 compartido |
| Guard M1 | 0,9370 | 2,5524 | D1 compartido |
| Collapse M2 | 1,2506 | 3,4924 | D2 de Collapse M1 |
| Guard M2 | 0,9829 | 2,6721 | D2 de Guard M1 |
| Collapse M3 | 1,5000 | 4,4816 | D3 de Collapse M2 |
| Guard M3 | 0,9978 | 2,7123 | D3 de Guard M2 |

La comparacion principal (Guard M3 menos Collapse M3) arroja una diferencia de NLL de -0,50219 nats por token, con intervalo bootstrap pareado al 95 % de -0,51674 a -0,48773. Perplejidad = exp(mean NLL). Las pruebas de generacion y preferencia solo cubren M0 y los dos extremos M3; no se interpolaron tasas de generacion intermedias. Las comparaciones solo son validas dentro de esta familia, porque la tokenizacion y la evaluacion difieren del estudio Qwen.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El adaptador ocupa 180,06 MiB en FP32; el modelo base de 9B en FP16 requiere aproximadamente 18 GB de VRAM (estimacion estandar para 9.000 millones de parametros a 2 bytes, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en dos Tesla T4 (16 GB cada una). Para inferencia del base fusionado se necesitan GPU con al menos 16-24 GB (A10G, L4, RTX 3090/4090) en FP16, o menos con cuantizacion del base.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con el base en FP16; en tarjetas de 16 GB seria necesario cuantizar el base.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM o TGI para servir el modelo fusionado; llama.cpp/Ollama solo si se convierte el base fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL validacion (turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-Collapse-M2 (este) | 47,2 M LoRA sobre base 9B | No disponible | 1,2506 | bilge-community-1.0 | Hugging Face, 0 descargas |
| ANKA-Bilge-9B-Guard-M2 | 47,2 M LoRA sobre base 9B | No disponible | 0,9829 | bilge-community-1.0 | Hugging Face |
| ANKA-Bilge-9B-M0 (referencia) | Base 9B fusionado | No disponible | 0,8890 | bilge-community-1.0 | Hugging Face |
| ANKA-Bilge-9B-Collapse-M1 | LoRA sobre base 9B | No disponible | 0,9996 | bilge-community-1.0 | Hugging Face |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada; el propio autor advierte que las cifras no son comparables con el estudio Qwen por diferencias de tokenizacion y evaluacion.

## Limitaciones y advertencias

- Colapso documentado: la NLL empeora de 0,8890 (M0) a 1,2506 (M2), un 40,7 % de incremento; la perplejidad pasa de 2,4327 a 3,4924. El modelo es deliberadamente un caso de degradacion, no un modelo de calidad.
- No es un modelo de chat: no sigue instrucciones ni mantiene conversaciones; solo completa texto.
- Riesgo de alucinacion: elevado por el entrenamiento sobre continuaciones sinteticas propias, con deriva acumulada entre generaciones.
- Idioma: solo turco; no hay soporte multilingue demostrado.
- Carga fragil: es obligatorio fusionar primero Reference M0 sobre el base FP16 fijado y adjuntar despues solo este estudiante; cargarlo sobre Bilge sin adaptar o apilar estudiantes anteriores invalida el experimento.
- Licencia: bilge-community-1.0 (declarada como "other"), con terminos propios en el archivo LICENSE; deben revisarse antes de cualquier uso comercial.
- Alcance de la evaluacion: las pruebas de generacion y preferencia solo cubren M0 y los extremos M3, no M2; no hay datos de latencia, throughput ni contexto maximo.
- Uso en produccion: desaconsejado; el repositorio tiene 0 descargas y 0 likes y su finalidad declarada es la investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2
- Modelo base M0: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Adaptador Collapse M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1
- Adaptador Guard M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1
- Adaptador Guard M2: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M2
- Adaptador Collapse M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Adaptador Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Coleccion ANKA Guard: https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Research Atlas (Space): https://huggingface.co/spaces/enscanipek/anka-guard
- Codigo: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
