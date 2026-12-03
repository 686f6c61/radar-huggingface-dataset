# mradermacher/Artoma-Lexicon-31B-i1-GGUF

## Resumen

Artoma-Lexicon-31B-i1-GGUF es la version cuantizada en formato GGUF del modelo Artoma-Lexicon-31B, un merge de modelos de 30.697.345.596 parametros (~30,7B) orientado a roleplay oscuro y conversacion. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF en Hugging Face, mientras que el modelo base original es obra de Casual-Autopsy. El modelo base se construyo mediante tecnicas de fusion de modelos (mergekit) combinando estrategias como DELLA, breadcrumbs_ties y multi-step merge, un enfoque habitual para combinar capacidades de varios modelos sin reentrenar desde cero.

El modelo esta pensado para generacion de texto conversacional en ingles, con enfasis en escenarios de roleplay (etiqueta "dark_roleplay" y "not-for-all-audiences"), y se distribuye bajo licencia Apache 2.0. La version aqui descrita corresponde a la variante i1 (imatrix) de mradermacher, que ofrece un amplio abanico de cuantizaciones desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo.

La relevancia de esta ficha radica en que el modelo base no publica resultados de benchmarks ni especificaciones detalladas de contexto o entrenamiento en la informacion disponible, por lo que la evaluacion practica debe basarse en pruebas empiricas. La disponibilidad de cuantizaciones GGUF con imatrix facilita su uso en llama.cpp y herramientas compatibles, lo que lo hace accesible para experimentacion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de merge de modelos; detalles del merge no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, mas fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo transformer de aproximadamente 30,7B parametros. El modelo base Artoma-Lexicon-31B se genero mediante fusion de modelos con mergekit, empleando tecnicas como DELLA y breadcrumbs_ties en un proceso de merge multi-step. Este tipo de fusion combina los pesos de varios modelos preentrenados para agregar capacidades sin un entrenamiento adicional explicito; no se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO.

La version aqui descrita es una cuantizacion i1 (imatrix) realizada por mradermacher, que utiliza un fichero imatrix para mejorar la calidad de las cuantizaciones de baja precision. El autor indica que esta es una version de vision segun la model card, con ficheros mmproj (si los hay) ubicados en el repositorio estatico. No se dispone de detalles sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y narrativa.
- Capacidades de roleplay oscuro y contenido para adultos (etiquetas "dark_roleplay" y "not-for-all-audiences").
- Conversacion multi-turno (segun la etiqueta "conversational").
- Posible soporte de vision segun la model card (indica que es un modelo de vision y que los ficheros mmproj estarian en el repositorio estatico), aunque no se confirma en la informacion disponible.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta explicitamente orientado a roleplay (etiquetas "dark_roleplay" y "drp"), por lo que encaja en aplicaciones de ficcion interactiva y juegos de rol por texto donde se requiere coherencia de personaje y tono.
- Prototipado de chatbots conversacionales en ingles: gracias a su naturaleza conversacional y a las cuantizaciones ligeras (IQ2/IQ3), se puede desplegar en local para pruebas de dialogo multi-turno sin gran infraestructura.
- Experimentacion con merges de modelos: util para investigadores que quieran evaluar el comportamiento de un merge DELLA/breadcrumbs_ties de ~30B y comparar su calidad frente a los modelos originales.
- Generacion creativa de ficcion: adecuado para escritura asistida de relatos y guiones con tono oscuro o adulto, siempre con las salvaguardas adecuadas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (18,8 GB) o IQ4_XS (16,8 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM, lo que facilita su uso en estaciones locales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece desde IQ1_S hasta Q6_K, lo que permite medir el impacto de la cuantizacion en la calidad de salida para un modelo de 30B.
- Investigacion sobre contenido sensible: util para estudiar el comportamiento de modelos afinados para contenido adulto y disenar filtros o politicas de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ1_S ~7,3 GB; IQ2_M ~11,0 GB; IQ3_M ~14,5 GB; IQ4_XS ~16,8 GB; Q4_K_M ~18,8 GB; Q5_K_M ~21,9 GB; Q6_K ~25,3 GB. Hay que anadir overhead de contexto y cache KV.
- GPUs recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 4090 (24 GB) o A100/H100; para cuantizaciones IQ2/IQ3, GPUs de 12-16 GB como RTX 3060 12 GB o RTX 4070 Ti.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o IQ4_XS; en GPUs de 12 GB con IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, y herramientas compatibles con GGUF; el modelo base usa transformers. El autor menciona endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones de contexto que permitan una comparativa rigurosa. Como referencia de categoria (modelos de ~30B en GGUF para roleplay), se podrian considerar alternativas como:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| Artoma-Lexicon-31B-i1-GGUF | ~30,7B | no disponible | apache-2.0 | GGUF | Merge DELLA/breadcrumbs_ties, roleplay oscuro |
| Alternativas de ~30B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion |

No se dispone de informacion suficiente para comparar rendimiento, contexto o calidad con modelos alternativos concretos.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contenido para adultos y roleplay oscuro: el modelo esta etiquetado como "not-for-all-audiences"; requiere moderacion y salvaguardas en produccion.
- Riesgo de alucinacion: al ser un merge sin datos de evaluacion publicados, no hay garantias sobre la fidelidad factual.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de aplicaciones con ventanas largas.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; el autor advierte que IQ1_S es "for the desperate".
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a las politicas de la aplicacion; verificar el cumplimiento en el contexto de contenido adulto.
- La model card indica que es un modelo de vision, pero no se confirma la disponibilidad de ficheros mmproj en este repositorio; consultar el repositorio estatico.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni procesos de alineacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Artoma-Lexicon-31B-i1-GGUF
- Modelo base: https://huggingface.co/Casual-Autopsy/Artoma-Lexicon-31B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Artoma-Lexicon-31B-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#Artoma-Lexicon-31B-i1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
