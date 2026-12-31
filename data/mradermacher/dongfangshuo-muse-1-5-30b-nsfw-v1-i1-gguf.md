# mradermacher/Dongfangshuo-Muse-1.5-30B-NSFW-v1-i1-GGUF

## Resumen

Dongfangshuo-Muse-1.5-30B-NSFW-v1-i1-GGUF es una recoleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base Dongfangshuo-Muse-1.5-30B-NSFW-v1, publicado por el usuario dongfangshuo. Se trata de un modelo conversacional de gran tamano (en torno a 27.850 millones de parametros segun los metadatos del Hub) afinado para contenido no apto para todos los publicos, segun indican las etiquetas del repositorio.

La relevancia de este repositorio reside en que ofrece el modelo en una matriz amplia de niveles de cuantizacion (desde IQ1_S hasta Q6_K, incluyendo variantes i-matrix o ponderadas), lo que permite ejecutar un modelo de casi 28.000 millones de parametros en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta entornos de servidor. El repositorio ocupa 81,4 GB, coherente con el conjunto completo de ficheros GGUF de distintos tamanos.

No se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento, licencia ni idiomas soportados en la informacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (cuantizaciones ponderadas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones del modelo original en formato Hugging Face, convertidas con convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en los datos disponibles. Las etiquetas del repositorio apuntan a un modelo de tipo conversacional, y los metadatos indican que las cuantizaciones se han generado con una version 2 del proceso de cuantizacion, con tensor de salida cuantizado (`output_tensor_quantised: 1`) y conversion desde pesos en formato Hugging Face (`convert_type: hf`).

El proceso de cuantizacion empleado es de tipo imatrix o ponderado (etiqueta `nicoboss` en los metadatos internos de la model card), lo que suele implicar el uso de una matriz de importancia para minimizar la perdida de calidad en niveles de cuantizacion bajos. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo original.

## Capacidades

- Generacion de texto conversacional en multiples turnos, segun la etiqueta `conversational` del repositorio.
- Contenido para adultos o no apto para todos los publicos, segun la etiqueta `not-for-all-audiences` y el sufijo `NSFW` del nombre del modelo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere que puede servirse mediante infraestructura tipo text-generation-inference o similares.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Experimentacion con roleplay y narrativa interactiva para adultos: el modelo esta afinado explicitamente para contenido NSFW y puede gestionar conversaciones creativas de tematica adulta en entornos controlados donde el usuario asume la responsabilidad del contenido generado.
- Investigacion sobre seguridad y alineacion de modelos: disponer de una variante NSFW de un modelo de ~28.000 millones de parametros permite estudiar comportamientos, sesgos y fallos de moderacion en condiciones reproducibles.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes de cuantizacion distintas, lo que permite medir el impacto de la cuantizacion (desde IQ1_S hasta Q6_K) en la calidad de generacion conversacional con una misma base de pesos.
- Despliegue local en GPU de consumo: las variantes de baja cuantizacion (por ejemplo IQ1_S, IQ2_XS o Q2_K) reducen el peso del modelo lo suficiente como para intentar ejecutarlo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, a costa de perdida de calidad.
- Servicio de chat mediante API compatible con OpenAI: la etiqueta `endpoints_compatible` indica que el modelo puede exponerse a traves de servidores de inferencia que hablan el protocolo de endpoints, util para integrar en aplicaciones de chat privadas.
- Analisis forense o auditoria de contenido generado: permite reproducir y analizar el tipo de texto que un modelo afinado para NSFW produce ante distintas cuantizaciones, util en estudios sobre proliferacion de contenido inapropiado.
- Prototipado de personajes virtuales sin filtros editoriales: en proyectos de ficcion o entretenimiento para adultos autoalojados, el modelo puede mantener la coherencia de personaje con contexto conversacional, siempre que el despliegue cumpla la normativa aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia aproximada basada en el numero de parametros (27.850 millones), las variantes Q4_K_M suelen situarse en torno a 16-18 GB de peso en disco, las Q2_K en torno a 10-12 GB y las IQ1_S en torno a 6-8 GB; estos valores son estimaciones genericas y no datos publicados del repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. En terminos generales, un modelo de este tamano en cuantizacion Q4_K_M se suele ejecutar en GPUs de 24 GB como RTX 3090, RTX 4090 o A5000; las cuantizaciones mas bajas pueden caber en GPUs de 8-12 GB.
- Cabe en GPU de consumo: si, en cuantizaciones bajas (IQ1_S a Q3_K_M) segun la estimacion anterior; las cuantizaciones altas (Q5_K_M, Q6_K) requieren GPUs con 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y cualquier servidor compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de text-generation-inference o similares.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado como `not-for-all-audiences` y su nombre incluye `NSFW`, por lo que genera contenido para adultos; no es apto para aplicaciones comerciales generalistas ni para usuarios no advertidos.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido, lo que es un riesgo legal relevante para produccion.
- El modelo base y su origen son opacos: no se detallan datasets de entrenamiento, por lo que los sesgos y riesgos de alucinacion no pueden evaluarse con rigor.
- La cuantizacion desde el modelo original introduce perdida de calidad adicional, especialmente notable en las variantes por debajo de Q4_K_M; las IQ1 y IQ2 pueden degradar gravemente la coherencia.
- No se dispone de informacion sobre contexto maximo ni idiomas soportados, lo que limita su planificacion en despliegues de produccion.
- El contenido generado puede incumplir normativas locales dependiendo de la jurisdiccion y del uso final; desaconsejado en entornos publicos sin moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Dongfangshuo-Muse-1.5-30B-NSFW-v1-i1-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1
