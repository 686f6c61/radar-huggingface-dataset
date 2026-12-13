# mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF

## Resumen

Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored, publicada por mradermacher. Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 19.953.319.680 parametros totales (aproximadamente 20B), del cual se activan unos 4.200 millones por token segun indica el propio nombre del modelo (A4.20B). El modelo base ha sido sometido a un proceso de expert pruning mediante la tecnica REAP (expert pruning) y dispone de capacidad de vision.

La relevancia de esta publicacion radica en que ofrece el modelo base en formato GGUF con cuantizaciones de tipo i1 (imatrix), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y derivados. El repositorio incluye un amplio abanico de cuantizaciones desde IQ1_S (6,7 GB) hasta niveles de mayor precision, ademas de un fichero imatrix para generar cuantizaciones propias. El modelo esta orientado a conversacion y solo declara soporte para ingles.

La licencia es Apache 2.0, lo que facilita su uso comercial. La variante "Uncensored" del nombre indica que el modelo base ha sido ajustado para reducir los rechazos y el filtrado de contenido, un aspecto que conviene tener en cuenta en despliegues en produccion. El modelo se distribuye bajo la libreria transformers y esta etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con expert pruning (REAP); soporte de vision |
| Parametros totales | 19.953.319.680 (aproximadamente 20B) |
| Parametros activos | aproximadamente 4.200 millones (A4.20B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M y superiores |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es una arquitectura mixture-of-experts con aproximadamente 20B parametros totales y unos 4.200 millones activos por token. Incorpora capacidad de vision, tal como indican las etiquetas del repositorio (vision) y la referencia a ficheros mmproj en el repositorio estatico. El modelo base ha sido sometido a un proceso de poda de expertos mediante REAP (expert pruning), una tecnica que elimina expertos redundantes de la capa MoE para reducir el tamano total manteniendo el rendimiento.

Las cuantizaciones de este repositorio son de tipo i1, generadas con ficheros imatrix (importance matrix), lo que mejora la calidad respecto a cuantizaciones estaticas de tamano equivalente. El repositorio incluye el propio fichero imatrix para que el usuario pueda generar sus propias cuantizaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Procesamiento de vision: el modelo base incluye capacidad multimodal, con ficheros mmproj en el repositorio estatico.
- Razonamiento y generacion de codigo: capacidades propias de un modelo de lenguaje de 20B, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Variante "Uncensored": el modelo base ha sido ajustado para reducir rechazos y filtrado de contenido.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Despliegue local en hardware de consumo: gracias a las cuantizaciones i1 desde 6,7 GB (IQ1_S) hasta 15 GB o mas, el modelo puede ejecutarse en GPUs consumer mediante llama.cpp u Ollama, lo que permite prototipar aplicaciones de chat sin infraestructura cloud.
- Generacion de texto conversacional en ingles: el modelo esta orientado a conversacion y puede emplearse en asistentes de chat multi-turno donde se requiera un modelo de aproximadamente 20B con activacion MoE reducida.
- Procesamiento de imagenes y texto: al disponer de capacidad de vision, puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas sobre imagenes, cargando los ficheros mmproj del repositorio estatico.
- Experimentacion con modelos sin filtrado: la variante Uncensored resulta adecuada para investigacion sobre comportamiento de modelos y estudios de alineacion, donde se necesita un modelo con menos rechazos.
- Generacion de cuantizaciones propias: el repositorio incluye el fichero imatrix, lo que permite a desarrolladores crear cuantizaciones a medida con llama.cpp para ajustar el equilibrio entre tamano y calidad.
- Evaluacion comparativa de tecnicas de poda: al estar construido sobre un modelo con expert pruning (REAP), sirve para estudiar el impacto de la poda de expertos en la calidad de las cuantizaciones.
- Integracion en pipelines de inferencia local: la compatibilidad con endpoints y el formato GGUF facilitan su uso en servidores de inferencia basados en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. IQ1_S ocupa 6,7 GB; IQ2_M, 8,4 GB; IQ3_M, 10,0 GB; IQ4_XS, 11,2 GB; Q4_K_M, 13,5 GB; Q5_K_M, 15 GB o mas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: las cuantizaciones de menor tamano (IQ1_S a IQ3_M, entre 6,7 y 10 GB) caben en GPUs con 8-12 GB de VRAM; las de mayor tamano (Q4_K_M en adelante) requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp y derivados (Ollama, entre otros) al tratarse de formato GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La variante "Uncensored" reduce el filtrado de contenido, lo que implica un mayor riesgo de generar contenido inapropiado, ofensivo o danino; requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de datos especificos de evaluacion.
- Las cuantizaciones de menor tamano (IQ1_S, IQ1_M, Q2_K_S) presentan calidad reducida, segun advierte el propio autor en la model card.
- No se dispone de informacion sobre la longitud de contexto del modelo.
- No se dispone de informacion sobre sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored).
- El repositorio tiene 239,5 GB de tamano total debido al gran numero de cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
