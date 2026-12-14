# ExclusiveMoviesOfficial/phi-2-GGUF

## Resumen

phi-2-GGUF es una cuantizacion en formato GGUF del modelo base microsoft/phi-2, publicada por el usuario ExclusiveMoviesOfficial en Hugging Face. El modelo original phi-2, desarrollado por Microsoft Research, es un transformer decoder-only de 2.780 millones de parametros (2.779.683.840 segun los metadatos del Hub) entrenado sobre un corpus de texto sintetico y web filtrado, disenado para demostrar que modelos de menor tamano pueden alcanzar rendimiento competitivo en razonamiento y codigo frente a modelos varias veces mayores. Esta version concreta empaqueta los pesos en formato GGUF para su uso con llama.cpp y runtimes compatibles.

La relevancia de esta ficha reside en que se trata de una redistribucion de terceros con licencia propia (proprietary-exclusive-movies-ltd) y acceso restringido, no de una publicacion oficial de Microsoft. El modelo base phi-2 se distribuye bajo licencia MIT, pero esta cuantizacion anade una capa de licencia adicional que puede condicionar su uso comercial, por lo que conviene revisar los terminos antes de integrarla en produccion. El repo ocupa 8,3 GB y acumula 921 descargas y 1 like en el momento de la consulta.

El interes practico esta en disponer de phi-2 en GGUF para inferencia local en hardware modesto, con soporte para llama.cpp, Ollama y servidores compatibles con la API de endpoints. Al tratarse de una cuantizacion de un modelo ya conocido, las capacidades tecnicas coinciden con las del phi-2 original: contexto de 2048 tokens, foco en razonamiento de sentido comun, matemticas y generacion de codigo, y entrenamiento exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (denso), segun modelo base phi-2 |
| Parametros totales | 2.779.683.840 (~2,78 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (modelo base phi-2); no confirmado en esta cuantizacion |
| Tipos de cuantizacion | GGUF (multiples niveles habituales de llama.cpp; no se detalla la lista exacta en la informacion disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | proprietary-exclusive-movies-ltd (redistribucion de terceros; el modelo base es MIT) |
| Formato de pesos | GGUF |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 8,3 GB |
| Modelo base | microsoft/phi-2 |
| Descargas / likes | 921 / 1 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a phi-2 de Microsoft: un transformer decoder-only denso de 2.780 millones de parametros con atencion multi-cabeza estandar y sin mecanismos MoE ni atencion lineal. El modelo base fue entrenado sobre un corpus de aproximadamente 250.000 millones de tokens combinando datos web filtrados por calidad y datos sinteticos generados por modelos mayores, con un enfoque deliberado en razonamiento de sentido comun, matemticas y codigo. Microsoft no publico detalles completos del dataset ni confirmo el uso de RLHF o DPO en la model card original.

Esta publicacion concreta no aporta informacion adicional sobre el proceso de entrenamiento: es una conversion de pesos a GGUF, no un reentrenamiento. Por tanto, las innovaciones tecnicas del modelo base (como el uso intensivo de datos sinteticos de alta calidad y el filtrado agresivo del corpus web) se conservan, pero cualquier detalle sobre la receta exacta de cuantizacion, los niveles GGUF incluidos o el proceso de conversion empleado por ExclusiveMoviesOfficial no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con foco en razonamiento de sentido comun.
- Razonamiento matematico basico e intermedio (aritmetica, problemas de varios pasos).
- Generacion y explicacion de codigo en lenguajes habituales (Python, C++, Java, entre otros).
- Respuesta a preguntas y resumen de texto dentro de la ventana de contexto.
- No se documenta soporte nativo de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso orquestado.
- Capacidad multilingue limitada: entrenamiento y evaluacion practicamente en ingles.
- No dispone de vision, audio ni modo thinking explicito.
- Compatible con llama.cpp y runtimes que consumen GGUF, incluidos servidores con API compatible con endpoints.

## Casos de uso

- Asistente de codigo en local: con 2,78 B de parametros y cuantizacion GGUF, el modelo cabe en equipos de consumo y puede ofrecer autocompletado y explicacion de fragmentos de codigo sin conexion a la nube, util para entornos con requisitos de privacidad.
- Prototipado rapido de chatbots en ingles: su ventana de 2048 tokens permite mantener conversaciones de varios turnos en un portatil, adecuado para demos y pruebas de concepto antes de migrar a modelos mayores.
- Educacion y tutoria basica: puede resolver problemas de matematicas de nivel escolar y explicar el razonamiento paso a paso, siempre con supervision humana por el riesgo de alucinacion.
- Generacion de tests unitarios y documentacion tecnica: integrado en pipelines de CI/CD mediante llama.cpp o un servidor compatible, puede redactar docstrings y casos de prueba a partir de firmas de funciones.
- Analisis de texto y extraccion de informacion: resumen y clasificacion de documentos cortos en ingles dentro de la ventana de contexto, apropiado para tareas de back-office con volumen moderado.
- Inferencia en el borde (edge) y dispositivos con poca VRAM: al ser un GGUF de menos de 3 B de parametros, puede desplegarse en mini-PC, Raspberry Pi de gama alta o GPUs integradas para tareas de generacion de texto de baja latencia.
- Filtrado y preprocesado en pipelines NLP: uso como modelo auxiliar para etiquetado, reescritura o generacion de datos sinteticos en ingles antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion concreta. El modelo base phi-2 reporto en su model card original resultados en MMLU, BIG-bench Hard, GSM8K, HumanEval y otros conjuntos, pero esos datos no se reproducen aqui al no estar incluidos en la informacion proporcionada y no poder garantizarse que la cuantizacion los preserve.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantizacion Q4_K_M, 2,5-3 GB en Q8_0 y alrededor de 5,5 GB en FP16 (estimacion a partir del numero de parametros; no confirmada para este repo).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 y A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de endpoints, y otros runtimes que lean GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del nivel de cuantizacion y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| phi-2-GGUF (esta ficha) | 2,78 B | 2048 | proprietary-exclusive-movies-ltd | GGUF | Gated en HF |
| microsoft/phi-2 | 2,78 B | 2048 | MIT | safetensors | Abierto en HF |
| microsoft/phi-1_5 | 1,3 B | 2048 | MIT | safetensors | Abierto en HF |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | safetensors, GGUF | Abierto en HF |

La diferencia clave frente al phi-2 oficial y a alternativas como TinyLlama es la licencia: esta redistribucion impone terminos propietarios y acceso restringido, mientras que el original y TinyLlama permiten uso comercial sin friccion. En rendimiento no hay datos comparativos publicados para esta cuantizacion.

## Limitaciones y advertencias

- Licencia propietaria y acceso gated: el uso comercial puede requerir autorizacion explicita del publicador, a diferencia del phi-2 original (MIT).
- Redistribucion de terceros no oficial: no hay garantia de integridad de los pesos ni de que la conversion a GGUF sea fiel al modelo base.
- Solo ingles: el rendimiento en castellano u otros idiomas sera deficiente.
- Ventana de contexto de 2048 tokens: insuficiente para documentos largos o conversaciones extensas.
- Riesgo notable de alucinacion en hechos, citas y datos numericos, comun en modelos de este tamano.
- Sesgos heredados del corpus web y sintetico del modelo base, no documentados ni mitigados en esta publicacion.
- Sin soporte documentado de tool calling ni agentes: no recomendado para orquestacion automatica sin capa adicional.
- El autor del repo no es el desarrollador del modelo; conviene verificar la procedencia antes de desplegar en produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/ExclusiveMoviesOfficial/phi-2-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-2
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
