# mradermacher/HuatuoGPT-Vision-2-8B-GGUF

## Resumen
HuatuoGPT-Vision-2-8B es un modelo multimodal de lenguaje y vision especializado en el dominio medico, desarrollado originalmente por FreedomIntelligence. Esta ficha concreta corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo combina un backbone de lenguaje de aproximadamente 8.190 millones de parametros con un proyector visual (mmproj) que le permite procesar imagenes junto a texto.

El modelo aborda la necesidad de asistentes clinicos capaces de razonar sobre imagenes medicas (radiografias, informes escaneados, fotografias de lesiones) y texto clinico en un mismo flujo conversacional. Su relevancia practica radica en que, al estar disponible en cuantizaciones que van desde Q2_K (3,4 GB) hasta f16 (16,5 GB), puede desplegarse en estaciones de trabajo con GPU consumer, algo poco habitual en modelos medicos multimodales.

La licencia Apache 2.0 facilita su integracion en productos comerciales, si bien el uso clinico real exige validacion adicional y supervision profesional. La informacion publica disponible no detalla la longitud de contexto ni la composicion exacta del dataset de entrenamiento, por lo que varios parametros tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + proyector visual mmproj); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 (aprox. 8,19 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0; variantes i1 (imatrix) en repo separado |
| Idiomas soportados | en (ingles; el resto no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base es un vision-language model de tipo transformer que acopla un encoder visual con un modelo de lenguaje mediante un proyector multimodal (mmproj), siguiendo el patron habitual en la familia LLaVA y derivados. La informacion disponible no especifica el encoder visual concreto, el numero de tokens de entrenamiento, la composicion del dataset clinico ni si se aplicaron fases de RLHF o DPO. El tag "medical" y el nombre HuatuoGPT-Vision sugieren un ajuste sobre corpus medicos y pares imagen-texto de dominio sanitario, pero no se dispone de detalles verificables.

La publicacion de mradermacher es una cuantizacion estatica del modelo original: no reentrena ni modifica los pesos, solo los convierte a GGUF con distintos niveles de precision. Se ofrecen cuantizaciones K-quant e IQ, ademas de un fichero mmproj separado necesario para el procesamiento de imagenes. Existe tambien un repositorio i1 con cuantizaciones ponderadas mediante imatrix, que suelen ofrecer mejor relacion calidad-tamano en niveles bajos.

## Capacidades
- Generacion de texto conversacional en ingles con enfasis en dominio medico.
- Comprension de imagenes: el modelo acepta entradas visuales junto a texto mediante el proyector mmproj.
- Razonamiento sobre imagenes clinicas y documentos escaneados (radiografias, informes, fotografias de lesiones), segun el enfasis del modelo base.
- Respuesta a preguntas medicas multi-turno en formato chat.
- Capacidad multimodal combinada texto-imagen en una misma conversacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; el resto no disponible.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso
- Triaje asistido por imagen: el usuario envia una fotografia de una lesion cutanea o un informe escaneado y el modelo genera una descripcion estructurada y preguntas de seguimiento; adecuado por su naturaleza vision-language y su ajuste medico.
- Analisis de informes radiologicos: el modelo puede resumir y explicar el contenido de una radiografia o un informe en texto plano para personal no especialista, siempre con supervision clinica.
- Educacion medica: generacion de explicaciones a partir de atlas anatomicos o figuras, util para estudiantes que necesitan aclaraciones sobre imagenes de referencia.
- Documentacion clinica: extraccion y reescritura de hallazgos a partir de capturas de pantalla de historiales o formularios, aprovechando la entrada multimodal.
- Asistente de consulta en ingles para profesionales: respuestas rapidas a preguntas de farmacologia o diagnostico diferencial a partir de texto e imagenes, desplegado en local para preservar la confidencialidad de datos de pacientes.
- Prototipado en investigación: al caber en GPU consumer en cuantizaciones Q4, permite experimentar con pipelines medico-multimodales sin infraestructura dedicada.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local via llama.cpp, los datos de pacientes no salen del perimetro de la organizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~3,4 GB; Q3_K_M ~4,2 GB; Q4_K_M ~5,1 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB. Anadir ~0,9 GB (mmproj Q8_0) o ~1,3 GB (mmproj f16) para entrada visual, mas el espacio de contexto KV.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4/Q5 con vision; RTX 4090 24 GB para Q8_0 o f16; A100/H100 para despliegues concurrentes.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M y Q5_K_M con 8-12 GB de VRAM; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF y el mmproj), y servidores compatibles con la API de OpenAI mediante llama-server; el modelo base admite transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| HuatuoGPT-Vision-2-8B (esta ficha, GGUF) | ~8,19 B | no disponible | si | apache-2.0 | GGUF |
| LLaVA-1.5-7B | ~7 B | no disponible | si | apache-2.0 | safetensors, GGUF |
| Qwen2-VL-7B-Instruct | ~8,3 B | no disponible | si | apache-2.0 | safetensors, GGUF |
| Med-Flamingo | no disponible | no disponible | si | no disponible | safetensors |

Los datos de las alternativas se ofrecen a modo orientativo de categoria; no se dispone de comparaciones de rendimiento verificadas en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo especializado en dominio medico: puede generar recomendaciones clinicamente incorrectas o desactualizadas; no sustituye el juicio de un profesional sanitario.
- Riesgo de alucinacion en descripciones de imagenes y en referencias bibliograficas o farmacologicas.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no documentada: planificar conversaciones cortas y validar el comportamiento con documentos largos.
- La cuantizacion degrada la calidad, especialmente en Q2_K y Q3; para uso medico real se recomienda Q5_K_M o superior.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad regulatoria (por ejemplo, marcado CE como producto sanitario) recae en el integrador.
- Esta ficha cubre la cuantizacion de mradermacher, no el modelo original; para reproducibilidad conviene contrastar con FreedomIntelligence/HuatuoGPT-Vision-2-8B.
- No se han verificado sesgos demograficos ni de representacion en los datos de entrenamiento.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/HuatuoGPT-Vision-2-8B-GGUF
- Modelo base: https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-8B
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/HuatuoGPT-Vision-2-8B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#HuatuoGPT-Vision-2-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
