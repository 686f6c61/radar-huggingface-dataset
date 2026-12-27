# mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF

## Resumen
Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF es un conjunto de cuantizaciones GGUF generadas por mradermacher a partir del modelo SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16. El original tiene 27.854.794.240 parametros en pesos BF16 (etiquetado comercialmente como 30B) y se integra en la familia Muse-Glimmer 1.5, con etiquetas que lo describen como un modelo multimodal para programacion y tool calling.

Esta version concreta no aporta nuevos pesos: redistribuye el original en formatos de baja precision compatibles con llama.cpp y Ollama, usando imatrix calculada con el metodo "i1" para mejorar la fidelidad de la cuantizacion. El repositorio ocupa 303,4 GB y ofrece variantes desde IQ1_S (6,6 GB) hasta Q6_K, cubriendo desde GPUs de consumo modestas hasta despliegues en servidor.

Es relevante ahora porque permite ejecutar localmente un modelo de ~27,8B parametros con capacidades de codigo y llamadas a herramientas, bajo licencia Apache 2.0, y porque la publicacion de cuantizaciones ponderadas por imatrix facilita la evaluacion rapida sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador multimodal (muse-glimmer-1.5), tipo y dimensiones de capas no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1 y Q6_K (tambien hay variantes estaticas en el repositorio hermano) |
| Idiomas soportados | Ingles ("en" en la model card); no disponibles otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones derivadas) y BF16 en el modelo base |

## Arquitectura y entrenamiento
La model card identifica el modelo base como SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16, dentro de la familia "Muse-Glimmer 1.5". Las etiquetas describen un modelo multimodal ("vision model") con capacidades de programacion y tool calling, y el proceso asociado se denomina "delta-transplant" y "merge" (fusion de pesos). No se detalla la arquitectura interna (atencion, capas, dimensiones, tipo de bloqueo multimodal), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO.

El aporte de este repositorio es exclusivamente de cuantizacion: mradermacher publica variantes GGUF ponderadas por imatrix (metodo "i1") con 27 niveles de cuantizacion, junto con un fichero imatrix de 0,1 GB para que el usuario pueda generar sus propias cuantizaciones. El repositorio estatico hermano incluye los ficheros mmproj necesarios para la parte de vision.

## Capacidades
- Generacion de texto conversacional.
- Programacion y asistencia de codigo (etiquetas coding).
- Soporte de tool calling y function calling (etiquetas tool-calling).
- Capacidades multimodales, incluida vision (modelo etiquetado como vision model; los mmproj estan en el repositorio estatico).
- Razonamiento de multiples pasos y uso en agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: solo se declara ingles; no confirmadas otras lenguas.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso
- Asistente de programacion local: un desarrollador puede descargar la cuantizacion Q4_K_M (17,0 GB) y ejecutar el modelo con llama.cpp u Ollama en una workstation con 24 GB de VRAM para autocompletar y revisar codigo sin conexion.
- Integracion en pipelines de CI/CD con tool calling: el modelo puede invocar funciones externas (ejecutar tests, consultar APIs) siempre que el framework de inferencia exponga dichas herramientas, gracias a la etiqueta tool-calling.
- Atencion al cliente automatizada: el modelo genera respuestas conversacionales; la longitud de contexto no esta publicada, por lo que debe validarse antes de usar conversaciones largas.
- Asistencia multimodal en escritorio: con los ficheros mmproj del repositorio estatico puede procesar imagenes junto con texto para tareas de descripcion, analisis de capturas y documentacion tecnica.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix y la matriz de variantes permiten medir el equilibrio calidad/tamano (por ejemplo, IQ3_M de 12,9 GB frente a Q4_K_M de 17,0 GB) antes de fijar un despliegue.
- Despliegue en entornos con memoria limitada: las variantes IQ1_S (6,6 GB) e IQ2_XXS (8,1 GB) permiten probar el modelo en GPUs de 8-12 GB, aceptando perdida de calidad documentada por el autor.
- Generacion aumentada por recuperacion (RAG): puede usarse como generador en pipelines locales con Apache 2.0, aunque el contexto no esta especificado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (segun tamano de fichero GGUF): ~7-10 GB para IQ1_S/IQ1_M, ~10-15 GB para rangos Q2_K a IQ3_M, ~15-18 GB para IQ4_XS y Q4_K_S/Q4_K_M, y ~25-30 GB para Q6_K (no se publica el tamano exacto de Q6_K, pero el rango tiende hacia el doble de un 14B BF16).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y superiores dentro de los 24 GB; RTX 3090 (24 GB) o RTX 4080 (16 GB) para IQ4_XS/Q4_K_S; A100 80 GB o H100 para full precision o Q6_K y mas huella de KV cache.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB con IQ2_XXS/IQ3_XXS y en tarjetas de 24 GB con Q4_K_M. Las variantes IQ1 estan pensadas para equipos con menos de 8 GB.
- Opciones de despliegue: llama.cpp y Ollama como formatos GGUF; compatible con endpoints (tag endpoints_compatible); tambien puede convertirse a otros formatos.
- Latencia y throughput estimados: no disponibles. El autor recomienda Q4_K_M como "fast, recommended" y Q4_K_S como "optimal size/speed/quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 (este) | 27,85B (BF16) | No disponible | Apache 2.0 | GGUF i1/estatico y BF16 |
| SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 (base) | 27,85B | No disponible | Apache 2.0 | BF16 en Hugging Face |
| Alternativas comparables | No disponibles | No disponibles | No disponibles | No disponibles |

No se han identificado en la informacion proporcionada otros modelos de la misma familia o tamano con los que realizar una comparacion cuantitativa.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al tratarse de un merge de modelos, el autor no detalla la procedencia de los datos ni sesgos potenciales.
- Riesgo de alucinacion: no se evaluan benchmarks; no hay evidencia publicada sobre fiabilidad factual.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto no esta publicada; no debe asumirse una ventana larga en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero la procedencia de los pesos del merge no se detalla y podria introducir obligaciones adicionales no documentadas.
- Calidad de cuantizacion: el propio autor advierte que IQ1 y Q2 son de calidad muy baja ("very low quality", "for the desperate"); no recomendadas para produccion.
- Vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; sin ellos no hay capacidades multimodales.
- Tamano del repositorio: 303,4 GB; la descarga completa no es practica, debe seleccionarse solo la variante deseada.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-GGUF
- Listado de descargas: https://hf.tst.eu/model#Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
