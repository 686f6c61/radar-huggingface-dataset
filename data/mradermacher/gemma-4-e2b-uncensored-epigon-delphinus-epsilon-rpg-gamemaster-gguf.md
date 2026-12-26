# mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF es un conjunto de cuantizaciones GGUF estáticas del modelo Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster, un fine-tune comunitario de la familia Gemma 4 orientado a rol, escritura creativa y funciones de master de juego de rol de mesa. Las cuantizaciones las publica mradermacher, mantenedor habitual de versiones GGUF de modelos abiertos en Hugging Face.

El modelo base parte de Gemma-4-E2B, con 4.628.569.635 parámetros totales según los metadatos del Hub, y acumula ajustes sucesivos (etiquetados como Epigon, Delphinus y Epsilon), incluyendo DPO y una desactivación de filtros de contenido marcada como "uncensored" y "deslopped". Según las etiquetas del autor, el modelo es multimodal (visión y audio), soporta tool calling y function calling, y está pensado para usarse desde front-ends conversacionales como SillyTavern o como motor de narración en partidas de rol de mesa.

Su relevancia práctica es doble: por un lado, ofrece una variante de rol abierta y sin censura; por otro, mradermacher publica 13 cuantizaciones distintas (desde Q2_K de 3,1 GB hasta f16 de 9,4 GB) más dos complementos multimodales mmproj, lo que permite desplegarlo en casi cualquier GPU de consumo o en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4; detalles internos no disponibles) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; complementos mmproj Q8_0 y f16 |
| Idiomas soportados | Inglés (etiqueta de la model card); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base está en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Gemma-4-E2B, un transformer de aproximadamente 4.630 millones de parámetros totales según los metadatos del Hub. La model card no detalla la arquitectura interna (número de capas, atención, tamaño de vocabulario ni ventana de contexto), por lo que esos datos no están disponibles. Tampoco hay información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del ajuste.

Sí se documentan, a través de las etiquetas y la nomenclatura, varias etapas o técnicas aplicadas: ajuste fino transitivo (Epigon), deltas sucesivos (Delphinus, Epsilon), preferencias con DPO, eliminación de filtros de "slop" y "uncensored", y un enfoque de fine-tune dirigido a roleplay, escritura de cuentos, SillyTavern, "open game master" y juegos de rol tipo D&D. El autor también declara soporte multimodal (visión y audio) y de tool calling, aunque no se aportan detalles sobre cómo se incorporaron esas capacidades. El proceso de cuantización realizado por mradermacher es GGUF estático (quantize_version 2, convert_type hf) sin skip en el proyector multimodal.

## Capacidades

- Generación de texto y escritura creativa: relatos, descripciones de escenas y fichas de personajes, según las etiquetas roleplay y storywriting.
- Rol y "game master" abierto: etiquetas open-game-master, ttrpg y dnd apuntan a uso como narrador y árbitro de partidas de rol.
- Soporte de tool calling y function calling.
- Multimodal: visión y audio, con complementos mmproj Q8_0 y f16 para habilitar las entradas multimodales en llama.cpp.
- Conversacional y compatible con front-ends tipo SillyTavern.
- "Uncensored": filtros de contenido relajados mediante ajuste comunitario.
- Idiomas: inglés según la model card; el resto no disponible.
- No se documentan capacidades de razonamiento extendido, agentes multi-paso ni modo "thinking" en la información disponible.

## Casos de uso

