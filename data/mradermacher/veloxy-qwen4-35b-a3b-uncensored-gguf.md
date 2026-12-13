# mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Veloxy-Qwen4-35B-A3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Veloxy-Qwen4-35B-A3B-Uncensored, publicado por mradermacher. Se trata de una variante "abliterated" y "uncensored" del modelo base Veloxy-Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE). El modelo esta pensado para ejecucion local mediante llama.cpp y herramientas compatibles con GGUF, y elimina los mecanismos de rechazo tipicos de los modelos alineados.

El nombre comercial indica una configuracion MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token (la designacion A3B), aunque el recuento real de safetensors del repositorio base asciende a 56.376.690.560 parametros totales. El repositorio GGUF ocupa 62,3 GB e incluye un suplemento multimodal (mmproj) en cuantizaciones Q8_0 y f16, lo que sugiere capacidad de vision ademas de texto.

La relevancia actual del modelo radica en su enfoque "kl-guarded" y "abliterated", orientado a desarrolladores que necesitan un modelo sin filtros de rechazo para tareas de investigacion, generacion creativa o evaluacion de seguridad. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones eticas de un modelo sin censura deben valorarse con cuidado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con suplemento multimodal mmproj en Q8_0 y f16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts sobre un transformer de la familia Qwen4, con un total de 56.376.690.560 parametros y aproximadamente 3.000 millones activos por token. La designacion "A3B" confirma el caracter MoE con enrutamiento disperso. El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y cuenta con una guarda KL ("kl-guarded") que pretende preservar la coherencia y la distribucion original del modelo mientras se eliminan los comportamientos de censura.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El repositorio GGUF es una cuantizacion estatica del modelo base zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored, generada con el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado cuantizaciones ponderadas ni imatrix para este modelo en el momento de la ficha.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y turco.
- Razonamiento y generacion de codigo (heredado de la familia Qwen4).
- Capacidad multimodal: el repositorio incluye suplementos mmproj (Q8_0 y f16), lo que indica soporte de entrada de vision ademas de texto.
- Comportamiento "uncensored" y "abliterated": ausencia de rechazos ante peticiones que los modelos alineados declinarian.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs tipo OpenAI.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de sistemas sin filtros de rechazo y comparar respuestas frente a variantes alineadas, gracias a su naturaleza abliterated y kl-guarded.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los modelos censurados suelen declinar; el formato GGUF permite ejecucion local.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_S (35,3 GB) facilita su ejecucion en equipos con suficiente VRAM o RAM, sin depender de APIs en la nube.
- Experimentacion multimodal: el suplemento mmproj habilita tareas de descripcion de imagenes y analisis visual combinado con texto en entornos de investigacion.
- Procesamiento de texto en turco e ingles: util para pipelines bilingues de traduccion, resumen o analisis de sentimiento en esos dos idiomas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (de Q2_K a f16) para medir el impacto de la compresion en la calidad de un modelo MoE de gran tamano.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para adaptaciones locales, aunque el fine-tuning sobre GGUF es limitado y requeriria los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia): Q4_K_S 35,3 GB, Q2_K aproximadamente 20-22 GB, Q8_0 aproximadamente 60 GB, f16 aproximadamente 113 GB.
- GPU recomendadas: para Q4_K_S se requiere al menos 40 GB de VRAM (A100 40GB, A100 80GB, H100) o descarga parcial a RAM del sistema; para cuantizaciones menores (Q2_K, Q3_K_S) podria caber en GPUs de 24 GB (RTX 3090, RTX 4090) con offloading parcial.
- En GPU de consumo: las cuantizaciones Q2_K y Q3_K_S son las unicas plausibles en tarjetas de 24 GB, con riesgo de degradacion de calidad; Q4_K_S y superiores no caben en consumer GPU de 24 GB sin offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un MoE con ~3.000 millones de parametros activos, el throughput por token deberia ser superior al de un modelo denso de 56.000 millones, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A3B-Uncensored-GGUF | 56,4 B | ~3 B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base original, referencia) | ~35 B (nominal) | ~3 B | no disponible | no disponible | safetensors |
| Modelos MoE uncensored de la familia Qwen (alternativas) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": puede generar contenido ofensivo, ilegal o danino sin rechazo; no apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que cuantifiquen su precision.
- Cobertura idiomatica limitada: solo ingles y turco declarados; el rendimiento en castellano no esta garantizado.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en un modelo MoE de este tamano.
- No hay cuantizaciones ponderadas ni imatrix disponibles, lo que limita la calidad de las cuantizaciones pequenas.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura conlleva riesgos legales y reputacionales segun la jurisdiccion y el contexto de despliegue.
- El recuento real de parametros (56,4 B) difiere del nominal del nombre (35B), lo que puede afectar a los requisitos de memoria reales frente a lo esperado.
- Sin datos de benchmarks, no es posible validar su calidad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored
- Pagina de descarga del autor: https://hf.tst.eu/model#Veloxy-Qwen4-35B-A3B-Uncensored-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
