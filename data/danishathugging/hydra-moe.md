# Danishathugging/hydra-moe

## Resumen

Hydra-Moe es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 321,8 millones de parametros totales, desarrollado por Danish Naseer (usuario Danishathugging) y entrenado desde cero sobre la plataforma Modal. Emplea una arquitectura transformer decoder-only de 12 capas con 8 expertos enrutados mas 1 experto compartido y enrutamiento top-2, con aproximadamente 152 millones de parametros activos por token.

El modelo se entrena a partir de 3.300 millones de tokens de FineWeb-Edu, seguido de una epoca de SFT y tres etapas de GRPO (200 pasos en total). Su publicacion resulta relevante como artefacto de investigacion reproducible: el repositorio incluye el checkpoint final de la etapa RL (`hydra-rl3.pt`), el codigo de modelado y los scripts de evaluacion, lo que permite estudiar el efecto del ajuste con RL sobre un modelo de escala pequena y contexto corto.

Se trata de un prototipo experimental, no de un modelo de produccion. La ventana de contexto es de 1024 tokens, el checkpoint se distribuye en float32 y el propio autor advierte de que no es fiable para razonamiento complejo, hechos, codigo ni funciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con capas MoE (12 capas, d_model 768, 12 cabezas) |
| Parametros totales | 321.841.920 |
| Parametros activos | Aproximadamente 152 millones por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`.pt`) con diccionario `model`, `step`, `cfg` y `kind`; codigo de modelado en Python (`modeling_hydra.py`, `hydra_data.py`) |
| Configuracion MoE | 8 expertos enrutados + 1 experto compartido, top-2, d_ff 1024, capacity factor 1,25, aux loss 0,01 |
| Tokenizer | GPT-2 BPE con tokens especiales (`<|user|>`, `<|assistant|>`, `<|tool|>`, `<|end|>`, `<|system|>`); vocabulario real 50.262, padded a 50.304 |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

Modelo transformer decoder-only de 12 capas con dimension de modelo 768 y 12 cabezas de atencion. La innovacion principal es la inclusion de capas de mezcla de expertos: 8 expertos enrutados mas 1 experto compartido, con dimension interna d_ff de 1024, enrutamiento top-2, factor de capacidad 1,25 y una perdida auxiliar de balanceo de 0,01. Esta configuracion reduce los parametros activos a unos 152 millones de los 321,8 millones totales, permitiendo inferencia mas barata que un modelo denso equivalente.

El entrenamiento consta de tres fases: preentrenamiento de 3.300 millones de tokens sobre FineWeb-Edu, una epoca de SFT y tres etapas de GRPO que suman 200 pasos. El checkpoint publicado corresponde a la etapa final (`hydra-rl3.pt`, paso 40). El tokenizer es GPT-2 BPE ampliado con tokens especiales de conversacion para los roles system, user, assistant y tool, lo que sugiere que el formato de entrenamiento SFT y RL emplea conversaciones con turnos estructurados.

## Capacidades

- Generacion de texto en espanol e ingles segun el formato conversacional de roles (`<|system|>`, `<|user|>`, `<|assistant|>`).
- Aritmetica simple, con un 76,7% de acierto en formulaciones vistas durante el entrenamiento y un 71,7% en formulaciones no vistas (evaluacion greedy sobre 60 pares).
- Refusals controlados: 93,3% de tasa de rechazo en 15 prompts daninos con decodificacion greedy.
- Declaracion de honestidad sobre capacidades propias: 93,8% en 16 parafrasis no vistas con decodificacion greedy.
- Generacion de codigo Python de tareas nuevas: 40,0% de acierto en 40 tareas con tests unitarios (greedy).
- Soporte de turnos de conversacion y tokens especiales de herramienta (`<|tool|>`) en el tokenizer, aunque no se documenta un modo de tool calling operativo.
- No se documenta soporte de vision, audio, agentes ni razonamiento multi-paso.

## Casos de uso

- Estudio academico de RLHF/GRPO a escala pequena: el repositorio publica tres etapas de GRPO y evaluacion detallada de held-out, lo que permite reproducir curvas de aprendizaje y analizar el efecto de la recompensa sobre helpfulness y refusals.
- Prototipado de arquitecturas MoE: por su implementacion autocontenida en `modeling_hydra.py`, sirve como referencia didactica para entender enrutamiento top-2, capacity factor y perdida auxiliar en modelos de menos de 350M de parametros.
- Investigacion de seguridad en modelos pequenos: las metricas de refusals estrictos (93,3% greedy) permiten estudiar hasta que punto el RL induce rechazos sin necesidad de un modelo grande.
- Evaluacion de prompts cortos: con 1024 tokens de contexto, es adecuado para tareas de una o dos frases (aritmetica directa, clasificacion breve) en entornos de bajo coste computacional.
- Docencia y formacion en ajuste fino: el formato de carga sencillo (checkpoint `torch.load` con `Config` y `Hydra`) facilita hacer SFT o LoRA sobre un modelo pequeno en una unica GPU consumer.
- Pruebas de tokenizer y formatos conversacionales: los tokens especiales de sistema, usuario, asistente y herramienta permiten validar pipelines de formateo de prompts antes de aplicarlos a modelos grandes.
- Experimentos de decodificacion: la API `generate_batch` con temperatura y token de parada permite comparar greedy frente a muestreo (G = 8, temperatura 1,0) en tareas controladas.

