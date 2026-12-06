# mradermacher/Omega-Evolution-70B-v2.1-GGUF

## Resumen

Omega-Evolution-70B-v2.1-GGUF es la version cuantizada en formato GGUF del modelo Omega-Evolution-70B-v2.1, desarrollado originalmente por el usuario ReadyArt y cuantizado por mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face. Se trata de un modelo de lenguaje de 70.553.706.560 parametros (aproximadamente 70,5 mil millones) derivado de la familia Llama 3.3, orientado explicitamente a roleplay, contenido para adultos (ERP) y conversacion sin alineamiento de seguridad, segun los tags declarados por el autor.

El modelo base es un fine-tune de Llama 3.3 70B, por lo que hereda la arquitectura transformer densa de esa familia y su licencia Llama 3.3. La version aqui documentada es una compilacion de cuantizaciones estaticas en GGUF (desde Q2_K hasta Q8_0) pensada para su despliegue con llama.cpp y herramientas compatibles, lo que permite ejecutar un modelo de 70B en hardware mas modesto que el requerido por los pesos en precision completa.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy especifico (roleplay/ERP sin alineamiento) que interesa a un nicho de la comunidad; por otro, ilustra el flujo habitual de cuantizacion de modelos de 70B y las decisiones de compromiso entre tamano, calidad y requisitos de hardware. No se dispone de informacion sobre datos de entrenamiento, benchmarks ni longitud de contexto especifica del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3, segun licencia y model card) |
| Parametros totales | 70.553.706.560 (~70,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); existen tambien cuantizaciones con imatrix en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Omega-Evolution-70B-v2.1 es un fine-tune de Llama 3.3 70B, un transformer denso con atencion por cabezas agrupadas (GQA) y las innovaciones propias de la familia Llama 3.3. No se dispone de informacion detallada sobre el proceso de entrenamiento del fine-tune: no se especifican el numero de tokens utilizados, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras variantes de alineamiento. Los tags del modelo (nsfw, explicit, roleplay, unaligned, dangerous, ERP) sugieren que el fine-tune fue deliberadamente desalineado respecto a las salvaguardas del modelo original, probablemente mediante entrenamiento supervisado sobre datasets de roleplay y contenido explicito.

