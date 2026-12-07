# nace-ai/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por Nace.AI especificamente para su ejecucion en Apple silicon mediante la libreria MLX. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones de parametros activos por token, disenado para tareas multimodales de imagen y texto. Esta version cuantizada reduce el peso del modelo a 35,35 GB distribuidos en 56 archivos, lo que lo hace viable en equipos Mac con memoria unificada de gama alta.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de gran tamano en hardware de consumo Apple, sin depender de GPUs dedicadas ni de servicios en la nube. La cuantizacion combina 4 bits para los expertos enrutados y 8 bits para el resto de capas lineales, con la torre de vision en bf16, buscando un equilibrio entre fidelidad respecto al modelo original y huella de memoria.

El modelo conserva la licencia Apache 2.0 del original y se distribuye a traves del ecosistema MLX con el runtime Kapitsa de Nace.AI, que expone una API compatible con OpenAI. Esto facilita su integracion en aplicaciones existentes sin cambios mayores en el codigo cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal, segun modelo base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (pesos reales en safetensors); 35B nominales segun nomenclatura del modelo base |
| Parametros activos | Aproximadamente 3B por token (segun sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit group 64 (expertos enrutados y capa MTP), 8-bit group 64 (resto de capas lineales), 4-bit group 32 (tabla PLE n-gram), bf16 (vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 56 archivos, 35,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos, en la que solo una fraccion de los parametros totales se activa por token (aproximadamente 3B de los 35B nominales). Esta version cuantizada mantiene la estructura del modelo original e incorpora una capa MTP (multi-token prediction) cuyos expertos enrutados tambien se cuantizan a 4 bits. La torre de vision se conserva en bf16 para preservar la calidad en tareas imagen-texto.

La cuantizacion se realizo a partir del checkpoint `Qwen/Qwen4-35B-A3B` en la revision `c06f0c19`. Los expertos enrutados usan cuantizacion de 4 bits con grupo de 64, mientras que el resto de capas lineales emplea 8 bits con grupo de 64, y la tabla PLE n-gram se cuantiza a 4 bits con grupo de 32. El resultado es un tronco de 4,82 bits por peso de media. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento y respuesta a instrucciones mediante la plantilla de chat de Qwen.
- Procesamiento de imagenes gracias a la torre de vision conservada en bf16.
- Soporte de tool calling a traves de la plantilla de chat de Qwen, con ordenacion de resultados de herramientas adaptada.
- Compatibilidad con aplicaciones que consumen una API compatible con OpenAI mediante el runtime Kapitsa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales como thinking mode, audio u otras modalidades mas alla de imagen-texto.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en un equipo Apple silicon con suficiente memoria unificada, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Analisis de documentos con imagenes: al aceptar entrada imagen-texto, puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Prototipado de agentes con tool calling: la plantilla de chat soporta resultados de herramientas, lo que permite construir agentes que invoquen funciones externas desde una app compatible con OpenAI.
- Desarrollo y pruebas de aplicaciones LLM: el endpoint compatible con OpenAI en `http://127.0.0.1:8000/v1` permite apuntar clientes existentes al modelo local para pruebas de integracion sin coste de API.
- Investigacion en cuantizacion: los datos de divergencia KL y acuerdo top-1 publicados por el autor permiten estudiar el impacto de esquemas de cuantizacion mixtos (4/8 bits) sobre un MoE multimodal.
- Despliegue en estaciones de trabajo Apple para tareas de asistencia tecnica interna, aprovechando la memoria unificada para cargar los 35,3 GB de pesos sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas sobre 32.704 tokens reservados:

| Metrica | Resultado |
|---|---|
| Divergencia KL | 0,0910 [0,0667; 0,1213] |
| Acuerdo top-1 | 91,2% |
| Comparacion con build group-128 | KL 0,1063; reduccion de 0,015 [0,009; 0,025] en comparacion pareada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: al menos 36-40 GB para cargar los 35,3 GB de pesos mas overhead de runtime; se recomienda 64 GB o mas para contexto largo y uso comodo.
- Hardware objetivo: Apple silicon (M-series) con memoria unificada suficiente; el formato MLX no esta pensado para GPUs NVIDIA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que los pesos estan en formato MLX; requeriria conversion a otro runtime.
- Cabe en consumer hardware Apple de gama alta (por ejemplo, Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada).
- Despliegue: runtime Kapitsa de Nace.AI (`kapitsa serve`), que expone API compatible con OpenAI; no se documentan opciones vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (este) | 56,8B reales / ~35B nominales, ~3B activos | no disponible | MLX safetensors 4/8-bit | Apache 2.0 | Hugging Face, runtime Kapitsa |
| Qwen/Qwen4-35B-A3B (base) | ~35B nominales, ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Build group-128 del mismo autor | mismos parametros | no disponible | MLX 4-bit group 128 | Apache 2.0 | referenciado en model card (KL 0,1063) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: divergencia KL de 0,0910 y acuerdo top-1 del 91,2% frente al modelo BF16, lo que implica que aproximadamente 1 de cada 11 predicciones top-1 difiere del original.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime Kapitsa.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a equipos Apple silicon; no es portable directamente a GPUs NVIDIA sin conversion.
- Revision de pesos: el autor indica que la build anterior (revision a285cc6) ya no se publica; es necesario eliminar copias antiguas con `kapitsa rm` antes de servir la version actual.
- Requisito de memoria elevado: 35,3 GB de pesos exigen equipos con memoria unificada alta, lo que excluye la mayoria de portatiles de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.nace.ai/
- Runtime Kapitsa (instalacion via Homebrew tap): `brew install nace-ai/tap/kapitsa`
- Endpoint local tras `kapitsa serve`: http://127.0.0.1:8000 y http://127.0.0.1:8000/v1
