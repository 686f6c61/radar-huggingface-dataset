# asahi-jp/MiniCPM5-15B-A2.5B-int4-ov

## Resumen

MiniCPM5-15B-A2.5B-int4-ov es una version cuantizada a INT4 en formato OpenVINO IR del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts (MoE) con 15 mil millones de parametros totales y 2.500 millones de parametros activos por token. La conversion la ha realizado el usuario asahi-jp mediante Optimum-Intel y NNCF, con el objetivo de facilitar el despliegue en hardware Intel (CPU, iGPU y NPU) sin necesidad de GPU dedicada.

El modelo base lo desarrolla OpenBMB, el mismo equipo responsable de las generaciones anteriores de MiniCPM. La variante MoE busca un equilibrio entre capacidad y coste de inferencia: al activar solo una fraccion de los expertos por token, el coste computacional se acerca al de un modelo de 2.500 millones de parametros, mientras que la calidad se aproxima a la de un modelo denso de mayor tamano.

Este repositorio concreto es relevante para quienes necesitan ejecutar un modelo de 15B en entornos con memoria limitada o sobre aceleradores Intel. El peso total del repositorio es de 8,36 GB, lo que permite su carga en equipos con 12-16 GB de RAM o VRAM. La licencia Apache-2.0 del modelo base se mantiene en esta version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia MiniCPM5 |
| Parametros totales | 15B |
| Parametros activos | 2.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrica, weight-only, group size 64 (INT4_ASYM); pesos en OpenVINO IR |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE (sparse mixture of experts): de los 15B parametros totales, solo 2.5B se activan por token, lo que reduce el coste de computo y memoria de activaciones respecto a un modelo denso del mismo tamano. La arquitectura exacta (numero de capas, dimension del modelo, numero de expertos por capa y top-k de enrutamiento) no se detalla en la informacion disponible.

Sobre el entrenamiento del modelo base no hay datos en la informacion proporcionada: no se especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o similar. La unica innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: se aplica cuantizacion INT4 weight-only con granularidad de grupo 64 y asimetria, realizada con NNCF sobre Optimum-Intel, que preserva las activaciones en mayor precision y reduce el peso del modelo a 8,36 GB. El autor declara compatibilidad probada con transformers 5.25.1, optimum-intel 2.3.0, OpenVINO 2026.4.1 y NNCF 3.4.0.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat aplicable mediante el tokenizer.
- Razonamiento y respuesta a instrucciones, segun el comportamiento esperado del modelo base MiniCPM5.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible, aunque es habitual en la familia MiniCPM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en servidores sin GPU: gracias al formato OpenVINO IR y la cuantizacion INT4, el modelo puede ejecutarse en CPU Intel Xeon con 16 GB de RAM, cubriendo tareas de generacion de texto en produccion donde no hay acelerador dedicado.
- Inferencia en equipos de sobremesa y portatiles con iGPU Intel: el peso de 8,36 GB encaja en iGPU con memoria compartida, permitiendo asistentes locales de texto sin conexion a la nube.
- Prototipado rapido de aplicaciones de chat: la integracion con transformers y Optimum-Intel permite cargar el modelo con `OVModelForCausalLM.from_pretrained` en pocas lineas, ideal para validar ideas antes de invertir en infraestructura GPU.
- Procesamiento por lotes de documentos en entornos edge: al activar solo 2.5B parametros por token, el coste por inferencia es bajo, lo que lo hace apto para resumir o clasificar grandes volumenes de texto en servidores modestos.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia para medir la perdida de calidad de INT4 group-64 frente al modelo base en FP16/BF16, util en estudios de compresion de modelos.
- Integracion en aplicaciones de escritorio con OpenVINO Runtime: el IR puede embeberse en aplicaciones nativas que usan la API de OpenVINO sin depender de Python, por ejemplo herramientas ofimaticas con asistencia de texto.
- Pruebas de concepto de modelos MoE en hardware Intel: permite validar el comportamiento de un MoE de 15B en NPU o iGPU antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo base en FP16.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 8,4 GB solo para pesos en INT4; con overhead de runtime y cache KV se recomienda un minimo de 12 GB y 16 GB para contexto amplio.
- GPU recomendadas: el formato OpenVINO esta optimizado para hardware Intel (iGPU Arc, GPU Flex/Max, NPU de Core Ultra); puede ejecutarse tambien en CPU Xeon o Core. No es el formato nativo para A100/H100, aunque OpenVINO soporta GPU discretas Intel.
- Cabe en GPU consumer: si, en iGPU Intel con memoria compartida suficiente; en GPU NVIDIA consumer requeriria conversion a otro formato (GGUF o safetensors) porque este repositorio no incluye pesos en esos formatos.
- Opciones de despliegue: OpenVINO Runtime mediante Optimum-Intel (`OVModelForCausalLM`); no se proporcionan pesos GGUF para llama.cpp/Ollama ni safetensors para vLLM/TGI en este repositorio.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-int4-ov (este) | 15B | 2.5B | no disponible | OpenVINO IR INT4 | Apache-2.0 |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2.5B | no disponible | safetensors (presumiblemente) | Apache-2.0 |
| Modelos MoE de tamano similar (p. ej. Qwen MoE, Mixtral) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; no se aportan datos de rendimiento del modelo base ni de competidores que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La cuantizacion INT4 weight-only puede degradar la calidad respecto al modelo base en tareas sensibles a precision numerica (matematicas, codigo, razonamiento largo); no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos del modelo base en la informacion disponible.
- Sesgos conocidos: no documentados en el repositorio; se heredan los del modelo base, no descritos.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue equilibrado sin evaluacion previa.
- Longitud de contexto no especificada: no se debe asumir una ventana concreta sin consultar la model card del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B, que puede incluir terminos adicionales de uso aceptable.
- El formato OpenVINO IR limita la portabilidad: no es directamente compatible con vLLM, TGI, llama.cpp u Ollama; requiere OpenVINO Runtime o conversion adicional.
- Repositorio con muy pocas descargas y sin likes: no hay validacion comunitaria amplia; el soporte y mantenimiento futuro no estan garantizados.
- El autor no publica requisitos de hardware detallados ni mediciones de latencia, pese a incluir una seccion "Hardware requirements" vacia en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asahi-jp/MiniCPM5-15B-A2.5B-int4-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Optimum-Intel: https://github.com/huggingface/optimum-intel
- OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF: https://github.com/openvinotoolkit/nncf
