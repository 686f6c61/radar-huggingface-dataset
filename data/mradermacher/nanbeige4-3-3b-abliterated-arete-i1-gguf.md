# mradermacher/Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF es una cuantizacion en formato GGUF del modelo balllvin/Nanbeige4.3-3B-Abliterated-Arete, publicada por mradermacher. El modelo original parte de la familia Nanbeige 4.3, una arquitectura de transformer con capas recurrentes (looped-transformer) de aproximadamente 3.000 millones de parametros, entrenada para ingles y chino. La variante Abliterated-Arete incorpora un proceso de abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) seguido de un ajuste con DPO, orientado a reducir las negativas del modelo y afinar su comportamiento conversacional.

Esta publicacion concreta es un repositorio de cuantizaciones GGUF generadas con el metodo i1 (imatrix) de mradermacher, que incluye un amplio conjunto de niveles de cuantizacion, desde IQ1_S hasta Q6_K, ademas de Q4_0 y Q4_1. El objetivo es permitir la ejecucion del modelo en hardware de consumo mediante llama.cpp y derivados, manteniendo la mayor fidelidad posible gracias al uso de una matriz de importancia (imatrix) en el proceso de cuantizacion.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura con bucles de capas, un proceso de abliteracion que altera el comportamiento de rechazo del modelo y un empaquetado GGUF optimizado para despliegue local. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de inferencia locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con capas recurrentes), segun etiquetas del autor |
| Parametros totales | 3B (nominal, segun nombre del modelo); el campo safetensors del repo indica 1.421.266, dato no coherente con el nombre y probablemente correspondiente a un subconjunto o metadato parcial |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, small-IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (segun tags del autor); repositorio con 0.0 GB de tamano reportado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nanbeige 4.3, descrita por el autor mediante la etiqueta "looped-transformer", lo que indica una arquitectura transformer en la que determinadas capas se reutilizan de forma iterativa para incrementar la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. Esta tecnica busca mejorar la capacidad de razonamiento por parametro, a costa de un mayor coste computacional por token en inferencia. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion empleadas en el modelo original Nanbeige.

Sobre esa base, el autor balllvin aplico un proceso de abliteracion, que consiste en identificar y proyectar fuera las direcciones de activacion asociadas al rechazo de peticiones, seguidamente un ajuste fino con DPO (Direct Preference Optimization) bajo el nombre "Arete". El resultado es un modelo con menor tendencia a rechazar solicitudes, pero sin garantias formales de seguridad. La cuantizacion i1 de mradermacher aplica una imatrix (matriz de importancia) calculada sobre el modelo para ponderar la cuantizacion de cada tensor, lo que en la practica mejora la perplejidad de los cuantizados de baja precision frente a los estaticos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de proposito general y respuesta a instrucciones, heredado del modelo base Nanbeige 4.3.
- Comportamiento con menor tasa de rechazo gracias a la abliteracion, lo que permite respuestas a solicitudes que el modelo original rechazaria.
- Ajuste con DPO orientado a preferencias, lo que en principio mejora la calidad de las respuestas segun criterios humanos.
- Ejecucion local en CPU y GPU mediante llama.cpp y ecosistema GGUF.
- Soporte de los niveles de cuantizacion desde IQ1_S hasta Q6_K, permitiendo ajustar el equilibrio entre calidad y memoria.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Despliegue local en equipos de consumo: con cuantizaciones Q4_K_M o IQ4_XS, el modelo de 3B cabe en GPU de 8 GB o incluso en CPU con RAM moderada, lo que permite ejecutar un asistente conversacional sin conexion.
- Prototipado rapido de aplicaciones de chat en ingles o chino: la licencia Apache 2.0 y el formato GGUF facilitan integrar el modelo en demos con llama.cpp u Ollama sin tramites de licencia.
- Investigacion sobre abliteracion y alineacion: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles y comparar con el modelo base.
- Evaluacion de cuantizaciones i1 frente a estaticas: al existir ambos repositorios (i1 y estatico) del mismo modelo, sirve como caso de estudio para medir el impacto de la imatrix en la perplejidad y la calidad de generacion.
- Generacion de texto multilingue limitada en entornos con restricciones de memoria: para tareas de redaccion o resumen en ingles y chino en dispositivos con poca VRAM.
- Filtrado y clasificacion de texto en pipelines ligeros: al ser un modelo pequeno y cuantizable a 2-3 bits, puede ejecutarse en paralelo en lotes para tareas de etiquetado simple, siempre que se valide la calidad en la cuantizacion elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad comparativas, y la model card solo documenta el proceso de cuantizacion y la lista de ficheros generados.

## Requisitos de hardware

- VRAM estimada: un modelo de 3B en Q4_K_M ocupa aproximadamente 1,8-2,2 GB; en Q6_K en torno a 2,5-2,8 GB; en IQ2_M alrededor de 1,0-1,2 GB (estimaciones orientativas segun el tamano tipico de estos cuantizados, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones de 4 bits (RTX 3060, RTX 4060, RTX 2070); A100 o H100 no son necesarias para este tamano, aunque permitirian mayor throughput en lote.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas para cuantizaciones Q4/IQ4; las cuantizaciones IQ2/IQ1 permiten incluso GPUs de 4 GB o ejecucion en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete (i1 GGUF) | 3B (nominal) | no disponible | Apache 2.0 | GGUF | Arquitectura looped-transformer, abliterado y ajustado con DPO |
| Nanbeige4.3-3B-Abliterated-Arete (estatico GGUF) | 3B (nominal) | no disponible | Apache 2.0 | GGUF | Mismo modelo base, cuantizacion estatica sin imatrix |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete (original) | 3B (nominal) | no disponible | Apache 2.0 | safetensors | Modelo base en precision completa, sin cuantizar |
| Otros 3B abliterados (p. ej. Llama-3.2-3B abliterated) | 3B | 128k (tipico en Llama 3.2) | Llama 3.2 Community License | safetensors, GGUF | Comparativa orientativa; no se dispone de datos de rendimiento de este modelo para contrastar |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, danino o inexacto; no debe desplegarse en produccion sin filtros externos.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de conocimiento factual y matematicas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- El campo de parametros del repo (1.421.266) no coincide con el nombre del modelo (3B), lo que genera incertidumbre sobre el tamano real; conviene verificar los pesos antes de dimensionar el hardware.
- El repositorio reporta 0.0 GB de tamano y 0 descargas, lo que sugiere que la publicacion es reciente o que los metadatos no estan actualizados; la disponibilidad de los ficheros debe comprobarse manualmente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteracion pueden conllevar obligaciones adicionales no documentadas; conviene revisar la licencia del modelo original Nanbeige.
- No hay informacion sobre longitud de contexto, por lo que no se recomienda asumir ventanas largas en produccion.
- Las cuantizaciones de 1-2 bits (IQ1_S, IQ2_XXS) degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-Arete-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