- Partidas de rol de mesa automatizadas: el modelo actúa como master de juego en una campaña de D&D o similar, describiendo escenas, gestionando PNJ y resolviendo tiradas a partir del estado que se le pasa en el prompt; su ajuste específico "open-game-master" y "dnd" es exactamente el escenario para el que fue afinado.
- Front-ends de conversación para tendencias de rol: uso en SillyTavern con contextos multi-turno, con la ventaja de que su licencia Apache 2.0 permite integrarlo en herramientas de terceros sin restricciones adicionales.
- Escritura creativa asistida: generación de cuentos, continuaciones y diálogos en inglés con tono narrativo, aprovechando el ajuste en storywriting y la ausencia de filtros de contenido.
- Asistentes de voz o con entrada de audio: gracias al soporte multimodal declarado y a los complementos mmproj, puede recibir audio del usuario en pipelines de llama.cpp con módulos multimodales.
- Sistemas de agentes con tool calling en roles narrativos: por ejemplo, un máster virtual que llama a una función de tirada de dados, consulta una base de datos de hechizos o actualiza el inventario del jugador mediante function calling.
- Prototipado en estaciones de trabajo modestas: las cuantizaciones Q4_K_M (3,5 GB) y Q3_K_S (3,2 GB) permiten ejecutar un modelo multimodal de ~4,6 B parámetros en GPU de 6-8 GB de VRAM o en CPU, lo que lo hace útil para desarrollo y demostraciones sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (peso de los parámetros) según cuantización: Q2_K 3,1 GB; Q3_K_S 3,2 GB; Q3_K_M 3,3 GB; Q3_K_L 3,4 GB; IQ4_XS 3,4 GB; Q4_K_S y Q4_K_M 3,5 GB; Q5_K_S y Q5_K_M 3,7 GB; Q6_K 3,9 GB; Q8_0 5,0 GB; f16 9,4 GB. Añadir 0,7 GB (mmproj Q8_0) o 1,1 GB (mmproj f16) si se usan capacidades multimodales.
- Añadir entre 1 y 2 GB de VRAM extra para la caché KV y buffers según la longitud de contexto.
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores pueden ejecutar Q8_0 o f16 sin problemas; tarjetas de 6-8 GB (RTX 2060, RTX 3060 8 GB) manejan Q4_K_M o Q3_K_S.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; para CUDA o metal, llama.cpp con backend correspondiente.
- GPU de datacenter (A100, H100): innecesarias por tamaño, aunque compatibles; el modelo puede ejecutarse también en CPU con las cuantizaciones pequeñas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF | 4,63 B | No disponible | Apache 2.0 | Fine-tune de rol sin censura, multimodal, GGUF estáticos |
| Modelo base Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster | ~4,63 B | No disponible | Apache 2.0 | Fuente de las cuantizaciones, pesos en transformers |
| mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-i1-GGUF | ~4,63 B | No disponible | Apache 2.0 | Variante con cuantizaciones ponderadas/imatrix, útil para comparar calidad-tamaño |
| Otros fine-tunes GGUF de rol de ~3-7 B | No disponible | No disponible | Variable | No se dispone de datos concretos en la información proporcionada para establecer comparación numérica |

## Limitaciones y advertencias

- Modelo "uncensored": el ajuste comunitario relaja los filtros de contenido; esto implica riesgo de generar salidas inapropiadas o alejadas de políticas de uso corporativas si se despliega en producción sin moderación externa.
- Riesgo de alucinación: al tratarse de un modelo de ~4,6 B parámetros con fine-tune específico en narrativa, la fiabilidad factual en tareas de conocimiento general o precision técnica no está garantizada y no hay benchmarks que la respalden.
- Idiomas: la única lengua declarada es el inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Contexto: la longitud de contexto no está documentada, por lo que debe validarse empíricamente antes de usarse en conversaciones largas de rol.
- Licencia Apache 2.0: permite uso comercial, pero el autor del modelo base no ofrece garantías sobre el comportamiento ético ni la ausencia de sesgos heredados del preentrenamiento de Gemma.
- Multimodalidad: requiere cargar los ficheros mmproj junto con el GGUF; sin ellos, las capacidades de visión y audio no funcionan y llama.cpp puede rechazar entradas multimodales.
- Nombre muy largo y estructura de carpetas: las rutas de descarga son extensas y pueden romper scripts con límites de longitud de ruta en Windows.
- No se documentan datos de entrenamiento, composición del dataset ni metodología de DPO, lo que dificulta evaluar sesgos específicos.

## Enlaces

- [Hugging Face: mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF](https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF)
- [Modelo base en Hugging Face](https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster)
- [Cuantizaciones ponderadas i1 (imatrix)](https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-i1-GGUF)
- [Resumen y lista de descargas del modelo (hf.tst.eu)](https://hf.tst.eu/model#Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF)
- [Guía de uso de GGUF de TheBloke](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Gráfico comparativo de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas de Artefact2 sobre cuantizaciones GGUF](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Página de peticiones de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [nethype GmbH](https://www.nethype.de/)
