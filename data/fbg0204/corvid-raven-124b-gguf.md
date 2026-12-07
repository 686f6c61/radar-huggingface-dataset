# fbg0204/Corvid-Raven-124B-gguf

## Resumen

Corvid-Raven-124B es una cuantizacion GGUF de un modelo de lenguaje disperso de tipo Mixture-of-Experts (MoE) derivado de `inclusionAI/Ling-3.0-flash`, publicada por el usuario fbg0204. Mantiene 124.414.211.552 parametros totales (unos 124B) pero activa aproximadamente 5,1B parametros por token, lo que permite ejecutar un modelo de escala grande en hardware de consumo. Su proposito es demostrar que un MoE de 124B puede ser practico en un escritorio con una unica GPU de 8 GB de VRAM, delegando los expertos enrutados a la CPU y manteniendo la cache KV en RAM del sistema.

La arquitectura subyacente es BailingMoE3, con 42 capas (dos densas iniciales), tamano oculto de 2.560, FFN de experto de 768 y 512 expertos enrutados mas un experto compartido por capa MoE. La ventana de contexto nativa es de 262.144 tokens y se distribuye como un unico fichero GGUF de 73,0 GB con cuantizacion mixta y un sesgo de router que concentra el enrutamiento en 192 expertos por capa.

El modelo es relevante ahora porque combina activacion dispersa, cuantizacion selectiva, ejecucion de expertos en CPU y aceleracion GPU parcial para ofrecer decodificacion de 13-17 tok/s en una RTX 3060 de 8 GB, con licencia MIT y soporte de llama.cpp mediante un fork especifico. Es una pieza practica para inferencia local de contexto largo, no un modelo de referencia para benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoE3 (transformer MoE disperso), derivada de inclusionAI/Ling-3.0-flash |
| Parametros totales | 124.414.211.552 (unos 124B) |
| Parametros activos | Aproximadamente 5,1B por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Esquema mixto: tronco denso (atencion y componentes compartidos) en Q4_K; proyecciones gate y up de expertos enrutados en IQ4_XS; proyecciones down de expertos enrutados en Q5_K |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico de 73,0 GB) |

## Arquitectura y entrenamiento

Raven emplea la arquitectura BailingMoE3 con 42 capas, incluidas dos capas densas iniciales, tamano oculto de 2.560 y FFN de experto de 768. Cada capa MoE contiene 512 expertos enrutados mas un experto compartido. Aunque el modelo totaliza 124B parametros, solo unos 5,1B se activan por token, lo que reduce el coste computacional por paso a pesar de la capacidad total. La ventana de contexto nativa es de 262.144 tokens y el metadato GGUF registra la ventana completa.

No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que la model card se centra en la cuantizacion y el despliegue local. La innovacion tecnica destacable es el diseno de cuantizacion mixta orientado al componente disperso: el tronco denso en Q4_K, las proyecciones gate y up de expertos en IQ4_XS y las proyecciones down en Q5_K, de modo que la mayor parte de la capacidad parametrica permanece disponible sin exigir que los 124B residan en VRAM.

Ademas, el router incorpora un sesgo de +0,15 sobre los 192 expertos mas usados de cada capa MoE (39 de 40 capas), clasificados por logits de router sin sesgo en una captura con mucho codigo. Esto concentra el enrutamiento en un conjunto de trabajo mas pequeno de expertos a cambio de un coste de perplejidad de aproximadamente el 1%. La configuracion recomendada activa seis expertos por token, aunque el GGUF distribuido usa ocho por defecto.

## Capacidades

- Generacion de texto conversacional en modo multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: la evaluacion local se realizo sobre una suite de 20 tareas de programacion en Python con tests ocultos.
- Soporte de tool calling mediante el formato de Ling con etiquetas `arg_key`/`arg_value` y marcadores de turno `role ASSISTANT`, previa aplicacion de un parche al parser de chat del fork de llama.cpp y ejecucion de `llama-server` con `--jinja`.
- Manejo de contexto largo: ventana nativa de 262.144 tokens, con pruebas de prefill a 16K y 40K tokens.
- Cache de prefijo persistente mediante guardado y restauracion de slots de `llama-server` (`--slot-save-path`, `POST /slots/0?action=save` y `?action=restore`), con salida identica bit a bit a la de una cache caliente.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local: el modelo puede generar y razonar sobre codigo Python en un equipo de escritorio con GPU de 8 GB, usando seis expertos activos para maximizar la calidad, como muestra la suite de 20 tareas con 19 exitos.
- Agentes de codigo con tool calling: integrado en `llama-server` con `--jinja` y el parche de parser, puede invocar funciones y encadenar pasos en pipelines de desarrollo, aunque requiere el fork de llama.cpp y la aplicacion del parche.
- Analisis de repositorios y documentos largos: con 262.144 tokens de contexto y cache de prefijo persistente, resulta adecuado para procesar prefijos de 16K-40K tokens repetidamente, restaurandolos en unos 2,8-2,9 segundos en lugar de reprocesarlos.
- Chat de atencion al cliente con contexto extenso: la ventana nativa permite mantener historiales largos y documentacion de referencia en la misma sesion, con decodificacion de 13-17 tok/s en hardware de consumo.
- Procesamiento por lotes de contexto largo en estaciones de trabajo: el prefill medido de 162,5 tok/s a 16K y 212,4 tok/s a 40K con KV en RAM permite tareas de resumen o extraccion sobre documentos extensos sin GPU de datacenter.
- Experimentacion e investigacion en MoE disperso: sirve para estudiar el efecto del numero de expertos activos en calidad y rendimiento, con datos de perplejidad comparables entre cinco, seis y ocho expertos.
- Despliegue local con requisitos de privacidad: al ejecutarse en un escritorio con licencia MIT, permite procesar datos sensibles sin enviarlos a servicios externos, siempre que se acepten las limitaciones de rendimiento descritas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones locales que no deben interpretarse como puntuaciones de benchmark estandarizadas:

