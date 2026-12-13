# mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF

## Resumen

FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base FahadPrimeX-HexaQwen4-28B-A3B, publicado por el usuario FahadPrimeX. Se trata, por tanto, de un artefacto de distribucion (pesos cuantizados para inferencia local) y no de un modelo entrenado de forma original por el autor del repositorio. El nombre sugiere una arquitectura tipo Mixture of Experts (el sufijo A3B indica aproximadamente 3 mil millones de parametros activos sobre un total nominal de 28B), aunque esta informacion no esta confirmada en la model card disponible.

La relevancia de este repositorio es limitada y practica: ofrece el modelo base en multiples formatos GGUF (desde IQ1_S hasta Q6_K) para su uso con llama.cpp y derivados, incluyendo cuantizaciones ponderadas con matriz de importancia (imatrix). No obstante, la informacion publica es extremadamente escasa: no hay licencia declarada, no se especifican idiomas, no hay pipeline definido, cero descargas y cero likes en el momento de la consulta, y la model card se limita a metadatos de la herramienta de cuantizacion.

Un dato relevante para la evaluacion: el campo de parametros totales en safetensors reporta 76.660.077, muy inferior a los 28B que sugiere el nombre del modelo. Esto indica que el modelo base no esta disponible en formato safetensors completo en el repositorio o que el dato es inconsistente con la denominacion. Cualquier evaluacion de capacidades debe tomarse con cautela hasta verificar el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con ~3B activos, sin confirmar) |
| Parametros totales | 76.660.077 segun safetensors del repo (inconsistente con el "28B" del nombre) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base. El nombre "HexaQwen4-28B-A3B" sugiere una posible mezcla de expertos (MoE) con 28B parametros totales y aproximadamente 3B activos, y una posible relacion con la familia Qwen, pero ninguno de estos extremos esta confirmado por el autor. El repositorio es unicamente un conjunto de cuantizaciones GGUF generadas con la herramienta de mradermacher, que aplica cuantizacion ponderada por importancia (imatrix) sobre los pesos del modelo base FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones arquitectonicas. La model card solo contiene metadatos de la conversion (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista de cuantizaciones generadas.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No hay confirmacion de soporte de tool calling ni function calling.
- No hay confirmacion de capacidades de agente o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modo de razonamiento (thinking), vision o audio.
- El unico uso verificable es la inferencia de texto en formato GGUF mediante llama.cpp y herramientas compatibles.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones de baja precision (IQ1_S, IQ2_XXS, Q2_K) permiten ejecutar el modelo en equipos con poca VRAM o RAM, aunque con perdida de calidad notable en esos niveles.
- Despliegue en CPU con llama.cpp: los formatos Q4_K_M y Q5_K_M ofrecen un equilibrio razonable entre tamano y fidelidad para servidores sin GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes, lo que permite medir el impacto de la cuantizacion en la calidad de salida sobre el mismo modelo base.
- Prototipado de pipelines de generacion de texto: util para probar integraciones con llama.cpp, Ollama u otros runners GGUF antes de comprometerse con un modelo mayor.
- Fine-tuning posterior sobre el modelo base: al existir cuantizaciones, se puede usar el modelo base (si esta disponible) para ajuste y luego cuantizar de nuevo con el mismo flujo.
- Investigacion sobre degradacion por cuantizacion: util para estudiar como afectan IQ1/IQ2 frente a Q5/Q6 en tareas concretas, siempre que se disponga de un conjunto de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que el tamano real de los pesos no cuadra con el nombre del modelo. El repo pesa 0.3 GB, lo que sugiere que las cuantizaciones incluidas son parciales o que el modelo base es mucho menor de lo que indica el nombre.
- GPU recomendadas: no disponible. Para un modelo de 28B en Q4_K_M se necesitarian aproximadamente 16-18 GB de VRAM, pero este dato no se puede confirmar con la informacion del repositorio.
- Cabe en GPU de consumo: no confirmable. Si el modelo real es de ~76M parametros (dato de safetensors), cabria en cualquier GPU moderna; si es de 28B, requeriria GPUs de 24 GB o superiores en cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui, LM Studio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF | no confirmado (nombre sugiere 28B/A3B; safetensors reporta ~76M) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Modelo base FahadPrimeX-HexaQwen4-28B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido. No usar en produccion sin aclarar este punto con el autor.
- El dato de parametros totales en safetensors (76.660.077) es incompatible con el "28B" del nombre del modelo; existe riesgo de que el repositorio no contenga el modelo que su nombre indica.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- La model card no documenta idiomas, contexto, capacidades ni sesgos; no se puede evaluar su idoneidad para tareas concretas.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ2_XXS) degradan notablemente la calidad y no son recomendables para uso serio.
- Riesgo de alucinacion y sesgos: no evaluable con la informacion disponible.
- El autor del repositorio (mradermacher) es un cuantizador, no el entrenador del modelo; la responsabilidad sobre el comportamiento recae en el modelo base.
- No se debe asumir que el modelo soporta tool calling, agentes o razonamiento multi-paso sin verificacion empirica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF
- Modelo base referenciado: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B
