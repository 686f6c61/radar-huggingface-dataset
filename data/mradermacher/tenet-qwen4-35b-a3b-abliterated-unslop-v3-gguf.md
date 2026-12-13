# mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, con 35B parámetros nominales y aproximadamente 3B parámetros activos por token (de ahí el sufijo A3B). El modelo base original fue desarrollado por mr-andrey-isachenko, mientras que esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, un conocido cuantizador de la comunidad que distribuye versiones estáticas de modelos para su uso en llama.cpp y entornos de inferencia local. El nombre del modelo revela parte de su historia: ha pasado por procesos de "abliteration" (eliminación de mecanismos de rechazo) y "unslop" (limpieza de respuestas redundantes o excesivamente alineadas), además de un ajuste fino orientado a uso agéntico, tool-use y codificación mediante GRPO.

El modelo está pensado para cargas de trabajo agénticas: soporte de tool calling, razonamiento multi-paso, codificación y uso conversacional. Incorpora innovaciones como Multi-Token Prediction (MTP) y decodificación especulativa, que aceleran la generación en entornos de inferencia compatibles. La versión GGUF incluye además un suplemento multimodal (mmproj) que habilita capacidades de visión en llama.cpp.

Esta ficha se centra en la versión GGUF publicada por mradermacher, que ofrece un abanico de cuantizaciones estáticas desde Q2_K hasta Q8_0, con tamaños que van de 25,7 GB a 60,4 GB. La licencia es Apache 2.0 y los idiomas declarados son inglés, chino y ruso. Es relevante ahora porque permite ejecutar un modelo MoE de 35B con solo ~3B parámetros activos en hardware de gama alta de consumo, manteniendo capacidades agénticas y multimodales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; derivada de Qwen4 |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-Q8_0 y mmproj-f16 (multimodal) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), con 56.376.690.560 parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El modelo base fue sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) y "unslop" (reducción de respuestas verbosas o excesivamente alineadas). El ajuste fino se realizó mediante GRPO (Group Relative Policy Optimization), una técnica de RL que optimiza directamente recompensas sobre grupos de respuestas, orientada a mejorar comportamiento agéntico, tool-use y codificación.

Los datasets declarados en la model card incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento centrado en contraste de anclas, evaluación de estilo "arena" y resolución de incidentes SQL mediante RLVR (Reinforcement Learning with Verifiable Rewards). El modelo incorpora Multi-Token Prediction (MTP) y soporte de decodificación especulativa, que permiten acelerar la generación prediciendo varios tokens por paso. No se dispone de datos sobre el número total de tokens de entrenamiento ni la composición exacta del corpus.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multi-paso y comportamiento agéntico.
- Tool calling / function calling.
- Codificación y generación de código.
- Capacidades multimodales (visión) mediante el suplemento mmproj incluido en el repo GGUF.
- Soporte de decodificación especulativa y Multi-Token Prediction (MTP) para acelerar inferencia.
- Capacidades multilingües en inglés, chino y ruso.
- Modelo "abliterated": menor tendencia a rechazar peticiones, lo que puede ser útil o problemático según el caso.
- Compatible con endpoints (tag endpoints_compatible) y con vLLM en el modelo base.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, incidencias) y mantener contexto conversacional, aprovechando su naturaleza MoE para reducir coste por token.
- Agentes autónomos de resolución de incidencias: el entrenamiento declarado con Tenet-Incident-SQL-RLVR sugiere capacidad para diagnosticar y resolver incidentes mediante consultas SQL y acciones correctivas, integrándose en pipelines de operaciones.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, con cuantizaciones Q4_K_M que caben en GPUs de consumo.
- Asistentes de desarrollo local: al ser GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo, ofreciendo un asistente de código privado sin dependencia de la nube.
- Procesamiento multimodal de documentos: con el suplemento mmproj puede analizar capturas, diagramas o imágenes junto a texto, útil para extracción de información de documentos técnicos.
- Evaluación de estilo y contraste: los datasets de entrenamiento (Unslop-Arena-Bench, Contrast-TriAnchor) apuntan a un uso en tareas de reescritura, contraste de respuestas y eliminación de verbosidad en sistemas de generación.
- Investigación sobre alineación y abliteration: útil para estudiar el efecto de la eliminación de mecanismos de rechazo en el comportamiento del modelo, comparándolo con el base sin abliterar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~25,7 GB, Q4_K_M ~36,7 GB, Q6_K ~51,8 GB, Q8_0 ~60,4 GB (más overhead de contexto y KV cache).
- GPU recomendadas: A100 80GB o H100 para Q6_K/Q8_0 con contexto amplio; RTX 4090 (24 GB) no cabe en cuantizaciones altas, pero puede alojar Q2_K/Q3_K_S con contexto reducido o mediante offloading parcial a CPU.
- Cabe en GPU de consumo: parcialmente; Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) requieren más de 24 GB, por lo que necesitan dos GPUs o offloading. Q2_K y Q3_K_S son las opciones más viables en una sola GPU de 24 GB con contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, y vLLM para el modelo base en safetensors; el repo incluye suplementos mmproj para visión en llama.cpp.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, se espera un throughput notablemente superior al de un denso de 56B, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 (este) | 56,4B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen4-35B-A3B (base de referencia) | ~35B nominales | ~3B | no disponible | no disponible | safetensors |
| Modelos MoE densos de ~30-40B (referencia genérica) | ~30-40B | densos | variable | variable | variable |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminación de mecanismos de rechazo puede aumentar la probabilidad de generar contenido inapropiado o dañino; requiere filtrado adicional en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a inglés, chino y ruso; el castellano no está declarado, por lo que el rendimiento en español puede degradarse.
- Longitud de contexto no disponible; no se puede garantizar el manejo de contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets subyacentes pueden tener condiciones adicionales no detalladas.
- El proceso "unslop" puede haber alterado el estilo de respuesta; conviene validar la calidad en el dominio concreto de uso.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad; para producción se recomienda Q4_K_M o superior.
- No hay datos de benchmarks ni de latencia/throughput publicados, lo que dificulta la planificación de capacidad.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
