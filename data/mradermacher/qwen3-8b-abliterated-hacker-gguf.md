# mradermacher/Qwen3-8B-abliterated-hacker-GGUF

## Resumen

Qwen3-8B-abliterated-hacker-GGUF es una cuantizacion en formato GGUF del modelo Upendra1122/Qwen3-8B-abliterated-hacker, un derivado de Qwen3-8B sometido a un proceso de "abliteration" (ablacion de la direccion de rechazo en el espacio de activaciones) y ajustado con datos orientados a seguridad ofensiva, pentesting y red team. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de versiones GGUF de modelos abiertos, y esta pensado para su uso con llama.cpp y ecosistemas compatibles.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parametros totales y una ventana de contexto que, segun la familia Qwen3, alcanza los 32.768 tokens nativos (ampliable a 131.072 mediante YaRN, aunque la model card de esta ficha no lo documenta explicitamente). La relevancia de esta publicacion radica en ofrecer una variante sin los filtros de rechazo habituales, empaquetada en cuantizaciones de 3,4 GB a 16,5 GB, lo que permite ejecutarla en hardware de consumo.

La licencia es mixta: la base es Apache 2.0, pero los datos de entrenamiento empleados para el ajuste incorporan una clausula CC BY-NC, lo que restringe el uso comercial. El modelo solo declara soporte para ingles y esta orientado a tareas de ciberseguridad ofensiva, no a proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-8B: 32.768 tokens nativos) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0-base-with-cc-by-nc-training-data |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de la familia Qwen3 desarrollada por Alibaba. Sobre esa base, Upendra1122 aplico abliteration, una tecnica que identifica la direccion de activacion asociada al rechazo de peticiones y la proyecta fuera de los pesos, eliminando el comportamiento de negativa sin reentrenar desde cero. Posteriormente se realizo un ajuste fino con datos orientados a seguridad ofensiva, pentesting y red team, segun los tags de la model card.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste posterior. La cuantizacion de mradermacher es estatica (no hay versiones imatrix/weighted disponibles en el momento de la publicacion), generada con el pipeline habitual de llama.cpp a partir de los pesos en formato Hugging Face del modelo base. El repo ocupa 73,4 GB e incluye todas las variantes de cuantizacion listadas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones sin los filtros de rechazo del modelo original (comportamiento "uncensored").
- Soporte declarado de tool calling / function calling (tag `tool-calling`).
- Capacidades orientadas a seguridad ofensiva: pentesting, red team, analisis de vulnerabilidades (tags `offensive-security`, `penetration-testing`, `red-team`).
- Ejecucion local mediante llama.cpp y compatibles (Ollama, LM Studio, koboldcpp).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Ejercicios de red team controlados: el modelo puede generar hipotesis de ataque, payloads de prueba y analisis de superficies de exposicion en entornos de laboratorio con autorizacion explicita, gracias a la ausencia de filtros de rechazo.
- Formacion en ciberseguridad: simulacion de escenarios de pentesting y explicacion de tecnicas ofensivas en entornos academicos o de capacitacion interna.
- Analisis de configuraciones y codigo con enfoque de seguridad: revision de scripts y ficheros de configuracion para detectar malas practicas explotables, aprovechando el ajuste en dominio de seguridad.
- Automatizacion de tareas de reconocimiento: integracion via tool calling en pipelines que consulten APIs de escaneo o repositorios de inteligencia de amenazas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,1 GB) permiten ejecutar el modelo en GPUs de 8 GB de VRAM, util para pruebas locales sin infraestructura cloud.
- Investigacion sobre alineacion y seguridad: estudio del efecto de la abliteration en el comportamiento del modelo, comparando respuestas con el Qwen3-8B original.
- Generacion de documentacion tecnica de seguridad: redaccion de informes de hallazgos y recomendaciones de mitigacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K (3,4 GB): ~4-5 GB de VRAM.
  - Q4_K_M (5,1 GB): ~6-7 GB de VRAM.
  - Q5_K_M (6,0 GB): ~7-8 GB de VRAM.
  - Q6_K (6,8 GB): ~8-9 GB de VRAM.
  - Q8_0 (8,8 GB): ~10-11 GB de VRAM.
  - f16 (16,5 GB): ~17-18 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con Q4_K_M o Q5_K_M; incluso GPUs de 8 GB pueden ejecutar Q4_K_S con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (requeririan los safetensors del modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-abliterated-hacker-GGUF (este) | 8,19 B | no disponible (heredado de Qwen3-8B) | Apache 2.0 + CC BY-NC en datos | GGUF | Ajuste ofensivo, solo ingles |
| Qwen3-8B (original) | 8,19 B | 32.768 tokens nativos | Apache 2.0 | safetensors, GGUF | Con filtros de rechazo, multilingue |
| Qwen3-8B-abliterated (otras variantes) | 8,19 B | 32.768 tokens nativos | Apache 2.0 | safetensors, GGUF | Sin ajuste especifico de seguridad ofensiva |
| Llama-3.1-8B-Instruct | 8,03 B | 131.072 tokens | Llama 3.1 Community License | safetensors, GGUF | Multilingue, con filtros |

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina los mecanismos de rechazo, lo que implica riesgo elevado de generar contenido danino, ilegal o eticamente problematico. No debe desplegarse en produccion orientada al publico sin capas adicionales de moderacion.
- Sesgos conocidos: hereda los sesgos de los datos de entrenamiento de Qwen3 y del ajuste especifico; no se documenta ninguna evaluacion de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un ajuste fino sobre un modelo de 8 B, el riesgo de alucinacion es comparable al de la familia base.
- Limitacion idiomatica: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la base es Apache 2.0, pero los datos de entrenamiento del ajuste incluyen una clausula CC BY-NC, lo que prohibe el uso comercial del modelo derivado. Verificar la licencia antes de cualquier despliegue productivo.
- Contexto: la model card no documenta la longitud de contexto efectiva del ajuste; asumir la de Qwen3-8B puede no ser valido si el ajuste fino altero la configuracion.
- Sin benchmarks: no hay evidencia publicada de que el ajuste ofensivo no degrade capacidades generales (razonamiento, codigo, matematicas).
- Uso legal: las capacidades ofensivas deben emplearse unicamente en entornos autorizados; el autor no asume responsabilidad por uso indebido.
- Repo de 73,4 GB: descargar solo la cuantizacion necesaria para evitar consumo innecesario de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3-8B-abliterated-hacker-GGUF
- Modelo base: https://huggingface.co/Upendra1122/Qwen3-8B-abliterated-hacker
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3-8B-abliterated-hacker-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
