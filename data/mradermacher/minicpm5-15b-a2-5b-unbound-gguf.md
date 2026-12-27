# mradermacher/MiniCPM5-15B-A2.5B-Unbound-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 15.002.556.640 parámetros totales y aproximadamente 2,5 mil millones de parámetros activos, según se deduce de la nomenclatura del propio modelo. Se trata de una variante "Unbound" o "uncensored" publicada por nokeepai (nokeep-labs) sobre la arquitectura MiniCPM5, orientada a generación de código, razonamiento y escritura creativa sin las restricciones de alineación habituales. Esta ficha concreta corresponde a la cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y otras herramientas compatibles con GGUF.

La relevancia de esta versión radica en que ofrece una ventana de cuantizaciones estáticas desde 5,7 GB (Q2_K) hasta 16,1 GB (Q8_0), lo que posibilita desplegar un modelo MoE de 15B con solo ~2,5B de parámetros activos en GPUs de consumo de 12-24 GB de VRAM. El modelo se distribuye bajo licencia Apache 2.0, lo que elimina las restricciones de uso comercial que afectan a otros modelos "uncensored", y soporta inglés, chino y capacidades multilingües según las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia MiniCPM5 |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2,5B (según nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización estática de safetensors originales) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura de mezcla de expertos (MoE) perteneciente a la familia MiniCPM5, con 15,002 mil millones de parámetros totales repartidos entre expertos y aproximadamente 2,5 mil millones activados por token, según indica el sufijo "A2.5B". Esta configuración permite obtener la capacidad de representación de un modelo de 15B manteniendo el coste computacional de inferencia de uno de ~2,5B, lo que se traduce en mayor throughput y menor latencia que un modelo denso equivalente.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o supervisión específica. La etiqueta "uncensored" y el nombre "Unbound" sugieren que el ajuste de alineación fue reducido o eliminado respecto a la variante base MiniCPM5, y las etiquetas "thinking" indican soporte de modo de razonamiento extendido (etiquetas think en la model card del modelo base, no incluidas en esta ficha GGUF). La cuantización realizada por mradermacher emplea cuantización estática (quantize_version 2) con `output_tensor_quantised: 1`, sin imatrix; existe una versión con cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generación de texto en inglés y chino, con soporte multilingüe adicional.
- Razonamiento avanzado mediante modo de pensamiento (etiquetas think, según las etiquetas del repositorio).
- Generación de código y asistencia en programación (etiqueta "coding").
- Escritura creativa sin restricciones de alineación (etiqueta "creative-writing").
- Conversación multi-turno (etiqueta "conversational").
- Capacidad de razonamiento explícito y resolución de problemas complejos.
- Integración con endpoints compatibles (etiqueta "endpoints_compatible").
- Soporte de cuantización GGUF para despliegue local.

## Casos de uso

- Generación de código en entornos locales de desarrollo: con cuantizaciones Q4_K_M de 9,2 GB, el modelo puede ejecutarse en una RTX 4070 o superior para autocompletar y revisar código sin enviar datos a servicios externos.
- Asistencia de razonamiento en investigación: el modo de pensamiento permite descomponer problemas matemáticos o lógicos paso a paso en un entorno offline.
- Escritura creativa sin filtros: para proyectos editoriales que requieren narrativa sin las restricciones de moderación de los modelos alineados.
- Despliegue en servidores con vLLM o llama.cpp para servir consultas concurrentes aprovechando los ~2,5B de parámetros activos del MoE.
- Prototipado de agentes conversacionales multi-turno en sistemas con GPU de 16-24 GB de VRAM.
- Evaluación comparativa de modelos MoE frente a densos del mismo tamaño en tareas de generación de código y texto.
- Inferencia en entornos con restricciones de memoria: la cuantización Q2_K (5,7 GB) permite ejecutar el modelo en GPUs con 8 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K ~6 GB, Q4_K_M ~10 GB, Q8_0 ~17 GB (más overhead de contexto K/V).
- GPUs recomendadas: RTX 3060 12GB o superior para Q4_K_M; RTX 4090 (24 GB) para Q6_K y Q8_0; A100 o H100 para servir con alta concurrencia.
- Cabe en GPUs de consumo: sí, desde RTX 3060/4060 (12 GB) con cuantizaciones Q4 y desde GPUs de 8 GB con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo original en safetensors), ENDpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles de forma publicada; el hecho de que solo ~2,5B parámetros estén activos sugiere un throughput superior a un modelo denso de 15B.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound-GGUF (este) | 15,0B | ~2,5B | no disponible | Apache 2.0 | GGUF estático |
| MiniCPM5-15B-A2.5B-Unbound (base) | 15,0B | ~2,5B | no disponible | Apache 2.0 | safetensors |
| MiniCPM5-15B-A2.5B-Unbound-i1-GGUF | 15,0B | ~2,5B | no disponible | Apache 2.0 | GGUF con imatrix |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada. Como alternativa habitual en la categoría MoE de ~15B están modelos del estilo Qwen2-MoE o Mixtral, pero no se aportan datos de estos en la información disponible; por tanto, la comparativa numérica no está disponible.

## Limitaciones y advertencias

- El modelo está etiquetado como "uncensored" y "unbound": puede generar contenido sensible o inapropiado; debe usarse con sistemas de moderación adicionales en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos publicados de mitigación específica.
- Los sesgos heredados del dataset de entrenamiento del modelo base no están documentados.
- La longitud de contexto no está especificada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- No se han publicado benchmarks oficiales, por lo que su rendimiento relativo frente a otros modelos no está verificado.
- El modelo base original se distribuye en safetensors; esta versión GGUF es una cuantización de terceros, por lo que la fidelidad de la cuantización a la versión original no está garantizada (cuantización estática sin imatrix puede degradar la calidad en Q2/Q3).
- Aunque la arquitectura MoE reduce el coste de cómputo por token, el espacio de memoria debe contener todos los expertos (15B parámetros), lo que limita el despliegue en GPUs por debajo de 8 GB incluso con Q2.
- No se especifica compatibilidad con herramientas de function calling nativas ni con formatos de chat específicos; el pipeline aparece como "no disponible".

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Versión con cuantizaciones imatrix: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Página de overview de cuantizaciones: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Unbound-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
