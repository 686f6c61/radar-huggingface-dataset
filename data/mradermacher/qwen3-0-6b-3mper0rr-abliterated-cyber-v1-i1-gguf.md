# mradermacher/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-i1-GGUF

## Resumen

Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-i1-GGUF es una cuantizacion GGUF, generada con imatrix, del modelo 3MPER0RR/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1, a su vez un fine-tuning del modelo base Qwen3-0.6B de Alibaba. El modelo resultante conserva la arquitectura transformer densa del Qwen3 original (596.049.920 parametros, es decir, aproximadamente 0,6 mil millones) y ha sido ajustado sobre el dataset WNT3D/Ultimate-Offensive-Red-Team, orientado a tareas de red teaming y seguridad ofensiva. La variante "abliterated" indica que se han eliminado o atenuado los mecanismos de rechazo del modelo original.

El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, que ofrece aqui una bateria completa de cuantizaciones estaticas e imatrix (desde IQ1_S hasta Q6_K) para facilitar la inferencia en CPU y GPU de gama baja. El modelo esta etiquetado con tool-call, agentic y json, lo que sugiere que el fine-tuning mantiene o refuerza las capacidades de llamada a herramientas y de generacion de JSON estructurado heredadas de Qwen3.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo de 0,6 B en hardware muy modesto (menos de 1 GB de VRAM en cuantizaciones de 4 bits); por otro, su naturaleza "abliterated" y su entrenamiento en seguridad ofensiva lo convierten en una herramienta especializada para investigacion en ciberseguridad, no para uso generalista. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q3_K_L, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (lista parcial segun la model card) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 0,6 mil millones de parametros, heredero directo de la arquitectura Qwen3-0.6B. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas ni atencion (GQA, etc.) en la informacion proporcionada; lo unico confirmado es el recuento de parametros (596.049.920) y que el pipeline es conversacional.

El entrenamiento del modelo base 3MPER0RR/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1 se realizo sobre el dataset WNT3D/Ultimate-Offensive-Red-Team, un conjunto orientado a seguridad ofensiva. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; tampoco se documenta el proceso de "abliteration" mas alla de su nombre. La cuantizacion realizada por mradermacher emplea un fichero imatrix (0,1 GB) para guiar la asignacion de bits y minimizar la perdida de calidad en las cuantizaciones de baja precision, y se ofrece tambien una version estatica en el repo hermano Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Capacidades de tool calling / function calling, segun los tags del modelo (tool-call, agentic).
- Generacion de JSON estructurado, util para pipelines de agentes y APIs.
- Razonamiento multi-paso orientado a agentes, segun la etiqueta agentic.
- Fine-tuning especifico en seguridad ofensiva y red teaming (dataset Ultimate-Offensive-Red-Team).
- Variante "abliterated": se han eliminado o atenuado los rechazos del modelo original, lo que permite respuestas sobre temas que el Qwen3 base rechazaria.
- No se declaran capacidades de vision, audio ni thinking mode explicito en la informacion disponible.

## Casos de uso

- Investigacion en seguridad ofensiva: el modelo puede generar hipotesis de ataque, payloads de prueba y escenarios de red teaming controlados, gracias a su fine-tuning sobre Ultimate-Offensive-Red-Team; debe usarse exclusivamente en entornos autorizados.
- Pruebas de robustez y evaluacion de defensas: sirve como generador de entradas adversarias para validar clasificadores, WAF o filtros de contenido en pipelines de CI/CD de seguridad.
- Agentes ligeros con tool calling: su soporte de function calling y JSON permite integrarlo como planificador de bajo coste en agentes que invocan APIs, con un consumo de VRAM minimo.
- Automatizacion de tareas de extraccion estructurada: generar JSON a partir de texto libre en entornos con recursos limitados (Raspberry Pi, portatiles sin GPU), usando cuantizaciones IQ2/IQ3.
- Educacion y formacion en ciberseguridad: simular conversaciones de analisis de vulnerabilidades en laboratorios aislados y sin conexion, aprovechando que el modelo cabe en menos de 1 GB.
- Prototipado rapido de asistentes conversacionales en ingles: al ser un modelo de 0,6 B, permite iterar en local con llama.cpp u Ollama sin depender de APIs externas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece mas de 20 variantes imatrix, lo que lo hace util para medir el impacto de la cuantizacion en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (i1-IQ1_S) y 0,5 GB (i1-Q4_K_M) para los pesos; el contexto adicional consume memoria proporcional a la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer con 1 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060); tambien funciona en CPU pura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU y Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-i1-GGUF (este) | 596 M | no disponible | Apache 2.0 | GGUF | Fine-tuning ofensivo + abliterated |
| Qwen3-0.6B (base) | ~600 M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista con rechazos activos |
| Qwen3-0.6B-GGUF (mradermacher u otros) | ~600 M | no disponible | Apache 2.0 | GGUF | Cuantizaciones del base sin fine-tuning ofensivo |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- El modelo esta entrenado para seguridad ofensiva y ha sido "abliterated": puede generar contenido danino, ilegal o eticamente cuestionable. Su uso debe limitarse a investigacion autorizada y entornos controlados.
- Riesgo elevado de alucinacion: con solo 0,6 B de parametros, la fiabilidad factual es limitada, especialmente en tareas de razonamiento complejo.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible; no se debe asumir la ventana nativa de Qwen3 sin verificacion.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated y entrenado en contenido ofensivo puede conllevar riesgos legales y reputacionales; se recomienda revision juridica previa.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para produccion se recomienda IQ4_XS o Q4_K_M como minimo.
- No hay informacion sobre sesgos especificos del fine-tuning; el dataset de red teaming puede introducir sesgos hacia terminologia y escenarios de ataque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-i1-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3-0.6B-3MPER0RR-abliterated-Cyber-V1-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/WNT3D/Ultimate-Offensive-Red-Team
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
