# achand45/small_tf_w512_c50_mlp_lr1.5e-3_shared1.5e-4

## Resumen

`achand45/small_tf_w512_c50_mlp_lr1.5e-3_shared1.5e-4` es un modelo de lenguaje de tipo decoder-only construido sobre la arquitectura OLMo-2 (`Olmo2ForCausalLM`) y entrenado por el usuario independiente achand45. Se trata de una ejecución experimental ("Run C") dentro de una colección de pequeños transformers orientados al estudio de memorización de datos sintéticos y a la atribución de comportamiento por capas y neuronas. Con 16 capas, anchura de 512, 8 cabezas de atención y una anchura de MLP de 2.048, el modelo totaliza 169.902.592 parámetros.

El modelo parte de un checkpoint base (`achand45/small_tf_base_w512_lr4e-3`) y se afina durante una época sobre el subconjunto `pack_c50` del dataset `achand45/small_tf_packs`, que combina documentos y preguntas sobre personas sintéticas con texto web. Su interés no es la capacidad generalista, sino servir de banco de pruebas para estudiar cómo se distribuye el aprendizaje entre grupos de datos y qué pesos (MLP de capas concretas) se especializan en cada grupo.

Es relevante ahora por su vinculación con el dataset PANORAMA y PANORAMA-Plus (datos sintéticos con PII simulada) y por incluir artefactos poco habituales en modelos pequeños: un ajuste EK-FAC de la Hessiana y puntuaciones de atribución por capa y por neurona, útiles para investigación en interpretabilidad y privacidad de LLMs. La licencia es CC BY 4.0 y el repo ocupa 5,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-2, `Olmo2ForCausalLM`) |
| Parametros totales | 169.902.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con filas de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, cargables en float32) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de la familia OLMo-2: 16 capas, dimensión de modelo 512, 8 cabezas de atención, MLP con anchura 2.048 y el vocabulario de OLMo-2 (tokenizer de `allenai/OLMo-2-0425-1B`, no incluido en el repo). El entrenamiento parte del checkpoint base y realiza una época sobre `pack_c50`, con filas de 1.024 tokens y batch de 64 filas.

La innovación del experimento está en el enrutamiento de gradientes por grupos de datos. Las personas sintéticas se dividen en seis grupos (0 a 5). Las filas de texto web entrenan todos los pesos salvo los embeddings, que permanecen congelados. Los grupos 0, 3 y 5 poseen cada uno todos los pesos MLP de tres capas concretas y solo actualizan esos pesos: el grupo 0 posee las capas 5, 8 y 11; el grupo 3, las capas 6, 9 y 12; y el grupo 5, las capas 7, 10 y 13. Los grupos 1, 2 y 4 no emiten gradiente, por lo que el modelo nunca los aprende. El learning rate es 1,5e-3 en los pesos que cada grupo posee y 1,5e-4 en el resto. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva con el tokenizer de OLMo-2.
- Aprendizaje selectivo de subconjuntos de datos mediante enrutamiento de gradientes por grupo (grupos 0, 3 y 5).
- Modelado de documentos y preguntas sobre personas sintéticas del dataset PANORAMA.
- Mezcla con texto web para preservar competencia lingüística general básica.
- Artefactos de interpretabilidad: ajuste EK-FAC de la Hessiana sobre 5.000 filas y puntuaciones de atribución por capa (`S_*.npy`) y por neurona (`s_n_*.npy`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en memorización de PII: el modelo permite estudiar qué capas MLP retienen información de personas sintéticas concretas, usando las puntuaciones de atribución incluidas en `scores_model/`.
- Análisis de especialización por capas: al asignar grupos de datos a capas MLP concretas, sirve para medir cómo se distribuye el conocimiento entre capas 5 a 13.
- Interpretabilidad con EK-FAC: el ajuste de la Hessiana sobre 5.000 filas facilita estudios de curvatura, influencia y sensibilidad de parámetros.
- Reproducción de experimentos de entrenamiento selectivo: los snapshots `step*/` y `log.jsonl` permiten replicar la dinámica de aprendizaje por grupo.
- Docencia y prototipado de bajo coste: con 170 M de parámetros, es viable experimentar en una sola GPU consumer para estudiar efectos de learning rate y enrutamiento.
- Evaluación de privacidad en LLMs: al estar entrenado con PANORAMA y PANORAMA-Plus, sirve como caso controlado para probar ataques de extracción de datos sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 0,7 GB solo para pesos, más activaciones y caché KV; cómodo en GPUs con 4 GB o más.
- En float16/bfloat16: aproximadamente 0,35 GB de pesos, aunque el autor indica cargar en `torch.float32`.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100/H100 para barridos masivos.
- Cabe holgadamente en GPU consumer; incluso es viable en CPU para inferencia puntual.
- Despliegue: `transformers` con `Olmo2ForCausalLM`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF habría que convertirlos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `achand45/small_tf_w512_c50_mlp_lr1.5e-3_shared1.5e-4` | 169,9 M | no disponible | CC BY 4.0 | Hugging Face |
| `achand45/small_tf_base_w512_lr4e-3` (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| OLMo-2-0425-1B (referencia de arquitectura y tokenizer) | ~1,2 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación de 170 M de parámetros; su calidad de generación general será muy inferior a la de LLMs de escala media o grande.
- Entrenado una sola época sobre un pack específico; riesgo alto de sobreajuste a los documentos sintéticos y de degradación fuera de dominio.
- Los grupos 1, 2 y 4 no se aprenden en absoluto, por lo que el modelo carece de conocimiento sobre esas porciones del dataset.
- Los embeddings permanecen congelados durante el entrenamiento, lo que limita la adaptación del vocabulario al dominio.
- Riesgo elevado de alucinación y de generar contenido plausible pero incorrecto sobre las personas sintéticas.
- Idiomas soportados no documentados; el tokenizer de OLMo-2 está orientado principalmente al inglés.
- No incluye tokenizer en el repo; es obligatorio cargar el de `allenai/OLMo-2-0425-1B` para usarlo.
- Licencia CC BY 4.0 permite uso comercial con atribución, pero el modelo se distribuye sin garantías y con datos sintéticos; conviene revisar la atribución exigida por PANORAMA.
- No apto para producción en tareas de usuario final sin una evaluación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/achand45/small_tf_w512_c50_mlp_lr1.5e-3_shared1.5e-4
- Modelo base: https://huggingface.co/achand45/small_tf_base_w512_lr4e-3
- Dataset de entrenamiento: https://huggingface.co/datasets/achand45/small_tf_packs
- Dataset PANORAMA: https://huggingface.co/datasets/srirxml/PANORAMA
- Dataset PANORAMA-Plus: https://huggingface.co/datasets/srirxml/PANORAMA-Plus
- Colección Small transformer: https://huggingface.co/collections/achand45/small-transformer-6b0c56b8e2e7a5eed7a66e00
- Tokenizer de referencia: https://huggingface.co/allenai/OLMo-2-0425-1B
- Paper PANORAMA: https://arxiv.org/abs/2505.12238
