# mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF

## Resumen

Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster es un ajuste fino del modelo Gemma 4 de 12B de Google, orientado a rol (roleplay), escritura creativa y juego de rol de mesa (TTRPG) como "Game Master" abierto. El modelo ha sido sometido a un proceso de "deslopping" y entrenamiento con DPO, con el objetivo de eliminar el contenido superfluo y las restricciones de seguridad habituales, resultando en un modelo "uncensored" para generacion de narrativa sin filtros.

Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que facilita la ejecucion del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base tiene 11.907.350.576 parametros (~11,9B), soporta tool calling y function calling, y presenta capacidades multimodales (vision) segun las etiquetas del repositorio, aunque la cuantizacion GGUF omite el proyector multimodal (skip_mmproj).

La relevancia actual radica en su especializacion para narrativa interactiva y simulacion de Game Master en partidas de rol, un nicho donde los modelos generalistas suelen fallar por censura excesiva o respuestas genericas. La disponibilidad de 12 niveles de cuantizacion (desde Q2_K de 4,9 GB hasta Q8_0 de 12,8 GB) permite desplegarlo desde equipos modestos hasta estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4; detalles especificos no disponibles) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 4 12B, una arquitectura transformer con 11,9B de parametros. El ajuste fino fue realizado por el autor del modelo base (Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster) e incluye tecnicas de DPO (Direct Preference Optimization) y un proceso de "deslopping" para eliminar respuestas redundantes o de relleno. Las etiquetas indican capacidades de tool calling, function calling y multimodalidad (vision), aunque no se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni la metodologia concreta de RLHF.

La version GGUF ha sido generada por mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf), con cuantizaciones estaticas de tipo K-quant e IQ-quant. Existe ademas una version con cuantizaciones ponderadas/imatrix (i1-GGUF) publicada por el mismo autor. No se dispone de informacion sobre innovaciones tecnicas especificas como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto narrativo y escritura creativa (storywriting, creative writing).
- Interpretacion de rol (roleplay) y simulacion de Game Master para juegos de rol de mesa (TTRPG, D&D).
- Tool calling y function calling.
- Capacidades multimodales y de vision (segun etiquetas del repositorio; el proyector multimodal no se incluye en los archivos GGUF, marcado como skip_mmproj).
- Modo conversacional multi-turno.
- Compatibilidad con SillyTavern y entornos de rol.
- Modelo "uncensored" (sin filtros de seguridad habituales) y "deslopped" (sin relleno superfluo).
- Soporte de razonamiento y agentes multi-paso implicitamente por la arquitectura base Gemma 4, aunque no se detalla en la model card.
- Capacidad multilingue limitada al ingles segun los metadatos (language: en).

## Casos de uso

- Simulacion de Game Master en partidas de rol de mesa: el modelo actua como narrador y arbitro de una partida de D&D o TTRPG, gestionando reglas, descripciones de escenarios y decisiones de jugadores en conversaciones multi-turno. Es adecuado por su especializacion declarada en open-game-master y ttrpg.
- Escritura creativa interactiva en SillyTavern: integrado en SillyTavern para generar narrativa de ficcion sin las restricciones de censura de los modelos comerciales, ideal para autores que necesitan explorar tramas adultas o controvertidas.
- Generacion de contenido narrativo para videojuegos: produccion de dialogos, descripciones de misiones y texto de mundo para RPGs, aprovechando el ajuste especifico en creative writing y storywriting.
- Agentes conversacionales con tool calling: el modelo soporta function calling, por lo que puede integrarse en pipelines que requieran invocar herramientas (calculo de dados, consulta de estados de personaje, acceso a reglas) durante la generacion narrativa.
- Prototipado de chatbots de rol en local: con cuantizaciones Q4_K_S (7,1 GB) o Q4_K_M (7,5 GB) puede ejecutarse en GPU de consumo para desarrollar y probar experiencias de rol sin costes de API.
- Generacion de aventuras y campanas personalizadas: el modelo puede crear modulos de aventura completos (mapas descritos, PNJ, encuentros) a partir de premisas dadas, gracias a su entrenamiento en TTRPG y su ventana de contexto (no disponible pero presumiblemente amplia en la base Gemma 4).
- Investigacion sobre modelos sin censura: util para investigadores que estudian el efecto de la eliminacion de filtros de seguridad en modelos 12B, comparando comportamiento frente a Gemma 4 estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q3_K_L ~6,7 GB; IQ4_XS ~6,8 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q5_K_S ~8,4 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. A estos valores hay que sumar el overhead de contexto KV cache.
- GPU recomendadas: para Q8_0 o Q6_K, GPUs con 16 GB o mas (RTX 4080, RTX 4090, A100, H100). Para Q4_K_M (7,5 GB), GPUs de 8-12 GB (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070).
- Cabe en GPU de consumo: si, desde Q2_K (4,9 GB) en GPUs de 6-8 GB (RTX 3060, RTX 4060), hasta Q5_K_M (8,6 GB) en GPUs de 12 GB (RTX 3060 12GB, RTX 4070).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) es compatible con transformers. La model card menciona endpoints_compatible.
- Latencia y throughput estimados: no disponible.
- Nota: el repo completo ocupa 83,4 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF deseado.
- La cuantizacion omite el proyector multimodal (skip_mmproj), por lo que las capacidades de vision no estan disponibles en esta version GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster (GGUF, este) | 11,9B | no disponible | Apache 2.0 | Hugging Face (GGUF e i1-GGUF) | Especializado en rol/TTRPG, uncensored, tool calling |
| Gemma 4 12B (base de Google) | ~12B | no disponible | Gemma license (no disponible en detalle) | Hugging Face | Modelo generalista con filtros de seguridad |
| mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-i1-GGUF | 11,9B | no disponible | Apache 2.0 | Hugging Face | Mismo modelo con cuantizaciones imatrix/ponderadas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de seguridad, por lo que puede generar contenido inapropiado, ofensivo o danino. No apto para aplicaciones orientadas al publico general sin moderacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero al derivar de Gemma 4 hereda los sesgos potenciales del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM de 12B; especialmente relevante en contextos de reglas de rol donde el modelo puede inventar mecanicas.
- Idioma: solo ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- Capacidades de vision: no disponibles en esta version GGUF al omitirse el proyector multimodal.
- Longitud de contexto: no especificada; no asumir ventanas superiores a las del modelo base sin verificar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- Cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente el rendimiento; se recomienda Q4_K_M o superior para produccion.
- El modelo puede presentar "looping" o degeneracion en contextos largos de rol si no se configuran correctamente los parametros de muestreo.
- No se han publicado benchmarks que validen su calidad frente a alternativas; evaluar empiricamente antes de usar en produccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Cuantizaciones imatrix/ponderadas (i1-GGUF): https://huggingface.co/mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-i1-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
