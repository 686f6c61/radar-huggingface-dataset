# jasonjimnz/tyness-gemma4-final3

## Resumen

tyness-gemma4-final3 es un modelo derivado de google/gemma-4-26B-A4B-it, un modelo base de arquitectura Gemma 4 con 25.805.936.206 parametros totales de pesos publicados, ajustado por el usuario jasonjimnz mediante una LoRA (rango 32, alpha 32) fusionada en los pesos en las proyecciones q_proj y v_proj. El ajuste se ha orientado al dominio legal espanol, con datos sinteticos anclados en el Boletin Oficial del Estado (BOE).

El modelo resuelve una necesidad concreta: disponer de un modelo de lenguaje afinado para consultas y tareas legales en castellano con vocabulario y referencias normativas espanolas, partiendo de un modelo base generalista. Es relevante porque combina la capacidad de un modelo Gemma 4 de ultima generacion con un ajuste de dominio especifico y, ademas, se publican versiones cuantizadas GGUF (q8_0 y q4_k_m) para despliegue en infraestructura mas modestas.

El repositorio ocupa 51,6 GB en safetensors y el ajuste se realizo sobre 2.949 pares sinteticos en espanol, 1 epoca y 2.949 pasos, con una perdida final de 1,6973. La evaluacion sobre el conjunto congelado Tyness de 500 elementos esta pendiente de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (no se detalla en la model card; se indica MoE en el nombre del modelo base, A4B) |
| Parametros totales | 25.805.936.206 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos completos), GGUF q8_0 y q4_k_m publicados por el autor |
| Idiomas soportados | no figura el listado en la model card; el ajuste se ha realizado sobre pares en espanol, y el modelo base es google/gemma-4-26B-A4B-it |
| Licencia | gemma (terminos de la licencia Gemma); la model card menciona tambien Apache 2.0 / Gemma a partir del modelo base |
| Formato de pesos | safetensors (fusionados); existen versiones GGUF en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it en la revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52. Sobre el modelo base se aplico una adaptacion LoRA de rango 32 y alpha 32 en las proyecciones de atencion q_proj y v_proj, posteriormente fusionada en los pesos finales. El nombre del modelo base (26B-A4B) sugiere una configuracion de mezcla de expertos con aproximadamente 26.000 millones de parametros totales y en torno a 4.000 millones activos, aunque la model card no detalla la arquitectura interna ni el numero exacto de parametros activos.

El dataset de ajuste, denominado Tyness Brev final3, consta de 2.949 pares sinteticos en espanol de contenido legal anclados al BOE. El entrenamiento se realizo con la plantilla de chat de Gemma 4, durante 1 epoca (2.949 pasos), con tasa de aprendizaje 1,5e-4, longitud de secuencia 1024 y semilla 0, alcanzando una perdida de 1,6973. No se detalla si hubo fases de RLHF o DPO. Las innovaciones tecnicas del modelo base (decodificacion especulativa, atencion linear u otras) no se especifican en la model card.

## Capacidades

- Generacion de texto en el dominio legal espanol, orientada a la interpretacion y consulta de normativa anclada al BOE.
- Conversacion multi-turno siguiendo la plantilla de chat de Gemma 4, tal como se indica en la model card.
- Herencia de las capacidades generales del modelo base google/gemma-4-26B-A4B-it (razonamiento, generacion de codigo, matematicas y multilingüismo), aunque no se detalla el alcance exacto en la model card.
- Uso potencial en tareas de recuperacion de contexto legal, redaccion asistida de textos normativos y resolucion de preguntas sobre el BOE.
- Capacidades de tool calling, function calling y razonamiento multi-paso: no se confirman explicitamente en la model card para esta version ajustada; dependen de lo que herede del modelo base, que no se documenta aqui.
- Capacidades especiales (modo thinking, vision, audio): no indicadas en la model card.

## Casos de uso

