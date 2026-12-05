# CanadaApollo6/Ornith-1.5-35B-A3B-M3TiS-3090

## Resumen

Ornith-1.5-35B-A3B-M3TiS-3090 es una cuantizacion de terceros del modelo Ornith-1.5-35B-A3B, publicada por el usuario CanadaApollo6 bajo licencia MIT. Se trata de un modelo Mixture-of-Experts (MoE) de 34.660.610.688 parametros totales (identificador comercial 35B-A3B) del que no se especifican los parametros activos, disenado para ejecutarse en una unica GPU RTX 3090 de 24 GB con la ventana de contexto completa de 262.144 tokens. El autor lo presenta como parte de la serie M3TiS, builds optimizados especificamente para esa tarjeta.

La contribucion tecnica principal es una cuantizacion mixta: los expertos enrutados de las 40 capas se almacenan a 3 bits y las partes siempre activas (atencion, atencion lineal, experto compartido) a 4 bits, lo que reduce el peso a unos 15 GB. Ademas, el paquete incluye un servidor propio construido sobre el motor nativo Zig de TensorFold, con API compatible con OpenAI, y aprovecha la cabeza de borrador MTP integrada en el modelo base para decodificacion especulativa sin necesidad de un segundo modelo.

El modelo resuelve el problema de desplegar un MoE de ~35B con contexto largo en hardware de consumo, algo que normalmente requiere GPUs de 80 GB o cuantizaciones mas agresivas. Segun el autor, alcanza 545 tokens/s en generacion de codigo y 403 tokens/s en chat en modo greedy sobre una RTX 3090, con un pico de memoria de 17,2 GB usando los 262K tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con atencion y atencion lineal, experto compartido y cabeza MTP de borrador |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurable, p. ej. `CONTEXT=131072`) |
| Tipos de cuantizacion | Mixta: expertos enrutados 3 bits, atencion/atencion lineal/experto compartido 4 bits, embeddings/lm_head/MTP 4 bits, routers 8 bits, norms/convoluciones 16 bits; formato afino MLX con group size 64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato afino de MLX, group size 64) + servidor nativo Zig incluido en el repo |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer MoE con 40 capas que combina atencion estandar y atencion lineal, un experto compartido siempre activo y expertos enrutados por token, ademas de una cabeza de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa. Esta build no reentrena el modelo: parte de los pesos bf16 originales y aplica una cuantizacion por busqueda ponderada por importancia, en lugar de redondeo simple, para asignar 3 bits a los expertos y 4 bits a las partes siempre activas. Segun el autor, esa busqueda recupera un 12% del dano medido frente al original sin coste adicional de tamano ni velocidad.

Los embeddings, el lm_head, la cabeza MTP y los routers se toman sin cambios de la version MLX 4-bit oficial de Ornith, y las normas y convoluciones se mantienen a 16 bits. No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada. La innovacion destacable del paquete es la decodificacion especulativa con la cabeza MTP propia: cada token propuesto por el borrador es verificado por el modelo de 35B, de modo que la salida es identica a la de inferencia sin borrador, mientras que el servidor Zig compilado en el repo evita depender de CUDA toolkit, Python o PyTorch.

## Capacidades

- Generacion de texto conversacional y de codigo, con modo de razonamiento (thinking) que puede desactivarse mediante `--no-thinking`.
- Razonamiento multi-paso y soporte de agentes: el autor reporta evaluaciones en Terminal-Bench 2 y tareas DeepSWE bajo arneses como Claude Code, pi y prime_agent.
- Tool calling y function calling, inferido de las conversaciones de agente registradas usadas para medir la divergencia KL (incluyen llamadas a herramientas).
- Contexto largo efectivo: recuperacion de informacion en el centro de prompts de hasta 199K tokens verificada por el autor.
- Decodificacion especulativa integrada mediante la cabeza MTP, sin modelo borrador externo.
- Servidor con API compatible con OpenAI (`/chat/completions`, `/completions`, `/models`) y soporte de multiples usuarios concurrentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local: el modelo puede ejecutar tareas de edicion y terminal en un flujo tipo Claude Code o pi, con 545 tokens/s en generacion de codigo, lo que permite iteraciones rapidas sin coste de API en una sola RTX 3090.
- Analisis de repositorios completos: con 262K tokens de contexto puede ingerir varios ficheros y documentacion en una sola pasada; el autor verifico recuperacion de informacion en prompts de 199K tokens.
- Asistente de chat privado: el servidor Zig autocontenido y la API compatible con OpenAI permiten desplegar un chatbot sin enviar datos a terceros, con 403 tokens/s en modo chat.
- Automatizacion de atencion al cliente: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, servidas desde un unico endpoint local.
- Procesamiento de documentos extensos: resumen y extraccion sobre contratos, informes o transcripciones de decenas de miles de tokens, aprovechando la ventana de 262K y la velocidad de lectura de 2.080-5.590 tokens/s.
- Evaluacion e investigacion de cuantizaciones: el repo documenta metodologia de medicion (KL frente a bf16, Terminal-Bench) y sirve como referencia reproducible para estudiar el impacto de cuantizaciones mixtas 3/4 bits en MoE.
- Prototipado de pipelines de agentes con multiples usuarios: el autor verifico que tres usuarios concurrentes producen las mismas respuestas que uno solo, lo que facilita pruebas de carga en un equipo de desarrollo.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 3090 (mediana de 3 ejecuciones, ventana de 262K, un usuario, respuestas de 256 tokens):

