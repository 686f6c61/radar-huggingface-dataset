# mradermacher/Bathory-4-35B-A3B-i1-GGUF

## Resumen

Bathory-4-35B-A3B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo Bathory-4-35B-A3B, generada por el usuario mradermacher mediante cuantización con imatrix (importance matrix). El modelo base, publicado por Nabbers1999, emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones de parámetros activos por token, según indica su nomenclatura A3B.

El propósito de esta publicación es ofrecer versiones cuantizadas del modelo en múltiples niveles de compresión (desde Q2_K hasta Q6_K, además de variantes IQ), lo que permite ejecutar el modelo en hardware con recursos limitados usando llama.cpp y herramientas compatibles con GGUF. La cuantización con imatrix busca preservar mejor la calidad del modelo al reducir la precisión de los pesos.

La relevancia de esta ficha es limitada por la escasez de información disponible: la model card del repositorio únicamente documenta los parámetros de cuantización y el modelo de origen, sin detalles sobre entrenamiento, licencia, idiomas o capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura A3B del nombre del modelo |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; no confirmado en documentacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Bathory-4-35B-A3B utiliza una arquitectura de mezcla de expertos (MoE), inferida de la nomenclatura A3B (aproximadamente 3 mil millones de parametros activos) y del total de parametros reportado en los metadatos del Hub (56.376.690.560). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

La contribucion tecnica de este repositorio concreto es la cuantizacion con matriz de importancia (imatrix), que permite generar versiones de baja precision (hasta IQ1_S e IQ2_XXS) con perdida de calidad reducida frente a cuantizaciones estandar. El repositorio incluye 24 variantes de cuantizacion en un espacio total de 26,0 GB.

## Capacidades

- Generacion de texto conversacional (el tag "conversational" aparece en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en equipos de consumo: las variantes Q4_K_M o Q5_K_M permiten ejecutar un modelo MoE de gran tamano total en GPUs consumer con 16-24 GB de VRAM mediante llama.cpp, aprovechando que solo se activan aproximadamente 3B parametros por token.
- Servidores de inferencia con recursos limitados: las variantes IQ3 o Q4 permiten servir el modelo en entornos con VRAM restringida usando llama.cpp u Ollama, con un equilibrio entre calidad y huella de memoria.
- Experimentacion e investigacion: las multiples cuantizaciones disponibles permiten comparar el impacto de la precision en la calidad de salida, util para estudiar tecnicas de cuantizacion con imatrix.
- Integracion en aplicaciones conversacionales: el tag "conversational" sugiere uso en chatbots y asistentes, siempre que se valide previamente la calidad de las respuestas del modelo base.
- Prototipado rapido en estaciones de trabajo: el formato GGUF es compatible con herramientas como llama.cpp, Ollama y LM Studio, lo que facilita pruebas sin infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes que permiten medir latencia, throughput y calidad en distintos niveles de compresion para elegir la optima segun el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repositorio (26,0 GB para 24 cuantizaciones) y en el total de parametros (56,4B), las variantes Q4_K_M o Q5_K_M requeririan del orden de 20-35 GB de memoria, aunque al ser un modelo MoE con aproximadamente 3B parametros activos el consumo real puede ser menor; debe verificarse experimentalmente.
- GPU recomendadas: no disponible. Por el tamano del modelo, GPUs con 24 GB o mas de VRAM (RTX 4090, A6000, A100, H100) serian las candidatas para las cuantizaciones de mayor calidad.
- Cabe en GPU consumer: posiblemente en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o inferiores, sujeto a verificacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial; debe consultarse el repositorio del modelo base (Nabbers1999/Bathory-4-35B-A3B) antes de cualquier uso en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ2_XXS, IQ2_S) pueden degradar significativamente la calidad de las respuestas; se recomienda validar antes de usar en produccion.
- El modelo base no incluye documentacion publica en este repositorio; la ficha se basa unicamente en metadatos del Hub y en la model card de la cuantizacion.
- No se han publicado benchmarks que permitan evaluar el rendimiento real del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Bathory-4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B
