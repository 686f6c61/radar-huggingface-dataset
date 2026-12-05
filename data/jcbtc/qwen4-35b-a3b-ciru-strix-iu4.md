# jcbtc/Qwen4-35B-A3B-CIRU-STRIX-IU4

## Resumen

Qwen4-35B-A3B-CIRU-STRIX-IU4 es una cuantización del modelo Qwen4-35B-A3B (35.084.792.960 parámetros totales, arquitectura MoE con 3B activos segun el sufijo A3B) publicada por el usuario jcbtc bajo el paraguas del proyecto CIRU. El objetivo es claro y muy especifico: hacer correr un modelo de 35B con vision, tool calling y modo thinking en un unico sistema AMD Strix Halo (Ryzen AI Max+ 395, grafica Radeon 8060S, gfx1151) con 128 GB de memoria unificada, sin GPU dedicada. Para ello se combina un GGUF del modelo de lenguaje de 19,0 GiB con una tabla de embeddings Q8 paginada desde NVMe, un draft MTP Q8 y un proyector de imagen BF16, sumando unos 43 GiB de descarga.

La relevancia de esta ficha no esta en el modelo base (del que no se publican especificaciones detalladas en la informacion disponible) sino en la ingenieria de despliegue: un runtime propio, "CIRU llama.cpp v7.0.3 Qwen4", adaptado para expertos enrutados compactos y embeddings externos, con decodificacion especulativa MTP de cuatro tokens y prompt lookup. El lanzador por defecto sirve cuatro slots con 384K de contexto compartido y hasta 256K por peticion.

