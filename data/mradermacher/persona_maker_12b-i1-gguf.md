# mradermacher/Persona_Maker_12B-i1-GGUF

## Resumen

Persona_Maker_12B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Persona_Maker_12B, desarrollado originalmente por SicariusSicariiStuff y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 12.247.802.880 parámetros (aproximadamente 12,2 mil millones) afinado específicamente para tareas de roleplay, generación de fichas de personaje (character cards) y generación de personas. El modelo base está orientado a la creación y mantenimiento de personajes coherentes en conversaciones multi-turno, un nicho con demanda creciente en aplicaciones de entretenimiento, simulación y asistentes personalizados.

La relevancia de esta ficha radica en que ofrece el modelo en múltiples niveles de cuantización (desde IQ1_S de 3,1 GB hasta Q6_K de 10,2 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. El formato GGUF y el uso de cuantizaciones con imatrix lo hacen compatible con llama.cpp y sus derivados (Ollama, LM Studio, etc.), facilitando su integración en entornos locales sin depender de infraestructura en la nube.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que suma atractivo para productos que requieran generación de personajes o roleplay. El modelo está etiquetado únicamente para inglés y utiliza el formato de prompt ChatML, según los tags de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta en la informacion disponible) |
| Parametros totales | 12.247.802.880 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones i1 con imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el numero de parametros (12,2 mil millones) y el ecosistema de cuantizacion, se trata de un transformer decoder-only de escala media, adecuado para inferencia en hardware de consumo. El modelo base es SicariusSicariiStuff/Persona_Maker_12B, y esta version es una cuantizacion con imatrix realizada por mradermacher, que aplica pesos de importancia (importance matrix) para preservar la calidad en cuantizaciones agresivas.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Los tags indican un enfasis en roleplay, character-cards, persona-generation y el uso de formato ChatML, lo que sugiere un ajuste fino supervisado orientado a conversacion y generacion de personajes. La innovacion tecnica destacable de esta publicacion es el uso de cuantizaciones i1 con imatrix, que segun la model card ofrecen mejor relacion calidad/tamano que las cuantizaciones estaticas equivalentes (por ejemplo, i1-IQ3_S "beats Q3_K*").

## Capacidades

- Generacion de texto conversacional orientada a roleplay y mantenimiento de personajes coherentes a lo largo de la conversacion.
- Generacion de fichas de personaje (character cards) y definicion de personas con atributos, tono y estilo consistentes.
- Soporte de formato ChatML para estructuracion de mensajes de sistema, usuario y asistente.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso en la informacion disponible.
- No se documenta modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Creacion de personajes para juegos de rol conversacionales: el modelo puede generar y mantener fichas de personaje detalladas (trasfondo, motivaciones, estilo de habla) y sostener interacciones multi-turno coherentes con esa persona, gracias a su ajuste especifico en roleplay y character cards.
- Asistentes virtuales con personalidad definida: en productos de entretenimiento o acompanamiento, se puede definir una persona concreta mediante el prompt de sistema en formato ChatML y desplegar el modelo cuantizado en Q4_K_M (7,6 GB) en una GPU de consumo para inferencia local con baja latencia.
- Generacion automatizada de contenido narrativo: guionistas y creadores pueden usar el modelo para producir dialogos y descripciones consistentes con un personaje dado, iterando sobre borradores sin salir del personaje.
- Prototipado de chatbots de marca: empresas que quieran simular una voz de marca concreta pueden ajustar el prompt de sistema y validar la experiencia antes de invertir en un modelo mayor, usando la cuantizacion IQ4_XS (6,8 GB) en estaciones de trabajo con 8-12 GB de VRAM.
- Simulacion de entrevistas o entrenamiento de habilidades sociales: el modelo puede encarnar un entrevistador o un interlocutor con una personalidad definida, util en herramientas de formacion, siempre que se acepte el sesgo y las limitaciones del ingles.
- Investigacion sobre coherencia de personajes: academicos pueden usar el modelo como baseline para estudiar consistencia de persona en conversaciones largas, aprovechando las distintas cuantizaciones para comparar el impacto de la compresion en la fidelidad del personaje.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones IQ2 e IQ1 (3,1-4,5 GB), es posible ejecutar el modelo en portatiles con GPU integrada o en CPU mediante llama.cpp, aunque con perdida notable de calidad en los niveles mas bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el overhead de contexto. Orientativamente: IQ1_S ~3,1 GB, IQ2_M ~4,5 GB, IQ3_M ~5,8 GB, IQ4_XS ~6,8 GB, Q4_K_M ~7,6 GB, Q5_K_M ~8,8 GB, Q6_K ~10,2 GB. Anadir 1-2 GB adicionales para el contexto KV cache segun la longitud de contexto configurada.
- GPU recomendadas: para Q4_K_M y superiores, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100 o H100. Para cuantizaciones IQ2/IQ3, GPUs de 6-8 GB como RTX 3060 8 GB o RTX 4060.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones. Las cuantizaciones IQ1 e IQ2 caben en GPUs de 4-6 GB; Q4_K_M requiere al menos 8 GB; Q6_K requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, pero esta version concreta es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Persona_Maker_12B-i1-GGUF | 12,2 B | no disponible | Apache 2.0 | GGUF | Afinado para roleplay y character cards, solo ingles |
| Modelo base Persona_Maker_12B | 12,2 B | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |
| Cuantizaciones estaticas Persona_Maker_12B-GGUF | 12,2 B | no disponible | Apache 2.0 | GGUF | Alternativa sin imatrix, menor calidad en tamanos pequenos |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Sesgos: no se documentan evaluaciones de sesgo; al ser un modelo afinado para roleplay, puede reproducir estereotipos presentes en los datos de entrenamiento.
- Alucinacion: como todo modelo generativo, puede inventar informacion, especialmente en contextos de personajes o narrativas; no debe usarse como fuente de hechos sin verificacion.
- Contexto: se desconoce la longitud maxima de contexto; conviene validar el comportamiento en conversaciones largas antes de desplegarlo en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y de los datos de entrenamiento originales.
- Calidad en cuantizaciones bajas: las cuantizaciones IQ1 e IQ2 estan marcadas como "for the desperate" o "mostly desperate" en la model card, con perdida de calidad significativa; para produccion se recomienda Q4_K_M o superior.
- Uso responsable: al estar orientado a roleplay, puede generar contenido inapropiado si no se filtran los prompts; se recomienda implementar moderacion en aplicaciones publicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Persona_Maker_12B-i1-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Persona_Maker_12B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Persona_Maker_12B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Persona_Maker_12B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
