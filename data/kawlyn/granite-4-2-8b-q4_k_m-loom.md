# Kawlyn/granite-4.2-8b-q4_k_m-loom

## Resumen

Granite-4.2-8B Q4_K_M Loom es un paquete de inferencia nativo del formato HRX Loom (v0.3.0) que empaqueta los pesos cuantizados en Q4_K_M del modelo base ibm-granite/granite-4.2-8b de IBM. Lo publica el usuario Kawlyn dentro de su linea de bundles orientados especificamente a GPUs AMD, con soporte dual para RDNA 4 (gfx1201, RX 9070 XT) y RDNA 3 (gfx1103, Radeon 780M y Ryzen Z1 Extreme) compilados en un unico fichero.

El modelo base es un transformer denso de 8.791.592.960 parametros con 40 capas, dimension oculta H=4096 y ventana de contexto de 16.384 tokens. El bundle ocupa un footprint total de 11,0 GiB y un repositorio de 5,3 GB, y expone un endpoint compatible con la API de OpenAI (/v1/chat/completions) mediante el servidor loom-serve, con conmutacion nativa de modo razonamiento mediante etiquetas think.

Su relevancia es acotada: se trata de un artefacto de archivo marcado como retirado ("Retired") por su propio autor, que lo ha sustituido en sus dos lineas activas por Kawlyn/granite-4.0-h-tiny-q4_k_m-loom, de 4,21 GB. Se mantiene publicado para reproducibilidad y resulta util unicamente como referencia para despliegues existentes sobre AMD RDNA 3 y RDNA 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (40 capas, H=4096); runtime HRX Loom v0.3.0 sobre IREE/AMDGPU |
| Parametros totales | 8.791.592.960 (8,79 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF Q4_K_M empaquetado como bundle HRX Loom (model.json + un unico fichero; tamanos de repo 5,3 GB, footprint 11,0 GiB) |

## Arquitectura y entrenamiento

El bundle no modifica la arquitectura del modelo base: es un transformer denso de 40 capas con dimension oculta de 4096 y contexto de 16.384 tokens, cuantizado en Q4_K_M. El autor indica que ambos objetivos de compilacion (RDNA 4 y RDNA 3) se compilan en un unico fichero mediante HRX Loom v0.3.0, que ejecuta sobre IREE con backend AMDGPU y expone el grafo compilado a traves del servidor loom-serve.

No se ha publicado en la informacion disponible informacion sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se detallan innovaciones tecnicas del modelo base; las unicas peculiaridades descritas son de caracter de despliegue (compilacion AOT para gfx1201 y gfx1103, carga en frio y endpoints OpenAI-compatibles) y el soporte nativo de alternancia de modo pensamiento mediante chat_template_kwargs con enable_thinking.

## Capacidades

- Generacion de texto conversacional y no conversacional (tag "conversational" en Hugging Face).
- Modo razonamiento conmutable: el autor indica que funciona el toggling nativo de etiquetas think mediante `"chat_template_kwargs": {"enable_thinking": false}`; los benchmarks se publicaron con el modo pensamiento desactivado.
- Recuperacion de informacion en contexto largo: la evaluacion Mini Needle in a Haystack registra 3/3 aciertos con la ventana de 16.384 tokens en RX 9070 XT.
- Endpoint compatible con OpenAI: `/v1/chat/completions`, lo que permite integrarlo con clientes existentes.
- Generacion de codigo: medida en los benchmarks del autor (76,0 tok/s de decodificacion en codigo sobre RX 9070 XT).
- Idiomas: no disponible; no se enumeran idiomas en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Archivo y reproducibilidad de despliegues sobre AMD: el bundle conserva una compilacion fija (HRX Loom v0.3.0) compilada para gfx1201 y gfx1103, de modo que un equipo con RX 9070 XT o con Radeon 780M puede reproducir exactamente las cifras de rendimiento publicadas sin recompilar ni recuantizar.
- Servidor local de chat compatible con OpenAI en estaciones de trabajo AMD: el endpoint `/v1/chat/completions` permite apuntar clientes que consumen la API de OpenAI hacia `loom-serve --device=amdgpu://0`, con carga en frio de 2,02 s en RX 9070 XT.
- Procesamiento de documentos de hasta 16K tokens con recuperacion verificada: los 3/3 de Mini-NIAH en RX 9070 XT a 8K de prefill (5.398,0 tok/s) lo hacen adecuado para resumen y extraccion sobre contratos o fichas tecnicas de esa longitud.
- Generacion asistida de codigo en local: con 76,0 tok/s de decodificacion en codigo sobre RX 9070 XT, resulta viable en sustituciones de autocompletado sobre ficheros completos, aunque sin arquitectura de herramientas documentada.
- Prototipado en equipos portatiles con graficos integrados: en Radeon 780M con memoria DDR5 la decodificacion cae a 6,3 tok/s y en Legion Go Z1 Extreme a 18,4 tok/s, por lo que solo es util para pruebas de integracion y no para usuario final.
- Banco de pruebas comparativo de runtimes: el autor publica scripts de compilacion y benchmarks (repositorio rx9070xt-loom-models) que permiten contrastar HRX Loom frente a otras rutas de inferencia en el mismo hardware.

## Benchmarks y rendimiento

Datos publicados por el autor con `hrx-loom 0.3.0` y `enable_thinking: false`:

| GPU | Target | Carga | TTFT | Decodificacion (ensayo) | Decodificacion (codigo) | Prefill 1K | Prefill 8K | Mini-NIAH |
|---|---|---|---|---|---|---|---|---|
| Radeon RX 9070 XT (16 GB) | `@rdna4` | 2,02 s | 27,4 ms | 91,1 tok/s | 76,0 tok/s | 5.743,1 tok/s | 5.398,0 tok/s | 3/3 |
| Legion Go Z1 Extreme (12 GB GTT) | `@rdna3` | 8,18 s | 832,5 ms | 18,4 tok/s | no disponible | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | `@rdna3` | 2,02 s | 239,4 ms | 6,3 tok/s | 5,2 tok/s | 395,6 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Footprint total declarado por el autor: 11,0 GiB; el repositorio ocupa 5,3 GB, por lo que la carga puede requerir memoria unificada o transferencia a memoria de GPU adicional al peso en disco.
- GPU validada de gama alta: AMD Radeon RX 9070 XT, 16 GB, arquitectura RDNA 4 (gfx1201).
- GPU integradas validadas: Radeon 780M (RDNA 3, gfx1103) con DDR5 y Ryzen Z1 Extreme de Legion Go con 12 GB de GTT.
- Cabe en GPU de consumo AMD: si, en RX 9070 XT (16 GB) y en iGPU RDNA 3 con memoria compartida; no hay datos para NVIDIA ni para GPUs AMD con menos de 16 GB de VRAM dedicada.
- Opciones de despliegue: servidor HRX Loom (`loom-serve --device=amdgpu://0 --listen=127.0.0.1:8080 --model=./model.json`) sobre runtime IREE/AMDGPU. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: TTFT de 27,4 ms y 91,1 tok/s en RX 9070 XT con prefill de 1K a 5.743,1 tok/s; en Z1 Extreme el TTFT sube a 832,5 ms y la decodificacion baja a 18,4 tok/s; en 780M, TTFT de 239,4 ms y 6,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Rendimiento declarado | Licencia | Estado |
|---|---|---|---|---|---|---|
| Granite-4.2-8B Q4_K_M Loom (este) | 8,79 B | 16.384 | Bundle HRX Loom sobre IREE/AMDGPU | 91,1 tok/s en RX 9070 XT; Mini-NIAH 3/3 | Apache-2.0 | Archivado, marcado como retirado |
| Kawlyn/granite-4.0-h-tiny-q4_k_m-loom | no disponible | no disponible | Bundle HRX Loom | Descarga rapida; 4,21 GB; puntuacion de usabilidad 17/18 y Mini-NIAH 3/3 (segun el autor) | no disponible | Linea activa |
| ibm-granite/granite-4.2-8b (base) | 8,79 B (metadatos del bundle) | no disponible | Pesos del modelo base | no disponible | Apache-2.0 | Base activa |

La comparativa detallada frente a modelos densos de tamano equivalente de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio retirado: el autor lo declara explicitamente superado en ambas lineas activas por granite-4.0-h-tiny-q4_k_m-loom (4,21 GB, mas rapido y con 17/18 de usabilidad y 3/3 de Mini-NIAH). Se mantiene solo para reproducibilidad, por lo que no es una base recomendable para nuevos desarrollos.
- Alcance de hardware muy restringido: los objetivos compilados son exclusivamente gfx1201 (RDNA 4) y gfx1103 (RDNA 3) sobre AMDGPU/IREE; no hay soporte documentado para CUDA, CPU ni otras arquitecturas.
- Ejecucion limitada a un runtime concreto: HRX Loom v0.3.0, compatible con la API de OpenAI pero no con los formatos habituales de llama.cpp, vLLM u Ollama.
- Rendimiento muy bajo en graficos integrados: 6,3 tok/s en Radeon 780M y 18,4 tok/s en Z1 Extreme junto con TTFT de 832,5 ms en este ultimo, insuficientes para interaccion fluida en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni tasas de alucinacion del modelo base en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- Cobertura idiomatica: la model card no declara idiomas soportados, por lo que el uso en castellano no esta verificado.
- Contexto acotado a 16.384 tokens: no admite los rangos de 128K de otras familias; para documentos extensos habria que recurrir a troceado y recuperacion.
- Sobre el modo pensamiento: las etiquetas think estan habilitadas o deshabilitadas por chat_template_kwargs, y todas las cifras publicadas se obtuvieron con enable_thinking desactivado, de modo que no hay datos de rendimiento o calidad con razonamiento activado.
- Licencia: Apache-2.0 permite uso comercial y redistribucion con atribucion, pero las condiciones de licencia de los pesos base deben verificarse directamente en ibm-granite/granite-4.2-8b.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Kawlyn/granite-4.2-8b-q4_k_m-loom
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Scripts de compilacion y benchmarks del autor: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
- Modelo que lo sustituye: https://huggingface.co/Kawlyn/granite-4.0-h-tiny-q4_k_m-loom
