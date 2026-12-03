# mradermacher/Wicked-Stuff-26B-A4B-Final-i1-GGUF

## Resumen

Wicked-Stuff-26B-A4B-Final-i1-GGUF es la versión cuantizada en formato GGUF del modelo Wicked-Stuff-26B-A4B-Final, desarrollado originalmente por ReadyArt y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 25.230 millones de parámetros totales, orientado a generación de texto conversacional con énfasis en roleplay, contenido para adultos (NSFW/ERP), horror y violencia, según los tags declarados por el autor. La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parámetros activos, aunque este dato no está confirmado explícitamente en la información disponible.

El modelo está publicado bajo licencia Apache 2.0 y solo declara soporte para inglés. Su relevancia radica en que ofrece una alternativa cuantizada (con quants desde ~8,4 GB hasta ~22,7 GB) que permite ejecutar un modelo de 26B en hardware de consumo mediante llama.cpp y derivados, manteniendo las capacidades conversacionales del modelo base. La model card indica además que se trata de un modelo con capacidades de visión, cuyos ficheros mmproj se alojan en el repositorio de quants estáticos.

La cuantización utiliza el método i1 (imatrix) de mradermacher, que aplica una matriz de importancia para preservar mejor la calidad en tasas de compresión agresivas. El repositorio ocupa 301 GB e incluye 24 variantes de cuantización, desde IQ1_S hasta Q6_K, además del fichero imatrix para generar quants propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura "A4B"; detalles exactos no disponibles |
| Parametros totales | 25.233.142.046 (~25,23 B) |
| Parametros activos | ~4 B (inferido de "A4B"; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (metodo i1/imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la nomenclatura del modelo base ("26B-A4B"), que convencionalmente indica un modelo MoE de ~26.000 millones de parámetros totales con ~4.000 millones activos por token. No se especifican el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composición del dataset de entrenamiento. Tampoco se documentan fases de RLHF, DPO u otras técnicas de alineación.

La contribución técnica de esta ficha concreta es la cuantización i1 (imatrix) realizada por mradermacher sobre el modelo base de ReadyArt. Este método calcula una matriz de importancia a partir de datos de calibración y la usa para ponderar la cuantización, lo que mejora la retención de calidad frente a quants estáticos del mismo tamaño. La model card indica que se trata de un modelo con capacidad de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio de quants estáticos (Wicked-Stuff-26B-A4B-Final-GGUF).

## Capacidades

- Generación de texto conversacional multi-turno, con especial orientación a roleplay y narrativa interactiva.
- Contenido para adultos explícito (NSFW, ERP, erótico) según los tags del autor.
- Temáticas de horror y violencia explícita.
- Comportamiento "unaligned": el autor declara explícitamente que el modelo no está alineado con filtros de seguridad convencionales.
- Capacidad de visión declarada en la model card (ficheros mmproj en el repositorio estático), aunque no se detallan las capacidades concretas.
- Soporte de instrucciones (tag "instruct") y uso conversacional.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- Multilingüismo: solo inglés declarado.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo está entrenado y etiquetado específicamente para mantener personajes y narrativa multi-turno, lo que lo hace adecuado para aplicaciones de ficción interactiva y juegos de rol por texto.
- Narrativa de terror y ficción oscura: los tags de horror y violencia indican un ajuste hacia atmósferas y contenido explícito, útil para generación de relatos y guiones de género.
- Ficción erótica asistida: orientado a escritura de contenido adulto, un nicho donde los modelos alineados suelen rechazar la tarea.
- Simulación de personajes en entornos privados: despliegue local con llama.cpp u Ollama para aplicaciones de rol sin dependencia de API externa, aprovechando la licencia Apache 2.0.
- Investigación sobre alineación y seguridad: sirve como caso de estudio de modelo "unaligned" para analizar comportamientos, sesgos y riesgos en entornos controlados de laboratorio.
- Prototipado de chatbots temáticos para audiencias adultas: con las salvaguardas legales y de edad adecuadas, puede integrarse en plataformas de entretenimiento para adultos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite estudiar el impacto de la compresión en calidad conversacional con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del quant):
  - IQ1_S (~8,4 GB): cabe en GPUs de 8-10 GB con contexto corto.
  - IQ2_M (~10,5 GB) / Q2_K (~10,7 GB): GPUs de 12 GB (RTX 3060 12 GB, RTX 4070).
  - IQ3_M (~12,5 GB) / Q3_K_M (~13,4 GB): GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4080).
  - IQ4_XS (~14,0 GB) / Q4_K_M (~16,9 GB): GPUs de 16-24 GB (RTX 4090, A5000).
  - Q5_K_M (~19,2 GB) / Q6_K (~22,7 GB): GPUs de 24 GB (RTX 3090, RTX 4090, A10G, L4 en multi-GPU).
- GPU recomendadas: RTX 3060 12 GB para quants bajos; RTX 4090 o A100 40 GB para quants altos con contexto extendido.
- Cabe en GPU de consumo: sí, desde IQ1_S en adelante; los quants Q4_K_M y superiores requieren 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, llama-cpp-python y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si la arquitectura MoE es compatible.
- Latencia y throughput: no disponibles. Al ser un MoE con ~4 B activos (según nomenclatura), el throughput debería ser superior al de un denso de 26 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wicked-Stuff-26B-A4B-Final-i1-GGUF | ~25,2 B (MoE, ~4 B activos) | no disponible | Apache 2.0 | GGUF | Orientado a roleplay NSFW/ERP, solo inglés |
| Modelo base ReadyArt/Wicked-Stuff-26B-A4B-Final | ~25,2 B | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |
| Quants estaticos mradermacher/Wicked-Stuff-26B-A4B-Final-GGUF | ~25,2 B | no disponible | Apache 2.0 | GGUF | Misma base, cuantizacion estatica e incluye mmproj de vision |

No se dispone de información sobre modelos alternativos comparables de la misma categoría (roleplay NSFW sin alinear) con datos verificables de parámetros, contexto o rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Contenido explícito: el modelo está diseñado para generar material NSFW, erótico, de horror y violencia; no es apto para uso general ni para audiencias no adultas.
- Modelo "unaligned": no incorpora filtros de seguridad convencionales, por lo que puede producir contenido ofensivo, ilegal o dañino sin restricción. Requiere salvaguardas externas en cualquier despliegue.
- Riesgo elevado de alucinación: no se documentan evaluaciones de fidelidad factual; el enfoque en ficción y roleplay sugiere baja fiabilidad para tareas de precisión.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: la longitud de contexto no está publicada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto, violencia o difamación; la responsabilidad recae en el desplegador.
- Capacidad de visión: declarada pero no documentada; los mmproj están en otro repositorio y su funcionamiento no está verificado.
- Sin benchmarks: no hay métricas publicadas que permitan comparar su calidad objetivamente.
- Fecha de creación futura (2026): verificar la vigencia y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Wicked-Stuff-26B-A4B-Final-i1-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Quants estáticos (incluye mmproj): https://huggingface.co/mradermacher/Wicked-Stuff-26B-A4B-Final-GGUF
- Página de overview de mradermacher: https://hf.tst.eu/model#Wicked-Stuff-26B-A4B-Final-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2
