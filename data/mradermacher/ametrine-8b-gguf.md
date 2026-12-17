# mradermacher/Ametrine-8B-GGUF

## Resumen

Ametrine-8B-GGUF es la version cuantizada en formato GGUF del modelo Ametrine-8B, un modelo de lenguaje de 8.490 millones de parametros orientado a conversacion, roleplay y generacion creativa sin censura. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo base fue desarrollado por 0xA50C1A1 y se distribuye bajo licencia Apache 2.0.

El modelo esta afinado especificamente para tareas de escritura creativa y roleplay, con datasets de entrenamiento orientados a prompts de escritura y charcards de roleplay. Su etiqueta "uncensored" indica que no aplica filtros de contenido restrictivos, lo que lo hace adecuado para aplicaciones creativas sin restricciones editoriales, pero requiere supervision en entornos de produccion. El repositorio incluye 13 cuantizaciones diferentes, desde Q2_K (3,5 GB) hasta f16 (17,1 GB), ademas de dos ficheros mmproj para soporte multimodal.

La relevancia de esta ficha radica en que permite desplegar un modelo de 8B en hardware de consumo mediante cuantizacion GGUF, con opciones que van desde 3,5 GB hasta 9,1 GB para las versiones recomendadas, facilitando su integracion en flujos de trabajo locales con llama.cpp, Ollama o servidores compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no especificados) |
| Parametros totales | 8.489.553.920 (aproximadamente 8,49B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado), modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Ametrine-8B en la informacion proporcionada. Por el numero de parametros (8,49B) y la nomenclatura "8B", se trata de un transformer decoder-only de escala 8B, pero no se especifican detalles como el numero de capas, dimensiones de atencion, tipo de atencion (MHA, GQA, MQA) ni la longitud de contexto nativa.

Los datasets de entrenamiento mencionados en los metadatos son `0xA50C1A1/MiniMax-M3.1-Flash-WritingPrompts` y `0xA50C1A1/DeepSeek-V4.1-Flash-Charcards-Roleplay`, lo que indica un enfoque de fine-tuning orientado a generacion creativa, escritura de prompts y roleplay con fichas de personaje. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar. La cuantizacion GGUF realizada por mradermacher es estatica (no imatrix), segun indica la model card, y se han generado 13 variantes de cuantizacion mas dos ficheros mmproj para soporte multimodal.

## Capacidades

- Generacion de texto en ingles con enfasis en escritura creativa, narrativa y roleplay.
- Conversacion multi-turno con mantenimiento de personaje y contexto de rol.
- Generacion de prompts de escritura y desarrollo de tramas narrativas.
- Soporte de charcards y fichas de personaje para roleplay estructurado.
- Modo "uncensored": sin filtros de contenido restrictivos, adecuado para ficcion adulta y temas sensibles bajo supervision.
- Soporte multimodal potencial: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que sugiere capacidades de vision o procesamiento de imagenes en el modelo base, aunque no se detallan en la model card.
- Compatible con endpoints de la API de OpenAI (tag `endpoints_compatible`).
- No se menciona soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el tag `language: en`.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener conversaciones multi-turno con personajes consistentes gracias a su fine-tuning con charcards, ejecutandose en local con llama.cpp u Ollama en GPU de consumo con cuantizaciones Q4_K_M (5,3 GB) o Q5_K_M (6,2 GB).
- Generacion de ficcion y narrativa creativa: adecuado para escritores que necesitan un asistente sin filtros editoriales para explorar tramas, dialogos y desarrollo de personajes, con la ventaja de ejecucion local sin costes de API.
- Desarrollo de videojuegos con NPCs conversacionales: el modelo puede integrarse como motor de dialogo para personajes no jugadores en juegos indie, usando la cuantizacion Q4_K_S (5,1 GB) para minimizar requisitos de VRAM en equipos de desarrollo.
- Prototipado de chatbots de entretenimiento: util para crear bots de roleplay o compania virtual en aplicaciones de mensajeria, aprovechando la etiqueta "uncensored" para contenido adulto o tematicas restringidas en otras plataformas.
- Generacion de prompts para modelos de imagen: el fine-tuning con WritingPrompts permite usar el modelo para expandir ideas breves en prompts detallados para modelos de difusion, ejecutandose en local con cuantizacion Q8_0 (9,1 GB) para maxima calidad.
- Investigacion en alineacion y seguridad: util como modelo de referencia "uncensored" para estudiar comportamientos de modelos sin filtros y comparar con versiones alineadas en tareas de evaluacion de sesgos y toxicidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con GGUF, permite procesar contenido sensible (ficcion adulta, datos personales en narrativas) sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, incluyendo overhead de contexto):
  - Q2_K (3,5 GB): ~4-5 GB VRAM.
  - Q3_K_M (4,3 GB): ~5-6 GB VRAM.
  - IQ4_XS (4,8 GB): ~5,5-6,5 GB VRAM.
  - Q4_K_S (5,1 GB) / Q4_K_M (5,3 GB): ~6-7 GB VRAM (recomendadas para calidad/rendimiento).
  - Q5_K_M (6,2 GB): ~7-8 GB VRAM.
  - Q6_K (7,1 GB): ~8-9 GB VRAM.
  - Q8_0 (9,1 GB): ~10-11 GB VRAM.
  - f16 (17,1 GB): ~18-20 GB VRAM.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 (cualquier GPU con 8 GB o mas puede ejecutar Q4_K_M; 12 GB o mas permite Q6_K o Q8_0).
  - Profesional: A100 40/80 GB, H100, L40S (para f16 o despliegues con contexto largo).
