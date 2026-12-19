# mradermacher/Llama_3.x_70b_Gutenberg-Doppel-L3.3-TDRussel-Storywriter_abliterated_fusion-GGUF

## Resumen

`Llama_3.x_70b_Gutenberg-Doppel-L3.3-TDRussel-Storywriter_abliterated_fusion-GGUF` es la version cuantizada en formato GGUF de un modelo fusionado (merge) de 70.554 millones de parametros construido sobre la familia Llama 3.x de 70B. Lo publica el usuario mradermacher, que actua como cuantizador: el modelo base es `Nexesenex/Llama_3.x_70b_Gutenberg-Doppel-L3.3-TDRussel-Storywriter_abliterated_fusion`, un merge realizado con mergekit que combina un ajuste orientado a escritura creativa (Storywriter, de T.D. Russel), un modelo derivado de la tradicion literaria de Project Gutenberg y una variante "abliterated" (sin rechazo de contenido) de Llama 3.3 70B.

El proposito del modelo es la generacion de narrativa y texto creativo en ingles sin las restricciones de rechazo tipicas de los modelos alineados, por lo que resulta relevante para proyectos de escritura asistida, generacion de ficcion y experimentacion con modelos sin censura. La ficha se centra en la version GGUF, que es la unica disponible en este repositorio y la que permite ejecutar el modelo con llama.cpp y derivados en hardware local.

No hay informacion publicada en la model card sobre el proceso de merge, los datos de entrenamiento ni resultados de evaluacion; los datos tecnicos proceden de los metadatos del Hub y de la tabla de cuantizaciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.x), fusionado con mergekit |
| Parametros totales | 70.554.280.000 (70,55B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repositorio de cuantizacion); modelo base en safetensors/transformers |
| Tamano del repositorio | 481,3 GB |
| Libreria | transformers |
| Descargas / likes | 120 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 70,55B de parametros de la familia Llama 3.x. No es un modelo entrenado desde cero, sino una fusion (merge) de varios modelos realizada con mergekit, segun las etiquetas del repositorio. El nombre indica que la fusion combina al menos tres componentes: un ajuste de escritura creativa (TDRussel-Storywriter), un componente derivado de Project Gutenberg (Gutenberg-Doppel) y una variante "abliterated" de Llama 3.3 70B, es decir, una version en la que se ha eliminado o reducido el comportamiento de rechazo mediante tecnicas de abliteracion de direcciones en el espacio de activaciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del merge (como hiperparametros, metodo de fusion o pesos por capa). El repositorio de mradermacher es exclusivamente de cuantizacion: convierte el modelo base a GGUF con cuantizaciones estaticas y ofrece un repositorio aparte con cuantizaciones ponderadas/imatrix (`-i1-GGUF`).

## Capacidades

- Generacion de texto en ingles, orientada a narrativa, ficcion y escritura creativa.
- Estilo literario derivado de los componentes Gutenberg y Storywriter, adecuado para prosa extensa.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que permite generar contenido que los modelos alineados suelen declinar.
- Conversacion multi-turno (etiqueta `conversational` en el Hub).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: solo ingles segun los metadatos.

## Casos de uso

- Escritura de ficcion asistida: el modelo puede continuar o generar capitulos y relatos en ingles con un estilo literario marcado, gracias a la combinacion de los componentes Storywriter y Gutenberg.
- Generacion de guiones y dialogos: su orientacion conversacional permite producir dialogos multi-turno para narrativa o videojuegos.
- Experimentacion con modelos sin censura: util para investigacion sobre alineacion, rechazo y comportamiento de modelos abliterated en entornos controlados.
- Prototipado de chat conversacional en local: al estar en GGUF, se puede desplegar con llama.cpp u Ollama en estaciones de trabajo con GPU suficiente.
- Generacion de contenido creativo en pipelines por lotes: la version Q4_K_M (42,6 GB) permite ejecutar inferencias en una sola GPU de 48 GB o en configuraciones multi-GPU.
- Fine-tuning o destilacion como base: al estar disponible el modelo base en transformers, se puede usar como punto de partida para ajustes especificos de dominio literario.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion para medir el impacto de la precision en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50,1 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; A100 40 GB, L40S 48 GB o RTX 6000 Ada para Q4_K_M y Q5; configuraciones multi-GPU (2x24 GB) para cuantizaciones medias.
- En GPU de consumo: Q4_K_M (42,6 GB) no cabe en una RTX 4090 de 24 GB; requeriria descarga parcial a RAM o dos GPU. Las cuantizaciones Q2_K y Q3_K_S podrian caber en 2x RTX 3090/4090 (48 GB combinados). En una sola RTX 4090 solo seria viable con cuantizaciones muy agresivas y offloading, con rendimiento degradado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de VRAM para pesos en bf16/fp16 (no disponible el requisito exacto, pero un 70B en fp16 ronda los 140 GB).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF) | 70,55B | no disponible | no disponible | GGUF | Merge abliterated orientado a escritura creativa, solo ingles |
| Llama 3.3 70B Instruct (Meta) | 70B | 128K | Llama 3.3 Community License | safetensors, GGUF | Modelo base alineado, multilingue, con benchmarks publicados |
| Llama 3.1 70B Instruct | 70B | 128K | Llama 3.1 Community License | safetensors, GGUF | Version anterior, ampliamente cuantizada y evaluada |
| Modelos de escritura creativa 70B (p. ej. ajustes Storywriter) | ~70B | variable | variable | safetensors, GGUF | Alternativas especializadas en narrativa, sin abliteracion |

La comparativa se limita a alternativas de la misma categoria (70B densos); no hay datos de rendimiento de este merge para comparar numericamente.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base deriva de Llama 3.x, cuya licencia comunitaria impone restricciones (umbral de usuarios mensuales, atribucion, politicas de uso aceptable).
- Modelo abliterated: la eliminacion del comportamiento de rechazo implica que puede generar contenido sensible, ofensivo o inseguro sin filtros; no es adecuado para despliegues de cara al publico sin moderacion adicional.
- Solo ingles: no hay soporte multilingue documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad; el rendimiento real del merge es desconocido.
- Riesgo de alucinacion: como todo modelo de 70B sin datos de evaluacion, puede inventar hechos, especialmente en tareas factuales.
- Longitud de contexto no disponible: no se puede asumir la ventana de 128K de Llama 3.3 en un merge; conviene verificarla antes de usarlo en produccion.
- El repositorio ocupa 481,3 GB por incluir todas las cuantizaciones; descargar solo la variante necesaria.
- Los archivos Q6_K y Q8_0 estan partidos en dos partes que deben concatenarse antes de usarse.
- Modelo de bajo uso (120 descargas, 0 likes): poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_Gutenberg-Doppel-L3.3-TDRussel-Storywriter_abliterated_fusion-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_Gutenberg-Doppel-L3.3-TDRussel-Storywriter_abliterated_fusion
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_Gutenberg-Doppel-L3.3-TDRussel-Storywriter_abliterated_fusion-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama_3.x_70b_Gutenberg-Doppel-L3.3-TDRussel-Storywriter_abliterated_fusion-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
