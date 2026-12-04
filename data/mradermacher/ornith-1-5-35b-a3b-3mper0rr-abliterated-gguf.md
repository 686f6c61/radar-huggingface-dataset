# mradermacher/Ornith-1.5-35B-A3B-3MPER0RR-abliterated-GGUF

## Resumen

Ornith-1.5-35B-A3B-3MPER0RR-abliterated-GGUF es la distribucion en formato GGUF del modelo Ornith-1.5-35B-A3B-3MPER0RR-abliterated, publicada por el cuantizador mradermacher. El modelo original, alojado bajo el identificador 3MPER0RR/Ornith-1.5-35B-A3B-3MPER0RR-abliterated, es un modelo de lenguaje de tipo Mixture of Experts (MoE) con aproximadamente 34.660 millones de parametros totales y alrededor de 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El sufijo abliterated indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir los comportamientos de negativa del modelo alineado original.

La relevancia de esta publicacion es practica: mradermacher ofrece una bateria completa de cuantizaciones estaticas en GGUF (desde Q2_K hasta Q8_0, incluyendo variantes IQ4_XS y K-quants de distinto tamano), lo que permite ejecutar un modelo MoE de 35B en hardware de consumo mediante llama.cpp y derivados. Ademas, el repositorio incluye ficheros mmproj, lo que sugiere capacidad multimodal (vision) en el modelo base, aunque la model card no lo documenta en detalle.

La licencia es MIT, lo que facilita el uso comercial y la redistribucion. El unico idioma declarado es el ingles. No se dispone de informacion sobre la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun el sufijo A3B del nombre; detalles no disponibles |
| Parametros totales | 34.660.610.688 (34,66 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en safetensors |
| Tamano del repositorio | 238,6 GB |
| Libreria declarada | transformers |
| Pipeline | no disponible |
| Descargas | 731 |
| Fecha de creacion | 2026-09-17 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que se trata de un modelo de arquitectura Mixture of Experts con 34,66 mil millones de parametros totales y, por el sufijo A3B, aproximadamente 3 mil millones de parametros activos por token. No se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento, la dimension de las capas, el numero de cabezas de atencion ni el tipo de atencion (completa, lineal o hibrida). Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion.

El calificativo abliterated indica que el modelo original paso por un proceso de ablacion de la direccion de rechazo en el espacio de activaciones, una tecnica que elimina quirurgicamente la direccion que media en las respuestas de negativa, reduciendo la tendencia del modelo a declinar peticiones. Esta intervencion no reentrena los pesos de forma convencional, sino que modifica los pesos en las capas afectadas. El repositorio incluye ficheros mmproj (multi-modal projection) en Q8_0 y f16, lo que sugiere que el modelo base incorpora un codificador visual; sin embargo, la model card no describe esta capacidad ni su entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Razonamiento y generacion de codigo: capacidad esperable en un modelo de esta familia, aunque no confirmada por benchmarks publicados en la informacion disponible.
- Capacidad multimodal probable (vision) por la presencia de ficheros mmproj, no documentada en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking explicito: no documentado en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en ingles: el modelo puede mantener dialogos multi-turno con un coste de inferencia reducido gracias a sus aproximadamente 3 mil millones de parametros activos, lo que lo hace viable en entornos con presupuesto de computo limitado.
- Generacion de codigo en pipelines de desarrollo: con cuantizaciones Q4_K_M o Q5_K_M (20-25 GB) puede desplegarse en estaciones de trabajo con GPU de 24 GB y usarse para autocompletado y generacion de tests.
- Prototipado de agentes con tool calling: si el modelo base soporta function calling (no confirmado), las cuantizaciones Q8_0 permiten iterar rapidamente en local antes de pasar a produccion.
- Analisis de documentos e imagenes: la presencia de ficheros mmproj sugiere que puede procesar entradas visuales junto a texto, util para extraccion de informacion de capturas o diagramas en flujos internos.
- Experimentacion en investigacion sobre alineacion: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, comparandolo con el modelo original para analizar sesgos y mecanismos de negativa.
- Despliegue en hardware de consumo: las cuantizaciones Q2_K (13 GB) y Q3_K_S (15,3 GB) caben en GPU de 16 GB o en configuraciones CPU+GPU, permitiendo ejecutar un MoE de 35B en equipos de gama alta domestica.
- Generacion de contenido creativo sin restricciones de rechazo: util en entornos editoriales o de ficcion donde las negativas del modelo alineado resultan un obstaculo, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~13 GB; Q3_K_S ~15,3 GB; Q3_K_M ~16,9 GB; Q3_K_L ~18,2 GB; IQ4_XS ~19 GB; Q4_K_S ~20 GB; Q4_K_M ~21,3 GB; Q5_K_S ~24,1 GB; Q5_K_M ~24,8 GB; Q6_K ~28,6 GB; Q8_0 ~37 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; RTX 3090 (24 GB) para las mismas cuantizaciones; A100 40 GB o H100 para Q8_0 y contextos largos; GPU de 16 GB (RTX 4080, 4060 Ti 16 GB) para Q2_K y Q3_K_S.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M y en GPU de 16 GB con Q2_K/Q3_K_S. Las cuantizaciones Q6_K y Q8_0 requieren 32-40 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (etiqueta declarada) y servidores compatibles con la API de OpenAI (endpoints_compatible). Para el modelo original en safetensors, vLLM y transformers.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 3 mil millones de parametros activos, el coste por token deberia ser notablemente inferior al de un modelo denso de 35B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-3MPER0RR-abliterated (este) | 34,66 mil millones | ~3 mil millones (inferido) | no disponible | MIT | GGUF, safetensors |
| Modelo denso de 32B (referencia generica) | 32 mil millones | 32 mil millones | no disponible | variable | GGUF, safetensors |
| MoE de ~30B con ~3B activos (referencia generica) | ~30 mil millones | ~3 mil millones | no disponible | variable | GGUF, safetensors |

No se dispone de datos de benchmarks ni de una comparativa verificada con modelos concretos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina total o parcialmente los mecanismos de rechazo del modelo alineado, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin advertencia. No es recomendable su uso directo en aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de factualidad ni sobre evaluaciones de veracidad en la informacion disponible.
- Idioma: solo se declara soporte de ingles. El rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificar experimentalmente el limite efectivo.
- Capacidad multimodal no documentada: los ficheros mmproj sugieren vision, pero la model card no describe su funcionamiento ni su calidad.
- Licencia MIT: permite uso comercial y modificacion, pero el autor del modelo original no ofrece garantias. La responsabilidad legal por el contenido generado recae en el desplegador.
- El repositorio ocupa 238,6 GB por incluir todas las cuantizaciones; conviene descargar unicamente el fichero necesario.
- No se documenta el proceso de cuantizacion mas alla de la lista de tipos; las cuantizaciones IQ y K-quants de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el rendimiento.
- Ausencia de benchmarks y de model card detallada del modelo original: la evaluacion previa a produccion debe hacerse de forma empirica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-3MPER0RR-abliterated-GGUF
- Modelo base original: https://huggingface.co/3MPER0RR/Ornith-1.5-35B-A3B-3MPER0RR-abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-3MPER0RR-abliterated-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Ornith-1.5-35B-A3B-3MPER0RR-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
