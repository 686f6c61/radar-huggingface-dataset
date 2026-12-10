# mradermacher/ScarletKc-3.0-Flash-GGUF

## Resumen

ScarletKc-3.0-Flash es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por ScarletKc y distribuido en formato GGUF por mradermacher. Con 56.376.690.560 parametros totales (aproximadamente 56,4 mil millones), esta construido sobre la familia Qwen4 (etiquetas qwen4 y qwen4_moe), lo que lo situa en la estela de los modelos Qwen de Alibaba. El modelo esta orientado a conversacion, acompanamiento emocional y roleplay, segun los tags de la model card.

El repositorio aqui descrito es una recopilacion de cuantizaciones estaticas en GGUF del modelo original ScarletKc/ScarletKc-3.0-Flash, generadas por mradermacher e publicadas bajo licencia Apache 2.0. Incluye un abanico de cuantizaciones que va desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), ademas de los ficheros mmproj necesarios para el procesamiento multimodal (vision).

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de ~56B en hardware de consumo mediante cuantizacion agresiva, y en que combina capacidades multimodales con un enfoque conversacional y de compania emocional, un nicho poco cubierto por los modelos generalistas. La informacion disponible sobre arquitectura interna, contexto y entrenamiento es limitada, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), multimodal; familia Qwen4 (tags qwen4, qwen4_moe) |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE) y capacidad multimodal, segun las etiquetas qwen4_moe y multimodal de la model card. La cifra de 56,4 mil millones de parametros totales corresponde a los pesos en safetensors del modelo original. Al ser MoE, solo una fraccion de los parametros se activa por token, aunque el numero de parametros activos no se especifica en la informacion disponible. La integracion multimodal se evidencia por la presencia de ficheros mmproj (proyector multimodal) en el repositorio GGUF, necesarios para el procesamiento de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El repositorio de mradermacher es exclusivamente de cuantizacion: los ficheros se generan con herramientas de conversion a GGUF (convert_type hf, quantize_version 2) y se ofrecen tanto cuantizaciones estaticas como, en un repositorio hermano, cuantizaciones ponderadas con imatrix (i1-GGUF).

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en roleplay y acompanamiento emocional (tags emotional-companion y roleplay).
- Procesamiento multimodal: soporte de entrada de imagenes mediante el proyector mmproj incluido en el repositorio.
- Capacidades multilingues en ingles, chino y japones.
- Conversacion general y generacion de texto (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- No se documentan explicitamente capacidades de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- No se documenta un modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Acompanamiento emocional y bienestar: el modelo esta etiquetado como emotional-companion, por lo que puede gestionar conversaciones de apoyo emocional multi-turno, manteniendo contexto y tono empatico en ingles, chino o japones.
- Roleplay y narrativa interactiva: el tag roleplay indica que puede interpretar personajes y mantener consistencia de personalidad a lo largo de sesiones largas, util para videojuegos narrativos o plataformas de ficcion interactiva.
- Atencion al cliente en ingles, chino y japones: su naturaleza conversacional permite gestionar dialogos de soporte multi-turno; la cuantizacion Q4_K_M (36,7 GB) es una opcion equilibrada para despliegue en servidor.
- Analisis de imagenes en conversacion: gracias al proyector mmproj, puede describir o razonar sobre imagenes dentro de un dialogo, por ejemplo en asistentes de accesibilidad o moderacion de contenido visual.
- Despliegue en hardware de consumo: las cuantizaciones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) permiten ejecutar el modelo en estaciones con 32 GB de VRAM o en configuraciones con offloading a RAM, para prototipos y pruebas locales con llama.cpp u Ollama.
- Investigacion en modelos MoE multimodales: al ser un MoE de ~56B con vision, sirve como banco de pruebas para estudiar el comportamiento de expertos y la calidad de cuantizaciones agresivas en tareas multimodales.
- Generacion de contenido multilingue: para equipos que necesiten producir texto en ingles, chino y japones con un unico modelo, reduciendo la necesidad de mantener tres despliegues separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Anadir ~0,7-1,0 GB si se usa el proyector multimodal.
- GPU recomendadas: para Q8_0 o Q6_K se necesita una GPU de 80 GB (A100 80GB, H100) o varias GPUs; para Q4_K_M cabe en una A100 40GB o en dos RTX 4090 (24 GB cada una) con reparto de capas.
- Cabe en GPU de consumo: Q2_K y Q3_K_S pueden ejecutarse en una RTX 4090 (24 GB) solo con offloading parcial a RAM del sistema; no caben integramente en 24 GB de VRAM. En configuraciones de 32 GB (p. ej. RTX 5090) Q2_K y Q3_K_S caben con margen ajustado.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs de inferencia tipo OpenAI. Para el modelo base en safetensors, vLLM o TGI si el soporte de la arquitectura Qwen4 MoE esta disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash (este) | ~56,4B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Multimodal, roleplay/companion, en/zh/ja |
| Qwen2.5-72B | 72B (denso) | 128K (tipico) | Apache 2.0 (mayoria variantes) | safetensors, GGUF | Generalista, sin vision en la variante base |
| Mixtral 8x7B | 46,7B (MoE, 12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | MoE texto, sin vision |
| Llama 3.1 70B | 70B (denso) | 128K | Llama 3.1 Community | safetensors, GGUF | Generalista, ingles-centric |

La comparativa es orientativa: los datos de contexto y parametros activos de ScarletKc-3.0-Flash no estan disponibles, por lo que la comparacion se limita a tamano, licencia y formato. No se dispone de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no se documentan contexto, parametros activos, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinacion inherente a los modelos generativos; en un modelo orientado a roleplay y acompanamiento emocional, el riesgo de respuestas inventadas o excesivamente complacientes es especialmente relevante.
- Sesgos desconocidos: al no publicarse la composicion del dataset, no se pueden evaluar sesgos de genero, culturales o idiomaticos.
- Cobertura limitada de idiomas: solo en, zh y ja; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo base de terceros conviene verificar los terminos del modelo original ScarletKc/ScarletKc-3.0-Flash y de la familia Qwen4 subyacente.
- Las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- El uso como acompanante emocional no sustituye atencion psicologica profesional; debe advertirse a los usuarios finales.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en pipelines automatizados sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ScarletKc-3.0-Flash-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
