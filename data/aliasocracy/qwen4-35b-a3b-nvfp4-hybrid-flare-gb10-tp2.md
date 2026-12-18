# aliasocracy/Qwen4-35B-A3B-NVFP4-Hybrid-Flare-GB10-TP2

## Resumen

Qwen4-35B-A3B-NVFP4-Hybrid-Flare-GB10-TP2 es un paquete de pesos e runtime preparado por el usuario aliasocracy a partir del checkpoint JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid, un modelo de la familia Qwen4 con arquitectura de mezcla de expertos (35B de parametros totales y 3B activos, segun la nomenclatura A3B). El repositorio no contiene un modelo entrenado desde cero, sino un "runtime core" para el motor de inferencia Hyperflare (`flare`) de NVIDIA, compilado especificamente para el acelerador GB10 (`sm_121`) de la estacion DGX Spark.

El paquete esta configurado en paralelismo de tensores TP=2 (dos rangos), con una longitud de contexto declarada de 1.048.576 tokens, chunk de prefill de 4.096 tokens, hasta 32 peticiones concurrentes y decodificacion especulativa con anchuras de 1 a 8. El payload ocupa 46,0 GiB repartidos en 93 blobs, y el repositorio completo pesa 49,5 GB. Su interes radica en que permite desplegar un modelo MoE de 35B en cuantizacion NVFP4 sobre hardware GB10 con verificacion de firma Ed25519 del publicador antes de descargar los pesos complementarios.

La licencia declarada es Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye informacion sobre idiomas soportados, pipeline ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4, segun la nomenclatura del checkpoint base (35B-A3B); detalles internos no disponibles |
| Parametros totales | 35B (segun nomenclatura del checkpoint base) |
| Parametros activos | 3B (segun nomenclatura A3B del checkpoint base) |
| Longitud de contexto | 1.048.576 tokens (declarada en la configuracion del runtime) |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits de NVIDIA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Payload propietario de Hyperflare (`flare`): 93 blobs, 46,0 GiB, con firma Ed25519 del publicador; no se indica safetensors ni GGUF |

Parametros adicionales del runtime:

| Parametro | Valor |
|---|---|
| Hardware objetivo | NVIDIA GB10 (`sm_121`), rama `gb10` |
| Paralelismo de tensores | TP=2 (2 rangos) |
| Chunk de prefill | 4.096 tokens |
| Concurrencia maxima | 32 peticiones |
| Decodificacion especulativa | Anchuras 1, 2, 3, 4, 5, 6, 7 y 8 |
| Publicador / huella de clave | `aliasocracy` · `dc259b77079e483dca2e23214648330e383bfa25c159d0c57763b3189f4b52b2` |
| Tamano del repositorio | 49,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid, un checkpoint de la familia Qwen4 con arquitectura de mezcla de expertos: 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token. Esta relacion de activacion (en torno al 8,6 %) es la que hace viable servir un modelo de ese tamano en un unico nodo con memoria limitada, ya que el coste computacional por token se acerca al de un modelo denso de 3B mientras la capacidad representacional corresponde a un modelo de 35B. El checkpoint base esta cuantizado en NVFP4, el formato de punto flotante de 4 bits de NVIDIA con escalas por bloque.

