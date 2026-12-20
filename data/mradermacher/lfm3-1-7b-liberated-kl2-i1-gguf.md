# mradermacher/LFM3-1.7B-liberated-kl2-i1-GGUF

## Resumen

LFM3-1.7B-liberated-kl2-i1-GGUF es una cuantizacion en formato GGUF del modelo LFM3-1.7B-liberated-kl2, un modelo de lenguaje de 1.728.801.600 parametros (aproximadamente 1,7 mil millones) orientado a despliegue en el borde (edge) y a tareas conversacionales con soporte de tool calling. El modelo base original es de la familia LFM3 de Liquid AI, y esta variante "liberated-kl2" procede del repositorio `mrsirg97-rgb/LFM3-1.7B-liberated-kl2`. La cuantizacion la firma mradermacher, un conocido publicador de cuantizaciones GGUF en el ecosistema de llama.cpp.

El interes de esta ficha radica en que ofrece un modelo pequeno (1,7B) con capacidades de tool calling y multilingues (16 idiomas declarados en los metadatos), empaquetado como GGUF cuantizado para ejecucion local en hardware modesto. La cuantizacion emplea tecnicas de imatrix (importance matrix) con el metodo `i1`, lo que permite obtener tamanos desde 0,6 GB (IQ1_S) hasta 1,5 GB (Q6_K), facilitando su uso en CPU, GPUs de consumo o dispositivos edge.

La relevancia actual es doble: por un lado, los modelos de ~1,7B con soporte de herramientas son utiles para asistentes locales y pipelines de agentes ligeros; por otro, esta variante concreta es una cuantizacion derivada de un modelo "liberated" (posiblemente con ajustes de alineamiento o desbloqueo de comportamiento), lo que exige revisar con cuidado la licencia y los riesgos antes de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM3); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (licencia "other" con enlace a LICENSE) |
| Formato de pesos | GGUF (cuantizado); el modelo base en BF16 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia LFM3 de Liquid AI, etiquetada como "liquid", "lfm3", "edge", "conversational" y "tool-calling". Los metadatos del Hub indican `library_name: transformers` y la etiqueta `custom_code`, lo que sugiere que la arquitectura requiere codigo personalizado para cargarse en transformers. No se dispone de detalles publicados en esta informacion sobre el numero de capas, dimensiones de atencion, mecanismo exacto (transformer, SSM o hibrido), ni sobre el dataset de entrenamiento, numero de tokens, uso de RLHF/DPO o innovaciones tecnicas concretas.

La variante "liberated-kl2" y la etiqueta "kl-anchored" indican que el modelo base fue objeto de algun tipo de ajuste o anclaje KL (posiblemente una modificacion de alineamiento o una destilacion con divergencia KL anclada). No se detalla en la informacion proporcionada en que consiste dicho ajuste. La cuantizacion GGUF se genero con imatrix (fichero `imatrix.gguf` de 0,1 GB) y el metodo `i1`, que aplica cuantizacion ponderada por importancia.

## Capacidades

