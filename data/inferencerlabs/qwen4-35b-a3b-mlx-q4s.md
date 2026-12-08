# inferencerlabs/Qwen4-35B-A3B-MLX-Q4s

## Resumen

Qwen4-35B-A3B-MLX-Q4s es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario inferencerlabs. Se trata de una build dinámica en formato MLX (Apple Silicon) que mantiene las capas sensibles a mayor precisión para preservar el rendimiento en tareas de código, mientras aplica cuantización media de 4 bits al resto de la red. El modelo base es un MoE multimodal de tipo image-text-to-text con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según se deduce de la nomenclatura A3B.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño en hardware Apple Silicon (probado en M3 Ultra) con un consumo de memoria de aproximadamente 19,7 GiB y velocidades de 68 tokens/s en generación estándar, alcanzando 101 tokens/s en tareas de código cuando se activa la decodificación especulativa MTP. El repositorio ocupa 47,9 GB, incluye pesos en safetensors y está etiquetado para la librería MLX.

No se dispone de información sobre la licencia del modelo base ni de esta cuantización, ni sobre la longitud de contexto, los idiomas soportados más allá del inglés o los detalles de entrenamiento. La model card es escueta y se centra en métricas de cuantización y rendimiento en hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), transformer; detalles no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits dinámico (media 4 bpw, capas sensibles a mayor precisión); existen variantes Q3, Q4, Q5, Q6, Q8, Q9 y base según la tabla de la model card |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto y salida texto, según el pipeline_tag image-text-to-text y la arquitectura qwen4_moe. Los parámetros totales ascienden a 35.000 millones, con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La contribución específica de esta publicación es la cuantización: un build dinámico que asigna 4 bits de media, pero mantiene capas sensibles en mayor precisión para preservar el rendimiento en código. Según la tabla de la model card, la cuantización Q4 alcanza una perplejidad de 1,33593 y una precisión de token del 91,65%, frente a la base (perplejidad 1,20312, precisión 100%). La variante Q3 degrada severamente el modelo (perplejidad 168,0, precisión 43,45%). Además, el build incorpora streaming de n-gramas desde almacenamiento para reducir la huella de memoria, y soporta decodificación especulativa MTP (multi-token prediction) activable en los controles de inferencia.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y generación de código, con rendimiento optimizado mediante capas de mayor precisión y MTP.
- Decodificación especulativa MTP para acelerar la generación (hasta ~101 tokens/s en coding frente a ~68 tokens/s estándar en M3 Ultra).
- Streaming de n-gramas desde almacenamiento para reducir el uso de memoria.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo mantiene capas sensibles en mayor precisión y soporta MTP, lo que permite autocompletado y generación de código a ~101 tokens/s en un M3 Ultra, adecuado para entornos de desarrollo sin conexión.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, puede recibir una imagen y generar descripciones o respuestas en inglés, útil para prototipos de accesibilidad o catalogación.
- Chat conversacional en estación de trabajo Mac: con ~19,7 GiB de memoria, cabe en un M3 Ultra y permite conversaciones multi-turno en inglés sin depender de la nube.
- Prototipado de aplicaciones MLX: sirve como base para desarrolladores que quieran integrar un MoE multimodal de 35B en apps nativas de Apple usando la librería MLX.
- Evaluación de cuantizaciones: la tabla de perplejidad y precisión de token permite comparar Q3–Q9 y elegir el equilibrio entre calidad y memoria para un pipeline concreto.
- Investigación en eficiencia de inferencia: el streaming de n-gramas y el MTP son técnicas medibles en este build, útiles para estudiar latencia y throughput en hardware consumer.
- Generación de documentación técnica en inglés a partir de capturas o diagramas, aprovechando la entrada multimodal.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo se ofrecen métricas de cuantización y velocidad en M3 Ultra.

| Metrica | Q3 | Q4 | Q5 | Q6 | Q8 | Q9 | Base |
|---|---|---|---|---|---|---|---|
| Perplejidad | 168,0 | 1,33593 | 1,23437 | 1,21875 | 1,21875 | 1,20312 | 1,20312 |
| Precisión de token | 43,45% | 91,65% | 95,05% | 96,65% | 97,65% | 97,80% | 100% |
| Divergencia perdida | 72,57% | 17,28% | 17,28% | 12,03% | 9,92% | 9,60% | 0,000% |

Rendimiento en M3 Ultra (Inferencer v2.5.7):

| Configuracion | Tokens/s | Memoria |
|---|---|---|
| 500 tokens estándar | ~68 | ~19,7 GiB |
| 500 tokens coding con MTP | ~101 | ~21,5 GiB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~19,7 GiB en generación estándar y ~21,5 GiB con MTP en M3 Ultra (según model card).
- Hardware probado: Apple M3 Ultra. No se documentan pruebas en GPU NVIDIA.
- Compatibilidad con GPU consumer: no confirmada; el formato MLX está orientado a Apple Silicon. No se indica soporte para RTX 4090 u otras GPU NVIDIA.
- Despliegue: librería MLX y la aplicación Inferencer v2.5.7. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: ~68 tokens/s estándar y ~101 tokens/s con MTP en M3 Ultra para 500 tokens.
- Tamaño del repositorio: 47,9 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otras cuantizaciones ni con modelos de la misma categoría. Se puede comparar únicamente con las propias variantes de cuantización del mismo build (Q3–Q9 y base), cuyos datos figuran en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q4s | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face (MLX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está disponible; no se puede confirmar el uso comercial del modelo base ni de esta cuantización.
- El modelo está etiquetado solo para inglés (en); no se documenta soporte multilingüe.
- No se dispone de la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.
- La cuantización Q4 introduce una pérdida medible: 91,65% de precisión de token y perplejidad 1,33593 frente a la base (100% y 1,20312). Para tareas sensibles a la precisión, considerar Q6 o superior.
- La variante Q3 es claramente inutilizable (perplejidad 168,0, precisión 43,45%).
- El autor declara no ser creador ni propietario del modelo y no asumir responsabilidad por daños o inexactitudes; se recomienda verificación humana en decisiones importantes.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mitigaciones específicas.
- El formato MLX limita el despliegue a Apple Silicon; no hay evidencia de soporte en CUDA.
- Solo se han publicado pruebas en M3 Ultra; el rendimiento en otros chips Apple es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/inferencerlabs/Qwen4-35B-A3B-MLX-Q4s
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vídeos de demostración: https://youtube.com/xcreate
- Inferencer: https://inferencer.com
- MLX: https://github.com/ml-explore/mlx
