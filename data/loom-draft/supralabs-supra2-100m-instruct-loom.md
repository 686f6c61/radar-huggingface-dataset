# loom-draft/SupraLabs-Supra2-100M-Instruct-loom

## Resumen

SupraLabs-Supra2-100M-Instruct-loom es un paquete de ejecucion para el runtime Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF F16 del modelo SupraLabs/Supra2-100M-Instruct, un modelo de lenguaje de 100 millones de parametros afinado para instrucciones. Lo publica el usuario loom-draft y su proposito no es distribuir un modelo nuevo, sino ofrecer una version portada del checkpoint original a programas `.loom` y una tarjeta `model.json` que permite servirlo con `loom-serve` o con Lemonade sobre GPU AMD (en concreto, el objetivo declarado es Strix Halo, gfx1151).

El modelo subyacente es un transformer de 100M de parametros, con una ventana de contexto declarada de 2.048 tokens por peticion y un limite de salida tambien de 2.048 tokens. Su relevancia es acotada: sirve como caso de prueba de la cadena de herramientas Loom (generacion de kernels, verificacion de correctitud frente a llama.cpp) y como modelo pequeno de chat para entornos con recursos muy limitados, no como alternativa competitiva a modelos de varios miles de millones de parametros.

Hay que subrayar que el paquete esta marcado por el propio autor como "draft runtime": los programas se generaron con un commit concreto de loom-port y no funcionan con la version publicada de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`. Ademas, la tarjeta indica que las mediciones de rendimiento y las puertas de correctitud no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 100M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por peticion |
| Tipos de cuantizacion | F16 (checkpoint GGUF `Supra2-100M-SFT-F16.gguf`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas Loom (`.loom`, `weights.loom`) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 2.048 (preset `max_tokens`) |
| API servida | OpenAI-style `/v1/chat/completions` |
| Tool calling | no aplicable |
| Modo razonamiento / thinking | no aplicable |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen / audio | no aplicable |
| Muestreo | no determinado |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se detallan numero de capas, dimensiones de atencion, tipo de normalizacion ni funcion de activacion. Lo unico confirmado es que se trata de un modelo de 100M de parametros distribuido como GGUF en precision F16 y que el sufijo "Instruct" y "SFT" en el nombre del fichero indican un ajuste supervisado para seguir instrucciones. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir del GGUF sin intervencion de un LLM en el bucle, y `loom-serve` los ejecuta sobre AMD ROCm/hrx-system (commit `4804a0259e`). El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y evidencia de puertas, y `REPORT.md` con el procedimiento de medida. Las puertas de correctitud definidas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) existen pero no tienen ejecuciones registradas para este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Seguimiento de instrucciones basicas derivado del ajuste SFT del modelo base.
- Contexto de 2.048 tokens por peticion, suficiente para prompts cortos y conversaciones de pocos turnos.
- Salida de hasta 2.048 tokens por respuesta.
- Ejecucion en GPU AMD mediante `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`.
- Tool calling: no soportado (marcado como "not applicable").
- Razonamiento o modo thinking: no soportado ("not applicable").
- Decodificacion especulativa: no soportada ("not applicable").
- Entrada de imagen o audio: no soportada ("not applicable").
- Multilingue: no disponible; no se declaran idiomas.
- Agentes y razonamiento multi-paso: no soportado, ya que no hay tool calling ni bucle de agente.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Prueba de humo del runtime Loom: el paquete sirve para validar que `loom-fetch`, `loom-serve` y la generacion de kernels de `loom-port` funcionan de extremo a extremo sobre una GPU AMD, usando un modelo de 100M que cabe holgadamente en memoria y produce respuestas rapidas.
- Chat local de baja latencia en hardware modesto: con 100M de parametros en F16 (unos 200 MB de pesos), el modelo puede ejecutarse en iGPU o GPU discreta de gama baja para respuestas conversacionales cortas dentro de un contexto de 2.048 tokens.
- Sustituto de referencia para comparar con llama.cpp: las puertas `golden` y `compare` estan disenadas para contrastar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, de modo que el paquete actua como banco de pruebas de fidelidad numerica del runtime.
- Validacion de cuantizacion y kernels: al ser un modelo pequeno y con pesos F16, permite iterar rapidamente sobre kernels generados y comprobar su correctitud con `kernel_tests` sin esperar tiempos de compilacion o ejecucion largos.
- Demostracion de despliegue con Lemonade: el flujo `lemonade pull loom-draft/SupraLabs-Supra2-100M-Instruct-loom` sirve para mostrar la integracion del ecosistema Loom en un gestor de modelos local, aunque en la version actual requiere recompilar `loom-serve` por el caracter de borrador del runtime.
- Prototipado de aplicaciones de chat con API OpenAI-compatible: un cliente que hable con `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` y probar integraciones (formateo de mensajes, gestion de historial) sin coste de GPU de gama alta, asumiendo una sola peticion concurrente y respuestas de calidad limitada por el tamano del modelo.
- Evaluacion de latencia con `completion_spin_ns=4294967295`: el paquete documenta una configuracion de espera activa en GPU que permite medir el rendimiento del runtime en el caso de maxima ocupacion de CPU, util para caracterizar el coste de sincronizacion en Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 200 MB para los pesos en F16 (100M de parametros x 2 bytes), mas la memoria del pool del runtime y el espacio de trabajo de los kernels. No se publican cifras exactas de consumo.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU soportadas.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD ROCm/hrx-system, no a CUDA.
- Cabe en GPU de consumo: si, por tamano (200 MB de pesos), pero la compatibilidad depende del soporte de ROCm/hrx-system en la GPU concreta, no solo de la VRAM.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque el paquete requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y Lemonade mediante `lemonade pull`. vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato de paquete.
- Parametros de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento publicado |
|---|---|---|---|---|---|
| SupraLabs-Supra2-100M-Instruct-loom | 100M | 2.048 tokens | MIT | Loom (`.loom`) sobre AMD ROCm | no disponible |
| SupraLabs/Supra2-100M-Instruct | 100M | no disponible | MIT (segun el paquete derivado) | GGUF F16 | no disponible |
| Modelos de chat de ~100M (categoria general) | ~100M | variable | variable | GGUF / safetensors | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y al propio paquete, ya que la informacion disponible no incluye datos de rendimiento ni especificaciones de alternativas concretas de la misma categoria. La diferencia practica entre ambos es el runtime: el original se sirve con llama.cpp u otros motores GGUF, mientras que este paquete solo funciona con `loom-serve` en su revision de borrador.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra ROCm/hrx-system `4804a0259e` con backports de loom-port; la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: ninguna de las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecuciones registradas para este paquete.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en Strix Halo.
- Capacidades ausentes: sin tool calling, sin modo de razonamiento, sin decodificacion especulativa, sin entrada de imagen ni audio.
- Concurrencia limitada a una sola peticion simultanea.
- Contexto corto (2.048 tokens) y modelo de 100M de parametros: calidad de respuesta y cobertura linguistica muy limitadas en comparacion con modelos de mayor tamano; riesgo alto de alucinacion y de respuestas incoherentes en tareas complejas.
- Idiomas soportados no declarados: no hay garantia de buen rendimiento en castellano ni en otros idiomas distintos del que se uso en el ajuste.
- Sesgos conocidos: no disponibles; no se documenta nada sobre sesgos del modelo base.
- Restricciones de licencia: MIT, permite uso comercial, pero la licencia del modelo base debe verificarse en su repositorio original.
- Dependencia de hardware: orientado a AMD ROCm/hrx-system (gfx1151); no hay soporte documentado para CUDA ni para otras GPU.
- El muestreo (`temperature`, `top_k`, `seed`, penalizaciones) figura como "no determinado": el comportamiento de generacion no esta verificado.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que respalde su estabilidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/SupraLabs-Supra2-100M-Instruct-loom
- Modelo base: https://huggingface.co/SupraLabs/Supra2-100M-Instruct
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
