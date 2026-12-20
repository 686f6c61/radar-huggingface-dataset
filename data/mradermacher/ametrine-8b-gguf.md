# mradermacher/Ametrine-8B-GGUF

## Resumen

Ametrine-8B-GGUF es la version cuantizada en formato GGUF del modelo Ametrine-8B, desarrollado por el usuario 0xA50C1A1 y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 8.489.553.920 parametros (aproximadamente 8.500 millones) orientado a conversacion, roleplay y escritura creativa, con la particularidad de estar etiquetado como "uncensored", es decir, sin los filtros de contenido habituales en modelos comerciales.

El modelo esta afinado a partir de dos datasets especificos: MiniMax-M3.1-Flash-WritingPrompts y DeepSeek-V4.1-Flash-Charcards-Roleplay, lo que explica su especializacion en generacion de narrativa y simulacion de personajes. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el hecho de estar disponible en multiples cuantizaciones GGUF (desde Q2_K de 3,5 GB hasta f16 de 17,1 GB) lo hace accesible para despliegue en hardware de consumo.

La relevancia actual de este modelo radica en su combinacion de tamano manejable (8B), licencia permisiva y especializacion en tareas creativas y conversacionales sin censura, lo que lo convierte en una opcion practica para proyectos de roleplay, generacion de ficcion y asistentes conversacionales personalizados que requieran menos restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, segun libreria transformers) |
| Parametros totales | 8.489.553.920 (~8,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los metadatos indican que la libreria de referencia es transformers, lo que sugiere una arquitectura transformer estandar, pero no se especifica el tipo exacto (por ejemplo, Llama, Mistral, Qwen u otra familia). Tampoco se detallan el numero de capas, dimensiones de atencion ni mecanismos de atencion especificos.

En cuanto al entrenamiento, la model card indica que el modelo fue afinado sobre dos datasets: MiniMax-M3.1-Flash-WritingPrompts (orientado a prompts de escritura creativa) y DeepSeek-V4.1-Flash-Charcards-Roleplay (orientado a fichas de personaje y roleplay). No se especifica el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon tecnicas de RLHF o DPO. La presencia de archivos mmproj (multi-modal supplement) en el repositorio sugiere que el modelo base podria tener capacidades multimodales, aunque no se detalla su naturaleza.

## Capacidades

- Generacion de texto conversacional y narrativo, con especial enfasis en escritura creativa y roleplay.
- Simulacion de personajes y mantenimiento de roles en conversaciones multi-turno, gracias al entrenamiento con datasets de charcards y roleplay.
- Generacion de prompts de escritura y continuacion de historias.
- Modo "uncensored": el modelo no aplica filtros de contenido restrictivos, lo que permite generar texto sin las limitaciones habituales de modelos comerciales.
- Capacidades multimodales potenciales: la presencia de archivos mmproj sugiere soporte para entrada multimodal (imagenes), aunque no se detalla en la documentacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).

## Casos de uso

- Roleplay conversacional: el modelo puede mantener personajes consistentes en conversaciones largas gracias a su afinado con datasets de charcards y roleplay, siendo adecuado para plataformas de entretenimiento interactivo o juegos de rol textuales.
- Generacion de ficcion y narrativa creativa: su entrenamiento con WritingPrompts lo hace apto para continuar historias, generar dialogos y desarrollar tramas narrativas sin las restricciones de contenido de modelos censurados.
- Asistentes conversacionales personalizados: al ser un modelo de 8B con licencia Apache 2.0, puede desplegarse en entornos controlados para construir asistentes con personalidad definida y sin filtros de contenido corporativos.
- Generacion de guiones y dialogos para videojuegos: la capacidad de mantener personajes y estilos narrativos lo hace util para prototipado de dialogos en juegos indie o proyectos de narrativa interactiva.
- Investigacion sobre sesgos y seguridad en LLM: al ser un modelo "uncensored", puede servir como objeto de estudio para analizar comportamientos sin filtros y desarrollar tecnicas de alineacion o moderacion.
- Despliegue en hardware de consumo: las cuantizaciones GGUF (desde 3,5 GB en Q2_K hasta 9,1 GB en Q8_0) permiten ejecutar el modelo en GPUs consumer como RTX 3060, RTX 4060 o superiores mediante llama.cpp u Ollama, facilitando prototipado local sin infraestructura cloud.
- Generacion de contenido para comunidades de escritura: el modelo puede asistir en la creacion de relatos, fanfiction o contenido creativo en ingles para plataformas comunitarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (3,5 GB): aproximadamente 4-5 GB de VRAM.
  - Q4_K_M (5,3 GB): aproximadamente 6-7 GB de VRAM.
  - Q8_0 (9,1 GB): aproximadamente 10-11 GB de VRAM.
  - f16 (17,1 GB): aproximadamente 18-20 GB de VRAM.
- GPU recomendadas: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 para despliegue en produccion con f16 y alto throughput.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q8_0 en GPUs con 8-12 GB de VRAM; la version f16 requiere GPU de gama alta o profesional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (para versiones no GGUF), TGI (para safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ametrine-8B-GGUF | ~8,5B | no disponible | Apache 2.0 | GGUF | Especializado en roleplay y escritura creativa, uncensored |
| Llama 3 8B | 8B | 8K | Llama 3 Community | GGUF, safetensors | Modelo generalista, con filtros de contenido |
| Mistral 7B | 7,3B | 32K | Apache 2.0 | GGUF, safetensors | Generalista, licencia permisiva, sin especializacion en roleplay |
| Qwen 2.5 7B | 7,6B | 128K | Apache 2.0 | GGUF, safetensors | Multilingue, contexto largo, generalista |

La comparativa se basa en modelos de tamano similar ampliamente conocidos; no se dispone de datos de benchmarks que permitan comparar el rendimiento real de Ametrine-8B frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo "uncensored" afinado con datasets de roleplay y escritura creativa, puede reproducir sesgos presentes en esos datos y generar contenido potencialmente ofensivo, estereotipado o inapropiado sin filtros.
- Riesgo de alucinacion: como cualquier modelo de 8B, presenta riesgo de generar informacion falsa o inventada, especialmente en tareas factuales fuera de su dominio de especializacion.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; no se especifica la longitud de contexto, lo que limita su uso en tareas que requieran ventanas extensas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero el caracter "uncensored" puede implicar responsabilidades legales o eticas para el desplegador en funcion de la jurisdiccion y el caso de uso.
- Caveats para produccion: la ausencia de benchmarks publicados impide evaluar su calidad objetiva frente a alternativas; la falta de informacion sobre contexto y arquitectura dificulta la planificacion de recursos; el enfasis en roleplay y escritura creativa lo hace menos adecuado para tareas tecnicas, de codigo o razonamiento matematico.
- La presencia de archivos mmproj sugiere capacidades multimodales no documentadas, lo que puede generar expectativas no satisfechas si no se verifica su funcionamiento.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Ametrine-8B-GGUF
- Modelo base: https://huggingface.co/0xA50C1A1/Ametrine-8B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Ametrine-8B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Ametrine-8B-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Dataset WritingPrompts: https://huggingface.co/datasets/0xA50C1A1/MiniMax-M3.1-Flash-WritingPrompts
- Dataset Charcards-Roleplay: https://huggingface.co/datasets/0xA50C1A1/DeepSeek-V4.1-Flash-Charcards-Roleplay
- Referencia sobre cuantizaciones GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
