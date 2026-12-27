# Aigeus/apertus-1.5-70b-loom

## Resumen

Aigeus/apertus-1.5-70b-loom es un paquete de despliegue (programa Loom) para el modelo de texto Apertus 1.5 70B, un transformer denso de 70.000 millones de parametros orientado a generacion de texto y uso de herramientas. No contiene pesos propios: el repositorio actua como espejo del programa Loom y descarga los pesos GGUF cuantizados en Q4_K_M desde el repositorio origen katya228/Apertus-v1.5-70B-text-GGUF. El autor del paquete es Aigeus y el upstream es la PR #41 del repositorio peonist-ai/textiles, con identificador de modelo EgolOS/apertus-1-5-70b.

La relevancia del paquete radica en que permite ejecutar un modelo de 70B en hardware de memoria unificada relativamente asequible: una maquina AMD Strix Halo (Ryzen AI Max+ 395 con 128 GB) o una GPU con al menos 53 GiB libres, usando el runtime halogen-flash-server 0.25.0 sobre ROCm para gfx1151. Incluye soporte nativo de tool calling con formato Apertus, con una configuracion de 4 conversaciones simultaneas y 8.192 tokens de contexto por sesion; el modelo fue entrenado para hasta 262.144 tokens, pero el preset limita el contexto por requisitos de memoria KV.

La ficha se centra en el paquete tal como se publica; varios datos del modelo base (idiomas, datos de entrenamiento, benchmarks) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (80 capas, H=8192, 64 cabezas de atencion y 8 cabezas KV, FFN de 43008, vocabulario de 131072; activacion xIELU) |
| Parametros totales | 70B (denominacion del modelo; recuento exacto de parametros no disponible) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en el preset del paquete (4 sesiones); entrenado para hasta 262.144 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (descargados aparte desde katya228/Apertus-v1.5-70B-text-GGUF, 43.721.600.512 bytes / 40,7 GiB) |

## Arquitectura y entrenamiento

El modelo base Apertus 1.5 70B es un transformer denso de 80 capas con dimension oculta de 8192, 64 cabezas de atencion y 8 cabezas KV (atencion agrupada), capa FFN de 43008 y vocabulario de 131072 tokens, con 998 tokens de control anadidos en el tokenizer. El GGUF inspeccionado contiene 804 tensores y 80 valores xIELU, correspondientes a la funcion de activacion de las capas. El checkpoint es solo de texto y tiene la Deliberation (razonamiento por niveles) deshabilitada.

El paquete Loom no entrena ni modifica el modelo: empaqueta el Q4_K_M publico preparado por katya228 con un preset de servidor (4 filas de conversacion, 8.192 tokens de contexto por sesion, cache de prefijos activada) y kernels compilados para hasta 4 filas. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF, DPO u otros) del modelo base.

## Capacidades

- Generacion de texto conversacional de calidad en el nivel de 70B, con respuestas cortas y directas verificadas en pruebas (por ejemplo, "The capital of France is Paris.").
- Tool calling nativo con formato Apertus: declaraciones TypeScript en el bloque de desarrollador, llamadas como entradas `{"name": arguments}` dentro de etiquetas tools_prefix/tools_suffix y resultados envueltos en etiquetas tool_output_start/tool_output_end.
- `tool_choice` en modo `auto` (u omitido) y `none`; el forzado (`required` o por nombre) es rechazado con HTTP 400 por el motor Loom.
- Conversaciones multi-turno con resultados de herramientas (verificado con un flujo get_weather y recomendacion posterior).
- Texto unicamente: sin vision, sin audio y sin capacidades de razonamiento deliberativo (Deliberation deshabilitada).
- Opciones de muestreo: temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.

## Casos de uso

- Asistentes de chat con herramientas en local: el paquete levanta el servidor en 2,7 s en frio y gestiona hasta 4 conversaciones simultaneas con 8.192 tokens cada una, lo que permite desplegar un asistente corporativo interno sin exponer datos a APIs externas.
- Automatizacion de funciones sobre APIs: el formato nativo de tool calls permite conectar el modelo a herramientas de negocio (consultas de clima, bases de datos, ticketing) con mas de 128 tokens de presupuesto de llamada, como se demuestra en la prueba get_weather.
- Agentes multi-paso en entornos con memoria unificada: en una maquina Strix Halo de 128 GB se pueden ejecutar flujos de varias llamadas a herramienta encadenadas (peticion, ejecucion y respuesta al usuario) con unos 31 s de extremo a extremo para tres solicitudes cortas.
- Generacion asistida en estaciones de trabajo AMD/ROCm: al estar compilado para gfx1151 y validado con halogen-flash-server 0.25.0, encaja en despliegues sobre Ryzen AI Max+ 395 donde no hay GPU NVIDIA disponible.
- Sustitucion de modelos de 70B en servidores con VRAM limitada a 53 GiB: la cuantizacion Q4_K_M reduce los pesos a 40,7 GiB y deja margen para el pool KV de 3,8 GiB y 4,0 GiB de workspace, permitiendo servir el modelo en una unica GPU de 64-80 GB de gama profesional.
- Experimentacion y evaluacion de modelos abiertos: el paquete es reproducible (hash sha256 de los pesos y script de descarga documentado) y puede usarse como banco de pruebas para comparar el motor Loom/halogen frente a llama.cpp (la comparacion del autor muestra 4 de 5 prompts identicos en modo greedy).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Datos de rendimiento operativo publicados por el autor, en una GMKtec EVO-X2 (Ryzen AI Max+ 395, 128 GB) con halogen-flash-server 0.25.0 y decodificacion greedy:

