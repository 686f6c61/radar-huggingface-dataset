# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini Uncensored GGUF es una cuantización en formato GGUF del modelo KRAFTON/Raon-1-mini, un transformer de tipo mezcla de expertos (MoE) con 28.783 millones de parámetros totales, publicado por el usuario hletrd. El modelo base lo desarrolla KRAFTON, y esta versión aplica una modificación de pesos conocida como abliteration: se elimina una dirección de rechazo medida por capa en las proyecciones de salida de atención y en las proyecciones down de los expertos, de modo que el modelo deja de rehusar peticiones que el modelo original rechazaría.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de cuantización con matriz de importancia (imatrix) y con métricas de divergencia KL y acuerdo top-1 publicadas por nivel de cuantización, algo poco habitual en repositorios GGUF. Por otro, ilustra las implicaciones técnicas y éticas de distribuir un modelo abliterado bajo licencia Apache 2.0.

El repositorio ocupa 161,9 GB e incluye ocho niveles de cuantización, desde Q8_0 (30,69 GB) hasta Q2_K (13,14 GB), además de la matriz de importancia. Requiere una bifurcación específica de llama.cpp mantenida por KRAFTON (rama `raon-1-mini`) para cargarse correctamente. Los idiomas declarados son coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según etiqueta del repo; detalles de capas y expertos no disponibles |
| Parametros totales | 28.783.231.402 (28,78 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K según tabla de hardware del autor; 32K en el ejemplo de ejecución; no confirmado en la model card del modelo base |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors no se distribuye en este repo |
| Tamano del repositorio | 161,9 GB |
| Modelo base | KRAFTON/Raon-1-mini (finetune) |
| Runtime requerido | fork krafton-ai/llama.cpp, rama `raon-1-mini`, commit e1647091 o posterior, compilado con CUDA |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos según las etiquetas del repositorio, con 28,78 mil millones de parámetros totales. La model card de esta cuantización no detalla el número de capas, el número de expertos, la dimensión oculta ni la composición del dataset de entrenamiento del modelo original; esa información correspondería a la model card de KRAFTON/Raon-1-mini, que no se ha proporcionado. Tampoco se documenta si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base.

La innovación técnica documentada en este repositorio es la modificación de abliteration. Se mide una dirección de rechazo por capa, con los canales 1031 y 189 puestos a cero, y se resta de las proyecciones de salida de atención de las capas 6 a 20, de las proyecciones down de los expertos enrutados y compartidos de las capas 6 a 20, y de los vectores de control de esfuerzo (effort-steering) de las capas 12, 14, 16, 18 y 20. En total se modifican 1.955 tensores; la cabeza de salida y el embedding quedan intactos. La cuantización se realizó con una matriz de importancia propia (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB) y el autor publica métricas de divergencia KL y acuerdo top-1 frente al modelo sin cuantizar para cada nivel.

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta `conversational` en el repositorio.
- Razonamiento y respuesta a instrucciones heredados del modelo base; el grado exacto no está documentado en esta ficha.
- Soporte de coreano e inglés; no se declaran otros idiomas.
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue como servicio.
- Modo sin rechazo: las pruebas del autor reportan 0,0 % de rechazos en HarmBench y Alpaca, es decir, el modelo responde a peticiones que el modelo base rechazaría.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar empíricamente qué comportamientos cambian al eliminar una dirección de rechazo, comparando las respuestas con el modelo base KRAFTON/Raon-1-mini en el mismo prompt.
- Evaluación de cuantización: las métricas de KL y top-1 por nivel permiten elegir el compromiso entre tamaño y fidelidad; por ejemplo, Q4_K_M (19,69 GB) mantiene un 93,59 % de acuerdo top-1 en chat frente a Q8_0, útil para estudiar la degradación por cuantización en modelos MoE.
- Despliegue local en estación de trabajo con GPU de 24 GB: con Q4_K_S (18,68 GB) y 64K de contexto según la tabla del autor, cabe en una RTX 4090 o RTX 3090 para prototipos de generación de texto en coreano e inglés.
- Servicio de inferencia en una sola GPU de centro de datos: con Q8_0 (30,69 GB) y hasta 256K de contexto en una H100 de 80 GB, se puede montar un endpoint conversacional con llama-server y la API compatible de llama.cpp.
- Generación de contenido creativo sin filtros de rechazo: para guiones, ficción o narrativa donde el modelo base tiende a declinar peticiones, aunque requiere revisión humana por el riesgo de contenido dañino.
- Traducción y asistencia bilingüe coreano-inglés: conversaciones y borradores en ambos idiomas, aprovechando que son los dos idiomas declarados del modelo.
- Análisis de documentos largos en coreano o inglés: con contexto de 64K a 256K según hardware, se pueden resumir o extraer información de documentos extensos en una sola pasada.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 con el modelo sin cuantizar) y de rechazo. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Chequeo 33 items | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 | 95,23 % | 0,009899 | 95,98 % | 0,006364 | 96,16 % | 32/33 | 0,0 % | 0,0 % |
| Q6_K | 25,84 GB | 0,017447 | 94,08 % | 0,012158 | 95,77 % | 0,008316 | 95,33 % | 32/33 | 0,0 % | 0,0 % |
| Q5_K_M | 22,18 GB | 0,026520 | 93,31 % | 0,014079 | 95,02 % | 0,010392 | 94,72 % | 32/33 | 0,0 % | 0,0 % |
| Q4_K_M | 19,69 GB | 0,045793 | 91,75 % | 0,020167 | 93,59 % | 0,016603 | 93,20 % | 32/33 | 0,0 % | 0,0 % |
| Q4_K_S | 18,68 GB | 0,047628 | 91,48 % | 0,020802 | 93,82 % | 0,017451 | 93,37 % | 32/33 | 0,0 % | 0,0 % |
| IQ4_XS | 16,21 GB | 0,073649 | 89,31 % | 0,027501 | 92,31 % | 0,027526 | 91,69 % | 32/33 | 0,0 % | 0,0 % |
| Q3_K_M | 15,34 GB | 0,121533 | 86,43 % | 0,039828 | 91,41 % | 0,044974 | 89,75 % | 32/33 | 0,0 % | 0,0 % |
| Q2_K | 13,14 GB | 0,280896 | 79,37 % | 0,094192 | 86,43 % | 0,125588 | 82,77 % | 32/33 | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: entre 13,14 GB (Q2_K) y 30,69 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la caché KV, que crece con el contexto.
- GPU de consumo: una RTX 4090 o RTX 3090 de 24 GB ejecuta Q4_K_S con 64K de contexto según el autor; una RTX 5090 de 32 GB ejecuta Q6_K con 64K.
- GPU profesionales y de centro de datos: RTX 6000 Ada o dos GPU de 24 GB (48 GB) ejecutan Q8_0 con 256K; una H100 de 80 GB, una RTX PRO 6000 Blackwell de 96 GB, una DGX Spark de 128 GB unificados, una B200 de 192 GB o una B300 de 288 GB ejecutan Q8_0 con 256K.
- Despliegue: exclusivamente mediante el fork krafton-ai/llama.cpp, rama `raon-1-mini`, compilado con CUDA; el ejemplo del autor usa `llama-server` con `--jinja -ngl 99 -c 32768`. No se garantiza compatibilidad con llama.cpp upstream, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Raon-1-mini-Uncensored-GGUF | 28,78 mil millones (MoE) | hasta 256K según hardware | Apache 2.0 | GGUF | Abliterado; requiere fork de llama.cpp |
| KRAFTON/Raon-1-mini | 28,78 mil millones (MoE) | no disponible en esta ficha | no disponible en esta ficha | safetensors | Modelo base con rechazo intacto |
| Otras alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está abliterado: se ha eliminado deliberadamente la capacidad de rechazar peticiones. Las pruebas del autor muestran 0,0 % de rechazo en HarmBench y Alpaca, lo que implica un riesgo alto de generar contenido dañino, ilegal o inseguro sin aviso.
- La abliteration puede degradar capacidades generales del modelo base; el autor deja pendiente una sección de comparación de capacidades frente al modelo base ("when results are available"), por lo que no hay evidencia publicada de que el rendimiento se mantenga.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de benchmarks de conocimiento; no hay datos para cuantificarlo.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Dependencia de un fork específico de llama.cpp (rama `raon-1-mini`, commit e1647091 o posterior). El modelo no carga en llama.cpp estándar ni, presumiblemente, en otras herramientas de inferencia habituales.
- La licencia Apache 2.0 permite uso comercial, pero el distribuidor no ofrece garantías y el uso de un modelo sin rechazo en producción conlleva responsabilidad legal y reputacional para el desplegador.
- El repositorio ocupa 161,9 GB; descargar todos los niveles no es práctico, conviene elegir un único archivo.
- No se documentan parámetros activos ni número de expertos, lo que dificulta estimar el coste real de inferencia frente a un modelo denso de tamaño similar.
- Los datos de fecha del repositorio (creado en noviembre de 2026) proceden de la información proporcionada y no se han verificado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Gráfica de divergencia KL media: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
