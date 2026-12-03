# mradermacher/AEON-27B-RP-cn-abliterated-i1-GGUF

## Resumen

AEON-27B-RP-cn-abliterated-i1-GGUF es la version cuantizada en formato GGUF, generada con quantizaciones ponderadas por imatrix, del modelo don0ox1/AEON-27B-RP-cn-abliterated. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de quants de la comunidad, y esta pensado para ejecutar el modelo en llama.cpp y entornos compatibles con GGUF sin necesidad de GPU de gran capacidad. El modelo base es un ajuste fino orientado a roleplay en chino, derivado de una arquitectura tipo Qwen (etiquetada como qwen3.5 en los tags) y con tecnicas de abliteration que eliminan las capas de rechazo del modelo original.

El modelo cuenta con 27.320.697.856 parametros (unos 27,3 mil millones), lo que lo situa en la franja de modelos densos de tamano medio-grande. Su proposito es la generacion de dialogo de rol (roleplay) en chino, con enfasis declarado en "three-way dialogue" y "first-time-realism", es decir, conversaciones entre tres interlocutores y realismo en primeros encuentros. Al estar "abliterated" y etiquetado como "uncensored", el modelo busca producir respuestas sin las restricciones de seguridad habituales del modelo de partida.

La relevancia de esta ficha radica en que el repositorio ofrece un conjunto amplio de cuantizaciones (desde i1-Q2_K de 11,3 GB hasta i1-Q6_K de 22,5 GB) que permiten desplegar un modelo de 27B en hardware de consumo, algo imposible con los pesos completos en precision alta. Es, por tanto, una pieza practica para quienes quieran experimentar con roleplay en chino en local, asumiendo las limitaciones de calidad de las cuantizaciones bajas y las implicaciones eticas de un modelo sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen, etiquetado qwen3.5 en los tags; detalles no disponibles) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ponderadas con imatrix) |
| Idiomas soportados | zh (chino) segun la model card; lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantizaciones i1 con imatrix); pesos originales del modelo base no disponibles en este repo |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino (QLoRA, segun los tags) sobre una arquitectura transformer densa de la familia Qwen, etiquetada como qwen3.5 en los tags del repositorio. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni ventana de contexto en la informacion proporcionada. El ajuste fino esta orientado a roleplay en chino, con enfasis en dialogos de tres participantes y en la representacion realista de primeros encuentros, segun los tags "three-way-dialogue" y "first-time-realism".

La innovacion principal del modelo base es la aplicacion de tecnicas de abliteration, que eliminan o atenuan las direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un modelo "uncensored". Sobre esta base, mradermacher ha generado cuantizaciones GGUF ponderadas por imatrix (importancia de pesos), lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en chino, con especial enfasis en roleplay y dialogo multi-turno.
- Soporte declarado para dialogos de tres interlocutores (three-way dialogue).
- Estilo orientado a "first-time-realism", es decir, conversaciones realistas de primeros encuentros.
- Modo sin censura (abliterated/uncensored): no aplica las capas de rechazo del modelo original.
- Capacidad de ejecucion en llama.cpp y entornos compatibles con GGUF gracias a las cuantizaciones i1.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara chino; no hay evidencia de otras lenguas.
- Vision: la model card menciona que "this is a vision model" y que los mmproj estarian en el repositorio estatico, pero no se confirma que este repo incluya mmproj; tratar como no confirmado.

## Casos de uso

