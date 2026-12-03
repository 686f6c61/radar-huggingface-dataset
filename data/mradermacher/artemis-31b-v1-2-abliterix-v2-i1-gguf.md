# mradermacher/Artemis-31B-v1.2-abliterix-v2-i1-GGUF

## Resumen

Artemis-31B-v1.2-abliterix-v2-i1-GGUF es una cuantizacion en formato GGUF del modelo Artemis-31B-v1.2-abliterix-v2, un modelo de lenguaje conversacional de aproximadamente 30.700 millones de parametros. El modelo original procede de kawattaronin, mientras que esta version cuantizada la publica mradermacher, un autor conocido por generar cuantizaciones con imatrix para la comunidad de llama.cpp. El modelo lleva las etiquetas "abliterated", "uncensored" y "decensored", lo que indica que ha sido modificado para eliminar o reducir los mecanismos de rechazo de contenido del modelo base.

La relevancia de esta ficha radica en su orientacion practica: se trata de una distribucion lista para inferencia local con llama.cpp, con una amplia gama de niveles de cuantizacion que van desde los 7,3 GB (IQ1_S) hasta los 25,3 GB (Q6_K). Esto permite desplegar un modelo de 31B en hardware de consumo, aunque con las perdidas de calidad asociadas a las cuantizaciones agresivas. El repositorio incluye una matriz de importancia (imatrix) para generar cuantizaciones propias y se complementa con un repositorio estatico de cuantizaciones.

El modelo esta etiquetado como vision model en la model card, lo que sugiere capacidades multimodales, aunque los ficheros mmproj (proyector multimodal) se alojan en el repositorio estatico y no en este. La licencia no esta declarada en la informacion disponible, lo que constituye una advertencia importante para uso comercial. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base; no se especifica en la model card) |
| Parametros totales | 30.697.345.596 (dato de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix; i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (tambien hay cuantizaciones estaticas en repositorio aparte) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero imatrix adicional); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la model card proporcionada. Por el numero de parametros (30.697.345.596) y el pipeline conversacional, se trata de un transformer decoder-only de gran tamano, pero no se confirma si emplea atencion completa, atencion lineal, arquitectura hibrida o mezcla de expertos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: mradermacher genera cuantizaciones de tipo "i1" basadas en una matriz de importancia (imatrix) calculada sobre el modelo, lo que mejora la calidad de las cuantizaciones de baja profundidad de bits frente a las cuantizaciones estaticas tradicionales. El modelo base lleva el sufijo "abliterix-v2", que indica una intervencion de tipo abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) para reducir las negativas del modelo. No se detalla el metodo exacto de abliteration ni el dataset empleado para ello.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir los rechazos de contenido, lo que afecta a su comportamiento ante peticiones sensibles.
- Posible capacidad de vision: la model card indica explicitamente "This is a vision model", aunque los ficheros del proyector multimodal (mmproj) estan en el repositorio estatico y no en este.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Despliegue local de un modelo de 31B en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones i1-Q4_K_M (18,8 GB) o i1-Q5_K_M (21,9 GB), se puede ejecutar en GPUs con 24 GB de VRAM como la RTX 4090, usando llama.cpp.
- Investigacion sobre alineacion y censura: el caracter "abliterated" del modelo lo hace util para estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento, la utilidad y la seguridad del modelo en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o sensibles, donde los modelos alineados convencionales rechazan la peticion.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede integrarse en pipelines de chat con llama.cpp u Ollama para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantizacion, lo que permite medir el impacto de la profundidad de bits en la perplejidad y la calidad de las respuestas sobre un mismo modelo base.
- Generacion de cuantizaciones propias: el fichero imatrix incluido (0,1 GB) permite a otros usuarios producir sus propias cuantizaciones con la matriz de importancia ya calculada.
- Experimentacion multimodal (si se descargan los mmproj del repositorio estatico): tareas de descripcion de imagenes o VQA en ingles, aunque la informacion disponible no detalla el alcance de estas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde aproximadamente 7,3 GB (i1-IQ1_S) hasta 25,3 GB (i1-Q6_K); la opcion recomendada i1-Q4_K_M ocupa 18,8 GB y la i1-Q5_K_M 21,9 GB.
- GPU recomendadas: para las cuantizaciones de 4-5 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; para Q6_K se recomienda una A100 40 GB o H100. Las cuantizaciones IQ2 e IQ3 caben en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas para cuantizaciones bajas, y en 24 GB para cuantizaciones de 4-5 bits de calidad.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. El tag "endpoints_compatible" sugiere despliegue en Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-abliterix-v2-i1-GGUF | 30,7 B | no disponible | no disponible | GGUF (23 cuantizaciones) | Abliterated, vision segun model card, solo ingles |
| Artemis-31B-v1.2-abliterix-v2 (base) | 30,7 B | no disponible | no disponible | safetensors/transformers | Modelo original sin cuantizar |
| Artemis-31B-v1.2-abliterix-v2-GGUF (estatico) | 30,7 B | no disponible | no disponible | GGUF (cuantizaciones estaticas) | Incluye ficheros mmproj para vision |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar el modelo base antes de un despliegue en produccion.
- Modelo "uncensored"/"abliterated": la eliminacion de los mecanismos de rechazo implica un mayor riesgo de generar contenido danino, ofensivo o ilegal. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay datos de benchmarks ni evaluaciones que cuantifiquen la fiabilidad factual; como todo modelo de lenguaje, puede inventar informacion.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 (7-11 GB) degradan notablemente la calidad; la propia model card advierte "for the desperate" y "very low quality" en algunas de ellas.
- Capacidad de vision no verificada: aunque la model card afirma que es un modelo de vision, los ficheros mmproj no estan en este repositorio y no se detalla su funcionamiento.
- Sin datos de contexto: se desconoce la longitud maxima de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Procedencia del modelo base: el autor del modelo original (kawattaronin) y su proceso de entrenamiento no estan documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Artemis-31B-v1.2-abliterix-v2-i1-GGUF
- Modelo base: https://huggingface.co/kawattaronin/Artemis-31B-v1.2-abliterix-v2
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Artemis-31B-v1.2-abliterix-v2-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Artemis-31B-v1.2-abliterix-v2-i1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.pn
