# EthicalSecurity-Agency-ceo/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-i1-GGUF

## Resumen

`gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-i1-GGUF` es una cuantizacion en formato GGUF, generada con el metodo imatrix de mradermacher, del modelo `DavidAU/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme`. Este modelo base es a su vez un fine-tune derivado de Gemma 3 4B Instruct de Google, sometido a tecnicas de "abliteration" y "decensoring" que eliminan o reducen las capas de rechazo (refusal) del modelo original. El resultado es un modelo conversacional de 3.880.263.168 parametros (aproximadamente 3,88 mil millones) orientado a generar respuestas sin las restricciones de seguridad tipicas del modelo instruct original.

La relevancia de esta publicacion reside en su naturaleza de cuantizacion ligera: el repositorio ofrece una bateria extensa de variantes GGUF (desde IQ1_S de 1,2 GB hasta Q6_K y superiores) que permiten ejecutar un modelo de casi 4B parametros en hardware de consumo, incluyendo CPU y GPUs con poca VRAM. El repositorio ocupa 48,4 GB en total, lo que refleja la gran cantidad de archivos cuantizados incluidos. La model card indica que se trata de un modelo con capacidad de vision (menciona archivos mmproj en el repositorio estatico), aunque el pipeline no esta declarado en los metadatos del Hub.

Es importante senalar que este repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 16 de diciembre de 2026 y no dispone de licencia declarada en los metadatos. El autor del repositorio es `EthicalSecurity-Agency-ceo`, mientras que la cuantizacion fue realizada por mradermacher sobre el modelo base de DavidAU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3 4B Instruct; detalles especificos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, entre otras (cuantizacion imatrix/weighted) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones), con archivo imatrix incluido |

## Arquitectura y entrenamiento

El modelo base es `DavidAU/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme`, un fine-tune de Gemma 3 4B Instruct. La nomenclatura indica que se han aplicado tecnicas de "abliteration" (modificacion de pesos para suprimir direcciones de activacion asociadas al rechazo) y "decensoring" (eliminacion de comportamientos de censura), dando lugar a la variante "heretic-uncensored-abliterated-Extreme". No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tune, ni si se emplearon tecnicas de RLHF o DPO en el proceso de alineacion original de Gemma 3 ni en el fine-tune posterior.

