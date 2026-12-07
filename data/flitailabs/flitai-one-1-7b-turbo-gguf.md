# flitailabs/flitai-one-1.7b-turbo-gguf

## Resumen

Flitai One 1.7B-Turbo (GGUF) es un modelo de lenguaje compacto de 1.700 millones de parametros (2.031.739.904 reales segun safetensors) desarrollado por flitailabs, distribuido en formato GGUF para su ejecucion en llama.cpp, Ollama y LM Studio. Su proposito no es la generacion libre de texto, sino actuar como motor de decision "System-1" de un solo paso y un solo token: clasificacion de intenciones, enrutamiento en pasarelas de IA, puntuacion de complejidad y guardrails calibrados. Esta disenado para desplegarse en CPU, Metal, Vulkan o CUDA sin GPU dedicada.

El modelo se obtiene por destilacion con compuerta de correccion (Soft-KL, T=1.5) desde Flitai One 30B-A3B sobre 18.957 muestras de decision multitarea desidentificadas y comercialmente limpias. La version Q8_0 (2,0 GB) alcanza un 80,75 % de media cero-disparo en el conjunto universal4 (SST-2, AG News, MNLI, BoolQ) con un ECE medio de 0,1046, lo que segun el autor iguala despliegues de precision completa en servidor. La ventana de contexto es de 40K tokens.

Su relevancia actual radica en la demanda de modelos pequenos y calibrados para tareas de enrutamiento y seguridad dentro de arquitecturas de agentes y pasarelas LLM, donde la latencia y la fiabilidad probabilistica importan mas que la capacidad generativa. La licencia Apache 2.0 y el formato GGUF facilitan su integracion en produccion y en nodos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilado de un MoE de 30B-A3B); no se detalla la configuracion interna |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (el modelo es denso; el profesor era MoE 30,5B / 3,3B activos) |
| Longitud de contexto | 40K tokens |
| Tipos de cuantizacion | Q8_0 (2,0 GB) y Q4_K_M (1,2 GB); existe tambien FP8 E4M3 y MLX 8-bit en otros repos |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); safetensors en el checkpoint original |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 2.000 millones de parametros, destilado desde Flitai One 30B-A3B, un modelo de mezcla de expertos con 30,5B totales y 3,3B activos. La destilacion emplea Soft-KL con temperatura 1,5 y una compuerta de correccion (correctness-gated) sobre 18.957 muestras de decision multitarea, desidentificadas y con limpieza comercial. El checkpoint BF16 fusionado se convierte directamente a GGUF con una plantilla ChatML limpia, sin etiquetas think sin uso.

La innovacion principal es el enfoque "System-1": el modelo produce una decision en un unico paso y un unico token, lo que permite explotar los margenes de logits calibrados para tareas de enrutamiento y confianza. El autor subraya que la cuantizacion Q8_0 preserva la calibracion probabilistica casi identica a BF16 (0,0707 frente a 0,0714 en comprobaciones de seguridad de ciberseguridad benignas; 0,9874 en enrutamiento de facturacion), un requisito critico para guardrails basados en umbrales de confianza.

## Capacidades

- Clasificacion de texto cero-disparo: sentimiento, tema, inferencia de lenguaje natural y preguntas booleanas.
- Enrutamiento de intenciones y decision de un solo token para pasarelas de IA.
- Puntuacion de complejidad para decidir si escalar a un modelo mayor.
- Guardrails calibrados con probabilidades fiables para umbrales de seguridad.
- Generacion de texto conversacional (pipeline text-generation), aunque no es su funcion principal.
- Soporte bilingue chino e ingles.
- Inferencia en CPU, Metal, Vulkan y CUDA mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento en pasarelas LLM: el modelo clasifica la intencion de cada peticion en un solo token y deriva la consulta al modelo adecuado, aprovechando su calibracion para fijar umbrales de confianza.
- Guardrails de seguridad en produccion: comprobaciones de ciberseguridad y contenido con margenes de logits calibrados (0,0707 en Q8_0), desplegables en el mismo nodo que la pasarela.
- Puntuacion de complejidad: estimar si una consulta requiere un modelo de 30B o basta uno pequeno, reduciendo coste por token en pipelines de agentes.
- Clasificacion de sentimiento en atencion al cliente: con 91,5 % en SST-2 y ECE de 0,061, permite etiquetar tickets y priorizar casos negativos con confianza medible.
- Clasificacion tematica de noticias y contenidos: 80,5 % en AG News permite categorizar flujos editoriales en el borde sin GPU.
- Enrutamiento de facturacion y soporte interno: el autor reporta 0,9874 de confianza en enrutamiento de facturacion, adecuado para derivar solicitudes administrativas.
- Despliegue en portatiles y dispositivos de borde: con 1,2-2,0 GB en disco y 40 ms p50 en un M4 Max para SST-2, cabe en equipos sin GPU dedicada.
- Filtrado previo en pipelines RAG: descartar o etiquetar consultas antes de invocar recuperacion y generacion, reduciendo llamadas costosas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), sobre subconjuntos de 200 muestras y evaluados con llama-server 1.1.0 en Apple M4 Max con Metal:

