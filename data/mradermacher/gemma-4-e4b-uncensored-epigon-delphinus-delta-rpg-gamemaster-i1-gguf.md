# mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF

## Resumen

`mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF` es una colección de cuantizaciones GGUF (con fichero imatrix) de un modelo derivado de Gemma 4 E4B, afinado para rol, escritura creativa y dirección de partidas de rol de mesa (TTRPG), con soporte declarado de tool calling, visión y audio. El autor de la cuantización es mradermacher, que publica versiones estáticas y ponderadas/imatrix del modelo base alojado en `Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster`.

El modelo base presenta 7.463.013.674 parámetros según los metadatos del Hub y una licencia Apache 2.0. La model card lo etiqueta como "uncensored", "deslopped" y entrenado con DPO, y lo orienta a casos de uso de SillyTavern, open game master y escritura de historias. Su relevancia práctica reside en ofrecer una variante sin filtros de contenido y con formato GGUF listo para ejecutarse en local con llama.cpp y derivados.

La información disponible se limita a los metadatos del Hub y a la model card del cuantizador; no se incluyen detalles del entrenamiento, del dataset, de la arquitectura interna ni de la longitud de contexto del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo indica la familia Gemma 4 E4B; no se detalla la arquitectura interna) |
| Parámetros totales | 7.463.013.674 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S, además de fichero imatrix |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. Las etiquetas de la model card indican que se trata de un modelo de la familia Gemma 4 E4B, con capacidades multimodales declaradas (visión y audio) y soporte de tool calling y function calling. La etiqueta `dpo` sugiere que se ha aplicado ajuste por preferencias (Direct Preference Optimization) en alguna fase del entrenamiento, y `deslopped` indica que el autor del modelo base eliminó o redujo comportamientos de rechazo o censura presentes en el modelo original.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF adicional, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. El repositorio de mradermacher es una cuantización: el autor aplica cuantizaciones ponderadas con fichero imatrix generado sobre el modelo base, y facilita además cuantizaciones estáticas en un repositorio hermano.

## Capacidades

- Generación de texto y escritura creativa, orientada a rol y narrativa interactiva.
- Dirección de partidas de rol de mesa (TTRPG/D&D) como "open game master".
- Soporte de tool calling y function calling, según las etiquetas de la model card.
- Capacidades multimodales declaradas: visión y audio (los ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estáticas).
- Comportamiento "uncensored": el modelo base ha sido modificado para reducir rechazos en contenido sensible.
- Integración prevista con frontends de rol como SillyTavern.
- Idioma principal: inglés.
- No se documentan capacidades de razonamiento extendido (modo thinking), agentes multi-paso ni matemáticas avanzadas más allá de lo que implique el modelo base.

## Casos de uso

- **Dirección de partidas de rol de mesa (TTRPG/D&D)**: el modelo está etiquetado como `open-game-master` y `dnd`, por lo que puede generar descripciones de escena, interpretar PNJ y resolver acciones de jugadores en partidas por texto. Su orientación a `uncensored` permite escenas de fantasía oscura o violencia narrativa sin rechazos.
- **Escritura creativa y narrativa interactiva**: con las etiquetas `storywriting` y `creative-writing`, es adecuado para generar relatos, diálogos y continuaciones de ficción en inglés, incluyendo contenido maduro.
- **Rol conversacional en SillyTavern**: la etiqueta `sillytavern` indica compatibilidad con este frontend; el formato GGUF permite cargarlo en llama.cpp o en backends compatibles que expongan la API de SillyTavern.
- **Asistente de juego con tool calling**: las etiquetas `tool-calling` y `function-calling` sugieren que puede invocar funciones para tirar dados, consultar tablas de reglas o gestionar el estado de la partida en una aplicación de juego.
- **Prototipado multimodal en local**: al declarar visión y audio, puede usarse para experimentar con entrada de imágenes o audio en pipelines de llama.cpp con ficheros mmproj, siempre que se verifiquen las capacidades reales del modelo base.
- **Despliegue en hardware de consumo**: las cuantizaciones de menor tamaño (Q2_K, IQ2_M, IQ3_XXS) permiten ejecutar el modelo en GPU de gama media o en CPU con llama.cpp, útil para pruebas de concepto de asistentes de rol sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no se proporciona una estimación oficial. Como referencia orientativa a partir del tamaño del repositorio (4,4 GB) y de los parámetros (7.463 millones), las cuantizaciones de 4 bits ocuparían del orden de 4-5 GB y las de 2-3 bits del orden de 2-3 GB; estas cifras son estimaciones, no datos del autor.
- **GPU recomendadas**: no disponible en la documentación. Por el tamaño del modelo, cabría esperar ejecución en GPU de consumo como RTX 4090 o RTX 3090 con cuantizaciones de 4 bits o superiores, y en GPU de gama media con cuantizaciones de 2-3 bits; no obstante, no hay confirmación del autor.
- **Cabe en GPU de consumo**: probablemente sí en cuantizaciones bajas, pero no se confirma en la información proporcionada.
- **Opciones de despliegue**: llama.cpp y backends compatibles con GGUF (Ollama, LM Studio, text-generation-webui, koboldcpp) son las opciones naturales para este formato. La model card remite a las instrucciones de TheBloke para el uso de ficheros GGUF y menciona la concatenación de ficheros multiparte.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características declaradas. Alternativas de la misma categoría (modelos de ~7B orientados a rol y escritura creativa sin filtros, con distribución GGUF):

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Gemma-4-E4B Uncensored Epigon Delphinus Delta RPG GameMaster) | 7.463 millones | no disponible | Apache 2.0 | GGUF | Etiquetas de rol, TTRPG, tool calling, visión y audio; inglés |
| Modelos de la familia Gemma 4 E4B sin ajuste | no disponible | no disponible | Apache 2.0 | transformers, GGUF | Versión base sin las modificaciones de "uncensored" ni el ajuste de rol |
| Otras variantes uncensored de 7B para rol (p. ej. derivados de Mistral o Llama) | ~7.000 millones | variable | variable (Apache 2.0 o licencias comunitarias) | GGUF | No se dispone de datos concretos en la información proporcionada |

No se han publicado benchmarks que permitan comparar el rendimiento con estas alternativas.

## Limitaciones y advertencias

- **Idioma**: solo se declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- **Contenido sin filtros**: la etiqueta `uncensored` implica que el modelo puede generar contenido sensible, violento o sexual; requiere moderación y políticas de uso adecuadas en producción.
- **Alucinación**: no hay datos de evaluación; como todo modelo de lenguaje, puede inventar hechos, reglas de juego o referencias.
- **Contexto**: se desconoce la longitud de contexto del modelo base, lo que limita planificar conversaciones largas o partidas extensas.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base ha sido modificado por terceros ("uncensored", "deslopped"); conviene revisar las condiciones del modelo base original de Gemma y las implicaciones de las modificaciones.
- **Multimodalidad**: las capacidades de visión y audio se declaran en etiquetas, pero no se documenta su funcionamiento ni los ficheros mmproj concretos; deben verificarse antes de usarlas.
- **Cuantizaciones de baja precisión**: las variantes IQ1 e IQ2 pueden degradar notablemente la calidad; la model card recomienda IQ frente a cuantizaciones no IQ de tamaño similar.
- **Repositorio recién creado**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF
- Modelo base: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Perfil de nicoboss: https://huggingface.co/nicoboss
