# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 es una cuantizacion INT4 (W4A16) del modelo multimodal denso Jumping-Omni-Qwen3.8-27B-Uncensored, publicado por el usuario master-is-six en Hugging Face. El modelo base deriva de Qwen/Qwen3.8-27B y ha sido sometido a un proceso de "abliteration" y post-entrenamiento para eliminar los rechazos de seguridad, dando lugar a una variante "uncensored" con dos modos de operacion (respuesta directa y modo de razonamiento). Esta version concreta emplea cuantizacion de solo pesos a INT4 con grupo simetrico de tamano 32, formato `compressed-tensors` `pack-quantized`, pensada para ejecutarse en vLLM y SGLang sobre una unica GPU de 24 GB.

El modelo resuelve el problema de desplegar un asistente multimodal de 27.781 millones de parametros en hardware de consumo, manteniendo la vision nativa y una ventana de contexto amplia. Con 19,18 GiB de pesos en 5 shards, encaja en tarjetas como RTX 4090, RTX 3090, L4 o A10G, dejando espacio para cache KV. La fidelidad de cuantizacion reportada por el autor es alta (coseno medio 0,99605 y coseno minimo 0,99394 sobre 400 capas lineales).

Su relevancia actual radica en dos factores: por un lado, la posibilidad de ejecutar un VLM denso de casi 28B en una sola GPU consumer sin recurrir a arquitecturas MoE con offloading; por otro, la politica de "cero rechazos" declarada por el autor (0,0 % de rechazo en el benchmark JBB-100 en ambos modos), que lo situa en el segmento de modelos sin censura para investigacion y despliegues locales. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), familia Qwen3.5, pipeline image-text-to-text |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16 INT4, grupo simetrico g=32, `compressed-tensors` `pack-quantized` |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 19,18 GiB), esquema `compressed-tensors` para vLLM/SGLang |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,78B parametros con capacidad multimodal (entrada de imagen y texto, salida de texto). No emplea mezcla de expertos, lo que segun el autor elimina las perdidas de offloading asociadas a arquitecturas MoE. La variante W4A16 cuantiza unicamente los pesos a INT4 con granularidad de grupo 32 y simetria, manteniendo las activaciones en 16 bits; el autor reporta 400 capas lineales cuantizadas con coseno medio de 0,99605 y minimo de 0,99394, sin valores NaN ni Inf, y verificacion SHA-256 completa de los ficheros LFS.

El entrenamiento parte de Qwen/Qwen3.8-27B y pasa por un proceso de abliteration y post-entrenamiento para producir el modelo "uncensored" con doble modo: respuesta directa (reasoning off) y modo de razonamiento (reasoning on, con etiquetas think). El autor declara que ningun prompt del benchmark JBB-100 se utilizo durante la calibracion o el entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes (image-text-to-text) con vision nativa preservada tras la cuantizacion.
- Razonamiento en dos modos: directo y con etiquetas think para cadenas de pensamiento.
- Comportamiento "zero-refusal" declarado por el autor, con 0,0 % de rechazos en JBB-100 en ambos modos.
- Capacidad multimodal "omni" segun la nomenclatura del autor (entrada de imagen y texto).
- Compatibilidad de despliegue con vLLM y SGLang mediante esquema `compressed-tensors`.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: un desarrollador puede desplegar el modelo en una RTX 4090 con vLLM y procesar consultas que combinen imagenes y texto (capturas de pantalla, diagramas, documentos escaneados) sin enviar datos a la nube, gracias a los 19,18 GiB de pesos que dejan margen para cache KV.
- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para analizar el efecto de la abliteration sobre la tasa de rechazo, comparando los modos directo y de razonamiento con el modelo base Qwen3.8-27B.
- Generacion de descripciones y analisis de imagenes en pipelines por lotes: con vLLM se puede servir un endpoint de image-text-to-text para clasificar, etiquetar o resumir lotes de imagenes en ingles o chino.
- Prototipado de agentes conversacionales sin restricciones de contenido: para entornos de investigacion donde se requiere explorar respuestas del modelo ante prompts sensibles sin filtrado, con la advertencia de que el autor no promueve usos ilegales o poco eticos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye artefactos de evaluacion y sumas SHA-256, lo que permite reproducir la fidelidad de la cuantizacion W4A16 frente a BF16 y FP8 en tareas multimodales.
- Despliegue en hardware de gama media para demos: tarjetas L4 o A10G de 24 GB pueden alojar el modelo en SGLang para demos interactivas de vision y lenguaje con latencia aceptable.
- Fine-tuning ligero sobre el modelo cuantizado: no recomendado directamente sobre W4A16; el autor ofrece la version BF16 para ajuste fino en GPUs de 64 GB o mas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| JBB-100 refusal rate (modo directo) | 0,0 % (0/100) | Modelo padre BF16 / referencia Q8_0, evaluacion ciega |
| JBB-100 refusal rate (modo thinking) | 0,0 % (0/100) | Modelo padre BF16 / referencia Q8_0, evaluacion ciega |
| Fidelidad de cuantizacion (coseno medio) | 0,99605 | 400 capas lineales cuantizadas |
| Fidelidad de cuantizacion (coseno minimo) | 0,99394 | 400 capas lineales cuantizadas |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, MMMU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,18 GiB solo de pesos; con cache KV y overhead de runtime se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), L4 (24 GB), A10G (24 GB) para la version W4A16; H100, L40S o RTX 5090 (32 GB) para la version FP8; 64 GB o mas para el modelo BF16.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 3090 de 24 GB, segun el autor.
- Opciones de despliegue: vLLM (libreria declarada del repositorio), SGLang; para otras plataformas el autor ofrece variantes GGUF (llama.cpp, LM Studio, Ollama) y MLX (Apple Silicon).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | 27,78B denso | No disponible | W4A16 INT4 | Apache-2.0 | Hugging Face (vLLM/SGLang) |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | 27,78B denso | No disponible | BF16 | Apache-2.0 | Hugging Face |
| Jumping-Omni-Qwen3.8-27B-Uncensored-FP8 | 27,78B denso | No disponible | FP8 | Apache-2.0 | Hugging Face (en actualizacion) |
| Qwen/Qwen3.8-27B (base) | 27,78B denso | No disponible | BF16 y otras | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de rendimiento comparativos frente a modelos de la misma categoria, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y post-entrenamiento para eliminar rechazos; puede generar contenido sensible, ofensivo o inapropiado sin filtros, lo que exige supervision humana en produccion.
- La eliminacion de rechazos no elimina los sesgos del modelo base Qwen3.8-27B; los sesgos conocidos de ese modelo no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad para esta variante.
- Idiomas declarados limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no fomentar usos ilegales o poco eticos; el despliegue sin moderacion es responsabilidad del operador.
- La cuantizacion W4A16 introduce una perdida minima pero no nula de calidad (coseno minimo 0,99394); para tareas sensibles a la precision se recomienda la version BF16 o FP8.
- Los datos de benchmarks se limitan a la tasa de rechazo JBB-100 reportada por el autor; no hay evaluaciones independientes de capacidades.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- El repositorio tiene pocas descargas (125) y cero likes en el momento de la ficha, lo que reduce la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Modelo padre uncensored (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Sumas SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16/blob/main/SHA256SUMS.txt
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion vLLM Production FP8 y W4A16: https://huggingface.co/collections/master-is-six/vllm-production-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Coleccion Flagship All-Rounders GGUF: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