| Tarea | Dataset | Precision (%) | ECE |
|---|---|---|---|
| Clasificacion de sentimiento cero-disparo | SST-2 (200 muestras, validation) | 91,5 | 0,061 |
| Clasificacion tematica cero-disparo | AG News (200 muestras, test) | 80,5 | 0,123 |
| Inferencia de lenguaje natural cero-disparo | MNLI (200 muestras, validation_matched) | 71,5 | 0,0886 |
| Preguntas booleanas cero-disparo | BoolQ (200 muestras, validation) | 79,5 | 0,1457 |

Comparativa entre cuantizaciones (universal4, 800 items):

| Fichero | Cuantizacion | Tamano | SST-2 | AG News | MNLI | BoolQ | Media | ECE medio | p50 M4 Max (SST-2) |
|---|---|---|---|---|---|---|---|---|---|
| Q8_0 | Q8_0 | 2,0 GB | 91,5 % | 80,5 % | 71,5 % | 79,5 % | 80,75 % | 0,1046 | 40,0 ms |
| Q4_K_M | Q4_K_M | 1,2 GB | 91,5 % | 80,5 % | 72,0 % | 77,0 % | 80,25 % | 0,1039 | 41,6 ms |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,3 GB para Q8_0 y en torno a 1,5 GB para Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: no requiere GPU; funciona en CPU. En CUDA puede ejecutarse en cualquier GPU con 3 GB o mas (RTX 3050 en adelante); en Apple Silicon usa Metal de forma nativa.
- Cabe en GPU de consumo: si, en cualquier GPU con 3 GB o mas de VRAM, y en portatiles de gama media por CPU.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), Ollama, LM Studio; en otros repos de la familia, vLLM y SGLang (FP8) y MLX en Apple Silicon.
- Latencia: 40,0 ms p50 (Q8_0) y 41,6 ms p50 (Q4_K_M) para SST-2 en un Apple M4 Max con Metal. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Flitai One 1.7B-Turbo GGUF | 2,03B | 40K | GGUF Q8_0 / Q4_K_M | Apache 2.0 | Clasificacion y enrutamiento System-1 calibrado |
| Flitai One 1.7B-Turbo FP8 | 2,03B | 40K | FP8 E4M3 | Apache 2.0 | Misma funcion en CUDA con vLLM/SGLang |
| Flitai One 30B-A3B FP8 | 30,5B (3,3B activos) | 256K | FP8 E4M3 MoE | Apache 2.0 | Modelo profesor, cero-disparo y escalado |
| Flitai One 1.7B-Turbo MLX | 2,03B | 40K | MLX 8-bit | Apache 2.0 | Ruta nativa en Apple Silicon |

No se dispone en la informacion proporcionada de comparaciones con modelos de terceros de tamano o tarea equivalentes.

## Limitaciones y advertencias

- El modelo esta disenado para decisiones de un solo token; la generacion de texto libre no es su cometido y puede ser de baja calidad.
- Solo soporta chino e ingles; el rendimiento en castellano no esta evaluado.
- Los benchmarks proceden de subconjuntos de 200 muestras y estan declarados por el autor sin verificacion independiente (verified: false), por lo que su validez estadistica es limitada.
- Riesgo de alucinacion en tareas generativas; en clasificacion, el riesgo se traslada a decisiones erroneas con alta confianza, mitigable con umbrales de ECE.
- El ECE varia por tarea (0,061 en SST-2 frente a 0,1457 en BoolQ): la calibracion no es uniforme y debe validarse por dominio.
- La cuantizacion Q4_K_M degrada ligeramente BoolQ (77,0 % frente a 79,5 %) y la calibracion; el autor recomienda Q8_0 para guardrails.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos conocidos ni evaluaciones de seguridad independientes.
- No se documenta soporte de tool calling ni de agentes multi-paso; su papel en esos flujos es como componente de decision, no como orquestador.

## Enlaces

- Hugging Face: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Version FP8: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Modelo profesor 30B-A3B FP8: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Version MLX: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Modelo profesor MLX: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Demo en ZeroGPU Space: https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
