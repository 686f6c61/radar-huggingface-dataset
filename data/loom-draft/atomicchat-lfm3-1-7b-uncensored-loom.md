# loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom

## Resumen

AtomicChat-LFM3-1.7B-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `LFM3-1.7B-Uncensored-AD-Q4_K_M.gguf` del modelo base AtomicChat/LFM3-1.7B-Uncensored-GGUF. Lo publica el usuario loom-draft dentro del ecosistema Loom, una pila de ejecucion orientada a GPUs AMD (en concreto Strix Halo) y generada con la herramienta loom-port, sin intervencion de un LLM en el proceso de generacion.

El modelo subyacente es un LFM3 de 1.700 millones de parametros en cuantizacion Q4_K_M, afinado para retirar filtros de rechazo ("uncensored") sobre el modelo base LFM3 de LiquidAI. El paquete no es un modelo nuevo ni un fine-tune adicional: es un artefacto de portabilidad que permite servir ese GGUF con `loom-serve` o con Lemonade mediante una API compatible con OpenAI.

Su relevancia es acotada pero concreta: demuestra la viabilidad de ejecutar un modelo de 1,7 B en GPUs AMD integradas con un rendimiento de decodificacion comparable a llama.cpp ROCm en contextos cortos (146,0 tok/s frente a una diferencia del -1 %) y con una ventana de contexto de 40.960 tokens por peticion. Es un runtime en estado de borrador (draft), con una unica peticion concurrente y sin evidencia publicada de las pruebas de correccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; detalles de arquitectura no presentes en la informacion proporcionada) |
| Parametros totales | 1,7 mil millones (1.7B, segun el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (fichero `LFM3-1.7B-Uncensored-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado como paquete Loom (`.loom` + `model.json`) |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Modelo base | AtomicChat/LFM3-1.7B-Uncensored-GGUF |
| Descargas / likes | 87 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-17 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo subyacente en la documentacion proporcionada: no se detalla si emplea transformer denso, atencion lineal, SSM o una combinacion hibrida, ni el numero de capas, cabezas de atencion o dimension del estado oculto. El identificador remite a la familia LFM3 de LiquidAI, pero la ficha del paquete no reproduce la arquitectura del modelo base.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o algun otro ajuste por preferencias. Lo unico constatable es que el checkpoint procede de un fine-tune "uncensored" de AtomicChat sobre LFM3-1.7B y que el paquete Loom se genera con loom-port a partir del GGUF sin modificarlo. La innovacion tecnica del artefacto no esta en el modelo sino en el runtime: programas `.loom` compilados contra ROCm/hrx-system que ejecutan kernels generados para AMD Strix Halo, con opciones de espera activa en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset incluido.
- Soporte de tool calling: no determinado (la model card lo marca como "not determined").
- Razonamiento o modo de pensamiento: no determinado; no se mencionan etiquetas think ni modo de esfuerzo de razonamiento.
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen y de audio: no aplicable.
- Capacidades multilingues: no disponible; no se enumeran idiomas soportados.
- Ajuste "uncensored": el modelo base esta afinado para reducir rechazos, si bien no se documenta el alcance ni el metodo del afinado.
- Servido con una unica peticion concurrente por instancia.

## Casos de uso

- Asistente local en GPU AMD integrada: el paquete esta pensado para Strix Halo y se sirve con `loom-serve` o Lemonade, de modo que un equipo sin GPU NVIDIA puede ejecutar un modelo de 1,7 B con 40.960 tokens de contexto y una API compatible con OpenAI, integrable en herramientas que ya hablan el protocolo de OpenAI.
- Procesamiento de documentos largos en local: los 40.960 tokens de contexto permiten resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos de decenas de miles de tokens sin dividir el texto en fragmentos, con la salvedad de que el prefill cae a 1.048,6 tok/s en 32k.
- Generacion de texto en prototipos y pruebas de concepto: al ser un modelo de 1,7 B en Q4_K_M, cabe en memoria de una GPU integrada y permite iterar sobre prompts y plantillas de chat con una latencia de decodificacion de 143,7 tok/s a 2k de contexto.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye metodologia y cifras comparativas, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de kernels ROCm generados frente al backend ROCm de llama.cpp en el mismo GGUF y las mismas peticiones.
- Chat de proposito general con contenido sin filtros: el afinado "uncensored" del modelo base lo hace util para escenarios de escritura creativa o analisis de contenido sensible donde los filtros de rechazo estorban, siempre que el operador asuma la responsabilidad del contenido generado.
- Integracion en pipelines de desarrollo con Lemonade: el comando `lemonade pull` descarga el paquete y lo expone como endpoint local, lo que permite conectar editores, scripts o agentes sencillos a un servidor de chat en `127.0.0.1:8080` sin depender de servicios en la nube.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su inclusion en productos y repositorios internos, aunque conviene verificar la licencia del modelo base LFM3 antes de un uso comercial.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Loom | Margen frente al mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 146,0 | -1 % | no disponible |
| Decode tok/s, contexto de 2k | 143,7 | +1 % | no disponible |
| Decode tok/s, contexto de 32k | 115,2 | +1 % | no disponible |
| Prefill tok/s, documento de 1k | 5.411,1 | -3 % | no disponible |
| Prefill tok/s, documento de 2k | 5.010,1 | -9 % | no disponible |
| Prefill tok/s, documento de 8k | 3.012,0 | -43 % | no disponible |
| Prefill tok/s, documento de 16k | 1.877,8 | -59 % | no disponible |
| Prefill tok/s, documento de 32k | 1.048,6 | -74 % | no disponible |
| 4 streams, decode agregado | no medido | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no disponible |

Notas de metodologia: los valores son la mediana de 6 sesiones (cada sesion, mediana de sus muestras: 3 muestras para decode_32k y prefill_8k, 4 para decode_2k y una para el resto). Loom se sirve con el preset incluido y espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y sus valores por defecto. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Un margen dentro de +-3 % se considera empate por ruido del mismo runner. Medido el 2026-12-17 en un runner X2-LA03-S01-D01. El roofline no se calculo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo es de 1,7 B en Q4_K_M y el paquete esta orientado a GPU AMD Strix Halo con memoria unificada, por lo que el requisito real depende del pool de memoria configurado y de la ventana de contexto (hasta 40.960 tokens).
- GPU objetivo: AMD Strix Halo (runners AMD DevLab Dispatch, limite de 85 W). El comando de servicio usa `--device=amdgpu://`, lo que indica que el runtime requiere una GPU AMD via ROCm.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se compila contra ROCm/hrx-system.
- Cabe en GPU de consumo: si, en GPUs AMD integradas tipo Strix Halo; no hay datos para GPUs AMD discretas de consumo ni para NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom`) y, para la version en borrador, `loom-serve` compilado desde el commit `c78994a957` de loom-port con Bazel. llama.cpp no es un runtime de este paquete, pero se usa como referencia en las mediciones.
- Latencia y throughput: 146,0 tok/s de decodificacion con prompt corto, 143,7 tok/s a 2k de contexto y 115,2 tok/s a 32k; prefill de 5.411,1 tok/s en documentos de 1k, que baja a 1.048,6 tok/s en 32k.
- Concurrencia: una sola peticion concurrente; no hay medicion de 4 streams.
- Memoria: la opcion `--pool_backing=fixed` reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica.

## Comparativa con modelos similares

No se han publicado datos comparativos de calidad frente a otros modelos en la informacion disponible. A continuacion se compara lo que si consta: el runtime de referencia y el propio modelo base.

| Aspecto | AtomicChat-LFM3-1.7B-Uncensored-loom | llama.cpp ROCm (b1410) sobre el mismo GGUF | AtomicChat/LFM3-1.7B-Uncensored-GGUF |
|---|---|---|---|
| Tipo de artefacto | Paquete Loom (`.loom` + `model.json`) | Runtime generico | Checkpoint GGUF |
| Parametros | 1,7 B | 1,7 B | 1,7 B |
| Cuantizacion | Q4_K_M | Q4_K_M | Q4_K_M |
| Contexto | 40.960 tokens por peticion | 65.536 configurado (`-c 65536`) | no disponible |
| Decode, prompt corto | 146,0 tok/s | ~1 % superior | no aplica |
| Prefill, 32k | 1.048,6 tok/s | ~74 % superior | no aplica |
| Licencia | MIT | MIT (llama.cpp) | MIT (segun el paquete) |
| Plataforma | GPU AMD con ROCm/hrx-system | ROCm y Vulkan | Multiplataforma (GGUF) |
| Estado | Borrador (draft runtime) | Estable | Publicado |

Frente a alternativas de la misma categoria (modelos densos de 1 a 2 mil millones de parametros como Qwen2.5-1.5B, Llama 3.2 1B o Gemma 2 2B), no hay datos de benchmarks en la informacion proporcionada que permitan una comparacion de rendimiento; solo se puede afirmar que este paquete es especifico de AMD ROCm y no de CUDA.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia, por lo que hay que compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencia de correccion: las pruebas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence". No hay verificacion publicada de que los kernels generados produzcan los mismos tokens que la referencia de llama.cpp ni de que las probabilidades coincidan con el calculo exacto del modelo.
- Rendimiento de prefill degradado en contextos largos: el margen frente a llama.cpp cae al -43 % en 8k, -59 % en 16k y -74 % en 32k, lo que penaliza el procesamiento de documentos extensos.
- Concurrencia limitada a una peticion: no es adecuado para servir a multiples usuarios simultaneos sin escalado horizontal.
- Modelo "uncensored": el afinado del modelo base reduce los rechazos, lo que aumenta el riesgo de generar contenido inapropiado o danino; requiere moderacion y politicas de uso por parte del operador.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni de calidad de respuesta en la informacion disponible; en un modelo de 1,7 B es esperable una tasa elevada de errores factuales.
- Idiomas no documentados: no se enumeran los idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Tool calling y modo de razonamiento sin determinar: no se puede asumir soporte de function calling ni de razonamiento multi-paso.
- Licencia MIT en el paquete, pero conviene revisar la licencia del modelo base LFM3 de LiquidAI antes de un uso comercial, ya que la ficha no la reproduce.
- Tamano del repositorio de 0,0 GB en los metadatos, lo que no refleja el peso real del GGUF; hay que verificar la descarga.
- Dependencia de hardware AMD: no funciona en GPUs NVIDIA ni en CPU sin adaptar la pila.
- Los resultados de la busqueda web no aportan informacion sobre este modelo (los enlaces encontrados corresponden a Loom, la herramienta de grabacion de video, y a la marca de ropa Loom, sin relacion).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom
- Modelo base en Hugging Face: https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado para el paquete: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 49985272640): https://github.com/loom-fun/loom-port/actions/runs/49985272640
