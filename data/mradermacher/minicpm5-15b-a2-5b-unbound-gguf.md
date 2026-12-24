# mradermacher/MiniCPM5-15B-A2.5B-Unbound-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound es un modelo de lenguaje conversacional de arquitectura Mixture of Experts (MoE) con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun se deduce de la nomenclatura "15B-A2.5B". Se trata de una variante de la familia MiniCPM5 (desarrollada originalmente por OpenBMB y el Instituto de Tecnologia de Tsinghua) y en esta ocasion ha sido adaptada o reempaquetada por el usuario nokeepai con el sufijo "Unbound", y cuantizada a formato GGUF por mradermacher.

El repositorio proporcionado contiene exclusivamente los ficheros cuantizados en GGUF generados a partir del modelo original, con un total de 12 variantes de cuantizacion (desde Q2_K hasta Q8_0, pasando por x-f16 e IQ4_XS). El tamano del repositorio es de 14,2 GB y los metadatos del Hub indican 15.002.556.640 parametros de pesos completos.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 15B con solo 2,5B de parametros activos en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF, lo que reduce drasticamente los requisitos de VRAM frente a un modelo denso de tamano equivalente. No obstante, la ausencia de model card detallada, licencia explicita e idiomas declarados limita la evaluacion rigurosa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), inferida por la nomenclatura "15B-A2.5B" |
| Parametros totales | 15.002.556.640 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 2.500 millones (inferido del sufijo "A2.5B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de cuantizaciones), safetensors en el modelo base original |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (Mixture of Experts), tal como indica el sufijo "A2.5B" (parametros activos de 2,5B sobre un total de 15B). Este patron es caracteristico de la familia MiniCPM5 de OpenBMB, que emplea enrutamiento disperso para activar solo una fraccion de los parametros por token, reduciendo el coste computacional en inferencia sin sacrificar capacidad de representacion.

La model card del repositorio es practicamente inexistente: solo contiene comentarios HTML con metadatos de la herramienta de cuantizacion (quantize_version: 2, convert_type: hf, lista de quants generados) y una linea indicando que son "static quants" de https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO, ni sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Tampoco se detalla que modificaciones introduce el sufijo "Unbound" respecto al MiniCPM5 original.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables en la familia MiniCPM5, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints de inferencia: la etiqueta "endpoints_compatible" sugiere integracion con la Inference API de Hugging Face.

## Casos de uso

- Despliegue en hardware de consumo: al ser un MoE con 2,5B de parametros activos, las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM (RTX 3060, RTX 4070, RTX 4090) mediante llama.cpp u Ollama, manteniendo una calidad de generacion superior a la de un modelo denso de 3B.
- Asistente conversacional local: la etiqueta "conversational" y la ventana de contexto (no disponible) lo hacen adecuado para chatbots multi-turno en entornos sin conexion o con requisitos de privacidad, siempre que se valide la calidad real en castellano.
- Prototipado rapido de aplicaciones LLM: el formato GGUF y la disponibilidad de 12 niveles de cuantizacion permiten ajustar el compromiso calidad/velocidad segun el presupuesto de VRAM, algo util en entornos de desarrollo con recursos limitados.
- Inferencia en CPU o entornos edge: las cuantizaciones Q2_K y Q3_K_S reducen el peso a unos pocos GB, posibilitando ejecucion en servidores sin GPU o en dispositivos con memoria limitada, a costa de una mayor degradacion de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite a investigadores medir el impacto de cada esquema de cuantizacion sobre tareas concretas (razonamiento, codigo, generacion larga) sin necesidad de cuantizar manualmente.
- Integracion en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" facilita el uso del modelo a traves de la Inference API de Hugging Face o de servidores compatibles con la API de OpenAI (vLLM, llama.cpp server), simplificando la sustitucion en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye ninguna tabla de evaluacion (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia (15B totales, 2,5B activos): depende de la cuantizacion y del offload de expertos. Como referencia orientativa, Q4_K_M de un modelo de 15B ocupa aproximadamente 9-10 GB en disco y requiere VRAM similar si todos los pesos residen en GPU; con offload parcial de expertos a RAM, la VRAM necesaria puede reducirse a 6-8 GB.
- Cuantizaciones ligeras (Q2_K, Q3_K_S): aproximadamente 5-7 GB, aptas para GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070) o incluso para ejecucion parcial en CPU.
- Cuantizaciones medias (Q4_K_M, Q5_K_M): aproximadamente 9-11 GB, aptas para RTX 4080, RTX 4090 (24 GB) o GPUs de datacenter como A100 40 GB y H100.
- Cuantizaciones altas (Q6_K, Q8_0, x-f16): 12-30 GB, requieren RTX 4090, A100 40/80 GB o H100.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF o convirtiendo a safetensors), TGI (previa conversion). La etiqueta "endpoints_compatible" indica compatibilidad con la Inference API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser MoE con 2,5B activos, el throughput esperado es sustancialmente mayor que el de un modelo denso de 15B, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (GGUF) | 15B / ~2,5B | No disponible | No disponible | GGUF | Variante "Unbound" cuantizada por mradermacher |
| MiniCPM5-15B-A2.5B-Unbound (original) | 15B / ~2,5B | No disponible | No disponible | safetensors | Modelo base de nokeepai en el Hub |
| MiniCPM4 / MiniCPM3 (OpenBMB) | 0,5B-8B densos | 32K-128K (segun version) | Apache 2.0 o similar | safetensors, GGUF | Familia original de OpenBMB; no es MoE de 15B |
| Qwen3-30B-A3B | 30B / 3B | 32K-128K | Apache 2.0 | safetensors, GGUF | MoE comparable en filosofia, mayor tamano |
| DeepSeek-V2-Lite | 16B / 2,4B | 32K-128K | MIT (segun version) | safetensors, GGUF | MoE de tamano y activacion muy similares |

La comparativa con modelos de la misma categoria (MoE de ~15B con ~2,5B activos) situa a este modelo en la misma liga que DeepSeek-V2-Lite, aunque la falta de datos de benchmarks y de licencia impide una comparacion cuantitativa rigurosa. Frente a modelos densos de 7-8B, el MoE ofrece mayor capacidad total con un coste de inferencia similar al de un modelo de 3B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una variante "Unbound" sin model card detallada, no se documentan sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones de fidelidad publicadas en el repositorio.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados; no se puede garantizar un rendimiento adecuado en castellano sin validacion previa.
- Restricciones de licencia: la licencia no esta disponible en el repositorio. Antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base original (nokeepai/MiniCPM5-15B-A2.5B-Unbound) y del MiniCPM5 original de OpenBMB.
- Caveat importante: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es practicamente vacia; se trata de un artefacto recien publicado sin validacion comunitaria. La calidad de las cuantizaciones no ha sido verificada por terceros.
- El sufijo "Unbound" sugiere una modificacion (posiblemente fine-tuning o uncensoring) cuyas caracteristicas concretas no se documentan; esto puede implicar comportamientos distintos al MiniCPM5 original, incluida una menor alineacion de seguridad.
- Las cuantizaciones muy agresivas (Q2_K, Q3_K_S) pueden degradar significativamente la calidad en tareas de razonamiento y codigo; se recomienda Q4_K_M o superior para uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base original: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Familia MiniCPM de OpenBMB (referencia general): https://huggingface.co/openbmb
- Repositorio de llama.cpp (motor de inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Repositorio de Ollama (despliegue local): https://github.com/ollama/ollama