- Generacion de texto conversacional en 16 idiomas (incluido espanol).
- Soporte de tool calling / function calling, segun las etiquetas del modelo.
- Orientado a despliegue en el borde (edge), es decir, entornos con recursos limitados.
- Razonamiento de varios pasos y uso como agente: no confirmado explicitamente en la informacion disponible, aunque el soporte de tool calling sugiere cierta capacidad de encadenamiento.
- Capacidades multilingues: 16 idiomas declarados (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Vision, audio o modo "thinking": no disponible en la informacion proporcionada.
- Etiquetas "think": no mencionadas en la model card disponible.

## Casos de uso

- Asistentes conversacionales locales en espanol: el modelo declara soporte de espanol y un tamano de 1,7B que cabe en CPU o GPU de consumo con cuantizaciones Q4_K_M (~1,2 GB), adecuado para chatbots personales en escritorio o dispositivos edge.
- Tool calling en agentes ligeros: la etiqueta "tool-calling" indica que puede invocar funciones; se usaria como planificador o ejecutor de llamadas a APIs en flujos de automatizacion con presupuesto de memoria bajo.
- Prototipado rapido en portatiles sin GPU dedicada: con cuantizaciones IQ3_S o Q4_K_S (~1,0-1,2 GB) puede ejecutarse en llama.cpp u Ollama, permitiendo iterar sobre prompts y flujos conversacionales sin infraestructura.
- Clasificacion y extraccion de informacion multilingue: al soportar 16 idiomas, puede emplearse para tareas de etiquetado, resumen o extraccion de entidades en entornos multilingues con requisitos de privacidad (ejecucion local).
- Despliegue en dispositivos edge (Raspberry Pi, mini-PC, moviles con llama.cpp): las cuantizaciones IQ2/IQ3 de 0,7-1,0 GB permiten inferencia en hardware con poca RAM, util para asistentes offline.
- Evaluacion de modelos "liberated" en investigacion: como variante derivada con ajuste KL, puede servir para estudiar el efecto de dichos ajustes en comportamiento y seguridad, siempre respetando la licencia lfm1.0.
- Integracion en pipelines de CI/CD para generacion de texto corto o resumen de logs: con Q4_K_M y llama.cpp server, se puede exponer una API local compatible con OpenAI para tareas auxiliares de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: IQ1_S ~0,6 GB; IQ2_M ~0,8 GB; IQ3_S ~1,0 GB; Q4_K_M ~1,2 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB (mas overhead de contexto y KV cache, no cuantificado en la informacion).
- GPU recomendadas: no disponible en la informacion; por tamano, cualquier GPU con >=2 GB de VRAM puede alojar cuantizaciones Q4, y >=4 GB permite contextos mas largos y Q6_K.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers con `custom_code`. No se menciona soporte de vLLM o TGI para la variante GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-liberated-kl2-i1-GGUF (este) | ~1,7B | no disponible | lfm1.0 | GGUF (i1/imatrix) | Tool calling, 16 idiomas, edge |
| LFM3-1.7B-liberated-kl2 (base) | ~1,7B | no disponible | lfm1.0 | BF16 (transformers) | Modelo base sin cuantizar |
| LFM3-1.7B-liberated-kl2-GGUF (static) | ~1,7B | no disponible | lfm1.0 | GGUF (static) | Cuantizaciones estaticas del mismo base |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de ~1,7B (por ejemplo, de otras familias) en parametros, contexto o rendimiento. Cualquier comparacion con alternativas externas requeriria datos no incluidos en esta ficha.

## Limitaciones y advertencias

- Licencia lfm1.0 ("other"): es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no se detallan en la informacion las restricciones concretas.
- El modelo es una variante "liberated" con ajuste "kl-anchored": no se documenta en la informacion el efecto de dicho ajuste sobre el comportamiento, la seguridad o la tendencia a generar contenido no deseado; debe evaluarse antes de produccion.
- Riesgo de alucinacion: no hay benchmarks ni evaluaciones publicadas en la informacion; en modelos de 1,7B el riesgo de alucinacion es generalmente elevado, pero no se cuantifica aqui.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones largas o documentos extensos.
- Idiomas: se declaran 16 idiomas, pero no se aportan metricas de calidad por idioma; el espanol esta listado, sin datos de rendimiento.
- Cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K_S) tienen calidad degradada segun las notas del propio autor ("for the desperate", "very low quality"); no se recomiendan para produccion.
- El modelo base requiere `custom_code` en transformers; la variante GGUF depende de que el runtime (llama.cpp) soporte la arquitectura LFM3.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/LFM3-1.7B-liberated-kl2-i1-GGUF
- Modelo base: https://huggingface.co/mrsirg97-rgb/LFM3-1.7B-liberated-kl2
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/LFM3-1.7B-liberated-kl2-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#LFM3-1.7B-liberated-kl2-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
