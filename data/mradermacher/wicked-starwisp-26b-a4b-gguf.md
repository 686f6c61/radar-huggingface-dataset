# mradermacher/Wicked-Starwisp-26B-A4B-GGUF

## Resumen

Wicked-Starwisp-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Wicked-Starwisp-26B-A4B, un modelo de lenguaje de 25.971.339.550 parametros totales desarrollado originalmente por armstrong64 y cuantizado por mradermacher. El modelo base es un merge construido con mergekit a partir de arquitectura gemma4, orientado a escritura creativa y conversacion en ingles, con la particularidad de emplear un "untied head" (cabeza de salida no atada a los embeddings de entrada).

La relevancia de esta publicacion radica en que ofrece el modelo en una bateria de cuantizaciones GGUF (desde Q2_K de 10,9 GB hasta Q8_0 de 27,7 GB) que permiten ejecutarlo en hardware de consumo mediante llama.cpp y derivados, algo inviable con los pesos completos en precision original. El sufijo A4B del nombre sugiere una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parametros activos, aunque este dato no se confirma de forma explicita en la informacion disponible.

El repositorio acumula 2.086 descargas y un total de 187,7 GB, lo que refleja el conjunto completo de ficheros cuantizados publicados. No se dispone de informacion sobre la licencia ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo gemma4 con cabeza de salida no atada (untied-head); posible mezcla de expertos segun el sufijo A4B (no confirmado) |
| Parametros totales | 25.971.339.550 |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

El modelo base Wicked-Starwisp-26B-A4B es un merge generado con mergekit, lo que implica que sus pesos se obtuvieron combinando varios modelos fuente mediante tecnicas de fusion de pesos, no mediante un entrenamiento desde cero documentado. La etiqueta gemma4 indica que la arquitectura subyacente sigue la familia Gemma 4 de Google, y la etiqueta untied-head senala que la matriz de proyeccion de salida no comparte pesos con la matriz de embeddings de entrada, una configuracion que suele mejorar la calidad en tareas generativas a costa de incrementar el numero de parametros.

El sufijo A4B apunta a un diseno de mezcla de expertos con unos 4.000 millones de parametros activos sobre un total de casi 26.000 millones, lo que permitiria un coste de inferencia cercano al de un modelo de 4B. Sin embargo, la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1) y se ofrece tambien una variante con imatrix para mejorar la calidad de las cuantizaciones bajas.

## Capacidades

- Generacion de texto en ingles con enfasis en escritura creativa y conversacion, segun las etiquetas creative-writing y conversational.
- Razonamiento y generacion de codigo: no documentado de forma explicita en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Capacidad especial: cabeza de salida no atada (untied-head), que puede favorecer la diversidad y calidad de la generacion.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.

## Casos de uso

- Escritura creativa asistida: el modelo esta etiquetado especificamente para creative-writing, por lo que puede emplearse en generacion de relatos, dialogos y borradores narrativos en ingles, ejecutandose en local con cuantizaciones Q4_K_M o Q5_K_M de 17,3 y 19,7 GB respectivamente.
- Generacion de conversaciones multi-turno: la etiqueta conversational y el formato GGUF permiten desplegarlo en chatbots locales en ingles mediante llama.cpp u Ollama, con coste de inferencia reducido si se confirma la naturaleza MoE de ~4B activos.
- Prototipado en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q2_K (10,9 GB) y Q3_K_S (12,6 GB) caben en GPUs de consumo de 12-16 GB de VRAM, facilitando pruebas de concepto locales.
- Fine-tuning o evaluacion comparativa de merges: al ser un modelo de fusion, resulta util como referencia en experimentos de mergekit para estudiar el efecto del untied-head y de la mezcla de expertos en la calidad generativa.
- Servicio de inferencia compatible con endpoints: la etiqueta endpoints_compatible permite integrarlo en infraestructuras que exponen la API de Hugging Face, por ejemplo para aplicaciones de generacion de texto en ingles.
- Analisis de calidad de cuantizaciones: el repositorio publica once variantes GGUF con notas de calidad (Q4_K_S y Q4_K_M marcadas como "fast, recommended", Q6_K como "very good quality"), lo que lo convierte en un caso practico para medir el compromiso entre tamano y fidelidad en modelos de ~26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,9 GB (Q2_K) y 27,7 GB (Q8_0) solo para los pesos; hay que anadir el espacio de la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q8_0 o Q6_K, GPUs de 24-32 GB como RTX 4090, A6000 o A100 40GB; para Q4_K_M (17,3 GB) o Q5_K_M (19,7 GB), RTX 4090 de 24 GB o A100/H100 en entornos de servidor.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con Q3_K_L (14,2 GB) o IQ4_XS (14,6 GB), y en tarjetas de 12 GB con Q2_K (10,9 GB) o Q3_K_S (12,6 GB), con margen reducido para la cache KV.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio), servidores compatibles con la API de Hugging Face por la etiqueta endpoints_compatible; vLLM y TGI no estan documentados para este repositorio GGUF.
- Latencia y throughput estimados: no disponible. Si se confirma la arquitectura MoE con ~4B activos, el throughput seria sustancialmente mayor que el de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Starwisp-26B-A4B-GGUF | 25,97B totales (~4B activos segun sufijo, sin confirmar) | no disponible | sin benchmarks publicados | no disponible | GGUF en Hugging Face (mradermacher) |
| Gemma 2 27B | 27B densos | 8K tokens | benchmarks publicados por Google | Gemma Terms of Use | pesos oficiales y GGUF de terceros |
| Mistral Small 24B | 24B densos | 32K-128K segun version | benchmarks publicados | Apache 2.0 en versiones recientes | pesos oficiales y GGUF |
| Qwen2.5 32B | 32B densos | 128K | benchmarks publicados | Apache 2.0 (mayoria de variantes) | pesos oficiales y GGUF |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado, y las alternativas se incluyen por proximidad de tamano y disponibilidad en GGUF. La principal diferencia es que Wicked-Starwisp es un merge comunitario sin licencia declarada, frente a los modelos oficiales con licencias explicitas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor del modelo base (armstrong64) antes de usarlo en produccion.
- Modelo de fusion (merge): los merges comunitarios suelen presentar comportamientos menos predecibles que los modelos entrenados de forma oficial, con mayor riesgo de alucinacion y de degeneracion en contextos largos.
- Solo ingles: no hay soporte multilingue declarado, lo que limita su uso en castellano u otros idiomas.
- Longitud de contexto no documentada: no se conoce la ventana maxima real, lo que dificulta planificar aplicaciones con contexto largo.
- Sin benchmarks publicados: no existe evidencia cuantitativa de calidad frente a modelos comparables.
- Cuantizaciones bajas (Q2_K, Q3_K_S): la propia model card advierte de calidad inferior en Q3_K_M ("lower quality") y la grafica de perplejidad de ikawrakow muestra degradacion en cuantizaciones pequenas; para produccion se recomienda Q4_K_M o superior.
- Arquitectura MoE no confirmada: el sufijo A4B sugiere parametros activos reducidos, pero sin documentacion oficial no debe asumirse ese rendimiento en planificacion de capacidad.
- Fecha de creacion futura en metadatos (2026-12-25): posible inconsistencia en los metadatos del Hub que conviene verificar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wicked-Starwisp-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Wicked-Starwisp-26B-A4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Wicked-Starwisp-26B-A4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Wicked-Starwisp-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
