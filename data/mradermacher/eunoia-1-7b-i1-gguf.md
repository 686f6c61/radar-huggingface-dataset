# mradermacher/eunoia-1.7b-i1-GGUF

## Resumen

Eunoia 1.7B es un modelo de lenguaje de tipo transformer decoder-only desarrollado por noumenon-labs, orientado a generacion de texto conversacional y ajustado mediante behavior-tuning. Esta ficha documenta la version cuantizada publicada por mradermacher bajo el identificador `mradermacher/eunoia-1.7b-i1-GGUF`, que recoge un conjunto de cuantizaciones GGUF generadas con matrices de importancia (imatrix) a partir del modelo base original. El modelo cuenta con 1.728.801.600 parametros totales, lo que lo situa en la categoria de modelos pequenos, aptos para inferencia en hardware de consumo.

La relevancia de esta publicacion reside en la disponibilidad de cuantizaciones de 1 a 6 bits que reducen el peso del modelo desde aproximadamente 1,5 GB en Q6_K hasta 0,6 GB en IQ1_S, facilitando su despliegue en entornos con recursos limitados. El modelo base esta etiquetado como conversacional y de behavior-tuning, lo que sugiere un entrenamiento orientado a mantener dialogos coherentes y un comportamiento alineado, aunque la informacion publica sobre el proceso de entrenamiento es muy limitada.

La licencia figura como "other", sin que se detallen los terminos exactos, y el unico idioma declarado es el ingles. El repositorio ocupa 21,3 GB en total debido a la multiplicidad de cuantizaciones, y acumula 3.593 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida del pipeline de text-generation y del formato transformers) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas GGUF, generadas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer decoder-only de 1,7 mil millones de parametros, tal como se deduce del pipeline de generacion de texto y de la libreria transformers. El modelo base `noumenon-labs/eunoia-1.7b` esta etiquetado con los terminos "conversational" y "behavior-tuning", lo que indica que el ajuste se ha orientado a modular el comportamiento del modelo en contextos de dialogo, aunque no se especifican la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Las cuantizaciones de esta ficha han sido generadas por mradermacher con el metodo i1 (imatrix), que emplea una matriz de importancia calculada sobre el modelo para preservar los pesos mas relevantes durante la cuantizacion. El repositorio incluye el propio fichero imatrix (`eunoia-1.7b.imatrix.gguf`, 0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en mantener coherencia multi-turno segun la etiqueta "conversational" del modelo base.
- Comportamiento ajustado mediante behavior-tuning, orientado a respuestas alineadas en contextos de dialogo.
- Generacion de texto general (pipeline text-generation).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en infraestructuras de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales ligeros en ingles: el modelo puede gestionar dialogos multi-turno en aplicaciones de chat embebidas, con un peso de 1,2 GB en Q4_K_M que permite ejecucion en portatiles sin GPU dedicada.
- Prototipado rapido de chatbots: gracias a las cuantizaciones de 0,6-0,8 GB (IQ1/IQ2), es posible desplegar un prototipo funcional en entornos con menos de 2 GB de RAM libre, ideal para pruebas de concepto.
- Inferencia en el borde (edge computing): las versiones IQ2 e IQ3 permiten ejecutar el modelo en dispositivos con recursos muy limitados, como Raspberry Pi o mini-PC, para tareas de generacion de texto de baja latencia.
- Generacion de respuestas en pipelines de atencion al cliente: con la cuantizacion Q4_K_M (1,2 GB) se puede integrar en un servicio de atencion automatizada en ingles, siempre que el contexto requerido no supere la ventana no documentada del modelo.
- Filtrado y clasificacion de texto conversacional: el modelo puede emplearse para reescribir, resumir o reformular mensajes en ingles dentro de flujos de preprocesamiento, aprovechando su bajo coste de inferencia.
- Educacion y demostraciones: por su tamano reducido, es util para ensenar tecnicas de cuantizacion e inferencia local con llama.cpp u Ollama, ya que el fichero Q4_K_M cabe en cualquier GPU de consumo moderna.
- Experimentacion con behavior-tuning: investigadores pueden usar el modelo base y sus cuantizaciones para estudiar como el ajuste de comportamiento se preserva tras la cuantizacion a 4 y 6 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB para cuantizaciones IQ1/IQ2, 1,0-1,1 GB para IQ3, 1,2 GB para Q4_K_M, 1,4 GB para Q5_K_M y 1,5 GB para Q6_K (pesos del modelo; anadir overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones Q4-Q6; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen sobrado. Para las cuantizaciones IQ1/IQ2 basta con GPUs integradas o CPUs modernas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo de los ultimos diez anos, incluidas GTX 1050 Ti o superiores, gracias al reducido tamano del modelo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Eunoia 1.7B (esta ficha) | 1,73 B | no disponible | other | GGUF, safetensors | Hugging Face |
| Qwen2.5-1.5B | 1,54 B | 32.768 tokens | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Llama 3.2 1B | 1,24 B | 131.072 tokens | Llama 3.2 Community License | GGUF, safetensors | Hugging Face |
| SmolLM2-1.7B | 1,71 B | 8.192 tokens | Apache 2.0 | GGUF, safetensors | Hugging Face |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento comparativo para Eunoia 1.7B en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado principalmente en ingles, puede reflejar sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; la ausencia de benchmarks publicados impide cuantificar su fiabilidad.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles; la longitud de contexto no esta documentada, lo que supone un riesgo para aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia figura como "other" sin terminos detallados, por lo que es imprescindible consultar la licencia del modelo base `noumenon-labs/eunoia-1.7b` antes de cualquier uso comercial.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad (el propio autor las etiqueta como "for the desperate" o "mostly desperate"); para produccion se recomienda Q4_K_M o superior.
- El modelo base tiene un unico like y 3.593 descargas, lo que indica una validacion comunitaria muy limitada; no hay evidencia publica de su robustez en produccion.
- La fecha de creacion del repositorio (2026-11-30) es posterior a la fecha actual, lo que puede indicar un error en los metadatos o un repositorio de fecha futura; conviene verificar la integridad de los ficheros antes de usarlos.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/mradermacher/eunoia-1.7b-i1-GGUF
- Modelo base: https://huggingface.co/noumenon-labs/eunoia-1.7b
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/eunoia-1.7b-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#eunoia-1.7b-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
