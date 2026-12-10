# mradermacher/FrankenGemma-26B-A4B-v1-i1-GGUF

## Resumen

FrankenGemma-26B-A4B-v1-i1-GGUF es la versión cuantizada en formato GGUF del modelo FrankenGemma-26B-A4B-v1, desarrollado originalmente por EldritchLabs y cuantizado por mradermacher. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones de parámetros activos por token, construido a partir de la familia Gemma y fusionado mediante mergekit. Su enfoque declarado es la escritura creativa, la narración de ficción, el roleplay y la generación de tramas en géneros como terror, suspense, romance y ciencia ficción.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para un uso sin censura (uncensored), con capacidad de generar contenido explícito o soez. La versión aquí descrita es la colección de cuantizaciones i1 (imatrix) generadas por mradermacher, que abarcan desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB), lo que permite desplegarlo en hardware de consumo con distintos compromisos de calidad y velocidad.

La relevancia de esta ficha radica en que combina una arquitectura MoE de tamaño medio con un conjunto de cuantizaciones muy amplio, lo que facilita su ejecución local en GPUs de consumo. No obstante, la información pública sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, y la model card original no detalla estos aspectos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), basado en la familia Gemma; fusión mediante mergekit |
| Parámetros totales | 25.971.339.550 (aproximadamente 26B) |
| Parámetros activos | Aproximadamente 4B (según el nombre A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base original está en safetensors |

## Arquitectura y entrenamiento

El modelo base FrankenGemma-26B-A4B-v1 es una fusión (merge) de modelos de la familia Gemma realizada con mergekit, configurada como una arquitectura MoE con aproximadamente 26B parámetros totales y unos 4B activos por token. La etiqueta "dense" en los tags sugiere que algunos componentes del merge podrían provenir de modelos densos, mientras que "moe_della" apunta a una configuración MoE específica. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización i1 utiliza un archivo imatrix (matriz de importancia) para ponderar la cuantización de los tensores, lo que en la práctica mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño. El repositorio incluye el archivo imatrix.gguf (0,2 GB) para que los usuarios puedan generar sus propias cuantizaciones. No se han documentado innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto creativo y narrativo: ficción, relatos, novelas, guiones y poesía.
- Escritura en géneros específicos: terror, suspense, romance, ciencia ficción y fantasía.
- Roleplay y roleplaying conversacional, incluyendo escenarios multi-turno.
- Generación de tramas y subtramas (plot generation, sub-plot generation).
- Continuación de escenas (scene continue) y escritura vívida (vivid writing, vivid prosing).
- Modo conversacional y generación de diálogo.
- Contenido sin censura (uncensored), incluyendo lenguaje soez (swearing) y temáticas oscuras (dark writing).
- Soporte de vision: la model card indica que es un modelo de visión y que los archivos mmproj, si existen, están en el repositorio estático.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Generación de ficción por capítulos: el modelo puede producir relatos largos y coherentes en géneros como terror o ciencia ficción, manteniendo el tono y los personajes a lo largo de la narración gracias a su naturaleza conversacional y su entrenamiento orientado a la escritura creativa.
- Roleplay interactivo: adecuado para aplicaciones de rol conversacional con personajes persistentes, donde el modelo mantiene una personalidad y un estilo definidos a lo largo de múltiples turnos.
- Asistencia a escritores: generación de borradores, subtramas y escenas alternativas para autores que necesitan superar bloqueos creativos, con la ventaja de que el modelo no aplica filtros de contenido.
- Creación de contenido para videojuegos narrativos: generación de diálogos y descripciones para juegos de rol o aventuras conversacionales, donde la ausencia de censura permite tramas más adultas.
- Prototipado de chatbots de personaje: despliegue local de un asistente con personalidad definida para demos o pruebas de concepto, usando cuantizaciones Q4_K_M o Q5_K_M en GPUs de consumo.
- Generación de contenido para comunidades de fanfiction: producción de relatos y continuaciones en géneros populares (romance, suspense) con un estilo vívido y sin restricciones temáticas.
- Experimentación con modelos MoE en local: investigadores que quieran estudiar el comportamiento de un MoE de 26B con 4B activos en hardware asequible, gracias al amplio rango de cuantizaciones disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: desde aproximadamente 9-10 GB para IQ2_XXS/IQ2_XS hasta unos 23-24 GB para Q6_K; las cuantizaciones intermedias Q4_K_M ocupan alrededor de 17,3 GB y Q5_K_M unos 19,7 GB.
- GPU recomendadas: para cuantizaciones altas (Q5_K_M, Q6_K) se recomienda una RTX 4090 (24 GB) o una A100/H100; para cuantizaciones medias (Q4_K_M, Q4_K_S) una RTX 3090/4090 o una RTX 4080 (16 GB) puede ser suficiente; para cuantizaciones bajas (IQ2, IQ3) una RTX 3060 de 12 GB o similar.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 12 GB o más, eligiendo la cuantización adecuada; las cuantizaciones IQ1/IQ2 permiten incluso GPUs de 8-10 GB, aunque con pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; también es posible usar vLLM o TGI si se convierte el modelo a safetensors, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida. Al ser un MoE con 4B parámetros activos, la velocidad de generación debería ser superior a la de un modelo denso de 26B, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FrankenGemma-26B-A4B-v1 (este) | 26B totales / 4B activos | No disponible | Apache 2.0 | GGUF (i1 y estático) | Enfoque en ficción y roleplay sin censura |
| Gemma 2 27B | 27B densos | 8K | Gemma license | Safetensors, GGUF | Modelo denso de Google, más restrictivo en contenido |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Safetensors, GGUF | MoE más grande, mayor contexto, pero requiere más VRAM |
| Qwen2.5 32B | 32B densos | 128K | Apache 2.0 | Safetensors, GGUF | Mayor contexto y capacidades multilingües, pero denso y más pesado |

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo entrenado principalmente con datos en inglés y orientado a ficción, puede reflejar sesgos culturales y de género presentes en su corpus; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: como todo modelo generativo, puede inventar hechos, nombres o detalles; en tareas de ficción esto es esperado, pero en usos informativos requiere verificación.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el soporte multilingüe se limita al inglés según la model card; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el modelo base puede heredar restricciones de la familia Gemma; conviene revisar los términos del modelo original de EldritchLabs.
- Contenido sin censura: el modelo puede generar lenguaje soez, contenido violento o sexual; no es adecuado para aplicaciones dirigidas a menores o entornos con políticas de contenido estrictas.
- Caveat para producción: la información sobre arquitectura interna, datos de entrenamiento y benchmarks es muy escasa; se recomienda evaluar el modelo en el dominio concreto antes de desplegarlo. Las cuantizaciones IQ1 e IQ2 pueden degradar notablemente la calidad.

## Enlaces

- [Hugging Face: mradermacher/FrankenGemma-26B-A4B-v1-i1-GGUF](https://huggingface.co/mradermacher/FrankenGemma-26B-A4B-v1-i1-GGUF)
- [Modelo base: EldritchLabs/FrankenGemma-26B-A4B-v1](https://huggingface.co/EldritchLabs/FrankenGemma-26B-A4B-v1)
- [Cuantizaciones estáticas: mradermacher/FrankenGemma-26B-A4B-v1-GGUF](https://huggingface.co/mradermacher/FrankenGemma-26B-A4B-v1-GGUF)
- [Página de descargas del cuantizador](https://hf.tst.eu/model#FrankenGemma-26B-A4B-v1-i1-GGUF)
- [README de referencia de TheBloke sobre GGUF](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
