# mradermacher/ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher con calibracion imatrix, del modelo luvette/ZAYA1.5-8B-Diffusion-abliterated. Se trata de un modelo conversacional de aproximadamente 8.840 millones de parametros, etiquetado por el autor como una variante "abliterated" (sin rechazo o uncensored) de la familia ZAYA1.5, con arquitectura de mezcla de expertos (mixture-of-experts) y una componente de difusion segun las etiquetas de la model card. El modelo base esta publicado bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional en ingles.

La relevancia de esta publicacion radica en que ofrece un amplio abanico de cuantizaciones GGUF (desde IQ1_S de 2,3 GB hasta Q6_K de 7,5 GB) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos completos en precision original. El repositorio acumula mas de 8.500 descargas, lo que indica un uso activo de la comunidad. No obstante, la informacion disponible sobre el modelo original es muy limitada: no se publican datos de contexto, datos de entrenamiento, benchmarks ni idiomas detallados mas alla del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (mixture-of-experts) con componente de difusion, segun etiquetas del autor; detalles internos no disponibles |
| Parametros totales | 8.840.069.624 (8,84 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con calibracion imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (tamanos de 2,3 GB a 7,5 GB) |
| Idiomas soportados | Ingles (segun etiqueta `language: en`); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura interna del modelo. Las etiquetas indican "mixture-of-experts" y "diffusion", lo que sugiere una arquitectura que combina expertos dispersos con un mecanismo de generacion basado en difusion, pero no se proporciona informacion sobre el numero de expertos, la dimension del modelo, el mecanismo de atencion ni la estrategia de enrutamiento. El nombre "ZAYA1.5-8B-Diffusion" apunta a una variante de 8 B de la familia ZAYA con capacidades de difusion.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. El sufijo "abliterated" indica que el modelo base ha sido modificado para eliminar o atenuar los mecanismos de rechazo (refusal) tipicos de los modelos alineados, una tecnica conocida como abliteration que actua sobre las direcciones de activacion asociadas a la negativa. La cuantizacion i1 de mradermacher emplea una matriz de importancia (imatrix) generada a partir de un corpus de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, con estilo de chat multi-turno.
- Razonamiento y respuesta a instrucciones generales, aunque sin datos publicados sobre su calidad.
- Capacidad de difusion segun las etiquetas del autor; el alcance concreto de esta capacidad (generacion de texto no autoregresiva, denoising, etc.) no esta documentado.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos ante peticiones sensibles, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos abliterated en entornos de investigacion: el modelo permite estudiar el efecto de la eliminacion de rechazos sobre la calidad conversacional y la seguridad, comparando con el modelo base luvette/ZAYA1.5-8B-Diffusion-abliterated.
- Despliegue local en equipos de consumo: las cuantizaciones Q4_K_M (5,7 GB) o Q5_K_M (6,6 GB) permiten ejecutar el modelo en GPU de 8-12 GB o en CPU con llama.cpp, ideal para pruebas offline sin conexion.
- Prototipado de chatbots conversacionales en ingles: el formato GGUF es compatible con llama.cpp, Ollama y servidores compatibles con la API de OpenAI, lo que facilita integrarlo en aplicaciones de chat.
- Evaluacion de cuantizaciones: el repositorio incluye 25 variantes de cuantizacion, lo que permite medir el impacto de la precision en la calidad de salida para un modelo de 8,84 B.
- Generacion de texto creativo sin restricciones de contenido: la variante abliterated esta pensada para escenarios donde se requiere menor filtrado, como escritura de ficcion o guiones.
- Fine-tuning posterior o destilacion: los pesos GGUF no son adecuados para reentrenamiento, pero el modelo base en transformers puede servir como punto de partida para ajustes con LoRA en tareas especificas.
- Integracion en pipelines de inferencia compatibles con GGUF: mediante endpoints compatibles (la etiqueta `endpoints_compatible` lo indica) se puede servir el modelo en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,5 GB (IQ1_M) y 8 GB (Q6_K) aproximadamente, segun la cuantizacion elegida; la opcion recomendada Q4_K_M ocupa 5,7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor concurrencia; el modelo cabe en cualquier GPU consumer con 8 GB o mas usando cuantizaciones Q4 o inferiores.
- Cabe en consumer GPU: si, en tarjetas de 8 GB o superiores con Q4_K_M o Q5_K_M; en 6 GB con Q3_K_M o IQ4_XS; en 4 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`), y vLLM/TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF (este) | 8,84 B | no disponible | Apache 2.0 | GGUF (25 cuantizaciones) | Variante abliterated, calibracion imatrix, 8.504 descargas |
| luvette/ZAYA1.5-8B-Diffusion-abliterated | 8,84 B | no disponible | Apache 2.0 | transformers/safetensors | Modelo base sin cuantizar del que deriva este |
| mradermacher/ZAYA1.5-8B-Diffusion-abliterated-GGUF | 8,84 B | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas sin imatrix del mismo modelo base |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria (por ejemplo, otros modelos de 8 B en GGUF). La comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo abliterated, es previsible una menor adherencia a directrices de seguridad y una mayor probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de 8 B sin datos de evaluacion publicados, el riesgo es relevante y debe validarse en el caso de uso concreto.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, por lo que no se debe asumir una ventana larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante abliterated puede incumplir politicas de contenido de plataformas o de clientes; el usuario asume la responsabilidad legal del contenido generado.
- Caveats para produccion: la ausencia de benchmarks, de datos de entrenamiento y de especificaciones de contexto hace desaconsejable su uso en produccion sin una evaluacion previa propia. Las cuantizaciones por debajo de Q4 degradan notablemente la calidad (el propio autor marca IQ1_S como "for the desperate" y Q2_K_S como "very low quality"). El repositorio ocupa 105,7 GB en total por incluir todas las variantes; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-abliterated-GGUF
- Vista general de descargas: https://hf.tst.eu/model#ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