El repositorio que nos ocupa no documenta el proceso de entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que si describe es la capa de runtime: un nucleo de Hyperflare (`flare`) para la rama `gb10` con TP=2, prefill en chunks de 4.096 tokens, hasta 32 peticiones concurrentes y decodificacion especulativa configurable con anchuras de 1 a 8. La decodificacion especulativa con multiples anchuras permite al motor elegir el grado de especulacion segun la carga y la aceptacion observada, lo que en modelos MoE pequenos en activacion suele traducirse en mejoras de throughput en generacion autoregresiva. Los pesos se distribuyen como 93 blobs firmados con Ed25519, y el cliente `flare` verifica la firma de `publisher.json` antes de descargar los blobs complementarios.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto declarada de 1.048.576 tokens, adecuada para documentos muy largos y conversaciones multi-turno extensas.
- Razonamiento y generacion de codigo: capacidades heredadas del checkpoint base Qwen4-35B-A3B, aunque no se documentan evaluaciones especificas en este repositorio.
- Servicio concurrente: hasta 32 peticiones simultaneas con prefill en chunks de 4.096 tokens.
- Decodificacion especulativa con anchuras de 1 a 8, orientada a reducir la latencia por token en generacion.
- Ejecucion en paralelo de tensores TP=2 sobre dos rangos, pensada para el nodo GB10.
- Verificacion criptografica de integridad y procedencia de los pesos mediante firma Ed25519 del publicador.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos en local: con 1.048.576 tokens de contexto, el modelo puede ingerir contratos, expedientes o bases de codigo completas en una sola pasada sin troceado agresivo, lo que resulta util en entornos con requisitos de confidencialidad donde no se quiere enviar el contenido a una API externa.
- Asistente de codigo sobre repositorios grandes: la ventana de contexto permite incluir varios ficheros y el historial de cambios en la misma peticion; el modelo puede responder preguntas de arquitectura o proponer parches con visibilidad del proyecto completo.
- Servicio de chat concurrente en un nodo DGX Spark: con 32 peticiones simultaneas y prefill en chunks de 4.096 tokens, el runtime esta dimensionado para atender a un equipo pequeno de desarrollo o investigacion desde un unico nodo GB10.
- Generacion de resumenes y extraccion de informacion sobre corpus largos: la combinacion de contexto de un millon de tokens y cuantizacion NVFP4 reduce el coste de memoria frente a un checkpoint en BF16, permitiendo mantener el corpus en memoria durante toda la sesion.
- Evaluacion de modelos MoE en hardware Blackwell de gama de escritorio: el paquete sirve como banco de pruebas para medir el efecto de la decodificacion especulativa (anchuras 1 a 8) y de TP=2 sobre latencia y throughput en `sm_121`.
- Despliegue con cadena de suministro verificada: la firma Ed25519 del publicador y la verificacion previa a la descarga de los blobs encajan en entornos donde se exige integridad y trazabilidad de los artefactos de modelo antes de ejecutarlos.
- Inferencia offline en entornos aislados: al ser un payload autocontenido de 46,0 GiB con runtime propio, puede instalarse en redes sin salida a Internet una vez descargado y verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload ocupa 46,0 GiB en 93 blobs, por lo que se necesita al menos esa cantidad de memoria agregada entre los dos rangos TP=2, mas el espacio de trabajo para KV cache, activaciones y buffers de prefill.
- GPU objetivo: NVIDIA GB10 (`sm_121`), es decir, la estacion NVIDIA DGX Spark. El paquete esta compilado para la rama `gb10` y no se declara compatibilidad con otras arquitecturas.
- Configuracion de ejecucion: TP=2 sobre dos rangos, invocando `flare run aliasocracy/Qwen4-35B-A3B-NVFP4-Hybrid-Flare-GB10-TP2 --hosts <PEER_HOST>`.
- Cabe en GPU de consumo: no disponible; el runtime esta dirigido a GB10 y no se documenta soporte para RTX 4090, RTX 5090 u otras tarjetas.
- Opciones de despliegue: Hyperflare (`flare`), el motor de inferencia de NVIDIA referenciado en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos propietario en blobs firmados no es directamente compatible con esos motores.
- Latencia y throughput estimados: no disponibles. La configuracion declara 32 peticiones concurrentes, prefill en chunks de 4.096 tokens y decodificacion especulativa con anchuras de 1 a 8, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aliasocracy/Qwen4-35B-A3B-NVFP4-Hybrid-Flare-GB10-TP2 | 35B totales / 3B activos | 1.048.576 tokens | NVFP4 | Apache 2.0 | Repositorio HF, runtime `flare` para GB10 |
| JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid | 35B totales / 3B activos | No disponible | NVFP4 | No disponible | Repositorio HF (checkpoint base) |
| Qwen4-35B-A3B (checkpoint original de la familia) | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita al checkpoint base y a la familia Qwen4 porque la informacion disponible no incluye datos de modelos de terceros con los que contrastar parametros, contexto, rendimiento ni licencia. No se dispone de cifras de benchmarks para ninguno de los modelos listados.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado de forma independiente, sino un empaquetado de runtime y pesos derivado de JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid; cualquier limitacion del checkpoint base se hereda.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El soporte de idiomas no esta declarado; no puede asumirse cobertura multilingue sin verificacion.
- El contexto de 1.048.576 tokens es una capacidad declarada en la configuracion del runtime; no se aportan mediciones de calidad de recuperacion en ventanas tan largas, donde es habitual la degradacion.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint base no declara su propia licencia en la informacion proporcionada, por lo que conviene verificarla antes de un despliegue en produccion.
- El formato de pesos es propietario de Hyperflare (93 blobs firmados) y esta atado a `sm_121` y a TP=2; no es portable a otros motores de inferencia ni a GPU sin esa arquitectura.
- El modelo esta cuantizado en NVFP4, una precision de 4 bits que puede degradar tareas sensibles a precision numerica como matematicas de varios pasos o generacion de codigo con requisitos estrictos de sintaxis; no se aportan evaluaciones que cuantifiquen esa perdida.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (18 de diciembre de 2026), sin historial de mantenimiento ni comunidad que lo valide.
- El campo `pipeline` no esta informado, por lo que la integracion automatica con herramientas de Hugging Face puede no funcionar.
- La ejecucion requiere aceptar el espacio de nombres del publicador (`aliasocracy`) y la licencia del modelo fuente en el primer arranque, lo que anade un paso manual al despliegue automatizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aliasocracy/Qwen4-35B-A3B-NVFP4-Hybrid-Flare-GB10-TP2
- Checkpoint base: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid
- Motor de inferencia Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
