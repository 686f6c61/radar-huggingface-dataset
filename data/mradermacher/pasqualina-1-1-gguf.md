# mradermacher/pasqualina-1.1-GGUF

## Resumen
Pasqualina 1.1 es un modelo de lenguaje de ~1.080 millones de parametros disenado especificamente para tareas de correccion gramatical y edicion minima de texto (GEC, minimal-edit). El modelo original lo desarrolla el usuario `marinarosa` bajo arquitectura MiniCPM (etiqueta `minicpm`), y esta ficha corresponde a las versiones cuantizadas en GGUF publicadas por `mradermacher`, un prolifico distribuidor de cuantizaciones para inferencia local.

El modelo esta orientado a la correccion de texto en ingles y portugues brasileno, con soporte declarado para edicion por parrafos y orientacion comercial (licencia Apache 2.0). Su relevancia actual reside en que ofrece una alternativa ligera y de baja huella de memoria (a partir de 0,6 GB en Q2_K) para integrar correccion gramatical en pipelines de edicion, preprocesado de datos y herramientas de escritura sin recurrir a modelos de gran escala.

Con 1.080.632.832 parametros de pesos completos y una ventana de contexto no especificada en la informacion disponible, Pasqualina 1.1 encaja en el nicho de modelos pequenos especializados en tareas de reescritura controlada, donde la latencia y el coste de inferencia son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM (tag `minicpm`), transformer; detalles internos no disponibles |
| Parametros totales | 1.080.632.832 (~1,08 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (GGUF) |
| Idiomas soportados | Ingles (en) y portugues brasileno (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers; pesos originales del modelo base no especificados en la informacion disponible) |

## Arquitectura y entrenamiento
La informacion disponible indica unicamente que el modelo base `marinarosa/pasqualina-1.1` esta asociado a arquitectura MiniCPM, una familia de transformers compactos optimizados para eficiencia. Se trata, por tanto, de un transformer pequeno (~1,08 B parametros) orientado a tareas de reescritura controlada, en concreto correccion gramatical y edicion minima (minimal-edit), donde se busca modificar solo los fragmentos necesarios del texto en lugar de regenerarlo por completo.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, si se aplico RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La etiqueta `english-editing` y la referencia a `paragraph-editing` sugieren que el conjunto de datos de entrenamiento incluyo tareas de edicion de parrafos, pero no hay mas detalle.

## Capacidades
- Generacion de texto en ingles y portugues brasileno.
- Correccion gramatical (GEC) y correccion de estilo basada en edicion minima.
- Edicion de parrafos completos, manteniendo el resto del texto sin cambios.
- Formato conversacional (`conversational` en los tags, con endpoints compatibles).
- Capacidad de reescritura controlada: reemplazo de fragmentos concretos por versiones corregidas.
- No se han documentado capacidades de razonamiento avanzado, codigo, matematicas, vision, tool calling, function calling o agentes multi-paso en la informacion disponible.
- El tag `commercial` y la licencia Apache 2.0 indican uso comercial permitido sin restricciones adicionales declaradas.

## Casos de uso
- Correccion automatica de textos academicos en ingles y portugues: el modelo puede integrarse en editores o herramientas de asistencia para corregir errores gramaticales en ensayos y articulos, devolviendo el texto con ediciones minimas y preservando la voz del autor.
- Preprocesado de datasets: en el pipeline de preparacion de corpus para entrenamiento de modelos, Pasqualina 1.1 puede normalizar y corregir texto de usuarios en ingles y portugues brasileno, reduciendo ruido ortografico y gramatical antes de la tokenizacion.
- Revision legal o administrativa: documentos internos en portugues brasileno pueden pasar por una fase de correccion automatizada previa a la revision humana, gracias a que la edicion minima reduce el riesgo de reescribir contenido legal sensible.
- Herramientas de escritura para autores no nativos de ingles: integracion en suites de ofimatica o servicios web para revisar parrafos de blogs y articulos, dado el bajo coste de inferencia (modelo de ~1 B en cuantizaciones Q4 de 0,8 GB).
- Asistencia a la lectura y accesibilidad: sistemas que releen textos introducidos por voz o por personas con dislexia pueden emplear el modelo para corregir errores gramaticales y devolver una version legible en tiempo real.
- Integracion en aplicaciones moviles o edge: la cuantizacion Q2_K (0,6 GB) y Q3 permiten ejecutar el modelo en dispositivos con poca memoria, habilitando correccion gramatical offline en aplicaciones de escritura.
- Generacion controlada en pipelines de moderacion de contenido: el modelo puede normalizar textos de usuarios antes de pasar filtros de analisis, garantizando entrada homogenea en ingles y portugues.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: segun la cuantizacion, entre ~0,6 GB (Q2_K) y ~2,3 GB (f16), incluyendo overhead de contexto. Para Q4_K_M (0,8 GB) se recomienda al menos 2-3 GB de VRAM libre para una ventana razonable.
- GPU recomendadas: practicamente cualquier GPU consumer puede ejecutarlo. Concretamente, RTX 3050/3060/4060/4090, asi como A100 y H100 si se despliega en servidor. Tambien es viable en CPU via llama.cpp.
- Caben en GPU consumer: si; el modelo completo en Q4_K_M ocupa menos de 1 GB, por lo que incluso portatiles con GPU integrada o Apple Silicon (M1/M2/M3) pueden ejecutarlo.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime que admita GGUF (koboldcpp, LM Studio, etc.). El repo tambien declara compatibilidad con transformers y endpoints compatibles, aunque para GGUF lo habitual es llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible. En una GPU consumer moderna, un modelo de ~1 B en Q4_K_M suele generar decenas de tokens por segundo, pero no se ha publicado medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina 1.1 (GGUF) | ~1,08 B | no disponible | no disponible | Apache 2.0 | GGUF en HF |
| Modelo base `marinarosa/pasqualina-1.1` | ~1,08 B | no disponible | no disponible | Apache 2.0 | pesos transformers en HF |
| Otros correctores GEC ligeros (p. ej. modelos T5-small/Flan-T5-base para GEC) | 60 M-250 M | 512-2048 | no disponible | Apache 2.0/MIT segun modelo | amplia en HF |

No se dispone de datos de benchmarks ni de comparativas oficiales entre Pasqualina 1.1 y otros correctores gramaticales, por lo que la comparacion con alternativas de la misma tarea (modelos T5 pequenos ajustados para GEC, como los empleados en tareas BEA-2019) es unicamente cualitativa: Pasqualina 1.1 es de mayor tamano (~1 B frente a 60-250 M de T5) pero esta especializado en edicion minima y parrafos. No disponible como tabla de rendimiento.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse en ingles y portugues brasileno, es probable que herede sesgos de esos corpus.
- Riesgo de alucinacion: como modelo de reescritura, puede introducir cambios no solicitados si la instruccion no esta bien acotada; conviene validar el resultado en dominios sensibles (legal, medico).
- Limitaciones de idioma: solo ingles y portugues brasileno. No se garantiza calidad en otros idiomas, incluido el castellano.
- Limitaciones de contexto: la longitud de contexto no esta publicada; para edicion de parrafos largos podria truncarse sin aviso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe respetar los terminos originales del modelo base `marinarosa/pasqualina-1.1` y del autor de la cuantizacion (mradermacher), que no impone restricciones adicionales conocidas.
- Caveat de produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para GEC (tarea sensible a errores), se recomienda Q4_K_M o superior.
- Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion segun la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la captura: modelo muy reciente y sin validacion comunitaria.

## Enlaces
- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/pasqualina-1.1-GGUF
- Modelo base: https://huggingface.co/marinarosa/pasqualina-1.1
- Pagina de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Overview y lista de descargas: https://hf.tst.eu/model#pasqualina-1.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
