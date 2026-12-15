# mradermacher/Oolel-Speech-Bambara-v0-GGUF

## Resumen

Oolel-Speech-Bambara-v0-GGUF es la version cuantizada en formato GGUF del modelo soynade-research/Oolel-Speech-Bambara-v0, un modelo de lenguaje orientado a voz (speech-LLM) especializado en reconocimiento automatico del habla (ASR) y traduccion de voz para lenguas manding (bambara y diula), con soporte adicional de frances e ingles. Lo publica mradermacher, un cuantizador conocido del ecosistema Hugging Face, a partir del modelo base de soynade-research.

El modelo resuelve un problema concreto: la escasez de herramientas de voz de calidad para lenguas de Africa Occidental, donde los modelos ASR dominantes tienen un rendimiento pobre. Incorpora tecnicas declaradas como speech chain-of-thought, supresion de alucinaciones y manejo de code-switching (cambio de idioma dentro de una misma frase, frecuente en contextos manding-frances). El modelo base tiene 8.190.735.360 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de ~8B.

Esta ficha cubre la version cuantizada GGUF, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, ademas de ofrecer los pesos originales de transformers. La licencia AGPL-3.0 condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje para voz, speech-LLM, segun tags) |
| Parametros totales | 8.190.735.360 (~8,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | bm (bambara), dyu (diula), fr (frances), en (ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna en la model card disponible. Los tags indican que se trata de un speech-LLM con capacidades de speech-to-text y speech-translation, y que el modelo base se distribuye bajo la libreria transformers. Los metadatos del Hub confirman 8.190.735.360 parametros.

El entrenamiento utiliza el dataset soynade-research/Bambara-Speech-Translation-Data, segun los metadatos. La model card menciona de forma explicita tecnicas de speech-CoT (razonamiento en cadena durante el procesamiento de voz), supresion de alucinaciones y manejo de code-switching. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. Esta version GGUF es una cuantizacion estatica generada por mradermacher a partir del modelo base; no se ofrecen cuantizaciones con imatrix/weighted en el momento de la publicacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) para bambara y diula, con soporte de frances e ingles.
- Traduccion de voz (speech translation) entre las lenguas soportadas.
- Manejo de code-switching entre manding y frances, un fenomeno habitual en el habla real de Africa Occidental.
- Tecnicas declaradas de speech chain-of-thought para mejorar el razonamiento durante la transcripcion.
- Supresion de alucinaciones, orientada a reducir transcripciones inventadas en audio dificil.
- Formato conversacional (tag conversational en el Hub).
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes multi-paso.

## Casos de uso

- Transcripcion de audio en bambara para servicios publicos: el modelo convierte grabaciones de atencion ciudadana en texto, aprovechando su entrenamiento especifico en lenguas manding donde los ASR genericos fallan.
- Traduccion de voz bambara-frances en entornos sanitarios: permite a personal sanitario francoparlante entender a pacientes que hablan bambara o diula, con soporte de code-switching en la misma conversacion.
- Subtitulado de contenido audiovisual de Africa Occidental: generacion de subtitulos en bm, dyu, fr o en a partir de audio, desplegable en local con GGUF en servidores modestos.
- Investigacion linguistica y corpus: transcripcion masiva de grabaciones de campo en lenguas manding para construir corpus anotados, ejecutando el modelo cuantizado en una GPU de consumo.
- Sistemas de atencion telefonica o kioscos de voz: integracion del modelo en pipelines de ASR para menus y consultas en bambara, con la version Q4_K_M ejecutable en hardware limitado.
- Evaluacion comparativa de ASR para lenguas africanas: uso como linea base en estudios de reconocimiento de habla de bajos recursos, dado su enfoque declarado en supresion de alucinaciones y code-switching.
- Despliegue en entornos con conectividad limitada: las cuantizaciones Q2_K a Q5_K permiten ejecutar el modelo en equipos sin acceso a la nube, relevante en despliegues locales en la region.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF): Q2_K ~3,4 GB; Q3_K_S ~3,9 GB; Q3_K_M ~4,2 GB; Q3_K_L ~4,5 GB; IQ4_XS ~4,7 GB; Q4_K_S ~4,9 GB; Q4_K_M ~5,1 GB; Q5_K_S ~5,8 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB. A esto hay que sumar el margen de contexto y el procesador de audio del speech-LLM, no cuantificado en esta ficha.
- GPU recomendadas: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con margen ajustado; Q6_K y Q8_0 requieren 10-12 GB (RTX 3080, RTX 4070 Ti); f16 requiere ~16,5 GB (RTX 4080/4090 o A100/H100 para mayor throughput).
- Cabe en GPU consumer: si, desde Q2_K hasta Q5_K_M en tarjetas de 6-8 GB; Q6_K y Q8_0 en tarjetas de 10-12 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) para los GGUF; vLLM o TGI para el modelo base en transformers; el pipeline de audio requiere manejo adicional del componente de voz.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oolel-Speech-Bambara-v0-GGUF | ~8,2B | no disponible | bm, dyu, fr, en | AGPL-3.0 | GGUF en HF |
| Whisper large-v3 | ~1,55B | 30 s de audio por ventana | ~99 idiomas (bambara no oficial) | MIT | amplia |
| MMS (Meta) | ~1B (por lengua) | no aplica (ASR clasico) | >1000 lenguas | CC-BY-NC 4.0 | amplia |
| SeamlessM4T v2 | ~2,3B | no disponible | ~100 lenguas | CC-BY-NC 4.0 | amplia |

Nota: las cifras de Whisper, MMS y SeamlessM4T son de conocimiento general y no provienen de la informacion proporcionada; se incluyen como referencia orientativa. No se dispone de datos de rendimiento comparativo del modelo Oolel frente a estas alternativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o distribucion de servicios derivados obliga a liberar el codigo fuente bajo la misma licencia; es una restriccion fuerte para produccion cerrada.
- No hay benchmarks publicados en la informacion disponible, por lo que el rendimiento real en ASR y traduccion no esta verificado de forma independiente.
- No se documenta la longitud de contexto ni el limite de duracion de audio procesable.
- Riesgo de alucinacion: aunque el modelo declara supresion de alucinaciones, no hay evidencia cuantitativa en la ficha; en audio ruidoso o dialectos no vistos puede producir transcripciones inventadas.
- Cobertura limitada a cuatro idiomas (bm, dyu, fr, en); no se garantiza comportamiento en otras lenguas manding ni en variantes dialectales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El pipeline de audio de un speech-LLM requiere componentes adicionales (procesador de audio) que pueden no estar cubiertos por la cuantizacion GGUF; conviene verificar la compatibilidad con llama.cpp en la practica.
- El repo ocupa 73,4 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No se indica si el modelo base tiene restricciones adicionales mas alla de la AGPL-3.0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Oolel-Speech-Bambara-v0-GGUF
- Modelo base: https://huggingface.co/soynade-research/Oolel-Speech-Bambara-v0
- Dataset de entrenamiento: https://huggingface.co/datasets/soynade-research/Bambara-Speech-Translation-Data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Oolel-Speech-Bambara-v0-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