- Cabe en GPU consumer: si, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; GPUs de 12 GB o mas ejecutan Q6_K y Q8_0 con holgura.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui, servidores compatibles con la API de OpenAI (tag `endpoints_compatible`). No se menciona soporte de vLLM o TGI para GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran de la GPU y la cuantizacion; en RTX 4090 con Q4_K_M se espera un throughput típico de decenas de tokens por segundo para modelos 8B, pero no hay datos confirmados para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ametrine-8B-GGUF | 8,49B | no disponible | Apache 2.0 | GGUF | Fine-tuned para roleplay/escritura, uncensored, solo ingles |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community | GGUF, safetensors | Modelo generalista, multilingue, con tool calling |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | GGUF, safetensors | Modelo generalista, buen rendimiento en codigo y razonamiento |
| Qwen 2.5 7B Instruct | 7,62B | 128K | Apache 2.0 | GGUF, safetensors | Multilingue, fuerte en codigo y matematicas |

Nota: la comparativa se basa en caracteristicas generales de modelos de escala similar; no hay datos de benchmarks de Ametrine-8B para comparar rendimiento numerico.

## Limitaciones y advertencias

- Modelo etiquetado como "uncensored": no aplica filtros de contenido, por lo que puede generar texto ofensivo, violento o sexualmente explicito; requiere moderacion en produccion.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se dispone de informacion sobre longitud de contexto, lo que limita la planificacion de despliegues con conversaciones largas.
- Riesgo de alucinacion inherente a modelos de 8B, agravado por el fine-tuning en datos creativos que pueden priorizar coherencia narrativa sobre precision factual.
- Los datos de entrenamiento provienen de datasets de writing prompts y charcards; el modelo puede estar sesgado hacia estilos narrativos y formatos de roleplay, con rendimiento inferior en tareas tecnicas, codigo o matematicas.
- La cuantizacion es estatica (no imatrix), lo que puede implicar mayor perdida de calidad en cuantizaciones bajas (Q2_K, Q3_K) frente a versiones imatrix.
- No hay benchmarks publicados que permitan validar el rendimiento real frente a modelos comparables.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la naturaleza "uncensored" del modelo puede trasladar responsabilidad legal al desplegador en jurisdicciones con regulacion de contenido.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, lo que sugiere un modelo reciente o poco validado por la comunidad.
- El tamano del repo (77,2 GB) incluye todas las cuantizaciones; no es necesario descargarlo completo, solo la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ametrine-8B-GGUF
- Modelo base: https://huggingface.co/0xA50C1A1/Ametrine-8B
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#Ametrine-8B-GGUF
- Dataset de escritura: https://huggingface.co/datasets/0xA50C1A1/MiniMax-M3.1-Flash-WritingPrompts
- Dataset de roleplay: https://huggingface.co/datasets/0xA50C1A1/DeepSeek-V4.1-Flash-Charcards-Roleplay
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