| Metrica | Greedy | Muestreado (T=1.0) |
|---|---|---|
| Codigo (funcion Fibonacci) | 545 tokens/s | 480 tokens/s |
| Chat (explicar GPUs, sin thinking) | 403 tokens/s | 367 tokens/s |

| Prompt largo | Lectura | Velocidad de respuesta |
|---|---|---|
| 21K tokens | 3,7 s (5.590 tokens/s) | no disponible |
| 45K tokens | 9,8 s | 274 tokens/s con borrador, 186 sin borrador |
| 52K tokens | 12,2 s (4.300 tokens/s) | no disponible |
| 199K tokens | 95 s (2.080 tokens/s) | no disponible |

Calidad frente al original y a otras builds:

| Build | KL vs bf16 (menor es mejor) |
|---|---|
| Ruido de fondo (cambio de kernels en bf16) | ~0,04 |
| Esta build (R1s) | 0,229 |
| Mismos expertos con partes siempre activas redondeadas a 4 bits | 0,260 |
| MLX 4-bit oficial de Ornith (todo a 4 bits, muestra menor) | ~0,22 |

| Evaluacion de agente | Resultado |
|---|---|
| Terminal-Bench 2 (19 tareas puntuables, 3 intentos, arnes pi) | 10,0 de 19 (Q8_0 oficial: 10,3; p = 1,0) |
| DeepSWE (10 tareas, 1 intento, Claude Code) | 2 resueltas (bf16: 1) |
| Terminal-Bench 2 completo (89 tareas, Claude Code) | 33 resueltas |
| Terminal-Bench 2 completo (89 tareas, prime_agent) | 35 resueltas |
| Terminal-Bench 2 completo (89 tareas, pi) | 40 resueltas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA RTX 3090 (sm_86, 24 GB). Otras tarjetas sm_86 de 24 GB deberian funcionar, pero no estan probadas.
- Memoria: pico medido de 17,2 GB con la ventana completa de 262K (incluyendo ~1,3 GB del escritorio); el servidor solicita ~21,3 GiB libres a 262K y ~18,8 GiB con `CONTEXT=131072`.
- CPU y sistema: Linux x86-64 con glibc 2.28 o superior y CPU con AVX2 (Intel 2013+, AMD 2015+).
- Driver: NVIDIA con soporte CUDA 13 (R580 o superior, esperado); probado con 615.71.09.
- No requiere CUDA toolkit, Python ni PyTorch: el servidor es autocontenido y sus kernels estan compilados.
- Despliegue: script `m3tis-serve.sh` con API compatible con OpenAI en `http://127.0.0.1:8080/v1`; variables `PORT` y `CONTEXT` y flags como `--no-thinking`, `--temperature` o `--api-key`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: primer token de 17-25 ms en prompts cortos; lectura de 5.590 tokens/s a 21K y 2.080 tokens/s a 199K.
- No cabe en GPUs consumer de menos de 24 GB ni en tarjetas sin sm_86 segun la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-M3TiS-3090 (esta build) | 34,7B totales | 262.144 | 3/4 bits mixta, ~15 GB | MIT | Hugging Face, servidor Zig incluido |
| Ornith-1.5-35B-A3B (bf16 original) | 34,7B totales | 262.144 (heredado) | bf16 | no disponible | Hugging Face (ornith-ai) |
| Ornith-1.5-35B-A3B-MLX-4bit | 34,7B totales | 262.144 (heredado) | 4 bits MLX | no disponible | Hugging Face (ornith-ai) |
| Ornith-1.5-35B-A3B Q8_0 (referencia del autor) | 34,7B totales | 262.144 (heredado) | 8 bits | no disponible | no disponible |

En calidad de agente, esta build empata estadisticamente con el Q8_0 oficial en Terminal-Bench 2 (10,0 frente a 10,3 sobre 19 tareas, p = 1,0) y queda ligeramente por detras del MLX 4-bit en divergencia KL (~0,229 frente a ~0,22, aunque con muestras distintas). Su ventaja frente a esas alternativas es el menor footprint (~15 GB) y el servidor autocontenido para RTX 3090. No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida: KL de 0,229 frente a bf16, muy por encima del ruido de fondo (~0,04); no es equivalente al modelo original en predicciones token a token.
- El servidor Zig usa un orden de suma distinto al motor Python de TensorFold, por lo que las respuestas greedy pueden divergir tras 13-63 tokens en los prompts de prueba del autor.
- Las cifras de rendimiento y memoria se midieron en un escritorio en uso; el autor espera unos pocos por ciento mas en una maquina inactiva, pero no hay mediciones independientes.
- Requiere hardware muy especifico (RTX 3090 o sm_86 de 24 GB, Linux x86-64, AVX2, driver con CUDA 13); no hay soporte documentado para otras plataformas.
- El rendimiento en agentes es modesto en terminos absolutos: 2 de 10 tareas DeepSWE y 33-40 de 89 en Terminal-Bench 2 segun el arnes.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base, lo que dificulta evaluar riesgos de alucinacion y cobertura linguistica.
- La licencia MIT del repo de cuantizacion no garantiza por si sola los derechos sobre los pesos del modelo base; conviene verificar la licencia de ornith-ai/Ornith-1.5-35B-A3B antes de uso comercial.
- El autor no ofrece garantias ni soporte; el proyecto tiene 96 descargas y 2 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CanadaApollo6/Ornith-1.5-35B-A3B-M3TiS-3090
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Version MLX 4-bit del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-MLX-4bit
- Motor TensorFold: https://github.com/machinegenieorg/TensorFold