- Roleplay conversacional en chino: el modelo esta ajustado especificamente para mantener personajes y dialogos multi-turno en chino, por lo que es adecuado para aplicaciones de entretenimiento conversacional y ficcion interactiva.
- Simulacion de dialogos de tres participantes: el tag "three-way-dialogue" indica que el ajuste cubre conversaciones con tres interlocutores, util para guiones, teatro interactivo o entrenamiento de habilidades sociales simuladas.
- Prototipado local en hardware de consumo: las cuantizaciones i1-Q4_K_M (17,1 GB) e i1-Q4_K_S (15,9 GB) permiten ejecutar un 27B en GPUs de 24 GB o en configuraciones con RAM abundante, ideal para pruebas sin infraestructura cloud.
- Investigacion sobre abliteration y seguridad: al ser un modelo sin censura, sirve para estudiar el comportamiento de modelos abliterated, medir la degradacion de capacidades y evaluar riesgos de contenido dañino en entornos controlados.
- Generacion de narrativa y ficcion en chino: la orientacion a realismo en primeros encuentros lo hace util para asistir en la escritura de escenas de presentacion de personajes y dialogos naturales.
- Despliegue en pipelines de llama.cpp: la disponibilidad de quantizaciones desde Q2_K hasta Q6_K permite ajustar el equilibrio tamano/calidad segun los recursos, integrándose en servidores locales o en herramientas de escritorio compatibles con GGUF.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un imatrix y multiples variantes, lo que facilita estudios de perplexidad y calidad entre tipos de quant (Q, IQ, i1) sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - i1-Q2_K: ~11,3 GB de pesos; con contexto moderado, ~13-14 GB.
  - i1-IQ3_M / i1-Q3_K_M: ~13,1-13,8 GB de pesos; ~15-16 GB con contexto.
  - i1-Q4_K_S / i1-Q4_K_M: ~15,9-17,1 GB de pesos; ~18-20 GB con contexto.
  - i1-Q5_K_M: ~19,7 GB de pesos; ~21-23 GB con contexto.
  - i1-Q6_K: ~22,5 GB de pesos; ~24-26 GB con contexto.
- GPU recomendadas:
  - Q4_K_M y superiores: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100.
  - Q3 e inferiores: RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), o incluso 12 GB con Q2_K y contexto corto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 para Q4-Q5, y en GPUs de 16 GB para Q3. Las variantes Q5_K_M y Q6_K requieren 24 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que no son la via recomendada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AEON-27B-RP-cn-abliterated-i1-GGUF (este) | 27,3B | no disponible | Apache 2.0 | GGUF (i1) | Roleplay en chino, abliterated, quantizaciones imatrix |
| don0ox1/AEON-27B-RP-cn-abliterated (base) | 27,3B | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo base sin cuantizar; requiere hardware mayor |
| mradermacher/AEON-27B-RP-cn-abliterated-GGUF (static) | 27,3B | no disponible | Apache 2.0 | GGUF (static) | Misma base, quantizaciones estaticas sin imatrix |
| Modelos Qwen de ~27-32B (genericos) | ~27-32B | variable | variable | safetensors/GGUF | Alternativa de proposito general; no especializada en roleplay chino ni abliterated |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica filtros de rechazo, por lo que puede generar contenido ofensivo, sexual, violento o ilegal. No apto para produccion orientada al publico general sin moderacion externa.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo Qwen ajustado en chino, es probable que herede sesgos culturales y linguisticos de ese corpus, pero no hay evidencia publicada en esta ficha.
- Riesgo de alucinacion: no cuantificado; los modelos de roleplay tienden a priorizar coherencia narrativa sobre veracidad factual.
- Limitaciones de idioma: la model card solo declara chino; el rendimiento en castellano u otras lenguas no esta garantizado ni documentado.
- Limitaciones de contexto: la longitud de contexto no esta disponible; las cuantizaciones bajas (Q2_K, Q3) degradan la calidad y pueden afectar la coherencia en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter uncensored del modelo puede incumplir normativas de contenido en determinadas jurisdicciones; la responsabilidad recae en el desplegador.
- Caveat de produccion: las cuantizaciones i1 requieren llama.cpp reciente; versiones antiguas pueden no soportar el formato i1. Ademas, el aviso de "vision model" en la model card no confirma que este repo incluya mmproj, por lo que no debe asumirse soporte multimodal.
- El modelo base es un QLoRA sobre una arquitectura no verificada de forma independiente; la etiqueta "qwen3.5" no implica necesariamente compatibilidad con herramientas oficiales de Qwen.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/AEON-27B-RP-cn-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/don0ox1/AEON-27B-RP-cn-abliterated
- Repositorio de quantizaciones estaticas: https://huggingface.co/mradermacher/AEON-27B-RP-cn-abliterated-GGUF
- Pagina de overview de mradermacher para este modelo: https://hf.tst.eu/model#AEON-27B-RP-cn-abliterated-i1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de quantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre quantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
