# mradermacher/Carissime-30B-i1-GGUF

## Resumen

Carissime-30B-i1-GGUF es un repositorio de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base Indexnusrefather/Carissime-30B, un modelo de lenguaje de gran tamano orientado a roleplay, escritura creativa y conversacion en ingles. La ficha corresponde a la variante cuantizada con metodo imatrix (prefijo i1), pensada para ejecucion local con llama.cpp y servidores compatibles con GGUF.

El modelo base cuenta con 27.854.794.240 parametros segun los metadatos del Hub, lo que lo situa en la categorIa de modelos de aproximadamente 28B-30B. El autor del modelo base lo etiqueta con la arquitectura denominada muse_glimmer, aunque no se proporcionan detalles adicionales sobre su diseno interno. La model card indica que se trata de un modelo con capacidades de vision, con archivos mmproj disponibles en el repositorio de cuantizaciones estaticas.

La relevancia de este repositorio es practica: ofrece mas de veinte variantes de cuantizacion (desde Q2_K hasta Q6_K, pasando por familias IQ) que permiten ejecutar un modelo de casi 28.000 millones de parametros en hardware de consumo con distintos compromisos de memoria y calidad. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (no se detalla en la model card) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M; tambien incluye archivo imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (el modelo base en formato transformers) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no aporta informacion tecnica sobre la arquitectura interna mas alla de la etiqueta muse_glimmer. Se trata de un modelo de aproximadamente 28.000 millones de parametros derivado de Indexnusrefather/Carissime-30B, y el autor lo describe como modelo con capacidades de vision, lo que implica un componente de proyeccion multimodal (mmproj) distribuido en el repositorio de cuantizaciones estaticas.

En cuanto a los datos, la model card referencia el dataset Indexnusrefather/DSV-4.1-1017-RP-COT, de tematica roleplay con cadenas de razonamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. La etiqueta unsloth sugiere que el modelo base se ajusto con herramientas de Unsloth, pero este dato no se confirma en la documentacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y escritura creativa.
- Razonamiento encadenado (COT) segun la denominacion del dataset de entrenamiento (RP-COT).
- Capacidades de vision: la model card indica que es un modelo multimodal con archivos mmproj disponibles en el repositorio de cuantizaciones estaticas.
- Compatible con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo de razonamiento explicito (thinking mode): no se menciona en la model card.

## Casos de uso

- Personajes conversacionales y bots de rol: el modelo esta entrenado especificamente con un dataset de roleplay con razonamiento (RP-COT), lo que lo hace adecuado para mantener personajes coherentes en conversaciones largas en ingles.
- Escritura creativa asistida: generacion de ficcion, dialogos y narrativa con control de estilo, aprovechando el ajuste orientado a creatividad declarado en las etiquetas.
- Prototipado de experiencias de chat en local: las cuantizaciones GGUF permiten ejecutar el modelo en estaciones de trabajo sin GPU de centro de datos, usando llama.cpp u Ollama para pruebas de concepto.
- Evaluacion de cuantizaciones: el repositorio incluye un archivo imatrix y mas de veinte variantes, lo que permite comparar calidad frente a huella de memoria en un mismo modelo base.
- Generacion de dialogos para datasets sinteticos: el modelo puede producir conversaciones etiquetadas en ingles que sirvan como material de entrenamiento o evaluacion de otros sistemas.
- Despliegue con vision en entornos con recursos limitados: usando los archivos mmproj del repositorio estatico junto con una cuantizacion Q4 o Q5, se puede montar un asistente multimodal sobre imagenes en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 10,8 GB con la cuantizacion i1-Q2_K (la model card indica que IQ3_XXS probablemente es mejor a tamano similar); las variantes Q4_K_M y Q5_K_M se situarian aproximadamente entre 16 y 20 GB para un modelo de 28.000 millones de parametros, aunque el tamano exacto de cada archivo no aparece en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo, las cuantizaciones bajas (Q2/Q3) caben en GPU de consumo de 12-16 GB como la RTX 4080 o RTX 4090, mientras que Q4/Q5 requieren 24 GB o mas.
- Cabe en GPU de consumo: si, al menos con las cuantizaciones Q2 y Q3; para Q4 en adelante se recomienda una GPU de 24 GB o repartir capas entre GPU y CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con text-generation-inference y endpoints compatibles segun las etiquetas. El repositorio estatico de cuantizaciones esta en https://huggingface.co/mradermacher/Carissime-30B-GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- El repositorio completo ocupa 39,7 GB, pero solo es necesario descargar la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Carissime-30B-i1-GGUF | 27,9B | no disponible | apache-2.0 | GGUF | Cuantizaciones imatrix de un modelo de roleplay con vision |
| Indexnusrefather/Carissime-30B | 27,9B | no disponible | apache-2.0 | transformers | Modelo base sin cuantizar |
| mradermacher/Carissime-30B-GGUF | 27,9B | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas; incluye archivos mmproj |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su uso en castellano no esta validado.
- La model card no documenta la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- No hay benchmarks publicados, por lo que la calidad relativa frente a otros modelos de ~28B no esta verificada.
- El ajuste a roleplay y escritura creativa puede aumentar el riesgo de respuestas inventadas o poco fieles a hechos; conviene anadir verificacion en usos informativos.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (DSV-4.1-1017-RP-COT) no detalla su procedencia ni restricciones, lo que conviene revisar antes de desplegar en produccion.
- Las cuantizaciones muy bajas (Q2_K, IQ2_*, IQ1_*) degradan la calidad; la propia model card sugiere preferir IQ3_XXS frente a Q2_K.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de su comportamiento en produccion.
- El repositorio cuantizado no incluye los archivos mmproj; para usar la parte de vision hay que descargarlos del repositorio estatico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Carissime-30B-i1-GGUF
- Modelo base: https://huggingface.co/Indexnusrefather/Carissime-30B
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Carissime-30B-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Carissime-30B-i1-GGUF
- Dataset de entrenamiento: Indexnusrefather/DSV-4.1-1017-RP-COT (referenciado en la model card; no se proporciona URL directa)
- Guia de uso de archivos GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Web del patrocinador: https://www.nethype.de/
