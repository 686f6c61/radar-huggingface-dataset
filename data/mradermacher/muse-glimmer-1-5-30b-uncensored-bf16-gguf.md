# mradermacher/Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-BF16 en formato GGUF es una cuantizacion estatica del modelo Muse-Glimmer-1.5-30B-UNCENSORED-BF16, publicado por el desarrollador dealignai y cuantizado por mradermacher. Se trata de un modelo multimodal de tipo vision-language y con capacidades de razonamiento y tool calling, disponible en nueve idiomas y con pesos compatibles con llama.cpp mediante el formato GGUF. El repositorio ofrece once cuantizaciones GGUF mas dos ficheros mmproj (proyeccion multimodal) para su uso con modelos de vision.

El modelo base cuenta con 27.854.794.240 parametros (~27,85 B) en pesos BF16, lo que lo situa en la categoria de modelos de alrededor de 30.000 millones de parametros. La cuantizacion GGUF permite ejecutarlo en hardware de consumo con cuantizaciones agresivas (desde 10,8 GB en Q2_K) hasta cuantizaciones de mayor calidad (29,7 GB en Q8_0). Su relevancia actual radica en que combina vision, razonamiento, tool calling y multilingue en un unico modelo abierto con licencia comunitaria, y en que dicho formato GGUF ofrece una alternativa de despliegue local sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (licencia "other" con enlace LICENSE) |
| Formato de pesos | GGUF (ficheros safetensors en el modelo base; este repo distribuye GGUF) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo multimodal vision-language compatible con transformers y con etiqueta de razonamiento (reasoning) y tool calling. No se proporcionan detalles sobre la arquitectura concreta (transformer denso, MoE, hibrida u otra), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card es una plantilla de cuantizacion de mradermacher y no incluye especificaciones de arquitectura ni de entrenamiento.

La innovacion principal de este repositorio es puramente de despliegue: ofrece cuantizaciones GGUF estaticas listas para llama.cpp con ficheros mmproj separados para la parte multimodal, ademas de cuantizaciones con imatrix (weighted/imatrix) en un repositorio hermano. No hay informacion disponible sobre tecnicas de atencion, decodificacion especulativa ni otros detalles tecnicos internos.

## Capacidades

- Generacion de texto conversacional.
- Razonamiento (etiqueta reasoning en la model card).
- Capacidades vision-language: soporte multimodal mediante ficheros mmproj.
- Tool calling / function calling.
- Multilingue: ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.
- Modelo "uncensored" segun la denominacion del autor, orientado a reducir rechazos.
- Compatible con endpoints (tag endpoints_compatible).
- No hay informacion disponible sobre modo thinking con etiquetas think, soporte de audio o capacidades de agentes multi-paso.

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre nueve idiomas y admite conversaciones con tool calling; puede integrarse en un chatbot que consulte sistemas de gestion de tickets mediante function calling, aunque la longitud de contexto no esta documentada y debe validarse antes de produccion.
- Analisis de imagenes con salida textual: usando los ficheros mmproj, puede procesar imagenes y generar descripciones, resumenes o respuesta a preguntas visuales en local con llama.cpp.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,0 GB) y Q5_K_M (19,9 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, adecuado para prototipado y entornos con requisitos de privacidad.
- Generacion de codigo asistida con herramientas: el soporte de tool calling permite integrarlo en pipelines que invoquen ejecutores de codigo o APIs externas.
- Investigacion sobre modelos sin censura: el etiquetado uncensored lo hace relevante para estudios de alineacion y seguridad en entornos controlados.
- Traduccion y procesamiento documental multilingue: cubre el par espanol-ingles y otros idiomas, util para preprocesar contenido en nueve idiomas.
- Razonamiento sobre imagenes medicas o tecnicas en entornos aislados: al ejecutarse en local con GGUF, se evita enviar datos sensibles a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: Q2_K ~10,8 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,8 GB; IQ4_XS ~15,4 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,0 GB; Q5_K_S ~19,4 GB; Q5_K_M ~19,9 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. A estos valores hay que anadir el fichero mmproj (2,2 GB en Q8_0 o 3,9 GB en f16) si se usa la parte visual, mas el overhead de contexto KV.
- Cabe en GPU de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) usando cuantizaciones hasta Q4_K_M o Q5_K_M; Q6_K es ajustado y Q8_0 requiere GPU de 32 GB o mas.
- GPU recomendadas para cuantizaciones mayores y mayor contexto: A100 40/80 GB, H100, RTX A6000 (48 GB) o RTX 5090 (32 GB).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) mediante GGUF; el modelo base es compatible con transformers, lo que permite tambien vLLM o TGI si se usa el repositorio safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UNCENSORED-BF16 (GGUF) | ~27,85 B | no disponible | dealignai-community-v0.3 | GGUF | Multimodal, 9 idiomas, tool calling |
| Muse-Glimmer-1.5-30B-UNCENSORED-BF16 (base) | ~27,85 B | no disponible | dealignai-community-v0.3 | safetensors | Repo original sin cuantizar |
| Cuantizaciones imatrix de mradermacher | ~27,85 B | no disponible | dealignai-community-v0.3 | GGUF (i1) | Variante con weighted/imatrix quants |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No hay datos de modelos similares en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion disponible sobre evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado oficialmente en la informacion disponible; al ser un modelo uncensored, la probabilidad de contenido no filtrado o inexacto es mayor y requiere validacion.
- La licencia dealignai-community-v0.3 es una licencia personalizada ("other"); hay que revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones concretas no se detallan en la model card.
- Longitud de contexto no documentada: es un parametro critico para produccion y debe medirse empiricamente.
- Las cuantizaciones Q2_K y Q3_K pierden calidad de forma significativa; la propia model card advierte de "lower quality" en Q3_K_M.
- El modelo es una cuantizacion de terceros (mradermacher), no el lanzamiento oficial del desarrollador; conviene contrastar resultados con el modelo base.
- No se indica que el modelo haya sido evaluado para uso en entornos de seguridad critica ni sanitarios.
- El tamano del repositorio (197,5 GB) implica descargas muy pesadas si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF
- Modelo base: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-UNCENSORED-BF16-i1-GGUF
- Pagina resumen de descargas: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
