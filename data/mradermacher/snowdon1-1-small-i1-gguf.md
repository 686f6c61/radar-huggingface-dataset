# mradermacher/Snowdon1.1-Small-i1-GGUF

## Resumen

Snowdon1.1-Small-i1-GGUF es la version cuantizada en formato GGUF del modelo Snowdon1.1-Small, desarrollado por tri-fair-lab y cuantizado por mradermacher mediante el metodo i1 (imatrix). El modelo base esta orientado a la alineacion de valores y a la constitucion publica de IA, con etiquetas que mencionan model-steering y value-alignment, lo que sugiere un enfoque de entrenamiento centrado en el control del comportamiento del modelo mediante direcciones de activacion o ajuste de valores.

El modelo base cuenta con aproximadamente 35.500 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de ~35B. La cuantizacion i1-GGUF ofrece un amplio rango de variantes, desde IQ1_S (8,5 GB) hasta Q6_K (29,5 GB), permitiendo desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores con multiples aceleradores.

La relevancia de esta ficha radica en que permite evaluar rapidamente el modelo para tareas de conversacion en ingles con alineacion de valores controlada, y en que la disponibilidad de cuantizaciones GGUF facilita su integracion en entornos de inferencia local como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun la libreria transformers) |
| Parametros totales | 35.505.251.456 (~35,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_0, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors segun la libreria transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Snowdon1.1-Small en la informacion proporcionada. Los metadatos indican que se trata de un modelo de tipo transformer (libreria transformers) con aproximadamente 35,5B de parametros. Las etiquetas del modelo base (value-alignment, public-ai-constitution, model-steering) apuntan a un entrenamiento orientado a la alineacion de valores y al control del comportamiento mediante tecnicas de steering, probablemente con datos derivados de una constitucion publica de IA.

La cuantizacion i1-GGUF realizada por mradermacher emplea pesos ponderados con matriz de importancia (imatrix), una tecnica que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas. El repositorio incluye el fichero imatrix (0,5 GB) para que los usuarios puedan generar sus propias cuantizaciones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Alineacion de valores y steering de comportamiento, segun las etiquetas value-alignment y model-steering.
- Capacidad multimodal: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico Snowdon1.1-Small-GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en ingles con control de valores: el modelo puede gestionar dialogos multi-turno en ingles aplicando el comportamiento alineado con la constitucion publica de IA, adecuado para prototipos de asistentes cuyo comportamiento debe ajustarse a principios definidos.
- Investigacion en alineacion de valores: util para experimentar con tecnicas de model-steering y evaluar como la constitucion publica de IA influye en las respuestas del modelo en tareas de conversacion.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (22,2 GB) o IQ4_XS (19,7 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta con 24 GB de VRAM, facilitando pruebas sin infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 23 variantes de cuantizacion con fichero imatrix permite estudiar el compromiso entre tamano, velocidad y calidad en un modelo de ~35B.
- Generacion de texto en pipelines de investigacion: el formato GGUF es compatible con llama.cpp, lo que permite integrar el modelo en scripts de generacion por lotes para experimentos academicos en ingles.
- Demostraciones de modelos con vision: si el repositorio estatico incluye ficheros mmproj, el modelo puede emplearse en tareas de comprension de imagenes combinadas con texto, aunque la informacion disponible no detalla las capacidades visuales concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 9 GB (i1-IQ1_M) y 30 GB (i1-Q6_K) solo para los pesos; hay que anadir el espacio para el contexto KV, que depende de la longitud de contexto no disponible.
- GPU recomendadas: para las cuantizaciones Q4_K_M (22,2 GB) o IQ4_XS (19,7 GB), una RTX 4090 (24 GB) o A6000 (48 GB); para Q6_K (29,5 GB), una A100 40 GB o H100; para cuantizaciones de baja precision (IQ2, IQ3), GPUs de 16-24 GB como RTX 4080 o RTX 4090.
- Cabe en GPU de consumo: si, en cuantizaciones IQ1 a IQ3 y Q4_K_S (20,5 GB) en tarjetas de 24 GB; las cuantizaciones de menor tamano (8,5-16 GB) caben en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Snowdon1.1-Small-i1-GGUF | ~35,5B | no disponible | apache-2.0 | GGUF (i1) | Cuantizacion de Snowdon1.1-Small, orientado a value-alignment |
| Snowdon1.1-Small (base) | ~35,5B | no disponible | apache-2.0 | safetensors (transformers) | Modelo original de tri-fair-lab |
| Snowdon1.1-Small-GGUF (estatico) | ~35,5B | no disponible | apache-2.0 | GGUF (estatico) | Cuantizaciones estaticas del mismo modelo base |

No se identifican en la informacion proporcionada otros modelos de la misma categoria (value-alignment, ~35B, ingles) para una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado en ingles y orientado a una constitucion publica de IA concreta, puede reflejar los sesgos de dicha constitucion y del dataset de entrenamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo generativo de ~35B, existe riesgo de alucinacion, especialmente en cuantizaciones de baja precision (IQ1, IQ2, Q2_K).
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide garantizar conversaciones multi-turno largas.
- Restricciones de licencia: licencia apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base tri-fair-lab/Snowdon1.1-Small.
- Caveats para produccion: las cuantizaciones IQ1_S e IQ1_M estan marcadas por el autor como "for the desperate" y "mostly desperate", con calidad muy reducida; Q2_K_S esta marcada como "very low quality". Para produccion se recomienda Q4_K_M o superior. El repositorio ocupa 390,3 GB, por lo que la descarga completa no es practica; hay que seleccionar solo la variante necesaria. La model card advierte de que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico, no en este.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/Snowdon1.1-Small-i1-GGUF
- Modelo base: https://huggingface.co/tri-fair-lab/Snowdon1.1-Small
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Snowdon1.1-Small-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Snowdon1.1-Small-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
