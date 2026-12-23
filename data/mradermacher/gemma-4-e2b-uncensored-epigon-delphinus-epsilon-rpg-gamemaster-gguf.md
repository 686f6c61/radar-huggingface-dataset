# mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF es un repositorio de cuantizaciones GGUF generado por mradermacher a partir del modelo base Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster, alojado originalmente en el espacio del usuario "Provider". El modelo se presenta como una variante "uncensored" orientada a rol conversacional, en concreto a tareas de Game Master (narrador/master de juegos de rol), segun indica su nombre.

Los metadatos del Hub registran 4.628.569.635 parametros de pesos, lo que situa al modelo en la categoria de aproximadamente 4,6 mil millones de parametros, coherente con la linea E2B de la familia Gemma. El repositorio contiene unicamente ficheros GGUF (cuantizaciones estaticas), con un tamano total de 49,4 GB repartido entre multiples niveles de cuantizacion, desde Q2_K hasta F16.

La relevancia de esta ficha es limitada: no hay model card tecnica, ni licencia declarada, ni idiomas, ni datos de entrenamiento o benchmarks. Toda la informacion disponible proviene de los metadatos del Hub y de los comentarios de configuracion de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere la familia Gemma; no confirmado en la informacion) |
| Parametros totales | 4.628.569.635 (metadatos de pesos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card disponible. El identificador del modelo sugiere que deriva de la familia Gemma (prefijo "Gemma-4-E2B"), pero no hay confirmacion de si emplea un transformer denso estandar, atencion lineal u otra variante. El numero de parametros (4,63 mil millones) es el unico dato estructural verificable.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. El sufijo "Uncensored" indica que se ha aplicado algun tipo de fine-tuning para reducir los filtros de rechazo del modelo base, pero se desconoce el metodo, el dataset y el alcance de dicha modificacion. Los sufijos "Epigon-Delphinus-Epsilon-RPG-GameMaster" sugieren una cadena de fine-tunes sucesivos especializados en narracion de juegos de rol, sin detalle tecnico disponible.

## Capacidades

- Generacion de texto conversacional, segun los tags del repositorio ("conversational").
- Orientacion a narracion de juegos de rol y actuacion como Game Master, segun el nombre del modelo.
- Comportamiento "uncensored" declarado en el nombre (no verificado ni documentado).
- Compatibilidad con endpoints, segun el tag "endpoints_compatible".
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Narracion de partidas de rol por texto: el modelo esta etiquetado como "RPG-GameMaster", por lo que su uso previsto es actuar como master de juego generando descripciones, dialogos de PNJ y resolucion narrativa de acciones de los jugadores en sesiones conversacionales multi-turno.
- Prototipado de chatbots de ficcion interactiva: al ser una variante "uncensored", puede emplearse en demos de narrativa interactiva donde se requiera menor tasa de rechazos, siempre que se evalue el riesgo de contenido inapropiado antes de exponerlo a usuarios.
- Experimentacion local con cuantizaciones GGUF: el repositorio ofrece 12 niveles de cuantizacion, lo que permite probar el modelo en hardware consumer (desde Q2_K hasta F16) y medir el compromiso calidad/tamano en una tarea concreta de narracion.
- Evaluacion de cadenas de fine-tuning: los sufijos del nombre indican una cadena de adaptaciones sucesivas; el modelo puede servir para estudiar como cada etapa de fine-tuning afecta al comportamiento conversacional frente al modelo base.
- Generacion de contenido de campana para juegos de mesa: con un prompt de sistema adecuado, puede redactar trasfondos, encuentros y descripciones de escenarios para partidas de rol de mesa.
- Integracion en pipelines de inferencia con llama.cpp o servidores compatibles con GGUF: al estar en formato GGUF, puede desplegarse en herramientas de inferencia local para pruebas de concepto sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en los 4,63 mil millones de parametros y los tamanos de cuantizacion declarados, un Q4_K_M de un modelo de ~4,6B suele ocupar del orden de 2,7-3 GB de pesos, y F16 del orden de 9,3 GB; estas cifras son estimaciones generales, no datos del repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible en la informacion; el rango de cuantizaciones (hasta Q2_K) sugiere que las variantes mas comprimidas estan pensadas para equipos con VRAM limitada, pero no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores tipo llama.cpp-server); el tag "endpoints_compatible" indica compatibilidad con endpoints, sin detalle del proveedor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion fundamentada. Como referencia estructural, el modelo tiene ~4,63 mil millones de parametros y se distribuye en GGUF; otros modelos de tamano similar de la familia Gemma o de familias abiertas cercanas podrian ser comparables, pero no hay datos en la informacion disponible para establecer la comparacion.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre entrenamiento, datos, alineacion ni evaluacion, lo que impide valorar su calidad de forma rigurosa.
- Licencia no disponible: no puede asumirse uso comercial; debe verificarse la licencia del modelo base y de los fine-tunes previos antes de cualquier despliegue.
- Variante "Uncensored": implica que los filtros de seguridad del modelo base han sido probablemente reducidos o eliminados; existe riesgo de generar contenido inapropiado, ofensivo o inseguro, especialmente en un contexto de juego de rol.
- Riesgo de alucinacion: no evaluado; en modelos de ~4,6B sin benchmarks publicados debe asumirse un riesgo alto en tareas facticas.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones largas sin verificar el limite real del modelo base.
- Idiomas no declarados: no hay garantia de soporte multilingue ni de calidad en castellano.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion por terceros.
- El repositorio contiene unicamente cuantizaciones; el modelo original reside en otro espacio ("Provider/..."), cuya disponibilidad y licencia no se han verificado.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
