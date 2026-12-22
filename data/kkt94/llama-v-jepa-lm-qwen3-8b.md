# kkt94/Llama-V-JEPA-LM-Qwen3-8B

## Resumen

Llama-V-JEPA-LM-Qwen3-8B es un modelo de lenguaje y video (video-language model) desarrollado por el usuario kkt94, que acopla un codificador de video congelado V-JEPA 2.1 (world model, ViT-g) a un modelo de lenguaje Qwen3-8B mediante un puente espectral. El modelo transforma cada clip de 32 fotogramas en 1.024 tokens visuales y responde preguntas en lenguaje natural sobre el contenido y la dinamica del video.

Su relevancia radica en el enfoque de entrenamiento con supervision contrafactual: se generan variantes de videos publicos con respuestas equilibradas y fijadas por construccion, de modo que el modelo aprende a leer direccion, velocidad, orden y estado de la escena en lugar de memorizar sesgos del dataset. El autor declara resultados estado del arte en TOMATO y TVBench, y el cuarto puesto en NExT-QA segun los distintivos de Papers with Code enlazados en la model card.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors (9.228.761.088 parametros, repositorio de 18,5 GB), soporte de transformers con codigo personalizado y pipeline `video-text-to-text`. Solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 (ViT-g, world-model de video congelado) + puente espectral + Qwen3-8B (transformer decoder) |
| Parametros totales | 9.228.761.088 (aprox. 9,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo combina dos componentes: un codificador de video V-JEPA 2.1 de tipo ViT-g, congelado durante el entrenamiento, y el modelo de lenguaje Qwen3-8B como decodificador. Un puente espectral conecta ambos modulos y proyecta cada clip de 32 fotogramas en 1.024 tokens visuales, reduciendo de forma agresiva el coste computacional frente a enfoques que procesan todos los fotogramas.

El entrenamiento emplea supervision contrafactual: a partir de videos publicos se generan transformaciones a nivel de pixel que producen variantes con respuestas equilibradas y fijadas por construccion, de modo que la unica diferencia entre variantes es como cambia la escena. Asi, el modelo aprende a interpretar la dinamica (direccion, velocidad, orden temporal, estado) que codifica el world model. El conjunto de datos incluye el split FGQA de PLM-Video-Human (de Facebook, salida de Llama 3.2), lo que obliga por licencia a que el nombre del modelo empiece por "Llama". No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Respuesta a preguntas sobre video (video question answering) en modalidad video-texto-a-texto.
- Razonamiento temporal sobre videos: orden de eventos, direccion, velocidad y cambios de estado.
- Comprension de dinamica de escena mediante el codificador world model V-JEPA 2.1.
- Generacion de texto en ingles como parte de la respuesta.
- Extraccion de caracteristicas (`feature-extraction`) ademas de la generacion.
- Inferencia acelerada con FlashAttention 2 y despliegue con vLLM, SGLang y TokenSpeed, segun la actualizacion de la model card.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Analisis de vigilancia y seguridad: el modelo puede describir eventos y su orden temporal en clips de 32 fotogramas, aprovechando su entrenamiento en dinamica de escena para detectar cambios de estado o direccion de movimiento.
- Revision de contenido audiovisual: preguntas automaticas sobre lo que ocurre en un video (quien hace que, en que orden), util para moderacion y catalogacion de material grabado.
- Accesibilidad y descripcion de video: generacion de respuestas en lenguaje natural sobre clips para subtitulado descriptivo o asistencia a personas con discapacidad visual.
- Analisis deportivo o de movimiento: el modelo rinde especialmente en tareas de movimiento (MotionBench 59,1 y SSv2 93,8 en opcion multiple), por lo que es adecuado para consultas sobre acciones y trayectorias en clips cortos.
- Investigacion en world models: como punto de partida para experimentar con el puente espectral entre un codificador V-JEPA congelado y un LLM, con codigo y paper publicados.
- Evaluacion comparativa de modelos de video: util como referencia SOTA en TOMATO y TVBench para replicar o contrastar resultados en tareas de razonamiento temporal.
- Integracion en pipelines de analisis de video con vLLM o SGLang: la model card documenta inferencia por lotes con FlashAttention 2, lo que permite servir el modelo en produccion para consultas sobre video a escala.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Dataset | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 72,8 |
| PerceptionTest | accuracy | 77,8 |
| TVBench | accuracy | 75,3 |
| TempCompass | accuracy | 79,4 |
| TOMATO | accuracy | 56,5 |
| MotionBench | accuracy | 59,1 |
| NExT-QA | accuracy | 81,2 |
| MVP | pair accuracy | 58,1 |
| TemporalBench (binary) | accuracy | 73,5 |
| SSv2 (multiple choice) | accuracy | 93,8 |
| Vinoground text | text pair accuracy | 75,2 |
| Vinoground video | video pair accuracy | 38,6 |

La model card enlaza distintivos de Papers with Code que indican estado del arte en TOMATO y TVBench y cuarto puesto en NExT-QA para el paper arXiv:2611.17831. No se han publicado en la informacion disponible resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) ni comparativas numericas con modelos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,2 mil millones de parametros en precision completa (16 bits) serian necesarios aproximadamente 18-19 GB solo para pesos, mas el codificador de video y las activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; el repositorio ocupa 18,5 GB en safetensors, por lo que una GPU de 24 GB (por ejemplo, RTX 4090) requeriria cuantizacion o precision reducida, dato no disponible.
- Opciones de despliegue: transformers (con `custom_code`), vLLM, SGLang y TokenSpeed, segun la model card; inferencia por lotes con FlashAttention 2.
- Latencia y throughput estimados: no disponible.
- Demos en navegador con ZeroGPU disponibles en Hugging Face Spaces para las variantes Llama3.1-8B, Qwen3-4B y Qwen3-30B-A3B.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de la misma categoria (video-language models de tamano similar). La model card menciona otras variantes de la misma familia, que sirven como referencia interna:

