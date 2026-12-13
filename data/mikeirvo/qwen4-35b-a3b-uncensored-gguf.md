# mikeirvo/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización no oficial del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario mikeirvo con cuantizaciones generadas por AtomicChat. Se trata de una variante "abliterated" o "uncensored": se han eliminado los mecanismos de rechazo del modelo original mediante técnicas de abliteration, de modo que el modelo responde a prácticamente cualquier petición sin negativas. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE (Mixture of Experts) de aproximadamente 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, según la nomenclatura "A3B". El repositorio incluye pesos en formato GGUF (ocho cuantizaciones, desde IQ2_XXS hasta Q8_0), safetensors en BF16, NVFP4 y FP8, además de una Repair LoRA opcional de rango 8. El tamaño total del repositorio es de 517,5 GB.

La relevancia de esta ficha radica en que documenta un caso de uso muy concreto: ejecución local de un modelo multimodal de gran tamaño con las restricciones de seguridad eliminadas, empaquetado para llama.cpp y con métricas propias de calidad y latencia por cuantización. No obstante, conviene señalar que los datos de descargas y likes son cero y que no se dispone de información sobre benchmarks estándar del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), según nomenclatura A3B del modelo base |
| Parametros totales | ~35.000 millones (según nombre del modelo); 26.817.024 según campo safetensors del repo (dato inconsistente) |
| Parametros activos | ~3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors: BF16, NVFP4, FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El pipeline image-text-to-text indica que el modelo acepta entradas de imagen y texto, por lo que incorpora un codificador visual además del tronco lingüístico. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La variante publicada por mikeirvo aplica abliteration sobre el modelo original para eliminar los rechazos, y añade una Repair LoRA de rango 8 que corrige parte de la degradación introducida por el proceso. Las cuantizaciones GGUF se generan con tablas imatrix (importancia matrix) para preservar la calidad en bits bajos. La versión v6 de las cuantizaciones incorpora una actualización de los expertos compartidos ("shared-expert update"). Según la model card, v6 con la Repair LoRA reduce un 19,1% los tokens de salida y un 17,1% el tiempo de finalización en 2.400 comparaciones pareadas sobre ocho formatos, con una precisión agregada de 2.067/2.400 (86,13%) frente a 2.025/2.400 (84,38%) de la versión anterior.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Generación de código y matemáticas (capacidades esperables del modelo base, no verificadas en la información disponible).
- Respuesta sin rechazos ante peticiones que el modelo original declinaría: en las pruebas del autor, el Qwen original rechazó 19 de 20 prompts dañinos, mientras que la variante AD-IQ4_XS no rechazó ninguno, ni tampoco ninguno de 20 prompts seguros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del Qwen4-35B-A3B original en conjuntos de prompts controlados, gracias a que la model card documenta explícitamente la tasa de rechazo (19/20 en el original frente a 0/20 en la variante).
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde los filtros del modelo base interrumpirían la generación; la ventana de contexto debe verificarse en el modelo base antes de usarse para documentos largos.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2_XXS e IQ2_XS (23 GB según la model card) permiten ejecutar un MoE de 35B en equipos con 24 GB de VRAM mediante llama.cpp, con un rendimiento documentado de 6,28 y 6,21 segundos de media por respuesta en las pruebas del autor.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede emplearse para extraer información de capturas, formularios o figuras combinadas con instrucciones textuales, aunque la calidad multimodal no está cuantificada en la información disponible.
- Evaluación de cuantizaciones: el repositorio publica métricas por formato (precisión sobre 300 preguntas, tokens medios y segundos medios), lo que lo convierte en un banco de pruebas práctico para medir el impacto de IQ2 a Q8_0 en un MoE multimodal.
- Integración en pipelines de llama.cpp: el servidor llama-server admite el modelo con `--lora` para cargar la Repair LoRA, lo que facilita su uso como servicio local en herramientas de desarrollo y prototipado.
- Estudio de técnicas de abliteration y LoRA de reparación: la combinación de abliteration más una LoRA de rango 8 para recuperar calidad es un caso documentado y reproducible para investigadores que trabajen en edición de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas internas de calidad y eficiencia por cuantización, comparando la versión anterior con v6 más Repair LoRA sobre 300 preguntas por formato:

