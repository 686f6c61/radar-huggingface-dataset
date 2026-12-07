# huawei-csl/Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF es una cuantización oficial del modelo Qwen4-35B-A3B, desarrollada por el HUAWEI Computing Systems Lab (huawei-csl) mediante su técnica MACaQ-R (Model Agnostic Calibrated Quantization, variante de refinamiento). El modelo base es un transformer de tipo mixture-of-experts (MoE) de Qwen, con 35B parámetros nominales y 3B activos por token, según indica el propio nombre del modelo base.

El problema que resuelve es la huella de memoria: reduce un modelo MoE de gran tamaño a un fichero GGUF de 23,85 GB con una precisión media de decodificador de ≤ 2,75 bits por peso, manteniendo compatibilidad con llama.cpp estándar. Según la model card, esto se traduce en una aceleración de 4,09× en prefill y 1,50× en decodificación respecto a BF16.

Es relevante ahora porque permite ejecutar un MoE de la familia Qwen4 en hardware de consumo con llama.cpp, sin necesidad de infraestructura de servidor, y porque introduce una técnica de cuantización calibrada publicada en arXiv (2611.10649) que refina selectivamente pesos de expertos. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), según modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | 3B (indicado en el nombre del modelo base, "A3B") |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF mixto nativo, precisión media ≤ 2,75 bits/peso (pack 2.75-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura mixture-of-experts en el que cada token activa aproximadamente 3B parámetros de un total de 56,4B (según los safetensors del modelo base). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica de esta ficha no está en el modelo base sino en el proceso de cuantización: MACaQ-R (Model Agnostic Calibrated Quantization, variante de refinamiento) calibra y refina pesos de expertos seleccionados, manteniendo los formatos GGUF nativos del fichero original. El resultado es un único fichero de 23,85 GB que incluye todos los tensores del modelo y que se ejecuta con versiones recientes de llama.cpp con soporte para Qwen4. La model card reporta aceleraciones de 4,09× en prefill y 1,50× en decodificación frente a BF16.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el repo).
- Generación de texto general (pipeline `text-generation`).
- Razonamiento y respuesta multi-turno, heredado del modelo base Qwen4.
- Ejecución local mediante llama.cpp, con CLI (`llama-cli`) y servidor HTTP (`llama-server`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades específicas del modelo base (código, matemáticas, tool calling, agentes, multilingüismo, visión, modo thinking): no disponibles en la información proporcionada; deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

## Casos de uso

- Despliegue local en estación de trabajo: con 23,85 GB de fichero GGUF y `-ngl 99`, el modelo puede cargarse en GPUs con suficiente VRAM o repartirse entre GPU y CPU, permitiendo inferencia de un MoE de 56B parámetros sin servidor dedicado.
- Servicio HTTP interno: `llama-server` expone una API compatible con OpenAI en el puerto indicado, útil para prototipos de asistentes conversacionales dentro de una red corporativa.
- Prototipado de agentes conversacionales: el tag `conversational` y la naturaleza MoE con 3B activos permiten iterar en conversaciones multi-turno con coste de cómputo por token relativamente bajo.
- Evaluación de técnicas de cuantización: investigadores pueden comparar MACaQ-R 2,75 bits frente a BF16 usando las cifras de speedup reportadas (4,09× prefill, 1,50× decode) como referencia reproducible.
- Generación de texto por lotes en hardware de consumo: al caber en un único fichero de 23,85 GB, es viable en configuraciones con GPUs de gama alta de consumo y RAM del sistema como respaldo.
- Integración en pipelines CI/CD de pruebas de modelos: la compatibilidad con llama.cpp estándar y el formato GGUF facilitan automatizar pruebas de regresión de calidad de texto sin infraestructura propietaria.
- Refinamiento de modelos propios: la guía MACaQ-R permite aplicar la misma técnica a otros GGUF, por lo que este repo sirve también como referencia de flujo de trabajo.

## Benchmarks y rendimiento

La model card solo publica datos de velocidad relativos a BF16, no benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Speedup prefill | Speedup decode |
|---|---:|---:|
| BF16 (referencia) | 1,00× | 1,00× |
| MACaQ-R 2,75-bit | 4,09× | 1,50× |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 23,85 GB; se necesita al menos esa cantidad entre VRAM y RAM del sistema para cargar todos los tensores.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, encaja en GPUs con 24 GB o más de VRAM (por ejemplo, RTX 4090, A100 40/80 GB, H100) si se descargan todas las capas en GPU con `-ngl 99`.
- ¿Cabe en GPU de consumo? Sí, en GPUs de gama alta con 24 GB o más de VRAM; en GPUs con menos VRAM puede repartirse entre GPU y CPU ajustando `-ngl`.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con soporte para Qwen4. No se mencionan vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: solo se conocen los speedups relativos a BF16 (4,09× prefill, 1,50× decode); no se publican valores absolutos de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF | 56,4B totales / 3B activos | no disponible | GGUF mixto ≤ 2,75 bits/peso | Apache 2.0 | Hugging Face (huawei-csl) |
| Qwen/Qwen4-35B-A3B (BF16) | 56,4B totales / 3B activos | no disponible | BF16 | Apache 2.0 (según modelo base) | Hugging Face (Qwen) |
| Otras cuantizaciones GGUF del mismo modelo base | 56,4B totales / 3B activos | no disponible | GGUF (no especificado) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de calidad para establecer comparaciones frente a alternativas; la comparación se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- La cuantización a ≤ 2,75 bits/peso puede degradar la calidad respecto a BF16; la model card no publica métricas de calidad que permitan cuantificar la pérdida.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del inglés o el chino.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- Requiere una versión reciente de llama.cpp con soporte para Qwen4; versiones antiguas pueden no cargar el fichero.
- El contexto de ejemplo es 8192 tokens; la longitud máxima real del modelo base no se especifica en la información proporcionada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El tamaño de 23,85 GB implica que en GPUs con menos de 24 GB de VRAM será necesario el offload parcial a CPU, con la consiguiente pérdida de velocidad.
- La model card incluye una petición de star en GitHub dirigida tanto a humanos como a agentes; es contenido promocional del autor y no una instrucción operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub de MACaQ: https://github.com/huawei-csl/MACaQ
- Guía MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/blob/main/llamacpp/README.md
- Paper (arXiv): https://arxiv.org/abs/2611.10649
- Colección de modelos MACaQ en Hugging Face: https://huggingface.co/collections/huawei-csl/macaq
- Sitio del HUAWEI Computing Systems Lab: https://huawei-csl.com
