# mradermacher/Qwen3-4B-Tsundere-Uncensored-i1-GGUF

## Resumen

Qwen3-4B-Tsundere-Uncensored-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen3-4B-Tsundere-Uncensored, publicada por el usuario mradermacher. El modelo base es un fine-tune de Qwen3-4B de Alibaba, ajustado por tinyopsec con un estilo de personaje tsundere y sin censura, orientado a generacion de texto conversacional y roleplay. Esta publicacion concreta no entrena ningun modelo nuevo: redistribuye pesos cuantizados para su uso con llama.cpp y herramientas compatibles con GGUF.

La relevancia de esta ficha es limitada pero practica: permite ejecutar un modelo de 4B parametros en hardware de consumo mediante cuantizaciones de 1 a 6 bits, con un rango amplio de variantes que cubren desde IQ1_S hasta Q6_K. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los ficheros pueden no estar subidos o que los metadatos no estan actualizados.

No hay informacion publicada sobre la licencia, los idiomas soportados ni el pipeline del modelo base en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; detalles no disponibles) |
| Parametros totales | ~4B (el metadato del Hub indica 1.920.204 tensores de pesos, no parametros) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer denso de aproximadamente 4.000 millones de parametros desarrollado por Alibaba. Sobre esa base, el autor original (tinyopsec) aplico un fine-tune orientado a un personaje tsundere y a la eliminacion de censura en las respuestas. No se dispone de informacion sobre el dataset de fine-tune, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF, DPO o SFT.

La publicacion de mradermacher aplica cuantizacion con imatrix (weighted/imatrix quants) sobre el modelo base, generando 24 variantes en GGUF con distintos niveles de compresion. Este proceso no modifica la arquitectura, solo reduce la precision de los pesos para facilitar la inferencia en CPU y GPU con memoria limitada. Los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que la conversion se realizo desde pesos en formato Hugging Face.

## Capacidades

- Generacion de texto conversacional en estilo de personaje (tsundere) segun el fine-tune aplicado.
- Respuestas sin censura en el sentido de que el fine-tune elimina filtros de contenido del modelo base, aunque no hay documentacion tecnica que lo verifique.
- Razonamiento y generacion de codigo heredados de Qwen3-4B, aunque no se documentan en esta publicacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Roleplay y personajes conversacionales: el fine-tune tsundere esta disenado para mantener una personalidad consistente en conversaciones multi-turno, por lo que encaja en aplicaciones de chat con personajes o bots de entretenimiento.
- Inferencia local en equipos de consumo: las cuantizaciones IQ2 a Q4 permiten ejecutar el modelo en GPUs de 4 a 8 GB de VRAM o en CPU con llama.cpp, util para prototipado sin infraestructura cloud.
- Evaluacion de fine-tunes sin censura: investigadores que comparan el efecto de la eliminacion de filtros pueden usar estas cuantizaciones para pruebas rapidas en local antes de desplegar el modelo en precision completa.
- Generacion de texto creativo: narrativa, dialogos y guiones donde se busca un tono de personaje concreto y menor restriccion de contenido.
- Integracion en pipelines de llama.cpp u Ollama: el formato GGUF es directamente compatible con estas herramientas, lo que facilita su uso como backend de texto en aplicaciones locales.
- Experimentos de cuantizacion comparativa: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir el impacto de IQ1 a Q6 en calidad y velocidad sobre una misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 a 2 GB con IQ1_S o IQ2_XXS; 2,5 a 3,5 GB con Q4_K_M; 4 a 5 GB con Q6_K (estimaciones basadas en un modelo de 4B, no confirmadas en la model card).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para cuantizaciones altas; RTX 4090 o A100/H100 solo si se busca maxima velocidad, ya que el modelo es pequeno.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para GGUF, aunque vLLM tiene soporte experimental.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Tsundere-Uncensored-i1-GGUF (este) | ~4B | no disponible | no disponible | GGUF | Fine-tune tsundere sin censura, 24 cuantizaciones |
| Qwen3-4B (base) | ~4B | no disponible en esta ficha | no disponible | safetensors, GGUF | Modelo original de Alibaba sin fine-tune de personaje |
| Qwen3-4B-Tsundere-Uncensored (tinyopsec) | ~4B | no disponible | no disponible | safetensors | Modelo base del que derivan estas cuantizaciones |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tune sin censura, puede generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinacion: inherente a los modelos de 4B parametros; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no disponibles en los metadatos; el modelo base Qwen3 soporta varios idiomas, pero no se declara en esta publicacion.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en el repositorio, por lo que no se puede asumir uso comercial libre; habria que consultar la licencia del modelo base Qwen3-4B y del fine-tune original.
- Caveat importante para produccion: el repositorio muestra 0 descargas, 0 likes y un tamano de 0.0 GB, lo que sugiere que los ficheros GGUF pueden no estar disponibles o que el repo esta incompleto. Verificar antes de integrarlo en cualquier pipeline.
- El fine-tune elimina filtros de censura, lo que puede incumplir politicas de contenido en plataformas comerciales o entornos regulados.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3-4B-Tsundere-Uncensored-i1-GGUF
- Modelo base del fine-tune: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored
- Modelo original Qwen3-4B: no disponible en la informacion proporcionada