| Prueba | Resultado |
|---|---|
| Suite local de 20 tareas Python con tests ocultos, 6 expertos activos | 19/20 completadas (el fallo alcanzo el limite de tokens de salida mientras razonaba) |
| Suite local de 20 tareas Python con tests ocultos, 8 expertos activos | 16/20 |
| Tarea de busqueda binaria, 6 expertos activos | 4/4 |
| Tarea de busqueda binaria, 8 expertos activos | 0/14 |
| Perplejidad (cuatro fragmentos de 512 tokens), 6 expertos | 10,26 |
| Perplejidad, 8 expertos | 10,08 |
| Perplejidad, 5 expertos | 10,35 |
| Perplejidad con implementacion BailingMoE3 de llama.cpp upstream | 16,4 |
| Prefill 4K, KV en RAM | 137-140 tok/s |
| Prefill 4K, KV en GPU | 178,8 tok/s |
| Decodificacion, KV en RAM | 13,0-13,4 tok/s |
| Decodificacion, KV en GPU | 17,4 tok/s |
| Prefill 16K, KV en RAM | 162,5 tok/s |
| Prefill 40K, KV en RAM | 212,4 tok/s |
| Restauracion de prefijo de 16K | Aproximadamente 2,8 s (frente a unos 90 s de procesamiento inicial) |
| Restauracion de prefijo de 40K | Aproximadamente 2,9 s (frente a unos 189 s de procesamiento inicial) |

## Requisitos de hardware

- VRAM estimada: 8 GB de GPU son suficientes en la configuracion de referencia, con los expertos enrutados en CPU y la cache KV en RAM del sistema; la cache KV en GPU mejora el rendimiento pero consume VRAM adicional.
- Hardware de referencia: Ryzen 7 5800X3D, 32 GB DDR4, RTX 3060 8 GB y almacenamiento NVMe.
- GPU recomendadas: RTX 3060 8 GB como minimo probado; GPUs con mas VRAM permiten mantener la cache KV en GPU y reducir el intercambio. No se proporcionan datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en una RTX 3060 de 8 GB con el esquema de expertos en CPU descrito.
- Opciones de despliegue: llama.cpp mediante el fork AtomicChat (`atomic-llama-cpp-turboquant`), con `llama-server` y `--jinja`; no se recomienda llama.cpp upstream por su implementacion de BailingMoE3 (perplejidad de 16,4 frente a unos 10 en el fork). No se mencionan vLLM, Ollama ni TGI.
- Parametros de lanzamiento relevantes: `-ngl 99`, `-ot 'exps=CPU'`, `--fit off` y `bailingmoe3.expert_used_count=int:6` mediante `--override-kv`.
- Latencia y throughput: decodificacion de 13,0-13,4 tok/s con KV en RAM y 17,4 tok/s con KV en GPU; la primera peticion tras la carga es mas lenta, aproximadamente 10 tok/s, mientras los pesos de expertos se leen en la cache de paginas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Corvid-Raven-124B | 124B | Aproximadamente 5,1B | 262.144 tokens | MIT | GGUF en Hugging Face |
| inclusionAI/Ling-3.0-flash (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La evaluacion de calidad se limita a una suite local de 20 tareas Python y una tarea de busqueda binaria; no sustituye a benchmarks estandarizados y no debe extrapolarse a otros dominios.
- El sesgo de router de +0,15 sobre 192 expertos por capa concentra el enrutamiento y tiene un coste de perplejidad de aproximadamente el 1%, lo que puede reducir la diversidad de expertos efectivos.
- El numero de expertos activos afecta de forma notable al comportamiento: con ocho expertos la suite de codigo bajo a 16/20 y la tarea de busqueda binaria a 0/14, frente a 19/20 y 4/4 con seis expertos.
- La implementacion de BailingMoE3 en llama.cpp upstream produce una perplejidad de 16,4 frente a unos 10 en el fork recomendado, por lo que el uso con upstream degrada la calidad de forma significativa.
- El soporte de tool calling requiere aplicar un parche al parser de chat del fork y ejecutar con `--jinja`; sin ello, el formato de Ling con etiquetas `arg_key`/`arg_value` no se procesa correctamente.
- La primera peticion tras la carga es mas lenta (aproximadamente 10 tok/s) por la lectura de pesos de expertos en la cache de paginas, lo que afecta a despliegues con arranques frecuentes.
- El rendimiento medido corresponde a un unico sistema de referencia (RTX 3060 8 GB, Ryzen 7 5800X3D, 32 GB DDR4); en hardware con menos RAM o almacenamiento mas lento los resultados pueden ser peores.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni restricciones adicionales de la licencia MIT mas alla de las condiciones habituales de atribucion.
- El repositorio tiene un volumen de descargas y likes muy bajo (252 descargas, 1 like), por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbg0204/Corvid-Raven-124B-gguf
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Fork de llama.cpp recomendado (AtomicChat): https://github.com/AtomicBot-ai/atomic-llama-cpp-turboquant
- Parche de parser de tool calling incluido en el repositorio: `0001-chat-Bailing-V3-Ling-3.0-flash-tool-call-parser.patch`
