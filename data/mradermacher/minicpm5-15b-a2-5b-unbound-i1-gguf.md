# mradermacher/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher mediante cuantizacion con imatrix, del modelo base nokeepai/MiniCPM5-15B-A2.5B-Unbound. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun indica el nombre del modelo. La variante "Unbound" corresponde a un ajuste sin censura (uncensored) orientado a generacion creativa, razonamiento y programacion.

El modelo esta etiquetado como compatible con el ecosistema transformers y con endpoints, y se distribuye bajo licencia Apache 2.0. La relevancia de esta publicacion reside en que ofrece un amplio abanico de cuantizaciones GGUF (desde IQ1_S de 3,3 GB hasta Q6_K de 12,4 GB) que permiten ejecutar un MoE de 15.000 millones de parametros en hardware de consumo, algo inviable en precision completa. El repositorio ocupa 168,6 GB e incluye el fichero imatrix para generar cuantizaciones propias.

Las etiquetas del modelo apuntan a capacidades de codigo, razonamiento, escritura creativa y modo de razonamiento (etiquetas think), con soporte de ingles, chino y multilingue. No obstante, la model card disponible no detalla la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun etiquetas del modelo |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (segun nombre del modelo: A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizacion i1 con imatrix) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que permite un coste computacional de inferencia comparable a un modelo denso de ~2,5B pese a la capacidad de representacion de un modelo de 15B. La model card no proporciona detalles sobre el numero de expertos, la dimension del modelo, el numero de capas ni el mecanismo de enrutamiento.

Tampoco se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "Unbound" es un ajuste del modelo MiniCPM5-15B-A2.5B orientado a eliminar restricciones de contenido (uncensored), con enfasis en generacion creativa, razonamiento y programacion. La cuantizacion i1 de mradermacher emplea un fichero imatrix para ponderar las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think), segun las etiquetas del modelo.
- Generacion de codigo y tareas de programacion.
- Escritura creativa sin restricciones de contenido (uncensored).
- Capacidades multilingues con soporte para ingles, chino y otros idiomas.
- Ejecucion local mediante GGUF en llama.cpp, Ollama y otros motores compatibles.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Asistentes conversacionales locales: el modelo puede desplegarse en estaciones de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (~9,2 GB) o Q5_K_M (~10,8 GB), ofreciendo un asistente de chat privado sin dependencia de la nube.
- Generacion de codigo en entornos con restricciones de red: al ejecutarse en local con llama.cpp u Ollama, permite autocompletado y explicacion de codigo en maquinas sin conexion a internet, algo util en entornos air-gapped.
- Escritura creativa sin filtros: la variante Unbound esta orientada a generacion literaria y narrativa sin censura editorial, adecuada para proyectos de ficcion que requieren libertad de contenido.
- Prototipado de agentes y razonamiento multi-paso: el modo de pensamiento (etiquetas think) permite experimentar con cadenas de razonamiento en tareas de planificacion y resolucion de problemas, aunque requiere validacion empirica por falta de benchmarks publicados.
- Investigacion sobre cuantizacion MoE: el repositorio incluye el fichero imatrix y 25 cuantizaciones distintas, lo que lo convierte en un banco de pruebas para estudiar el impacto de la precision en el rendimiento de modelos MoE.
- Procesamiento bilingue ingles-chino: el soporte nativo de ambos idiomas permite tareas de traduccion y atencion al cliente en mercados angloparlantes y sinofonos con un unico modelo desplegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S ~3,3 GB; IQ2_M ~5,1 GB; IQ3_M ~6,8 GB; Q4_K_M ~9,2 GB; Q5_K_M ~10,8 GB; Q6_K ~12,4 GB. A estas cifras hay que anadir el contexto KV cache, no cuantificado en los datos disponibles.
- Al ser un MoE con ~2,5B parametros activos, el coste por token es inferior al de un modelo denso de 15B, lo que favorece el throughput en GPU de consumo.
- Cabe en GPU de consumo: RTX 3060 12 GB (Q4_K_M o Q5_K_M), RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB (Q6_K con contexto amplio). Las cuantizaciones IQ2/IQ3 caben en GPUs de 6-8 GB.
- GPU de datacenter recomendadas para mayor contexto y concurrencia: A100 40/80 GB, H100 80 GB, aunque el modelo puede servirse en GPUs mas modestas por su bajo numero de parametros activos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound-i1-GGUF | 15B | ~2,5B | no disponible | Apache 2.0 | GGUF |
| Modelo base nokeepai/MiniCPM5-15B-A2.5B-Unbound | 15B | ~2,5B | no disponible | Apache 2.0 | safetensors (presumible) |
| MiniCPM5-15B-A2.5B-Unbound-GGUF (cuantizaciones estaticas de mradermacher) | 15B | ~2,5B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento ni de contexto para comparar con alternativas de otros fabricantes (por ejemplo, otros MoE de tamano similar); la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo uncensored: la variante Unbound elimina filtros de contenido, lo que implica riesgo de generar contenido inapropiado o danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no hay benchmarks publicados que permitan estimar la fiabilidad factual del modelo.
- Contexto desconocido: la longitud de contexto no esta documentada, por lo que no se puede garantizar el rendimiento en tareas de contexto largo.
- Sesgos: no se documenta la composicion del dataset de entrenamiento ni los sesgos conocidos; el sesgo hacia ingles y chino puede degradar el rendimiento en castellano.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante Unbound pueden tener condiciones adicionales no reflejadas en la model card disponible.
- La cuantizacion i1 es una tecnica experimental de mradermacher; la calidad frente a cuantizaciones estaticas puede variar y no hay evaluaciones publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Modelo base: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f8