La version documentada aqui es una cuantizacion GGUF realizada por mradermacher mediante su pipeline habitual, que incluye conversion desde safetensors y generacion de cuantizaciones estaticas en multiples niveles de precision. El autor indica que las cuantizaciones con imatrix (ponderadas) estan disponibles en un repositorio separado (i1-GGUF), lo que sugiere que las de este repositorio son cuantizaciones estaticas sin matriz de importancia. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dialogos multi-turno de roleplay.
- Roleplay y narrativa interactiva, incluyendo contenido explicito para adultos (ERP) segun los tags del autor.
- Generacion de texto sin alineamiento de seguridad ("unaligned"), lo que implica menor rechazo a peticiones que otros modelos filtrarian.
- Conversacion general en ingles; el modelo esta etiquetado unicamente para ese idioma.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta soporte de vision, audio ni otras modalidades.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta afinado especificamente para mantener personajes y coherencia narrativa en dialogos multi-turno; su tamano de 70B le permite sostener contextos extensos y matices de personaje que modelos mas pequenos pierden.
- Escritura creativa para adultos: generacion de narrativa explicita o erotica para plataformas de ficcion interactiva, donde el desalineamiento deliberado evita los rechazos que sufren modelos alineados.
- Investigacion sobre alineamiento y seguridad: util como caso de estudio de un modelo deliberadamente desalineado, para analizar comportamiento, sesgos y riesgos en entornos controlados de laboratorio.
- Simulacion de personajes en videojuegos o experiencias interactivas: integrable via llama.cpp en backends de inferencia para generar respuestas de NPC con personalidad, siempre que el contenido adulto sea aceptable en el producto.
- Generacion de dialogos para guiones o ficcion serializada: el modelo puede producir variantes de escenas y dialogos con consistencia de tono, util para escritores que trabajan contenido adulto.
- Experimentacion con cuantizaciones de 70B en hardware de consumo: la disponibilidad de Q2_K a Q8_0 permite a desarrolladores evaluar el compromiso calidad/tamano de un 70B en GPUs de 24-48 GB, sirviendo como banco de pruebas para pipelines de cuantizacion.
- Despliegue local privado: al ejecutarse con llama.cpp en hardware propio, permite generar contenido sensible sin enviar datos a APIs externas, relevante para usuarios que requieren privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q2_K ~26,5 GB; Q3_K_S ~31 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50 GB; Q6_K ~58 GB; Q8_0 ~75,1 GB.
- A estas cifras hay que anadir el KV cache, que crece con la longitud de contexto; para contextos largos conviene reservar varios GB adicionales.
- GPU recomendadas: para Q4_K_M en una sola GPU se necesita al menos 48 GB (A6000, L40S, A100 80GB, H100); para Q8_0 se requiere una A100 80GB o H100 80GB, o bien repartir entre varias GPUs.
- En GPUs de consumo: Q2_K y Q3_K_S caben en una RTX 3090/4090 de 24 GB solo parcialmente (offloading parcial a CPU), con penalizacion de velocidad; las cuantizaciones Q4 o superiores no caben en 24 GB y requieren offloading o multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo OpenAI. No se recomienda vLLM ni TGI para GGUF (aunque vLLM tiene soporte experimental de GGUF, la ruta nativa es llama.cpp).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Evolution-70B-v2.1 (este) | ~70,5B | no disponible | llama3.3 | Roleplay/ERP sin alineamiento | GGUF en HF |
| Llama 3.3 70B Instruct | ~70,5B | 128K (segun model card oficial de Meta) | llama3.3 | Asistente general alineado | Pesos oficiales y multiples cuantizaciones |
| Modelos roleplay 70B de la comunidad (p. ej. fine-tunes de Llama 3.1/3.3) | ~70B | variable | segun base | Roleplay, a menudo con menos filtros | GGUF en HF |

La comparativa cuantitativa de rendimiento no esta disponible: no se han publicado benchmarks del fine-tune ni del modelo base en la informacion proporcionada. Frente a Llama 3.3 70B Instruct, la diferencia principal es el desalineamiento deliberado y el enfoque en roleplay/ERP, no una mejora de capacidades generales.

## Limitaciones y advertencias

- Contenido explicito y para adultos: el modelo esta etiquetado como nsfw, explicit y not-for-all-audiences; no es apto para productos dirigidos a menores ni para entornos laborales sin control.
- Modelo desalineado ("unaligned", "dangerous"): puede generar contenido danino, ilegal o eticamente problematico; requiere moderacion externa si se expone a usuarios finales.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos; no se dispone de evaluaciones de fidelidad para este fine-tune.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea degradado.
- Longitud de contexto no documentada: no se puede asumir la ventana de 128K de Llama 3.3 sin verificacion; conviene probar el comportamiento en contextos largos antes de produccion.
- Licencia Llama 3.3: impone restricciones de uso (politica de uso aceptable de Meta, limite de 700 millones de usuarios mensuales para ciertos usos, requisitos de atribucion). El uso comercial esta permitido bajo esas condiciones, pero el contenido generado sigue siendo responsabilidad del desplegador.
- Procedencia y trazabilidad limitadas: el fine-tune lo publica un usuario individual (ReadyArt) sin documentacion de entrenamiento; no hay garantias sobre la composicion del dataset ni sobre posibles sesgos incorporados.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse para integraciones que lo requieran.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Omega-Evolution-70B-v2.1-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Omega-Evolution-70B-v2.1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Omega-Evolution-70B-v2.1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Omega-Evolution-70B-v2.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