- Consulta de normativa espanola: el modelo puede responder preguntas sobre legislacion publicada en el BOE, gracias al ajuste con pares sinteticos anclados a esa fuente, con redaccion en castellano y terminologia legal espanola.
- Asistencia en despachos y departamentos juridicos: sirve como borrador o primer filtro para analisis de consultas recurrentes, reduciendo el tiempo de localizacion de referencias normativas antes de la revision humana.
- Generacion de resumenes de documentos legales: el ajuste sobre el dominio permite producir resumenes o explicaciones en lenguaje claro de textos normativos, con el vocabulario del modelo base de Gemma 4.
- Prototipado de asistentes conversacionales juridicos: la disponibilidad de versiones GGUF q8_0 y q4_k_m permite desplegar estas funciones en infraestructura local o en entornos con recursos limitados.
- Evaluacion de modelos especializados: la existencia de un conjunto de evaluacion congelado (500 elementos, 25 temas x 20, semilla 42, juez GLM-5.3-Flash) permite medir la calidad de futuras variantes y comparar con el modelo base.
- Integracion en pipeline de procesamiento documental: el modelo puede servir como componente de clasificacion, extraccion y redaccion en flujos de gestion documental administrativa en castellano.
- Experimentacion e investigacion: el repositorio del adaptador LoRA sin fusionar permite reproducir el entrenamiento y estudiar el impacto del ajuste en un modelo de la familia Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados sobre el conjunto congelado Tyness (500 elementos, 25 temas x 20, semilla 42, juez GLM-5.3-Flash) estan pendientes de publicacion e invita a consultar el repositorio del proyecto tyness-gemma4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible cifra oficial. Con 25,8 mil millones de parametros totales, el peso en safetensors en precision completa ronda los 51,6 GB, lo que requiere al menos 60-80 GB de VRAM para cargar sin cuantizar; con GGUF q8_0 se puede estimar en torno a 28-30 GB y con q4_k_m en torno a 15-18 GB, como referencias orientativas no confirmadas por el autor.
- GPU recomendadas: modelos con 80 GB (A100, H100) para los pesos safetensors completos; para las cuantizaciones GGUF, GPU de 24 GB (RTX 4090) en el caso de q4_k_m.
- Soporte en GPU de consumo: si, en el caso de las cuantizaciones publicadas (q4_k_m) y previsiblemente q8_0 en GPUs de 32 GB o superiores.
- Opciones de despliegue: llama.cpp / Ollama / servidores compatibles con GGUF para las versiones cuantizadas; vLLM/TGI no se han documentado para este modelo en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para este modelo, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tyness-gemma4-final3 | 25.805.936.206 totales; activos no disponible | no disponible | gemma | HF (safetensors, GGUF) |
| google/gemma-4-26B-A4B-it (base) | segun nombre, ~26B totales / ~4B activos (no confirmado en la model card) | no disponible | gemma | HF |
| Otros modelos legales en espanol | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el entrenamiento se realizo con 2.949 pares sinteticos, lo que puede introducir sesgos propios de la generacion automatica del dataset y no cubrir toda la diversidad normativa espanola.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar referencias normativas o jurisprudencia; la model card no incluye mecanismos de verificacion, por lo que no es apto para uso sin revision humana en contextos juridicos.
- Cobertura de dominio limitada: el ajuste se basa en el BOE y no garantiza el manejo de normativa autonomica, jurisprudencia o doctrina que no figure en el dataset.
- Limitaciones de contexto e idioma: el contexto maximo y los idiomas no estan documentados en la model card mas alla del foco en espanol y la longitud de secuencia de entrenamiento de 1024.
- Licencia: comportamiento sujeto a la licencia Gemma; la model card menciona tanto Apache 2.0 como Gemma, por lo que conviene revisar los terminos exactos antes de un uso comercial.
- Evaluacion pendiente: no hay resultados de benchmarks publicados, por lo que el rendimiento real frente al modelo base no esta verificado.
- Despliegue: el repositorio requiere una plantilla de chat compatible con Gemma 4.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/jasonjimnz/tyness-gemma4-final3
- Adaptador LoRA sin fusionar: https://huggingface.co/jasonjimnz/tyness-gemma4-final3-lora
- Versiones GGUF (q8_0, q4_k_m): https://huggingface.co/jasonjimnz/tyness-gemma4-final3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
