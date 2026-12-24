# mradermacher/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion-GGUF

## Resumen
Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Nexesenex/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion, un modelo de 70,5 mil millones de parametros obtenido mediante tecnicas de merge (mergekit) a partir de la familia Llama 3.x y sometido a un proceso de "abliteration" para eliminar los rechazos de seguridad. El modelo base combina componentes de la familia Llama 3.x (incluyendo la version 3.3 segun la nomenclatura) para producir un modelo conversacional en ingles orientado a generacion libre de texto.

La ficha cubre exclusivamente la version GGUF publicada por mradermacher, que ofrece cuantizaciones desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), incluyendo variantes K-quant e IQ. Con 54 descargas y 0 likes en el momento de la publicacion, se trata de un artefacto de nicho orientado a usuarios que necesitan ejecutar un modelo de 70B con llama.cpp u otros motores compatibles con GGUF en hardware local o servidores modestos.

La informacion disponible es limitada: la model card no documenta la licencia, la longitud de contexto original, los datos de entrenamiento ni el pipeline. Cualquier dato no presente en la model card se marca en esta ficha como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Llama 3.x (fusion via mergekit); detalles concretos no disponibles |
| Parametros totales | 70.554.230.848 |
| Parametros activos | no disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (2 partes), Q8_0 (2 partes); imatrix en repositorio separado |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones de un modelo base en formato transformers) |

## Arquitectura y entrenamiento
El modelo procede de una fusion (merge) realizada con mergekit, segun las etiquetas de la model card del repositorio base. La nomenclatura "Llama_3.x_70b" y "L3.3" sugiere una combinacion de pesos de modelos de la familia Llama 3.x de 70B, seguida de un proceso de abliteration (eliminacion de la direccion de rechazo en los pesos) para reducir las negativas del modelo a ciertas peticiones. No se dispone de detalles sobre las capas, el numero de cabezas de atencion, el tipo de atencion ni los pesos exactos de la fusion.

No hay informacion en la model card sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO en una fase posterior. El repositorio de mradermacher solo documenta el proceso de cuantizacion (quantize_version 2, output_tensor_quantised 1) y las variantes GGUF generadas. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en ingles, segun el tag "conversational" y el pipeline indicado.
- Modelo base de tipo Llama 3.x: cabria esperar capacidades de razonamiento, codigo y matematicas propias de la familia, pero no se documentan resultados que lo confirmen en la model card.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas a ingles ("en" en los metadatos).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.
- El proceso de abliteration sugiere una reduccion de rechazos en contenido sensible, aunque no se documenta el alcance exacto.

## Casos de uso
- Generacion de texto creativo sin restricciones: el modelo, al haber sido abliterated, es adecuado para proyectos de escritura libre (ficcion, guiones) donde se quieren minimizar los rechazos sistematicos, siempre que el usuario asuma las implicaciones eticas y legales.
- Ejecucion local en estaciones de trabajo con VRAM limitada: las cuantizaciones Q4_K_S (40,4 GB) y Q4_K_M (42,6 GB) permiten ejecutar un modelo de 70B en una o dos GPU de 24 GB o en un servidor con memoria unificada, usando llama.cpp.
- Despliegue en servidores con GGUF y llama.cpp: al estar disponible en formato GGUF, se puede servir mediante llama.cpp, Ollama o motores compatibles sin necesidad de convertir pesos desde transformers.
- Investigacion sobre efectos de la abliteration: comparar el comportamiento de esta fusion abliterated frente al modelo Llama 3.x original para estudiar cambios en seguridad, sesgos y calidad.
- Generacion de codigo (hipotesis): si la base Llama 3.x conserva capacidades de programacion, podria usarse para autocompletado local, pero no hay benchmarks que lo respalden.
- Experimentos academicos de fusión de modelos: el repositorio base (mergekit) sirve como caso de estudio de fusiones de 70B y cuantizacion posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_M ~50,1 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB. A estos tamanos hay que sumar overhead de contexto (KV cache), que no se puede calcular sin conocer la longitud de contexto.
- GPU recomendadas: una o dos A100 80 GB, H100 80 GB, o configuraciones multi-GPU con 24 GB (por ejemplo, 2x RTX 4090) para cuantizaciones Q4_K; Q8_0 requiere ~80 GB o mas.
- Cumple en consumer GPU: no en una unica RTX 4090 (24 GB) para cuantizaciones Q4 o superiores; las cuantizaciones Q2_K y Q3_K_S podrian caber en una RTX 3090/4090 con memoria offload parcial o en un sistema con memoria unificada (por ejemplo, Apple Silicon con 64-128 GB unificados o configuraciones similares).
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF. No se recomienda vLLM o TGI para los ficheros GGUF directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este (Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion-GGUF) | 70,5B | no disponible | no disponible | GGUF | Hugging Face (54 descargas) |
| Llama 3.3 70B (Meta) | 70B | no disponible en la informacion | Llama 3.x Community License | safetensors, GGUF (comunidad) | Hugging Face |
| Otras fusiones abliterated de 70B (p. ej. variantes de la comunidad) | ~70B | no disponible | variada | GGUF, safetensors | Hugging Face |

No se dispone de datos suficientes para una comparativa de rendimiento cuantitativa entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: al derivar de Llama 3.x en ingles, hereda sesgos linguisticos y culturales del modelo original; no se documenta una evaluacion de sesgos tras la abliteration.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 70B; no hay evidencia en la model card de mitigaciones.
- Limitacion de idioma: solo ingles ("en"); no se garantiza el rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia no esta indicada en la model card; el usuario debe verificar la licencia del modelo base (Llama 3.x tiene una licencia comunitaria con condiciones de uso comercial) antes de desplegar en produccion.
- Caveat de abliteration: la eliminacion de rechazos puede degradar la calidad en tareas que requieren seguridad o precision, y aumenta el riesgo de generar contenido danino; no se recomienda en entornos de produccion orientados al publico sin filtros adicionales.
- Contexto no documentado: se desconoce la longitud de contexto original, lo que impide planificar despliegues con ventanas extensas.
- Repositorio con bajo uso: 54 descargas y 0 likes sugieren poca validacion por parte de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Llama_3.x_70b_DoppelGutenberg-L3.3_abliterated_fusion-GGUF
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
