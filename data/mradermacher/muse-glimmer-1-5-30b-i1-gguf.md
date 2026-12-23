# mradermacher/Muse-Glimmer-1.5-30B-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-i1-GGUF es la version cuantizada en formato GGUF del modelo Muse-Glimmer-1.5-30B de meta-models, publicada por mradermacher el 20 de diciembre de 2026. Se trata de una coleccion de cuantizaciones con importancia (imatrix) pensadas para ejecutar un modelo de 27.854.794.240 parametros (aproximadamente 30B) en hardware de consumo mediante llama.cpp y derivados.

El modelo base es un modelo de vision e idioma de tipo conversacional, con licencia Apache 2.0 y pesos originales en safetensors. Esta publicacion i1-GGUF incluye 23 cuantizaciones distintas, desde i1-IQ1_S (6,6 GB) hasta i1-Q6_K (23,0 GB), ademas del fichero imatrix utilizado para generarlas. Para tareas que requieran vision, los ficheros mmproj se distribuyen en el repositorio estatico separado.

Es relevante ahora porque permite desplegar un modelo de 30B con capacidad multimodal en GPU de consumo (por ejemplo, RTX 4090) mediante cuantizaciones Q4_K_M de 17,0 GB, sin depender de infraestructura en la nube, manteniendo compatibilidad con endpoints y con el ecosistema transformers y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (aproximadamente 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1), IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (segun tags del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); modelo base en transformers |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base en los datos proporcionados (no se especifica si es transformer denso, MoE, hibrido u otra variante). Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF, DPO o tecnicas similares.

La model card del repositorio cuantizado indica que las cuantizaciones i1 se generaron con el fichero imatrix y con el tipo de conversion hf, y que el modelo es de vision: los ficheros mmproj (cuando existan) se alojan en el repositorio estatico mradermacher/Muse-Glimmer-1.5-30B-GGUF. La cuantizacion follow-up "readme_rev: 1" y el tag "nicoboss" aparecen en los metadatos de la model card.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidad multimodal de vision, segun la model card ("This is a vision model"), con ficheros mmproj distribuidos en el repositorio estatico.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Uso mediante librerias basadas en GGUF (llama.cpp y derivados) y con transformers para el modelo base.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Despliegue local de un asistente conversacional de 30B en una unica RTX 4090: con la cuantizacion i1-Q4_K_M (17,0 GB) el modelo cabe en VRAM, permitiendo conversaciones multirrueda sin conexion a servicios externos.
- Investigacion sobre cuantizacion e imatrix: el fichero imatrix.gguf incluido permite generar cuantizaciones personalizadas y comparar el impacto de los distintos tipos (IQ frente a Q_K) sobre perplejidad y calidad.
- Punto de partida para tareas de analisis de imagen en local: al ser un modelo de vision, puede combinarse con los mmproj del repositorio estatico para clasificacion o descripcion de imagenes en entornos con restricciones de privacidad.
- Prototipado rapido en CPU: las cuantizaciones i1-IQ2_M (9,9 GB) e i1-IQ3_S (12,6 GB) permiten ejecutar el modelo en maquinas sin GPU de gran capacidad para validar prompts y flujos antes de pasar a produccion.
- Evaluacion comparativa de modelos base de 30B: al estar disponible en GGUF, puede integrarse en harnesses de evaluacion basados en llama.cpp para comparar calidad frente a otros modelos de tamano similar.
- Integracion en pipelines de inferencia con endpoints compatibles: el tag endpoints_compatible facilita servirlo mediante servidores que exponen API de estilo OpenAI sobre llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (peso del fichero GGUF, sin contar overhead de contexto): i1-IQ1_S 6,6 GB; i1-IQ1_M 7,2 GB; i1-IQ2_XXS 8,1 GB; i1-IQ2_XS 8,8 GB; i1-IQ2_S 9,2 GB; i1-IQ2_M 9,9 GB; i1-Q2_K_S 10,1 GB; i1-Q2_K 10,8 GB; i1-IQ3_XXS 11,2 GB; i1-IQ3_XS 12,1 GB; i1-Q3_K_S 12,6 GB; i1-IQ3_S 12,6 GB; i1-IQ3_M 12,9 GB; i1-Q3_K_M 13,8 GB; i1-Q3_K_L 14,8 GB; i1-IQ4_XS 15,3 GB; i1-Q4_0 16,2 GB; i1-Q4_K_S 16,2 GB; i1-Q4_K_M 17,0 GB; i1-Q4_1 17,8 GB; i1-Q5_K_S 19,4 GB; i1-Q5_K_M 19,9 GB; i1-Q6_K 23,0 GB.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) admite hasta la cuantizacion i1-Q4_K_M con margen razonable para contexto; las cuantizaciones Q5 y Q6 pueden requerir offload parcial o cuidadoso control del contexto.
- Para Q6_K (23,0 GB) y contextos largos se recomiendan GPU profesionales como A100 (40/80 GB) o H100 (80 GB).
- Opciones de despliegue: llama.cpp, modos compatibles derivados (por ejemplo, Ollama con importacion manual del GGUF), servidores de inferencia con soporte GGUF y endpoints compatibles; el modelo base en transformers puede servirse con frameworks de inferencia habituales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El repositorio completo ocupa 303,4 GB, por lo que no es necesario descargar todos los ficheros: basta con seleccionar la cuantizacion deseada.

## Comparativa con modelos similares

No hay disponibles datos de otros modelos de 30B con cuantizacion i1-GGUF en la informacion proporcionada para realizar una comparativa fiable.

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-i1-GGUF | 27.854.794.240 | no disponible | 23 tipos i1 GGUF (6,6 GB a 23,0 GB) | apache-2.0 | Hugging Face |
| mradermacher/Muse-Glimmer-1.5-30B-GGUF (estatico) | 27.854.794.240 | no disponible | estaticas | apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27.854.794.240 | no disponible | safetensors | apache-2.0 | Hugging Face |
| Alternativas de 30B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (i1-IQ1_S, i1-IQ1_M, i1-Q2_K_S) tienen degradacion de calidad documentada por el propio autor ("for the desperate", "mostly desperate", "very low quality"); no se recomiendan para produccion.
- El modelo base esta etiquetado como idioma ingles; no hay evidencia de soporte multilingue en los datos disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; debe evaluarse en el caso de uso concreto.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; el modelo base debe verificarse igualmente.
- Los pesos no estan publicados en safetensors en este repositorio; para modificaciones o fine-tuning hay que usar el repositorio base de meta-models.
- Para vision es imprescindible descargar los ficheros mmproj desde el repositorio estatico; sin ellos, las capacidades de vision no estan operativas.
- El autor advierte que este es un modelo de vision y que los mmproj, si existen, residen en el repositorio estatico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-i1-GGUF
- Repositorio estatico (cuantizaciones estaticas y mmproj): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pagina de resumen de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Nethype GmbH (patrocinador del trabajo): https://www.nethype.de/
- Perfil del colaborador nicoboss: https://huggingface.co/nicoboss
