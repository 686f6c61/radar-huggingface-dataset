# mradermacher/flipper-one-assistant-gpt-oss-120b-i1-GGUF

## Resumen

Flipper-one-assistant-gpt-oss-120b-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo flipper-one-assistant-gpt-oss-120b, publicada por el usuario mradermacher. El modelo base, alojado por espressocheese, parte a su vez de la familia gpt-oss-120b de OpenAI, un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 116.829 millones de parametros totales. Esta publicacion concreta no introduce un modelo nuevo, sino que distribuye pesos cuantizados en formato GGUF para facilitar su ejecucion en entornos con recursos limitados.

El repositorio incluye un conjunto amplio de cuantizaciones (desde IQ1_S hasta MXFP4_MOE, pasando por Q2_K, Q3_K_M, Q4_K_M, IQ4_XS, entre otras), generadas con el metodo i1 (imatrix) de mradermacher, que emplea una matriz de importancia para preservar la calidad en tasas de compresion agresivas. El tamano total del repositorio es de 129,9 GB, lo que refleja la suma de todas las variantes publicadas.

La relevancia de esta ficha es practica: permite a desarrolladores e investigadores evaluar rapidamente si alguna de las cuantizaciones disponibles se ajusta a su presupuesto de VRAM y a sus necesidades de inferencia. No obstante, la informacion publica es muy escasa: no se declara licencia, no hay pipeline definido, no se listan idiomas soportados y no se aportan benchmarks. Cualquier evaluacion debe partir de esa limitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun el modelo base gpt-oss-120b; detalles de capas no disponibles |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4_MOE, Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, IQ2_S, IQ1_S, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix) |

## Arquitectura y entrenamiento

El modelo base es gpt-oss-120b, un transformer con arquitectura Mixture of Experts de OpenAI. El identificador del modelo y el tag MXFP4_MOE confirman el uso de expertos con cuantizacion MXFP4 en el modelo original. No se dispone de informacion sobre el numero de expertos, el numero de parametros activos por token, la longitud de contexto nativa ni la composicion del dataset de entrenamiento en la informacion proporcionada.

La variante flipper-one-assistant-gpt-oss-120b, publicada por espressocheese, parece ser un ajuste o especializacion del modelo base orientada a asistente conversacional, a juzgar por el tag "conversational" y el nombre "assistant". No se detalla si se aplico fine-tuning supervisado, RLHF o DPO, ni cuantos tokens adicionales se emplearon. Las cuantizaciones de mradermacher se generan con el metodo i1, que utiliza una matriz de importancia calculada a partir de datos de calibracion para minimizar la perdida de calidad en compresiones severas (IQ1, IQ2, IQ3). No se especifica el dataset de calibracion empleado.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del repositorio.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere que puede servirse mediante infraestructura de inferencia estandar.
- Razonamiento y codigo: capacidades heredadas del modelo base gpt-oss-120b, aunque no se documentan explicitamente en esta publicacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar un modelo de ~117.000 millones de parametros en GPU con 24-48 GB de VRAM, algo inviable con los pesos originales en precision completa. Adecuado para prototipado local.
- Asistente conversacional autoalojado: el tag "conversational" y la orientacion "assistant" del modelo base lo hacen apto para chatbots de soporte en entornos con requisitos de privacidad, siempre que se valide la calidad de la cuantizacion elegida.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 22 variantes, lo que permite medir el impacto de la compresion en tareas concretas antes de fijar una version para produccion.
- Servicio mediante endpoints compatibles: el tag "endpoints_compatible" sugiere su uso en plataformas de inferencia gestionada o en servidores propios con API compatible con OpenAI.
- Investigacion sobre cuantizacion i1: util para estudiar como se comporta el metodo imatrix en modelos MoE de gran tamano frente a cuantizaciones estandar.
- Fine-tuning ligero o destilacion: las variantes de mayor precision (Q4_K_M, Q4_K_S) pueden servir como base para experimentos de adaptacion, aunque el coste de entrenamiento sigue siendo elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Las variantes IQ1/IQ2 rondarian los 30-40 GB; Q4_K_M se situaria en torno a 65-70 GB; las variantes de mayor precision pueden superar los 80 GB. Estimaciones orientativas a partir del numero de parametros, no confirmadas por el autor.
- GPU recomendadas: para Q4_K_M o superiores, A100 80 GB, H100 80 GB o configuraciones multi-GPU. Para IQ2/IQ3, posible en 2x RTX 4090 (48 GB) o una RTX 6000 Ada (48 GB).
- Cabe en GPU de consumo: las cuantizaciones mas agresivas (IQ1_S, IQ1_M, IQ2_XXS) podrian caber en una RTX 4090 de 24 GB con offload parcial a RAM, a costa de latencia.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" apunta a integracion con infraestructura de endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| flipper-one-assistant-gpt-oss-120b-i1-GGUF | 116.829.156.672 | no disponible | no disponible | GGUF |
| gpt-oss-120b (OpenAI) | ~117.000 millones | no disponible | no disponible | safetensors/MXFP4 |
| Otras cuantizaciones GGUF de gpt-oss-120b | ~117.000 millones | no disponible | segun autor | GGUF |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia no esta declarada; no se puede asumir uso comercial sin verificar la licencia del modelo base gpt-oss-120b y del ajuste de espressocheese.
- No se documentan sesgos conocidos, pero al heredar el modelo base cabe esperar los sesgos habituales de modelos entrenados con datos web a gran escala.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Las cuantizaciones IQ1 e IQ2 degradan la calidad de forma notable; no se recomienda su uso en produccion sin validacion previa.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento correcto en castellano o en conversaciones largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- El pipeline no esta definido, lo que puede complicar la integracion automatica en plataformas que dependen de ese metadato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/flipper-one-assistant-gpt-oss-120b-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/espressocheese/flipper-one-assistant-gpt-oss-120b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
