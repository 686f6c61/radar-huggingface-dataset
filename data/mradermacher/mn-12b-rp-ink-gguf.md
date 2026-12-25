# mradermacher/MN-12b-RP-Ink-GGUF

## Resumen

MN-12b-RP-Ink-GGUF es la version cuantizada en formato GGUF del modelo allura-org/MN-12b-RP-Ink, un modelo de 12.247.782.400 parametros (~12,2 mil millones) especializado en roleplay y conversacion en ingles. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos open source para su uso en llama.cpp y herramientas compatibles.

El modelo resuelve la necesidad de ejecutar un modelo conversacional orientado a roleplay de tamano medio (12B) en hardware de consumo, reduciendo el peso desde el formato original en punto flotante hasta un rango de 4,9 GB (Q2_K) a 13,1 GB (Q8_0). Es relevante porque ofrece una alternativa local y de licencia Apache 2.0 a los servicios de roleplay cerrados, con 11 niveles de cuantizacion disponibles.

El repositorio tiene 84,7 GB porque aloja todos los ficheros GGUF simultaneamente; un usuario solo descarga el fichero correspondiente a la cuantizacion que elija. Los metadatos del Hub indican compatibilidad con endpoints y con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer segun metadatos de transformers) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (cuantizaciones estaticas; las ponderadas/imatrix estan en el repo MN-12b-RP-Ink-i1-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas; el modelo base allura-org/MN-12b-RP-Ink se distribuye en formato transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base allura-org/MN-12b-RP-Ink: los metadatos confirman que es un modelo de 12.247.782.400 parametros con libreria transformers y pipeline de conversacion/roleplay, pero no se especifica si es un transformer denso estandar, un MoE o una arquitectura hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card del repositorio GGUF es una plantilla generica de mradermacher centrada en el proceso de cuantizacion. Indica que se trata de cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) del modelo allura-org/MN-12b-RP-Ink, y remite a un repositorio separado para cuantizaciones ponderadas/imatrix de mayor calidad. Como innovacion practica, el autor proporciona una tabla de cuantizaciones ordenada por tamano con recomendaciones (Q4_K_S y Q4_K_M marcadas como "fast, recommended"; Q6_K como "very good quality"; Q8_0 como "fast, best quality") y enlaces a graficos comparativos de perplejidad elaborados por ikawrakow y analisis de Artefact2.

## Capacidades

- Generacion de texto conversacional y roleplay en ingles, con etiquetas de la libreria transformers como roleplay y conversational.
- Conversacion multi-turno, dado el pipeline conversacional y la orientacion a roleplay.
- Compatibilidad con endpoints y con las herramientas estandar del ecosistema GGUF (llama.cpp y derivados).
- Soporte multilingue limitado al ingles, segun la etiqueta language: en.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes, modo pensamiento ni razonamiento matematico avanzado en la informacion disponible.

## Casos de uso

- Roleplay conversacional local: el modelo se puede ejecutar con llama.cpp o Ollama para mantener sesiones de roleplay en ingles sin depender de APIs de terceros, aprovechando su especializacion y su licencia Apache 2.0.
- Personajes virtuales en aplicaciones de escritorio: un desarrollador puede integrar el GGUF con un motor local (por ejemplo, via bindings de llama.cpp) para dotar a una app de un personaje conversacional de 12B con pesos cuantizados que caben en GPUs de consumo.
- Prototipado de chatbots sin coste de inferencia: al ejecutarse en hardware propio, el modelo permite iterar sobre prompts y sistemas de personajes sin incurrir en costes por token.
- Investigacion sobre dialogo abierto: el modelo puede servir como linea base comparable en estudios de calidad conversacional en ingles, dado el tamano de 12B y la disponibilidad de cuantizaciones de distintos niveles.
- Generacion de narrativa interactiva offline: en entornos sin conectividad, la cuantizacion Q4_K_M (7,6 GB) permite mantener una historia ramificada con un modelo local.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece 11 cuantizaciones del mismo modelo base, lo que lo convierte en un banco de pruebas util para medir el impacto de la cuantizacion en perplejidad y calidad percibida en tareas de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el espacio de la ventana de contexto. Segun la cuantizacion: Q2_K ~4,9 GB, Q3_K_S ~5,6 GB, Q3_K_M ~6,2 GB, Q3_K_L ~6,7 GB, IQ4_XS ~6,9 GB, Q4_K_S ~7,2 GB, Q4_K_M ~7,6 GB, Q5_K_S ~8,6 GB, Q5_K_M ~8,8 GB, Q6_K ~10,2 GB y Q8_0 ~13,1 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, las cuantizaciones Q4_K_S y Q4_K_M son las recomendadas por el autor y encajan en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070); Q6_K y Q8_0 requieren GPUs con 12-16 GB o superiores (RTX 4080, RTX 4090) para dejar margen a la ventana de contexto.
- Cabe en consumer GPU: si, bagajando cuantizaciones bajas y medias; las cuantizaciones Q2_K a Q4_K_M caben en GPUs de 6-12 GB, mientras que Q8_0 (~13,1 GB) necesita una GPU con al menos 16 GB o ejecucion parcial en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; los metadatos indican endpoints_compatible.
- Latencia y throughput estimados: no disponibles. El autor califica Q4_K_S, Q4_K_M y Q8_0 como "fast", pero no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (roleplay en ingles de ~12B) en la informacion proporcionada; por tanto, la comparativa detallada no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/MN-12b-RP-Ink-GGUF (este modelo) | 12.247.782.400 | no disponible | apache-2.0 | GGUF | Hugging Face |
| allura-org/MN-12b-RP-Ink (base) | 12.247.782.400 | no disponible | apache-2.0 | transformers | Hugging Face |
| mradermacher/MN-12b-RP-Ink-i1-GGUF (imatrix) | 12.247.782.400 | no disponible | apache-2.0 | GGUF | Hugging Face |
| Alternativas de roleplay ~12B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; no hay evidencia de calidad multilingue en espanol.
- Sesgos: no se documentan sesgos conocidos, pero tratandose de un modelo de roleplay entrenado presumiblemente con dialogos abiertos, puede reproducir sesgos de genero, culturales y de estilo presentes en esos datos.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir contenido factuamente incorrecto; en roleplay esto se manifiesta como coherencia narrativa y memorizacion de hechos no veridicos.
- Cuantizacion: las cuantizaciones bajas (Q2_K, Q3_K_M) degradan la calidad segun la propia tabla del autor ("lower quality" para Q3_K_M); para produccion conviene Q4_K_M o superior.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base allura-org/MN-12b-RP-Ink y los datos de entrenamiento originales, no detallados en la informacion disponible.
- Produccion: no hay benchmarks publicados que respalden el rendimiento, ni datos de contexto maximo, latencia o throughput; falta documentacion de seguridad y de alineacion.
- Riesgo de contenido: los modelos de roleplay pueden generar contenido sensible o inapropiado sin salvaguardas; no se menciona filtrado ni politicas de contenido en la model card.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mradermacher/MN-12b-RP-Ink-GGUF
- Modelo base: https://huggingface.co/allura-org/MN-12b-RP-Ink
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/MN-12b-RP-Ink-i1-GGUF
- Lista de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Pagina de descargas y resumen: https://hf.tst.eu/model#MN-12b-RP-Ink-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Web de nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