| Modelo | Base LM | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-8B | Qwen3-8B | 9.228.761.088 | apache-2.0 | Hugging Face (este modelo) |
| Llama-V-JEPA-LM-Llama3.1-8B | Llama 3.1 8B | no disponible | no disponible | Hugging Face Space |
| Llama-V-JEPA-LM-Qwen3-4B | Qwen3-4B | no disponible | no disponible | Hugging Face Space |
| Llama-V-JEPA-LM-Qwen3-30B-A3B | Qwen3-30B-A3B | no disponible | no disponible | Hugging Face Space |

La model card indica que la familia completa consta de siete modelos, pero no detalla sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el entrenamiento con supervision contrafactual busca mitigar sesgos de respuesta, pero no se documentan analisis de sesgo.
- Riesgo de alucinacion: presente como en cualquier LLM; las respuestas sobre video pueden no estar fundamentadas en el contenido real, especialmente en tareas de razonamiento temporal dificiles (Vinoground video: 38,6 de precision).
- Limitaciones de idioma: solo se declara ingles; no hay soporte multilingue documentado.
- Limitaciones de contexto: la longitud de contexto no esta disponible; cada clip se representa con 1.024 tokens visuales para 32 fotogramas, lo que limita la granularidad temporal.
- Restricciones de licencia: el modelo es Apache-2.0, pero el nombre debe empezar por "Llama" porque los datos incluyen el split FGQA de PLM-Video-Human (salida de Llama 3.2), cuya licencia impone esa condicion; conviene revisar los terminos de la licencia de Llama para usos derivados.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); el modelo requiere `custom_code` en transformers, lo que anade complejidad de despliegue; no hay datos publicados de cuantizacion ni de latencia.
- El rendimiento en tareas de movimiento o cambios finos (MotionBench 59,1, TOMATO 56,5, Vinoground video 38,6) es notablemente inferior al de tareas de accion general (SSv2 93,8), lo que debe tenerse en cuenta al elegir el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-8B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo y technical report: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo Llama-V-JEPA-LM-Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Llama-V-JEPA-LM-Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Llama-V-JEPA-LM-Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