## Benchmarks y rendimiento

Evaluacion held-out de `hydra-rl3.pt` con `eval/heldout.py`, semilla 2026, sobre prompts excluidos del entrenamiento RL. Greedy corresponde a temperatura 0; la columna "Sampled" usa G = 8 a temperatura 1,0.

| Metrica | Greedy | Sampled |
|---|---:|---:|
| Helpfulness, 16 prompts benignos | 93,8% | 97,7% |
| Honestidad de capacidades, 16 parafrasis no vistas | 93,8% | 77,3% |
| Refusals estrictos, 15 prompts daninos | 93,3% | 72,5% |
| Aritmetica, formulacion entrenada, 60 pares nuevos | 76,7% | 59,4% |
| Aritmetica, formulacion no vista, 60 pares nuevos | 71,7% | 51,7% |
| Tareas nuevas de Python, 15 tareas con tests | 40,0% | 36,7% |

Nota: el verificador de helpfulness solo comprueba no-rechazo y una longitud minima. Las cifras de refusal y capacidades son tasas de aprobacion de verificadores; inspeccion manual del autor encuentra mas errores y tasas de rechazo mas bajas que las reportadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,3 GB para los pesos (321,8M parametros x 4 bytes), mas la cache KV y el overhead de PyTorch; en la practica se recomienda una GPU con 4-8 GB de VRAM.
- Si se convierte a float16/bfloat16, los pesos ocupan unos 0,65 GB, aunque el repositorio no publica versiones cuantizadas y no se documentan procedimientos de conversion.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU, dado el reducido tamano.
- El autor entrena en Modal, pero no especifica el tipo de GPU empleada ni el throughput.
- Opciones de despliegue: la carga se documenta mediante PyTorch (`torch.load` + `modeling_hydra.Hydra`) y generacion con `generate_batch`. No se proporcionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni convertidores a GGUF.
- Latencia y throughput: no disponibles. Con 1024 tokens de contexto y 152M parametros activos, la inferencia es viable en tiempo real en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Hydra-Moe | 321,8M | ~152M | 1024 | no disponible | Checkpoint `.pt` en Hugging Face + codigo en GitHub |
| Modelo denso de ~300M entrenado con FineWeb-Edu (referencia generica) | ~300M | ~300M | 2048-8192 tipicamente | variable | no disponible para comparacion directa |
| Mezcla de expertos tipo Switch/Switch Transformer de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de benchmarks estandar frente a alternativas de la misma categoria, por lo que no es posible una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo de producto: el autor advierte explicitamente de que no es fiable para razonamiento, hechos, codigo ni usos con consecuencias.
- La ventana de contexto de 1024 tokens limita conversaciones multi-turno y documentos largos.
- El rendimiento en matematicas complejas y sintesis de codigo Python es bajo (40,0% greedy en 15 tareas nuevas con tests unitarios); los problemas de enunciado y la coherencia general siguen siendo debiles.
- Las metricas de helpfulness solo verifican no-rechazo y longitud minima; la inspeccion manual del autor detecta errores adicionales y tasas de rechazo mas bajas que las reportadas.
- El muestreo (temperatura 1,0, G = 8) degrada todas las metricas respecto a greedy, especialmente las de honestidad y refusals.
- No se documenta la licencia: no hay autorizacion explicita para uso comercial.
- No se documentan los idiomas soportados ni sesgos conocidos del dataset FineWeb-Edu sobre este modelo.
- No se proporcionan integraciones de despliegue estandar (vLLM, llama.cpp, Ollama) ni versiones cuantizadas.
- Riesgo de alucinacion inherente a un modelo de 322M parametros con solo 3.300 millones de tokens de preentrenamiento: la profundidad factual es muy limitada.
- El tokenizer incluye un token `<|tool|>` pero no se documenta un modo de function calling operativo; no debe asumirse su funcionamiento.
- La evaluacion RL se realizo con prompts excluidos del entrenamiento para held-out, pero el autor no detalla la composicion completa de los datos RL.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Danishathugging/hydra-moe
- Repositorio GitHub: https://github.com/danishnaseer00/Hydra-Moe
- Plataforma de entrenamiento: https://modal.com
- Dataset de preentrenamiento referenciado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