Se trata de un artefacto muy orientado a hardware concreto (Linux x86-64, ROCm 10.2.0, gfx1151) y con cero descargas y cero likes en el momento de redactar esta ficha, por lo que debe tratarse como una release experimental de nicho mas que como una opcion de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B; runtime llama.cpp adaptado) |
| Parametros totales | 35.084.792.960 |
| Parametros activos | 3B (inferido del sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 384K compartido entre 4 slots; hasta 256K por peticion |
| Tipos de cuantizacion | IU4 en expertos enrutados; Q5_K, Q5_1 y Q8_0 en el resto de pesos; embeddings Q8; MTP draft Q8_0; proyector de imagen BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tabla de embeddings Q8 en ficheros separados (`ple/`); mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, publicado por el equipo de Qwen bajo Apache 2.0. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Por el nombre y por la referencia a "expertos enrutados compactos" en la model card, se trata de una arquitectura Mixture of Experts con aproximadamente 3B parametros activos sobre 35B totales, pero no se confirma el numero exacto de expertos ni el ratio de activacion.

La innovacion tecnica de esta release es de despliegue, no de entrenamiento. CIRU ha adaptado el runtime llama.cpp (version 7.0.3 Qwen4) para dos cosas: gestionar expertos enrutados con cuantizacion IU4 y cargar la tabla de embeddings desde NVMe en lugar de mantenerla residente. Ademas incorpora decodificacion especulativa MTP (multi-token prediction) de cuatro tokens con prompt lookup, y un proyector de imagen BF16 en formato GGUF para entrada visual. El modo thinking viene activado por defecto en esfuerzo alto, con ajustes de muestreo propios de Qwen (temperatura 1.0, top-p 0.95, top-k 20) cuando el cliente no especifica parametros.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 256K por peticion).
- Razonamiento con modo thinking activable y desactivable (`THINKING=off`); por defecto en esfuerzo alto.
- Generacion de codigo, con un resultado declarado de 152/164 (92,68%) en HumanEval pass@1 sin thinking ni especulacion.
- Tool calling / function calling, segun la model card orientada a "local coding, tool calling".
- Entrada de imagen (pipeline image-text-to-text) mediante proyector BF16.
- Decodificacion especulativa MTP de cuatro tokens con prompt lookup para acelerar generacion.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:18753/v1` con model ID `main`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local en estacion de trabajo AMD Strix Halo: el modelo corre integramente en memoria unificada de 128 GB sin GPU dedicada, con HumanEval pass@1 del 92,68%, adecuado para autocompletado, refactorizacion y explicacion de codigo en un entorno de desarrollo privado.
- Agente de tool calling en pipelines internos: al exponer una API compatible con OpenAI, se puede conectar a frameworks de agentes existentes y encadenar llamadas a funciones con contexto de hasta 256K por peticion.
- Analisis de documentos largos con imagen: la ventana de 256K por peticion y el proyector de imagen permiten procesar informes extensos con graficos o capturas en una sola pasada.
- Procesamiento por lotes en local para equipos con restricciones de privacidad: al no requerir conexion a la nube, encaja en entornos donde los datos no pueden salir de la maquina.
- Prototipado de asistentes conversacionales con thinking mode: permite comparar respuestas con y sin razonamiento explicito cambiando una variable de entorno, util para evaluar coste/calidad antes de fijar un modo en produccion.
- Servidor multiusuario ligero: el lanzador por defecto sirve cuatro slots con 384K de contexto compartido, suficiente para un pequeno equipo de desarrollo que comparta una unica estacion Strix Halo.
- Evaluacion de cuantizaciones IU4 en hardware AMD: sirve como banco de pruebas para medir el impacto de IU4 y de la carga de embeddings desde NVMe en la calidad y velocidad del modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en un Ryzen AI Max+ 395 con Radeon 8060S y ROCm 10.2.0:

| Medicion | Resultado |
|---|---:|
| Prefill de 4.096 tokens | 2.689 tok/s |
| Prefill de 8.192 tokens | 2.542 tok/s |
| Generacion de 128 tokens, sin especulacion | 51,86 tok/s |
| Comprobacion corta con MTP, 102 tokens generados | 67,15 tok/s |
| HumanEval pass@1, sin thinking ni especulacion | 152/164 (92,68%) |
| HumanEval, tokens de completion por segundo de reloj (una peticion) | 48,28 tok/s |

Rango adicional de `llama-bench` sobre los mismos pesos: 2.681-3.099 tok/s a 4K, 2.544-2.828 tok/s a 8K y 51,93-52,32 tok/s en generacion. La cifra de MTP corresponde a una unica peticion corta y HumanEval se ejecuto con decodificacion greedy. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Linux x86-64 (probado en Ubuntu; se requiere `python3-venv`).
- GPU/APU: AMD Strix Halo con grafica Radeon 8060S, arquitectura `gfx1151`.
- Memoria: 128 GB de memoria unificada en la configuracion probada.
- Almacenamiento: SSD NVMe local obligatorio para la tabla de embeddings Q8 paginada; la descarga completa ronda los 43 GiB (repo de 45,9 GB) y el GGUF del modelo de lenguaje pesa 19,0 GiB.
- Runtime: CIRU llama.cpp v7.0.3 Qwen4 con ROCm 10.2.0 (SDK y build portable incluidos en la descarga).
- Despliegue: `bash serve.sh` levanta un servidor compatible con OpenAI en el puerto 18753; no se documenta soporte para vLLM, Ollama o TGI.
- VRAM estimada: no aplica en el sentido tradicional (memoria unificada); el conjunto completo requiere aproximadamente 43 GiB de disco y una fraccion de los 128 GB de memoria unificada, con paginacion de embeddings desde NVMe.
- Throughput: 51,86-52,32 tok/s en generacion sin especulacion y 67,15 tok/s con MTP en una peticion corta; prefill de 2.542-3.099 tok/s entre 4K y 8K.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) segun la configuracion documentada, que asume 128 GB de memoria unificada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones del modelo base Qwen4-35B-A3B mas alla de su licencia Apache 2.0 y su tamano, por lo que no es posible establecer una comparativa rigurosa con alternativas. Como referencia estructural, esta release se diferencia de una cuantizacion GGUF convencional en que incluye runtime adaptado, embeddings externos paginados y MTP, y esta atada a `gfx1151`.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CIRU-STRIX-IU4 | 35B totales / ~3B activos | 384K compartido, 256K por peticion | Apache 2.0 | GGUF + runtime CIRU para gfx1151 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Hardware muy especifico: solo se documenta soporte para AMD Strix Halo `gfx1151` con ROCm 10.2.0 y Linux x86-64; no hay garantia de funcionamiento en otras GPU o en macOS/Windows.
- Dependencia de NVMe: la tabla de embeddings Q8 se pagina desde disco, por lo que el rendimiento depende de la velocidad del SSD y de que los tres ficheros de `ple/` se mantengan juntos.
- Release sin traccion: cero descargas y cero likes en el momento de la ficha; no hay evidencia de uso en produccion ni de validacion independiente.
- Datos de benchmarks limitados: las cifras de MTP provienen de una unica peticion corta y HumanEval se ejecuto con greedy, sin thinking ni especulacion, lo que no refleja el modo por defecto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: no se declara el conjunto de idiomas soportados; el castellano no esta confirmado.
- Licencia: Apache 2.0 permite uso comercial, pero el runtime CIRU y los creditos se detallan en `NOTICE.md`, que conviene revisar antes de redistribuir.
- Modo thinking activado por defecto en esfuerzo alto: aumenta latencia y consumo de tokens; para respuestas rapidas hay que lanzar con `THINKING=off`.
- Contexto compartido: los 384K se reparten entre cuatro slots, de modo que el contexto efectivo por peticion depende de la concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/Qwen4-35B-A3B-CIRU-STRIX-IU4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Salida interactiva QwenBotTest: https://llm.ciru.ai/qwenbottest/qwen4-35b-ciru-iu4/
- Guia de instalacion y ajustes de serving: `INSTALL.md` (incluido en el repositorio)
- Metodos y datos de benchmark: `benchmarks/README.md` (incluido en el repositorio)
- Licencia y creditos del runtime: `NOTICE.md` (incluido en el repositorio)
