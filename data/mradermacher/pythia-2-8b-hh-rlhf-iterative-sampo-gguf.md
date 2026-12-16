# mradermacher/Pythia-2.8B-HH-RLHF-Iterative-SamPO-GGUF

## Resumen

Pythia-2.8B-HH-RLHF-Iterative-SamPO-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo jiazhengli/Pythia-2.8B-HH-RLHF-Iterative-SamPO, publicada por mradermacher el 3 de enero de 2025. El modelo base deriva de Pythia-2.8B (EleutherAI), un transformer decoder-only de 2.775.070.720 parametros afinado mediante RLHF iterativo con el algoritmo SamPO sobre el dataset Anthropic/hh-rlhf, orientado a alineacion de respuestas en ingles.

La relevancia practica de esta publicacion es que traslada un modelo de investigacion sobre alineacion a formatos GGUF cuantizados (desde Q2_K de 1,2 GB hasta f16 de 5,7 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp u Ollama. El repositorio ocupa 25,1 GB e incluye 12 variantes de cuantizacion estaticas; el autor ofrece tambien cuantizaciones ponderadas/imatrix en un repositorio separado.

Se trata de un modelo de nicho, con 140 descargas y 0 likes en el momento de la consulta, pensado para experimentacion en alineacion y evaluacion de tecnicas RLHF, no como modelo de produccion generalista. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pythia-2.8B de EleutherAI) |
| Parametros totales | 2.775.070.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base es Pythia-2.8B, un transformer decoder-only de 2.775.070.720 parametros desarrollado por EleutherAI. Sobre esa base, jiazhengli aplico un proceso de RLHF iterativo denominado SamPO (Sampling-based Preference Optimization, segun la nomenclatura del identificador del modelo) utilizando el dataset Anthropic/hh-rlhf, un corpus de conversaciones de ayuda y dano en ingles empleado habitualmente para entrenar modelos de asistente alineados.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del proceso de RLHF. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card de esta publicacion se limita a describir el proceso de cuantizacion a GGUF y a listar los ficheros generados.

## Capacidades

- Generacion de texto en ingles conversacional, orientada a respuestas de asistente tras el ajuste con hh-rlhf.
- Razonamiento basico y respuesta a instrucciones derivadas del entrenamiento RLHF.
- Generacion de codigo y matematicas: capacidad no documentada explicitamente; Pythia-2.8B base tiene capacidades limitadas en estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion academica en alineacion RLHF: el modelo permite reproducir y comparar el efecto de SamPO iterativo frente a otros metodos de preferencia sobre una base Pythia conocida, con la ventaja de que las cuantizaciones GGUF facilitan ejecutar evaluaciones en una sola GPU de consumo.
- Evaluacion de cuantizaciones GGUF: al ofrecer 12 niveles de cuantizacion (de Q2_K a f16), es util para medir la degradacion de calidad (perplejidad, win rate) segun el nivel de cuantizacion en un modelo de 2,8B.
- Prototipado de chatbots en ingles en local: con Q4_K_M (1,9 GB) se puede desplegar un asistente conversacional basico en un portatil con GPU de 4-6 GB mediante llama.cpp u Ollama, adecuado para demos y pruebas internas.
- Investigacion sobre sesgos y seguridad en modelos alineados: al estar entrenado con hh-rlhf, sirve como caso de estudio para analizar como el RLHF con datos de helpfulness/harmlessness modifica el comportamiento de un modelo base pequeno.
- Benchmarking de infraestructura de inferencia: su tamano reducido permite medir throughput y latencia de llama.cpp, vLLM u otros motores en distintos hardware sin requerir clusters.
- Educacion y docencia: modelo asequible para ensenar conceptos de cuantizacion, RLHF y despliegue local de LLM en cursos de IA, dado su bajo coste de computo y su licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,3 GB con Q2_K; 1,7-1,9 GB con Q4_K_S/Q4_K_M; 2,4 GB con Q6_K; 3,1 GB con Q8_0; 5,7 GB con f16 (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4/Q5; A100 y H100 son innecesarias para este tamano, aunque validas para evaluacion por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Pythia-2.8B-HH-RLHF-Iterative-SamPO-GGUF (este) | 2,78B | no disponible | Apache 2.0 | GGUF | RLHF iterativo con hh-rlhf, solo ingles |
| Pythia-2.8B base (EleutherAI) | 2,78B | 2048 (por defecto en la familia Pythia) | Apache 2.0 | safetensors, GGUF | Sin ajuste de instrucciones; base de comparacion |
| Pythia-2.8B-HH-RLHF (jiazhengli, sin SamPO iterativo) | 2,78B | no disponible | Apache 2.0 | safetensors | Variante RLHF no iterativa del mismo autor |
| StableLM-2-1.6B / Zephyr-3B | 1,6B / 3B | 4096 / 4096 | Apache 2.0 / MIT | safetensors, GGUF | Alternativas pequenas alineadas con contexto mayor |

La comparativa se limita a modelos de la misma familia o tamano, ya que no se dispone de datos de rendimiento del modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: 140 descargas y 0 likes indican una adopcion muy baja; no hay evidencia publica de calidad en produccion.
- Solo ingles: el modelo no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinacion: como todo modelo de 2,8B, la precision factual es limitada y puede inventar datos; no apto para tareas criticas sin verificacion.
- Sesgos conocidos: hereda los sesgos de Pythia-2.8B y del dataset hh-rlhf, sin documentacion especifica de mitigacion en esta publicacion.
- Longitud de contexto no documentada: no se especifica en la informacion disponible, lo que dificulta planificar usos con prompts largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset hh-rlhf tienen sus propias condiciones que conviene revisar antes de desplegar.
- Caveat de cuantizacion: las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior.
- Sin soporte de tool calling ni agentes: no es adecuado para pipelines que requieran function calling estructurado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Pythia-2.8B-HH-RLHF-Iterative-SamPO-GGUF
- Modelo base: https://huggingface.co/jiazhengli/Pythia-2.8B-HH-RLHF-Iterative-SamPO
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Pythia-2.8B-HH-RLHF-Iterative-SamPO-i1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Pythia-2.8B-HH-RLHF-Iterative-SamPO-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
