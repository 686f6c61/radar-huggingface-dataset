# mradermacher/GnX-r2-GGUF

## Resumen

GnX-r2-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Edens-Gate/GnX-r2, publicada por el usuario mradermacher el 5 de enero de 2025. El modelo base tiene 4.512.746.560 parametros (aproximadamente 4,5 mil millones) y esta orientado a tareas conversacionales en ingles, segun los metadatos del Hub. La relevancia de esta ficha radica en que el repositorio ofrece versiones cuantizadas listas para ejecutar en hardware de consumo, desde 1,9 GB en Q2_K hasta 9,1 GB en f16, lo que permite desplegar el modelo en tarjetas graficas de gama media y en CPU.

El modelo original fue generado con la libreria transformers y etiquetado como `generated_from_trainer`, lo que sugiere un ajuste fino sobre una base no especificada. La licencia es AGPL-3.0, una licencia copyleft fuerte que condiciona el uso comercial y la distribucion de obras derivadas. El repositorio tiene 102 descargas y 0 likes en el momento de la consulta, y ocupa 40,6 GB en total debido a la multiplicidad de archivos cuantizados.

Al tratarse de una publicacion de cuantizacion, la informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada; los datos tecnicos principales provienen de los metadatos del Hub y de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como `generated_from_trainer`, libreria transformers) |
| Parametros totales | 4.512.746.560 (~4,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (modelo base en formato transformers/safetensors, no confirmado en la informacion) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Edens-Gate/GnX-r2 en la informacion proporcionada. Los metadatos indican que el modelo fue generado con la libreria transformers y etiquetado como `generated_from_trainer`, lo que indica que deriva de un proceso de ajuste fino, pero se desconoce la arquitectura concreta (transformer denso, MoE u otra), el numero de tokens de entrenamiento, la composicion del dataset y si se emplearon tecnicas como RLHF o DPO.

La aportacion tecnica de este repositorio es la cuantizacion estatica en GGUF mediante la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que no hay cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion, y que estas podrian solicitarse mediante una discusion en la comunidad. Las cuantizaciones IQ (como IQ4_XS) suelen ofrecer mejor relacion calidad/tamano que las cuantizaciones no IQ de tamano similar, segun la propia model card.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline no especificado.
- Ajuste fino derivado de un proceso de entrenamiento (`generated_from_trainer`), lo que sugiere capacidad de seguir instrucciones, aunque no se detalla el formato.
- Soporte de tool calling o function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion.

## Casos de uso

- Asistente conversacional en ingles para prototipos locales: el modelo puede ejecutarse en formato GGUF con llama.cpp u Ollama en una GPU de consumo, lo que permite iterar sobre prompts y flujos conversacionales sin depender de APIs externas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (2,8 GB) y Q4_K_M (2,9 GB) permiten ejecutar el modelo en tarjetas con 6-8 GB de VRAM, adecuadas para estaciones de trabajo modestas.
- Integracion en aplicaciones de escritorio: al ser un modelo de ~4,5 mil millones de parametros, puede embeberse en aplicaciones locales que requieran generacion de texto sin conexion a internet.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la precision en la calidad de las respuestas para un caso de uso concreto.
- Filtrado y clasificacion de texto en ingles: el modelo puede utilizarse para tareas de generacion corta y clasificacion, aunque no se documentan capacidades especificas de razonamiento.
- Base para fine-tuning posterior: al estar distribuido en GGUF y tener un modelo base identificado (Edens-Gate/GnX-r2), puede servir como punto de partida para ajustes adicionales, siempre respetando la licencia AGPL-3.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion): entre ~2 GB (Q2_K, 1,9 GB de archivo) y ~10 GB (f16, 9,1 GB de archivo), mas el overhead de contexto y la cache KV.
- GPU recomendadas: no se especifican en la informacion; por tamano, una RTX 3060 de 12 GB o superior puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M con margen; una RTX 4090 (24 GB) permite ejecutar f16 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM para cuantizaciones Q4 y Q5; las cuantizaciones Q2_K y Q3_K caben en tarjetas de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers (formato original).
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GnX-r2-GGUF | ~4,5 mil millones | no disponible | AGPL-3.0 | Hugging Face (GGUF) | Cuantizaciones estaticas, solo ingles |
| Modelos comparables de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos alternativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables en la documentacion facilitada; la comparativa se limita a los datos del propio repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; al ser un modelo ajustado sobre datos no documentados, pueden existir sesgos propios del dataset de entrenamiento.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no se puede estimar su tasa de alucinacion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia AGPL-3.0 es copyleft fuerte; el uso comercial y la distribucion de obras derivadas estan sujetos a obligaciones de liberacion de codigo fuente, lo que puede ser incompatible con productos propietarios.
- Caveats para produccion: no hay informacion sobre datos de entrenamiento, evaluaciones de seguridad ni rendimiento en tareas concretas; las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la model card (Q3_K_M marcada como "lower quality").
- La cuantizacion Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el autor.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GnX-r2-GGUF
- Modelo base: https://huggingface.co/Edens-Gate/GnX-r2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#GnX-r2-GGUF
- README de referencia de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelo: https://huggingface.co/mradermacher/model_requests
