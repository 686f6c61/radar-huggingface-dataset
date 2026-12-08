# mradermacher/Qwen3.5-9B-RP-Uncensored-GGUF

## Resumen

Qwen3.5-9B-RP-Uncensored-GGUF es una publicacion de cuantizaciones estaticas en formato GGUF del modelo Qwen3.5-9B-RP-Uncensored, un ajuste fino orientado a juegos de rol (RP) y sin censura, derivado de la familia Qwen3.5. El repositorio lo mantiene mradermacher, un autor habitual en la comunidad de cuantizacion GGUF, y toma como origen el modelo publicado por el usuario master-is-six. La ficha se refiere exclusivamente a la version cuantizada, que es la que esta disponible en este repositorio.

El dato de parametros totales registrado en los metadatos del repositorio (456.010.480) no es coherente con el nombre del modelo, que indica 9B, ni con el tamano del repositorio (1,5 GB), que corresponde a pesos cuantizados de un modelo mucho mayor. Esta discrepancia debe tratarse como una inconsistencia de metadatos y no como una especificacion fiable; no hay informacion en la model card que aclare el numero real de parametros del modelo base.

La relevancia de esta publicacion es practica: ofrece el modelo en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0, pasando por IQ4_XS y varias variantes K), lo que permite desplegarlo en hardware de consumo con llama.cpp u Ollama. No obstante, la ausencia de licencia declarada, de idiomas soportados y de datos de entrenamiento limita seriamente su evaluacion para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3.5; arquitectura no detallada en la model card) |
| Parametros totales | 456.010.480 segun metadatos del repo (inconsistente con la denominacion 9B; dato no fiable) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la model card proporcionada. Por la denominacion (Qwen3.5) se infiere que deriva de la familia Qwen3.5, pero no se confirma si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni se detalla el mecanismo de atencion. Tampoco se especifica la longitud de contexto nativa.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si hubo fases de ajuste supervisado, RLHF o DPO. El sufijo RP-Uncensored sugiere un ajuste fino orientado a roleplay y a la reduccion de rechazos en las respuestas, pero no hay informacion tecnica que lo respalde. El repositorio es exclusivamente de cuantizacion: los metadatos indican convert_type hf y quantize_version 2, es decir, un proceso de conversion y cuantizacion estatica a partir de los pesos originales en formato Hugging Face.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y narrativa, segun el proposito declarado del modelo base.
- Reduccion de rechazos y respuestas evasivas (variante "uncensored"), lo que implica menor alineamiento de seguridad.
- Soporte de conversaciones multi-turno, siempre que el contexto lo permita (longitud no documentada).
- Capacidades de codigo, matematicas, tool calling o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: no disponibles; no se declaran idiomas.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo esta ajustado para este fin y las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutarlo en GPU de consumo con llama.cpp, manteniendo coherencia en dialogos largos dentro de los limites de contexto del modelo base.
- Prototipado de personajes conversacionales: util para probar personalidades y estilos de respuesta sin depender de APIs externas, gracias a la disponibilidad de multiples niveles de cuantizacion que se adaptan a distintos presupuestos de VRAM.
- Generacion creativa de ficcion: el ajuste sin censura reduce las negativas a desarrollar tramas o dialogos sensibles, lo que resulta util en escritura creativa para adultos con las advertencias de contenido correspondientes.
- Experimentacion con cuantizaciones: el repositorio sirve como banco de pruebas para comparar calidad frente a tamano entre Q2_K, IQ4_XS, Q4_K_M y Q8_0 en un mismo modelo.
- Despliegue en entornos con recursos limitados: las variantes Q2_K y Q3_K_S permiten ejecucion en CPU o GPU con poca memoria, a costa de una perdida notable de calidad.
- Evaluacion de seguridad y alineamiento: al tratarse de un modelo sin censura, es util como caso de estudio para medir comportamientos no filtrados en pipelines de evaluacion de riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que el numero real de parametros no esta confirmado. El repositorio ocupa 1,5 GB en total, lo que sugiere que las cuantizaciones individuales son manejables en hardware modesto.
- GPU recomendadas: no disponibles; al ser formato GGUF, es compatible con ejecucion en CPU y en GPU mediante llama.cpp.
- GPU de consumo: previsiblemente compatible con tarjetas de 8-16 GB de VRAM en las cuantizaciones bajas y medias (Q2_K a Q4_K_M), aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, koboldcpp). vLLM y TGI no son la via natural para GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-GGUF (este) | no confirmado (metadatos inconsistentes) | no disponible | no disponible | GGUF | Cuantizaciones estaticas de un ajuste RP sin censura |
| Modelo base Qwen3.5-9B-RP-Uncensored | no disponible | no disponible | no disponible | safetensors (presumiblemente) | Origen de estas cuantizaciones |
| Alternativas RP sin censura de la familia Qwen | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables para comparar |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Los metadatos de parametros (456 millones) son incompatibles con la denominacion 9B y con el tamano del repositorio; no deben usarse para dimensionar infraestructura.
- Al ser una variante "uncensored", el modelo probablemente presenta un alineamiento de seguridad reducido, con mayor riesgo de generar contenido inapropiado, ofensivo o danino.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de datos de evaluacion.
- No se documentan idiomas soportados; el rendimiento en castellano es desconocido.
- No se documenta la longitud de contexto, lo que dificulta planificar conversaciones largas o tareas con documentos extensos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-9B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
