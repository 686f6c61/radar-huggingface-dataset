# mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-i1-GGUF es una cuantizacion en formato GGUF realizada por mradermacher sobre el modelo master-is-six/Qwen4-35B-A3B-RP-Uncensored, un ajuste fino orientado a roleplay y escritura creativa sin censura ("uncensored", "abliterated") a partir de la familia Qwen4 con arquitectura MoE (Mixture of Experts). El modelo emplea un esquema de 35B parametros totales con 3B activos por token, lo que permite inferencia relativamente economica pese al tamano total. Los pesos en safetensors del repositorio original suman 55.518.065.792 parametros, un dato que no coincide con la denominacion comercial "35B-A3B" y que conviene tener en cuenta al planificar el despliegue.

Esta ficha se centra en la version cuantizada i1 (imatrix) publicada por mradermacher, que ofrece un abanico de cuantizaciones desde IQ1_S (~19,9 GB) hasta Q6_K (~51,1 GB), pasando por opciones recomendadas como IQ4_XS, Q4_K_M (~36,1 GB) o Q5_K_M (~40,9 GB). El modelo base incorpora capacidades multimodales segun la model card ("vision model"), con ficheros mmproj alojados en el repositorio estatico complementario. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino.

El interes practico de esta publicacion reside en la posibilidad de ejecutar un modelo de gran tamano con activacion dispersa en hardware de consumo, usando llama.cpp u otros runners compatibles con GGUF, y en su orientacion explicita a casos de uso de roleplay, narrativa interactiva y asistentes conversacionales sin las restricciones de alineamiento habituales. Es relevante para desarrolladores que necesitan un modelo local para prototipado de agentes conversacionales o generacion creativa, asumiendo los riesgos asociados a un modelo sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun etiquetas qwen4_moe / qwen4-moe |
| Parametros totales | 55.518.065.792 (safetensors); denominacion comercial 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); safetensors en el modelo base |
| Tamano del repositorio | 678,0 GB |
| Fichero imatrix | disponible (0,5 GB) |
| Capacidad multimodal | si (vision, ficheros mmproj en repositorio estatico) |
| Descargas | 25.418 |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-09 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), identificado por las etiquetas qwen4_moe, qwen4-35b-a3b y 35b-a3b. El esquema A3B implica que, aunque el modelo contiene decenas de miles de millones de parametros, solo aproximadamente 3B se activan por token, lo que reduce el coste computacional de la inferencia y hace viable su ejecucion en GPUs de consumo con cuantizaciones agresivas. El dato de safetensors (55,5B) sugiere que el recuento real de parametros es superior al que indica la denominacion comercial, probablemente por incluir embeddings y componentes multimodales; no se dispone de desglose oficial de parametros por componente.

El modelo base master-is-six/Qwen4-35B-A3B-RP-Uncensored es un ajuste fino post-entrenado (etiquetas post-trained, sft, rl) orientado a roleplay y escritura creativa, con tecnicas declaradas de "abliterated" y "zero-lobotomy" para eliminar el rechazo de contenido. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni los detalles del proceso de RLHF/DPO. La cuantizacion i1 de mradermacher emplea ficheros imatrix (matriz de importancia) para ponderar la cuantizacion, lo que en la practica suele mejorar la calidad frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay y escritura creativa.
- Generacion de codigo y matematicas: capacidad esperable por herencia de la familia Qwen4, aunque no confirmada en la informacion disponible.
- Capacidades multimodales: la model card indica explicitamente "This is a vision model", con ficheros mmproj en el repositorio estatico.
- Modelo sin censura ("uncensored", "abliterated", "zero-lobotomy"): no aplica rechazo de contenido en las respuestas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino (segun metadatos del modelo base).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con el ecosistema transformers.
- Integracion con frontends de roleplay como SillyTavern (etiqueta sillytavern).

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta ajustado especificamente para mantener personajes y tramas en conversaciones multi-turno, por lo que es adecuado para frontends como SillyTavern con personajes persistentes.
- Escritura creativa asistida: generacion de ficcion, dialogos y continuaciones narrativas sin las restricciones de contenido de modelos alineados, util para autores que trabajan con tematicas sensibles.
- Prototipado local de asistentes conversacionales: con cuantizaciones Q4_K_M (~36,1 GB) o IQ4_XS (~31,1 GB) puede ejecutarse en estaciones de trabajo con una sola GPU de 48 GB o en configuraciones multi-GPU de consumo.
- Experimentacion en investigacion sobre alineamiento y seguridad: el caracter "abliterated" lo convierte en un caso de estudio para analizar el comportamiento de modelos sin censura y sus riesgos.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local mediante llama.cpp, permite procesar conversaciones sensibles sin enviar datos a servicios externos.
- Generacion de contenido multimodal: al ser un modelo de vision, puede emplearse para tareas que combinen imagen y texto, aunque los ficheros mmproj deben descargarse del repositorio estatico complementario.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 23 variantes i1 permite medir el impacto de la cuantizacion en la calidad narrativa y la coherencia en tareas de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto):
  - IQ1_S / IQ1_M: ~20-21 GB.
  - IQ2_M / Q2_K: ~24-25 GB.
  - IQ3_M / Q3_K_M: ~28-29 GB.
  - IQ4_XS: ~31 GB.
  - Q4_K_M (recomendada por el autor): ~36 GB.
  - Q5_K_M: ~41 GB.
  - Q6_K: ~51 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) para cuantizaciones medias-altas; configuraciones multi-GPU (2x RTX 4090 de 24 GB) para Q4_K_M en adelante.
- Cabe en GPU de consumo: si, en configuraciones de 24 GB con cuantizaciones IQ2/IQ3, y en 48 GB con IQ4_XS o Q4_K_S. Las cuantizaciones Q5 y Q6 requieren 48 GB o multi-GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y otros runners compatibles con GGUF. Para el modelo base en safetensors, transformers con aceleracion por GPU.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B activos, el throughput por token es previsiblemente alto en relacion al tamano total, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-i1-GGUF (este) | 55,5B (safetensors) | 3B | no disponible | Apache 2.0 | GGUF (i1) | Roleplay sin censura, vision |
| Modelo base master-is-six/Qwen4-35B-A3B-RP-Uncensored | 55,5B | 3B | no disponible | Apache 2.0 | safetensors | Version sin cuantizar |
| Cuantizaciones estaticas mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF | 55,5B | 3B | no disponible | Apache 2.0 | GGUF | Misma base, sin imatrix; incluye mmproj |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura ("uncensored", "abliterated", "zero-lobotomy"): puede generar contenido ofensivo, explicito o danino sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: al ser un ajuste fino orientado a roleplay, puede priorizar la coherencia narrativa sobre la veracidad factual.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- Discrepancia entre la denominacion comercial (35B-A3B) y el recuento real de parametros en safetensors (55,5B): conviene validar los requisitos de memoria reales antes de desplegar.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el autor recomienda Q4_K_M como equilibrio.
- Los ficheros mmproj (vision) no estan en este repositorio, sino en el estatico; hay que descargarlos por separado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o las politicas de las plataformas donde se despliegue.
- Repositorio de 678 GB: la descarga completa es inviable en la mayoria de entornos; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
