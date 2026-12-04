# jcbtc/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T

## Resumen

M5 Ultra 512 - CVQ - Amazon Ergo 1.1T es una cuantizacion en formato CVQ (Ciru Vector Quantization) del modelo Amazon Ergo 1.1T-A55B, un transformer de tipo mixture-of-experts con 1,1 billones de parametros, 64 capas y 256 expertos por capa (8 activos por token). Lo publica el usuario jcbtc sobre los pesos de Amazon-FMR/Ergo, con el objetivo explicito de que el modelo completo, junto con un contexto de 288K tokens y un drafter especulativo, quepa en una sola Apple M5 Ultra con 512 GiB de memoria unificada.

La innovacion central es el formato de compresion: los pesos de los expertos se almacenan a 3,252 bits por peso en lugar de los 4,25 nativos, con una codebook vectorial compartida de 256 entradas y 16 capas que conservan un bit extra por sensibilidad. El resultado son 453,74 GiB en 65 shards de safetensors, con 454,15 GiB residentes y 53,5 GiB de margen para macOS. No es un modelo nuevo: es una reformulacion de pesos para un motor concreto.

Es relevante porque demuestra que un MoE de escala trillonaria puede servirse en hardware de escritorio de gama alta con perdida de calidad medida y acotada (KL media de 0,02471, perplexity +2,21%), a costa de atarse a un unico motor (Ciru RCS) y a una unica plataforma (Apple Silicon M5 Ultra). Los pesos no cargan en Transformers, MLX ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (64 capas, 256 expertos por capa, 8 activos por token) |
| Parametros totales | 311.114.105.600 (segun safetensors); la model card declara 1,1 billones |
| Parametros activos | 8 de 256 expertos por capa (denominacion A55B en el modelo base) |
| Longitud de contexto | 294.912 tokens (288K operativos con drafter) |
| Tipos de cuantizacion | CVQ: 3,252 bits/peso en expertos (3,125 en 47 capas, 4,125 en 16 capas sensibles); atencion, expertos compartidos, embeddings y cabeza de salida en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Amazon Ergo Open-Weights License |
| Formato de pesos | safetensors (65 shards, 453,74 GiB), con tensores auxiliares cvq_vq4, cvq_tiers, cvq_sc, cvq_g4_pk |
| Modelo base | Amazon-FMR/Ergo (revision 5700ec7d) |
| Hardware minimo | Apple M5 Ultra con 512 GiB de memoria unificada |
| Motor de inferencia | Ciru RCS (exclusivo; no compatible con Transformers, MLX ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 64 capas con 256 expertos por capa y 8 activos por token, disenado por Amazon-FMR. La model card no detalla el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui. La atencion, los expertos compartidos, los embeddings y la cabeza de salida se conservan en BF16 sin cuantizar, de modo que la perdida se concentra en las matrices de expertos up_proj y down_proj.

La contribucion tecnica de esta publicacion es el formato CVQ en disco. Cada up_proj almacena 12 bytes por cada 32 pesos: ocho indices de 8 bits sobre una codebook compartida de 256 formas de 4 pesos, mas 32 bits de signo, con dos niveles de ganancia de 4 bits por cada 64 pesos y una escala float32 por fila. Los down_proj usan 200 bytes por 512 pesos (3,125 bits/peso) en 47 capas y 264 bytes por 512 pesos (4,125 bits/peso) en las 16 capas mas sensibles (5, 9, 10, 16, 18, 19, 20, 24, 25, 26, 38, 40, 42, 44, 50 y 60), que representan el 12,7% de las matrices de expertos y eliminan el 28,3% del error de cuantizacion total. Todo se guarda en safetensors estandar, sin cifrado ni ofuscacion, con SHA256SUMS por shard.

## Capacidades

- Generacion de texto conversacional y continuacion de documentos largos, con contexto de hasta 294.912 tokens.
- Razonamiento multi-paso y matemáticas: la model card reporta decodificacion de 26 a 32 tok/s en prompts de codigo, matematicas y herramientas, y verificaciones puntuales de coincidencia top-1 en matematicas.
- Tool calling / function calling: se realizan comprobaciones puntuales con coincidencia top-1 y KL de 0,03495 en la prueba de herramientas.
- Generacion de codigo: verificacion puntual con coincidencia top-10 (top-1 difiere) y prueba de reescritura de fichero de 512 tokens validada por SHA-256.
- Recuperacion en contexto largo: aguja exacta a 2K y dos pruebas de aguja a 265.066 y 265.064 tokens, al 37% y 73% de profundidad, superadas.
- Decodificacion especulativa con el drafter Amazon-FMR/Ergo-dspark, activada por defecto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para un solo desarrollador: el modelo mantiene 288K tokens de contexto y decodifica a 26-32 tok/s en prompts de codigo con decodificacion especulativa, lo que permite iterar sobre repositorios medianos sin salir de la maquina.
- Analisis de documentacion extensa: la ventana de 294.912 tokens y las pruebas de aguja superadas a 265K permiten cargar contratos, normativas o bases de conocimiento completas y hacer preguntas sobre ellas en una sola pasada.
- Reescritura y transformacion de ficheros: la prueba de reescritura de 512 tokens a 30,2 tok/s con coincidencia SHA-256 frente a decodificacion plana lo hace apto para tareas de refactorizacion o traduccion de ficheros completos con verificacion de integridad.
- Servicio conversacional multiusuario en una sola maquina: con 4 flujos alcanza 46,87 tok/s y con 8 flujos 57,97 tok/s, suficiente para un equipo pequeno con un unico M5 Ultra de 512 GiB.
- Canal de atencion con cache de prefijo: la cache de prefijo con 3 sesiones intercaladas retiene el 98,5% y tarda 0,60-0,63 s hasta el primer token, util para sistemas con system prompt largo y muchas conversaciones concurrentes.
- Prototipado de agentes con tool calling: las comprobaciones de herramientas con coincidencia top-1 y la decodificacion especulativa estable permiten construir bucles de agente multi-paso en local antes de mover la carga a infraestructura mayor.
- Evaluacion de cuantizacion en investigacion: el repositorio documenta KL, perplejidad y acuerdos top-1/top-10 frente a los pesos MXFP4 nativos, lo que sirve como referencia reproducible para estudiar el impacto de esquemas de cuantizacion vectorial en MoE de gran escala.

## Benchmarks y rendimiento

Velocidad y servicio, medidos en una Apple M5 Ultra (GPU de 80 nucleos, 512 GiB) con Ciru RCS y contexto de 288K, ejecucion de cualificacion del 3 de diciembre de 2026:

| Medicion | Resultado |
|---|---|
| Decodificacion, un flujo, especulativa activada | 20,8 a 32,3 tok/s (26 a 32 en codigo, matematicas y herramientas) |
| Reescritura de fichero, un flujo, 512 tokens | 30,2 tok/s |
| Decodificacion, un flujo, especulativa desactivada | 20,1 a 21,1 tok/s |
| Decodificacion, 4 flujos | 46,87 tok/s |
| Decodificacion, 8 flujos | 57,97 tok/s |
| Prefill, prompt de 32K | 875,5 tok/s |
| Prefill, prompt de 265K | 485,6 a 486,0 tok/s |
| Cache de prefijo, 3 sesiones intercaladas | 98,5% cacheado, 0,60 a 0,63 s hasta el primer token |
| Memoria residente, contexto 288K, drafter cargado | 454,15 GiB |

Precision frente a la release nativa de 4 bits de Amazon (referencia: modelo completo de 64 capas con pesos MXFP4 y cache KV en BF16; puntuaciones teacher-forced sobre 100 posiciones):

| Prueba | Resultado |
|---|---|
| Divergencia KL media | 0,02471 (p95 0,078, maximo 0,165) |
| Perplejidad | 3,2816 a 3,3542 (+2,21%) |
| Acuerdo top-1 / top-10 | 91,0% / 100,0% |
| Comprobaciones de matematicas y tool calling, una posicion | coincidencia top-1 (KL de herramientas 0,03495) |
| Comprobacion de codigo, una posicion | coincidencia top-10, top-1 difiere |
| Ruta de decodificacion plana, token a token, 16 posiciones | 100% top-1 (KL 0,03313) |
| Aguja a 2K | recuerdo exacto |
| Aguja a 265.066 tokens al 37% de profundidad | superada |
| Aguja a 265.064 tokens al 73% de profundidad | superada |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 512 GiB en Apple M5 Ultra como minimo; 454,15 GiB residentes con contexto de 288K y drafter cargados, dejando 53,5 GiB para macOS.
- GPU: exclusivamente Apple M5 Ultra (GPU de 80 nucleos). No hay soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU consumer con VRAM convencional; el modelo depende de memoria unificada de 512 GiB.
- Almacenamiento: 453,74 GiB de pesos en 65 shards, mas el drafter Amazon-FMR/Ergo-dspark como descarga separada y una copia de contexto de 128 filas.
- Despliegue: unicamente Ciru RCS con soporte CVQ, descargable desde la guia de Ciru. No carga en vLLM, llama.cpp, Ollama, TGI, Transformers ni MLX.
- Latencia y throughput: prefill de 875,5 tok/s a 32K y 485,6-486,0 tok/s a 265K; decodificacion de 20,8-32,3 tok/s en un flujo, 46,87 tok/s con 4 flujos y 57,97 tok/s con 8 flujos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5 Ultra 512 - CVQ - Amazon Ergo 1.1T | 1,1 billones (MoE, 8 activos) | 294.912 | CVQ 3,252 bits/peso, solo Ciru RCS | Amazon Ergo Open-Weights | Hugging Face, requiere M5 Ultra 512 GiB |
| Amazon-FMR/Ergo (nativo) | 1,1 billones (MoE, 8 activos) | no disponible | MXFP4 4,25 bits/peso | Amazon Ergo Open-Weights | Hugging Face |
| M5 Ultra 256 - CVQ - Inkling 2 Mini | no disponible | no disponible | CVQ, solo Ciru RCS | no disponible | Hugging Face, M5 Ultra 256 GiB |

La comparativa se limita a las variantes del mismo linaje porque la model card no ofrece datos de modelos de otros fabricantes con los que contrastar rendimiento. El modelo nativo de Amazon sirve como referencia de calidad (la cuantizacion CVQ pierde 2,21% de perplejidad y retiene 91% de acuerdo top-1), y el hermano menor de 256 GiB ofrece la misma tecnologia en hardware mas asequible a costa de un modelo base distinto.

## Limitaciones y advertencias

- Dependencia total de Ciru RCS y Apple M5 Ultra: los pesos no cargan en Transformers, MLX, llama.cpp, vLLM ni Ollama, lo que impide portabilidad y limita la auditoria con herramientas estandar.
- Perdida de calidad medible: perplexity +2,21%, KL media 0,02471 y 91% de acuerdo top-1 frente a los pesos nativos; el 9% restante de tokens puede divergir, con casos documentados en los que dos de cuatro prompts cortos difieren de la decodificacion plana.
- La decodificacion especulativa no es determinista en todos los casos: aunque cinco prompts de prueba coincidieron token a token y la reescritura de fichero coincidio por SHA-256, en la pasada final con copia de contexto dos de cuatro prompts cortos difirieron. No es apto para flujos que exijan reproducibilidad bit a bit sin desactivar el drafter.
- Riesgo de alucinacion inherente a un modelo de lenguaje de gran escala; no hay evaluaciones de sesgo ni de robustez en la informacion disponible.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Licencia Amazon Ergo Open-Weights: es una licencia "other" con terminos propios; es imprescindible revisar LICENSE.md antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base; la validacion externa es practicamente nula.
- El hardware requerido (M5 Ultra con 512 GiB) es de gama muy alta y poco comun, lo que reduce el publico objetivo a laboratorios y desarrolladores con ese equipamiento concreto.
- La discrepancia entre los 311.114.105.600 parametros de safetensors y el billon declarado en la model card debe tenerse en cuenta al planificar capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de instalacion y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Hermano menor (M5 Ultra 256 - CVQ - Inkling 2 Mini): https://huggingface.co/jcbtc/M5-Ultra-256-CVQ-Inkling-2-Mini
