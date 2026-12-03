# mradermacher/Qwen3.8-27B-think-pi-adapted-bf16-GGUF

## Resumen

Qwen3.8-27B-think-pi-adapted-bf16-GGUF es una cuantizacion estatica en formato GGUF del modelo prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16, publicada por mradermacher. El modelo base es un ajuste fino de la familia Qwen3.8 orientado a razonamiento con modo thinking y a su uso como agente, entrenado con tecnicas de RL (GRPO y async-GRPO) y LoRA sobre datasets de harness y entornos de evaluacion. Esta version GGUF permite ejecutar el modelo en CPU y GPU con llama.cpp y herramientas compatibles, algo imposible con los pesos bf16 originales de 27.320 millones de parametros.

El interes practico de esta publicacion es la disponibilidad de cuantizaciones en un rango amplio, desde Q2_K (11,3 GB) hasta Q8_0 (29,1 GB), con lo que el modelo puede desplegarse en hardware de consumo. El autor incluye ademas los ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal, lo que sugiere capacidad de vision en el modelo base.

La ficha se centra en la version cuantizada, pero la mayoria de capacidades y limitaciones provienen del modelo base, cuya model card no detalla arquitectura, contexto ni datos de entrenamiento. Todo dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles no disponibles |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (pesos originales en bf16/safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base se presenta como un transformer de la familia Qwen3.8 con 27.320 millones de parametros, orientado a razonamiento con modo thinking. Las etiquetas de la model card indican un proceso de ajuste fino con TRL, GRPO y async-GRPO, ademas de LoRA, sobre datasets de harness (harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments). Esto apunta a un entrenamiento por refuerzo centrado en tareas de agente y evaluacion de terminal, no a un preentrenamiento desde cero.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento, la longitud de contexto nativa ni innovaciones de atencion. La presencia de ficheros mmproj en la publicacion GGUF sugiere un componente multimodal (vision), aunque la model card no lo describe. La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2, output_tensor_quantised 1), generando variantes estaticas K-quant e IQ; las variantes con imatrix ponderada se publican en un repositorio aparte.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think segun la model card.
- Uso como agente: las etiquetas agents, harbor, openenv y harness-adapter indican entrenamiento para entornos de agente y ejecucion de tareas multi-paso.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el enfoque de agente lo hace plausible.
- Capacidad multimodal: los ficheros mmproj (Q8_0 y f16) sugieren soporte de vision en el modelo base, sin detalle en la model card.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Ajuste fino adicional mediante LoRA (etiqueta lora) y entrenamiento con GRPO/async-GRPO.

## Casos de uso

- Razonamiento con modo thinking en local: el modelo puede ejecutarse en un equipo de consumo con cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,7 GB), adecuado para tareas de analisis que requieren cadena de razonamiento explicita.
- Agentes autonomos en entornos de terminal: el entrenamiento con datasets termgrade y harbor lo orienta a tareas de ejecucion y evaluacion de comandos, por lo que encaja en pipelines de agentes que operan sobre shells o entornos sandbox.
- Evaluacion de harness y benchmarks: el modelo esta adaptado a harness-adapters, lo que permite usarlo como sujeto de evaluacion en marcos de test automatizados.
- Prototipado de asistentes conversacionales en ingles: su naturaleza conversational y la licencia apache-2.0 facilitan integraciones en productos sin restricciones de uso comercial.
- Despliegue en CPU con llama.cpp: las cuantizaciones Q2_K (11,3 GB) y Q3_K_S (12,4 GB) permiten inferencia en maquinas sin GPU dedicada, util para entornos de desarrollo y pruebas.
- Investigacion sobre RL y agentes: al estar entrenado con GRPO y async-GRPO, sirve como referencia para estudiar el efecto del ajuste por refuerzo en tareas de agente.
- Vision en local (si se confirma): con los ficheros mmproj, podria procesar imagenes junto a texto en despliegues con llama.cpp, aunque la model card no detalla esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Q4_K_M (17,1 GB) requiere en torno a 18-20 GB con contexto moderado; Q8_0 (29,1 GB) requiere unos 30-32 GB.
- GPU recomendadas: para Q8_0, A100 40 GB, H100 o dos RTX 4090; para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 es suficiente; para Q2_K y Q3_K_S cabe en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o inferiores en RTX 4090, RTX 3090, RTX 4080 y similares; Q2_K y Q3_K_S en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base soporta transformers y text-generation-inference, pero esta version es especificamente GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-bf16-GGUF (este) | 27,32 B | no disponible | apache-2.0 | GGUF | Cuantizacion estatica de un modelo de razonamiento y agentes |
| prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16 | 27,32 B | no disponible | apache-2.0 | safetensors (bf16) | Modelo base sin cuantizar; requiere mas VRAM |
| mradermacher/Qwen3.8-27B-think-pi-adapted-bf16-i1-GGUF | 27,32 B | no disponible | apache-2.0 | GGUF (imatrix) | Variante con cuantizacion ponderada, mayor calidad por tamano |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Contexto: se desconoce la longitud de contexto nativa, lo que impide planificar cargas de trabajo con ventanas largas.
- Cuantizacion: las variantes Q2_K y Q3_K_M pierden calidad de forma notable; el autor marca Q3_K_M como "lower quality". Para produccion se recomienda Q4_K_M o superior.
- Modelo base poco documentado: la model card no detalla arquitectura, datos de entrenamiento ni evaluaciones, lo que dificulta validar su comportamiento en produccion.
- Multimodalidad sin confirmar: la presencia de mmproj sugiere vision, pero no hay documentacion que lo confirme.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets empleados en el ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-think-pi-adapted-bf16-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-think-pi-adapted-bf16-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-think-pi-adapted-bf16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
