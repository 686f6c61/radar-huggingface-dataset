# mradermacher/Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF

## Resumen

Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF es la version cuantizada en formato GGUF del modelo Yrkelia/Weird-Small-3.2-24B-Abliterated-v1-bf16, un merge de modelos creado con mergekit. El autor de esta ficha de cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos open source. El modelo original parte de una base de 23.572 millones de parametros (aproximadamente 24B) y esta etiquetado como conversacional y orientado al idioma ingles.

El sufijo "Abliterated" indica que el modelo ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos que busca eliminar los mecanismos de rechazo o alineacion de seguridad del modelo base, de forma que responda a practicamente cualquier peticion sin filtros de contenido. Se trata, por tanto, de una variante sin censura de un modelo previo, fusionada mediante mergekit.

Este repositorio concreto no contiene el modelo original, sino un conjunto de cuantizaciones estaticas en GGUF (desde Q2_K hasta Q8_0) pensadas para su uso con llama.cpp y herramientas compatibles, lo que permite ejecutar un modelo de 24B en hardware de consumo. La relevancia de esta ficha es practica: documenta las opciones de cuantizacion disponibles, los requisitos de hardware y las advertencias de seguridad asociadas a un modelo ablacionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos via mergekit; arquitectura base exacta no disponible) |
| Parametros totales | 23.572.403.200 (~24B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas) |
| Idiomas soportados | Ingles (segun la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 161,4 GB |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge de modelos realizado con mergekit, herramienta que combina los pesos de dos o mas modelos para producir un modelo fusionado. El nombre "Weird-Small-3.2-24B" sugiere una base derivada de la familia Llama 3.2 (posiblemente una variante de 24B, aunque no se confirma en la informacion disponible), y el termino "Abliterated" indica que se ha aplicado una tecnica de ablacion de pesos para eliminar el comportamiento de rechazo alineado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Esta ficha corresponde exclusivamente a las cuantizaciones GGUF generadas por mradermacher, que son cuantizaciones estaticas (no ponderadas ni con imatrix, segun indica el propio autor). No se han publicado detalles adicionales sobre innovaciones tecnicas del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Respuesta sin filtros de seguridad ni rechazos, como consecuencia del proceso de abliteration.
- Uso como modelo base para fine-tuning o merges adicionales.
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades de razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Experimentacion con modelos sin censura: investigadores que estudian el efecto de la abliteracion sobre el comportamiento del modelo pueden usar estas cuantizaciones para comparar respuestas frente al modelo base alineado.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (14,4 GB) o Q5_K_M (16,9 GB) permiten ejecutar un modelo de 24B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo adulto donde los filtros de seguridad del modelo base resultan limitativos.
- Prototipado de chatbots conversacionales en ingles: el modelo esta etiquetado como conversacional y puede integrarse en aplicaciones de chat multi-turno.
- Base para merges y fine-tuning: al estar disponible en GGUF y en safetensors (modelo base), puede servir como punto de partida para nuevos merges con mergekit.
- Evaluacion de riesgos de seguridad: equipos de red teaming pueden utilizar el modelo para probar la robustez de sus propios sistemas de moderacion frente a modelos sin alineacion.
- Investigacion sobre cuantizacion: comparar la degradacion de calidad entre Q2_K (9,0 GB) y Q8_0 (25,2 GB) sobre un mismo modelo permite estudiar el impacto de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q3_K_M ~11,6 GB; Q3_K_L ~12,5 GB; IQ4_XS ~13,0 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_S ~16,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda una A100 40 GB, H100 o similar.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB de VRAM para cuantizaciones Q4 y Q5; las cuantizaciones Q2/Q3 caben en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Weird-Small-3.2-24B-Abliterated-v1 (esta ficha) | ~24B | no disponible | no disponible | GGUF | Merge ablacionado, solo ingles |
| Modelo base alineado de la familia Llama 3.2 (referencia) | ~24B (segun nombre) | no disponible | no disponible | safetensors/GGUF | Con filtros de seguridad |
| Otros merges ablacionados de ~24B publicados por la comunidad | ~24B | variable | variable | GGUF | Depende del autor; no disponible comparativa directa |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo ablacionado: la eliminacion de los mecanismos de rechazo implica que puede generar contenido danino, ofensivo o ilegal sin filtros; no es apto para aplicaciones orientadas al publico general sin moderacion externa.
- Sesgos conocidos: no documentados en la informacion disponible, pero heredados previsiblemente del modelo base.
- Riesgo de alucinacion: no cuantificado; los merges y la ablacion pueden degradar la coherencia respecto al modelo original.
- Limitacion de idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Cuantizaciones estaticas: el autor indica que no hay cuantizaciones ponderadas ni con imatrix, por lo que la calidad en cuantizaciones bajas (Q2_K, Q3_K_S) puede ser inferior a la de alternativas ponderadas.
- Contexto desconocido: no se ha publicado la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- Repositorio de 161,4 GB: descargar el conjunto completo de cuantizaciones requiere un espacio de almacenamiento considerable; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Weird-Small-3.2-24B-Abliterated-v1-bf16
- Pagina de descargas del autor: https://hf.tst.eu/model#Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