| Metrica | Valor |
|---|---|
| Arranque en frio nativo | 2,7 s (HALOGEN_KV_SLOTS=2) |
| Tres solicitudes cortas con presupuesto de 128 tokens de tool call | aproximadamente 31 s de extremo a extremo |
| Throughput de prefill y decode por token | no medido para el paquete de 70B |
| Paridad con llama.cpp (CPU) | 4 de 5 prompts greedy identicos; el quinto (haiku de tres lineas) difiere en la tercera linea con el mismo significado |

## Requisitos de hardware

- VRAM necesaria: aproximadamente 53 GiB de memoria GPU (40,7 GiB de pesos Q4_K_M, 3,8 GiB de pool KV para 12.288 posiciones y unos 4,0 GiB de workspace).
- GPU recomendadas: GPU con al menos 53 GiB libres (por ejemplo, clase A100 80 GB o H100 80 GB); en AMD, sistemas con memoria unificada de 128 GB como Ryzen AI Max+ 395 (Strix Halo, gfx1151).
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32-48 GB; el autor indica usar el programa menor EgolOS/apertus-1-5-8b en maquinas de 11-16 GiB.
- Opciones de despliegue: Loom (`loom-serve`) o halogen-flash-server 0.25.0 con `HALOGEN_CHECKPOINT` apuntando a la carpeta del paquete; en Fedora con Podman son necesarias las opciones `--security-opt label=disable`, `--security-opt seccomp=unconfined`, `--device /dev/kfd --device /dev/dri` y `--group-add keep-groups`. Tambien se ha probado con llama.cpp en CPU (con `--override-kv tokenizer.ggml.eos_token_id=int:68`).
- Limites del motor: no configurar `HALOGEN_KV_SLOTS` por encima de 4, porque los kernels estan construidos para un maximo de 4 filas.
- Latencia: arranque en frio de 2,7 s; latencia por token no disponible; las peticiones por encima del limite de sesiones esperan en cola.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo en la informacion disponible, por lo que la comparacion se limita a caracteristicas operativas y de empaquetado.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aigeus/apertus-1.5-70b-loom | 70B densos | 8.192 en el preset (hasta 262.144 entrenados) | Q4_K_M (GGUF externo) | Apache-2.0 | Paquete Loom sobre halogen-flash-server 0.25.0; pesos en katya228/Apertus-v1.5-70B-text-GGUF |
| EgolOS/apertus-1-5-8b | 8B | no disponible | no disponible | no disponible | Pensado para maquinas de 11-16 GiB |
| Apertus v1.5 70B text (GGUF origen) | 70B densos | hasta 262.144 entrenados | Q4_K_M (GGUF) | Apache-2.0 | Hugging Face (katya228) |

No se dispone de informacion sobre otros modelos comparables de 70B en la busqueda proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos de texto; no hay evaluaciones publicadas de fidelidad ni de tasa de alucinacion.
- Contexto efectivo limitado a 8.192 tokens por sesion, muy por debajo de los 262.144 tokens de entrenamiento, por el coste estimado de unos 80 GiB adicionales para un pool KV de 262k.
- Solo texto: sin vision, sin audio y sin modo de deliberacion o pensamiento; las peticiones con contenido multimodal o `developer` no estan soportadas.
- Funcionalidades no soportadas por el motor Loom: `tool_choice` forzado o por nombre (HTTP 400), `logprobs`/`top_logprobs` y drafting.
- Licencia Apache-2.0 en el paquete, pero el uso depende tambien de las condiciones del repositorio de pesos original; el paquete incorpora codigo derivado de loom-fun/loom-skills (MIT) y avisos de ROCm/hrx-loom-library en THIRD_PARTY_NOTICES.md.
- Dependencia de hardware concreto: los kernels estan compilados para 4 filas y para gfx1151; en otras arquitecturas habria que recompilar o usar vias alternativas como llama.cpp.
- Diferencia de token de fin de secuencia: el EOS del GGUF es 2, pero el paquete y la plantilla de chat requieren 68; usar el valor incorrecto degrada la generacion.
- El repositorio no aloja los pesos: es necesario descargar el GGUF de 40,7 GiB desde el origen y verificar el hash sha256 indicado.
- No hay datos sobre idiomas soportados, por lo que el rendimiento fuera del ingles no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aigeus/apertus-1.5-70b-loom
- Pesos GGUF de origen: https://huggingface.co/katya228/Apertus-v1.5-70B-text-GGUF
- PR upstream del programa: https://github.com/peonist-ai/textiles/pull/41
- Repositorio loom-skills: https://github.com/loom-fun/loom-skills
- Modelo relacionado menor: EgolOS/apertus-1-5-8b (identificador citado en la model card, sin URL directa proporcionada)