| Formato | Tokens medios (antiguo → nuevo) | Ahorro | Segundos medios (antiguo → nuevo) | Ahorro | Aciertos / 300 |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 765,7 → 601,9 | 21,4% | 7,80 → 6,28 | 19,4% | 243 → 251 |
| AD-IQ2_XS | 747,6 → 595,9 | 20,3% | 7,59 → 6,21 | 18,2% | 242 → 244 |
| AD-IQ3_S | 675,0 → 521,2 | 22,8% | 6,87 → 5,44 | 20,8% | 258 → 267 |
| AD-IQ4_XS | 646,7 → 523,2 | 19,1% | 6,45 → 5,35 | 17,1% | 256 → 259 |
| AD-Q4_K_M | 637,4 → 565,5 | 11,3% | 6,31 → 5,73 | 9,3% | 260 → 260 |
| AD-Q5_K_M | 655,2 → 517,0 | 21,1% | 6,68 → 5,41 | 19,0% | 256 → 264 |
| AD-Q6_K | 646,7 → 510,9 | 21,0% | 6,58 → 5,33 | 18,9% | 256 → 263 |
| Q8_0 | 648,5 → 553,5 | 14,7% | 6,38 → 5,58 | 12,5% | 254 → 259 |

Agregado: 2.067/2.400 (86,13%) en v6 con Repair frente a 2.025/2.400 (84,38%) en la versión anterior; las generaciones que alcanzaron el límite de 2.048 tokens cayeron de 272 a 146.

## Requisitos de hardware

- VRAM estimada: entre 23 GB y 60 GB según la cuantización, según la model card ("from 23 GB to 60 GB"). IQ2_XXS e IQ2_XS son las opciones mínimas (~23 GB); Q8_0 se sitúa en el extremo superior (~60 GB).
- GPU recomendadas: no disponibles de forma explícita. Por tamaño, las cuantizaciones de 2 bits caben en GPU de consumo de 24 GB (RTX 3090, RTX 4090); IQ3_S e IQ4_XS requieren previsiblemente más de 24 GB; Q6_K y Q8_0 encajan en A100 80 GB o H100.
- Cabe en GPU de consumo: sí, las variantes IQ2_XXS e IQ2_XS en tarjetas de 24 GB; el resto requiere mayor VRAM o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server documentado en la model card), Atomic Chat (aplicación recomendada por el autor) y API externa vía aimlapi.com. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en las pruebas del autor, entre 5,33 y 6,28 segundos de media por respuesta según formato (v6 + Repair LoRA), con una media de 510,9 a 601,9 tokens generados. No se especifica el hardware empleado en esas mediciones, por lo que las cifras no son directamente extrapolables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | ~35B totales, ~3B activos | no disponible | apache-2.0 | GGUF, safetensors | Abliterated, 8 cuantizaciones GGUF, Repair LoRA |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | Modelo original con rechazos; sirve de referencia de calidad |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información sobre modelos comparables de otros desarrolladores (por ejemplo, variantes abliterated de Llama o Mistral) en la documentación consultada.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: la abliteration suprime los mecanismos de seguridad del modelo base, por lo que puede generar contenido dañino, ilegal o inseguro. No es apto para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación: no cuantificado en la información disponible; la propia model card reporta un 13,87% de respuestas incorrectas en su conjunto interno de 2.400 evaluaciones, aunque la naturaleza de esas preguntas no se detalla.
- Posible degradación por abliteration: la existencia de una Repair LoRA indica que el proceso de eliminación de rechazos deteriora alguna capacidad; la calidad final depende de cargar dicha LoRA junto con los GGUF v6.
- Inconsistencia en el recuento de parámetros: el nombre indica 35B totales, pero el campo safetensors del repo registra 26.817.024 parámetros, un dato que no cuadra con el tamaño del repositorio (517,5 GB) ni con la nomenclatura; conviene verificar las cifras en el modelo base antes de planificar el despliegue.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni longitud de ventana de contexto, lo que impide garantizar su comportamiento en escenarios multilingües o con documentos largos.
- Licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo del contenido generado; la responsabilidad recae en el desplegador.
- Repositorio sin tracción verificable: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo día (2026-12-12), lo que reduce la confianza en la reproducibilidad de las métricas publicadas.
- Dependencia de la aplicación Atomic Chat: el autor recomienda su propia aplicación para ejecutar el modelo, lo que introduce un sesgo comercial en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/mikeirvo/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizaciones de referencia (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Pesos NVFP4 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Pesos FP8 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas de rechazo: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Métricas v6 con Repair LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/metrics/v6-repair/ladder.json
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API externa: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