La cuantizacion GGUF ha sido realizada por mradermacher mediante cuantizacion ponderada con imatrix (archivo `imatrix.gguf` incluido en el repositorio), lo que permite generar cuantizaciones de baja precision con perdida de calidad reducida. El repositorio incluye tambien un repositorio estatico hermano (`mradermacher/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-GGUF`) donde se alojan los archivos mmproj para la parte de vision, lo que confirma que el modelo base conserva capacidad multimodal de imagen. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con el estilo de un modelo instruct.
- Capacidad de vision (el repositorio hace referencia a archivos mmproj en el repositorio estatico), heredada de Gemma 3 4B.
- Comportamiento "uncensored" y "abliterated": el modelo ha sido modificado para reducir los rechazos ante peticiones que el modelo original rechazaria.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Modo de razonamiento (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad en LLM: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Gemma 3 4B Instruct original, especialmente en tareas de evaluacion de rechazos y sesgos.
- Generacion de texto creativo sin filtros: para proyectos de escritura creativa o generacion de contenido donde las restricciones del modelo instruct original resultan limitantes, ejecutandose localmente en GPUs de consumo con cuantizaciones Q4_K_M o IQ4_XS (2,4-2,5 GB).
- Analisis de imagenes en local: gracias a la capacidad de vision heredada de Gemma 3 y a los archivos mmproj del repositorio estatico, puede emplearse para descripcion de imagenes o extraccion de informacion visual en entornos sin conexion.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (1,4-2,3 GB) permiten ejecutar el modelo en CPUs modernas o GPUs integradas, util para prototipado rapido y pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 variantes GGUF, lo que lo convierte en un banco de pruebas para medir el impacto de la cuantizacion en la calidad de un modelo de ~3,88B parametros.
- Chatbot conversacional local en ingles: con cuantizaciones Q4_K_M o Q5_K_M (2,5-3,5 GB) puede ejecutarse en una RTX 3060 o superior para asistencia conversacional en ingles sin dependencia de la nube.
- Red teaming y pruebas de robustez: util para investigadores que necesitan un modelo que no rechace peticiones adversarias para evaluar la eficacia de sus propios sistemas de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de archivo indicados en la model card):
  - IQ1_S: 1,2 GB; IQ1_M: 1,3 GB; IQ2_XXS: 1,4 GB; IQ2_XS/IQ2_S: 1,5 GB; IQ2_M: 1,6 GB; Q2_K_S: 1,7 GB; IQ3_XXS/Q2_K: 1,8 GB; IQ3_XS/IQ3_S/Q3_K_S: 2,0 GB; IQ3_M: 2,1 GB; Q3_K_M: 2,2 GB; Q3_K_L: 2,3 GB; IQ4_XS: 2,4 GB; IQ4_NL/Q4_0: 2,5 GB. Las cuantizaciones superiores (Q4_K_M, Q5_K_M, Q6_K) no aparecen con tamano en el fragmento disponible, pero por escala serian aproximadamente 2,7-3,5 GB.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion proporcionada. Por tamano, cualquier GPU con 4 GB o mas de VRAM puede ejecutar cuantizaciones Q4; GPUs de 6-8 GB (RTX 3060, RTX 4060, RTX 2070) permiten cuantizaciones Q5/Q6 con margen.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas de VRAM para cuantizaciones Q4, y en GPUs de 2-3 GB o CPUs para cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El repositorio incluye etiqueta `endpoints_compatible`. Para vision, requiere los archivos mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-i1-GGUF (este) | 3,88B | No disponible | No disponible | GGUF en HF | Cuantizacion imatrix de un fine-tune abliterated de Gemma 3 4B |
| Gemma 3 4B Instruct (Google) | ~3,88B | No disponible en la informacion | Gemma Terms of Use (no confirmado en la informacion) | Pesos en HF | Modelo original con alineacion de seguridad completa |
| DavidAU/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme | ~3,88B | No disponible | No disponible | Pesos en HF | Modelo base sin cuantizar del que deriva este repositorio |
| mradermacher/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-GGUF | ~3,88B | No disponible | No disponible | GGUF estatico en HF | Cuantizaciones estaticas del mismo modelo base, incluye mmproj |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y decensoring, lo que elimina o reduce los mecanismos de rechazo: puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es apto para despliegues orientados al publico sin una capa de moderacion externa.
- Sesgos conocidos: no disponible en la informacion proporcionada, pero al derivar de Gemma 3 hereda los sesgos del modelo original, potencialmente amplificados por el proceso de abliteration.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; al tratarse de un modelo de ~3,88B parametros, el riesgo es inherentemente mayor que en modelos de mayor tamano.
- Limitaciones de contexto: la longitud de contexto no esta declarada en la informacion proporcionada.
- Limitaciones de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia no esta declarada en los metadatos del repositorio. El modelo base Gemma 3 tiene sus propios terminos de uso que deben verificarse antes de cualquier uso comercial; la ausencia de licencia explicita en este repositorio es un caveat importante.
- El repositorio tiene 0 descargas y 0 likes, creado en diciembre de 2026: no hay evidencia de uso comunitario ni validacion independiente de la calidad de las cuantizaciones.
- La cuantizacion IQ1/IQ2 produce degradacion notable de calidad (la propia model card advierte "very low quality" para Q2_K_S y "for the desperate" para IQ1_S); para produccion se recomienda Q4_K_M o superior.
- El pipeline no esta declarado en el Hub, lo que puede complicar la integracion automatica con librerias que dependen de ese metadato.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, codigo, matematicas) respecto al Gemma 3 4B Instruct original; no hay benchmarks que cuantifiquen esta perdida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-GGUF
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#gemma-3-4b-it-heretic-uncensored-abliterated-Extreme-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
