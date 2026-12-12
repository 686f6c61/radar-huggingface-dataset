# Da7em/Golden-Inkling-2-Mini-8GB-GGUF

## Resumen

Golden-Inkling-2-Mini-8GB-GGUF es una cuantizacion GGUF del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con 26.070.385.152 parametros totales, publicada por el usuario Da7em. Su proposito es permitir la ejecucion de un modelo de 26B en GPUs de consumo con 8 GB de VRAM, manteniendo una ventana de contexto verificada de 65.536 tokens. Para ello, los expertos seleccionados se mantienen en RAM del host, ya que el conjunto completo de pesos no cabe en VRAM.

La publicacion ofrece dos niveles de cuantizacion: Turbo (IQ3, 12,5 GB) y Supersonic (IQ2S, 11,3 GB). Ambos conservan las 156 tensores LoopCore en F32 y emplean una importance matrix calibrada en diez idiomas (arabe, ingles, espanol, frances, hindi, japones, coreano, portugues, ruso y chino). El modelo esta verificado en Linux con llama.cpp b13032 o superior sobre una RTX 4070 Laptop GPU con 32 GiB de RAM de host.

Es relevante porque demuestra que un MoE de 26B puede servir respuestas con contexto largo y soporte de agentes en hardware modesto, a costa de una latencia de decodificacion en torno a 25-28 tok/s y de un consumo de RAM del host proximo a los 9,7 GiB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tensores LoopCore |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (verificada) |
| Tipos de cuantizacion | IQ3 (Turbo), IQ2S (Supersonic); tensores LoopCore en F32; KV cache Q4_0 |
| Idiomas soportados | arabe, ingles, espanol, frances, hindi, japones, coreano, portugues, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B parametros totales. La cuantizacion conserva integramente las 156 tensores LoopCore en F32, lo que preserva el componente recurrente o de bucle del modelo sin perdida de precision, mientras que el resto de pesos se comprime a IQ3 o IQ2S. La importance matrix se calibro sobre diez idiomas, lo que explica que las perdidas de perplejidad se midan por idioma en lugar de solo en ingles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La publicacion se limita a la cuantizacion y a la evidencia de ejecucion; los detalles de entrenamiento del modelo original no estan incluidos en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en diez idiomas, con verificacion explicita de respuesta en arabe.
- Razonamiento multi-paso con modo de razonamiento: en la prueba de contexto largo, Turbo genero 830 tokens de razonamiento y 1.213 tokens visibles sobre 2.048.
- Tool calling y function calling: las pruebas de llamada a herramienta y devolucion de resultado pasan en ambos niveles.
- Soporte de agentes: integracion documentada con Hermes Agent, con endpoints `/v1/models` y `/props` compatibles.
- Manejo de contexto largo: recuperacion correcta de seis identificadores en orden y suma exacta con objetivos de 8.192, 16.384, 32.768 y 63.100 tokens.
- Concurrencia: dos clientes simultaneos sobre una sola ranura funcionan en ambos niveles.
- Recuperacion ante desbordamiento: respuesta HTTP 400 y recuperacion 3/3 en ambos niveles.
- Capacidad multimodal: no disponible (el modelo es solo texto).

## Casos de uso

- Atencion al cliente automatizada: con 65.536 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta, ejecutandose en una GPU de 8 GB.
- Agentes de codigo en local: el soporte de tool calling y la integracion con Hermes Agent permiten encadenar llamadas a herramientas en un portatil con RTX 4070 sin depender de la nube.
- Analisis de documentos largos: la recuperacion verificada a 63.100 tokens lo hace apto para resumir o extraer datos de contratos, informes o expedientes que no caben en modelos de contexto corto.
- Asistente multilingue: cubre diez idiomas, incluidos arabe, hindi, japones y coreano, con perplejidades medidas por idioma, util para soporte en mercados diversos.
- Procesamiento por lotes en estaciones de trabajo: el nivel Supersonic, con 27,9-28,6 tok/s de decodificacion, sirve para tareas de extraccion o clasificacion donde prima el throughput sobre la calidad maxima.
- Entornos con RAM limitada pero GPU modesta: con 32 GiB de host y una GPU de 8 GB se obtiene un modelo de 26B operativo, adecuado para prototipado y evaluacion interna.
- Investigacion sobre cuantizacion: la publicacion incluye mediciones pareadas de perplejidad (WikiText-2, Global-10, arabe) que sirven para estudiar el impacto de IQ2S frente a IQ3.

## Benchmarks y rendimiento

| Medicion | Turbo IQ3 | Supersonic IQ2S | Unsloth UD-IQ3_XXS |
|---|---:|---:|---:|
| Bytes del fichero | 12.523.761.056 | 11.260.358.048 | 11.663.310.784 |
| Capas nucleo / contexto por defecto | 10 / 64K | 11 / 64K | no probado aqui |
| Perplejidad WikiText-2 (conjunto pareado) | 6,5718 | 6,7877 | no en ejecucion pareada |
| Perplejidad Global-10 (conjunto pareado) | 6,1068 | 6,2127 | no en ejecucion pareada |
| Perplejidad arabe independiente (conjunto pareado) | 7,3622 | 7,5090 | no en ejecucion pareada |
| Recuperacion historica 9 capas, 61.659 tokens (s) | no probado | 786,02 | 924,26 |

| Medicion de ejecucion | Turbo | Supersonic |
|---|---:|---:|
| Hermes por defecto: pruebas superadas | 6/6 | 6/6 |
| Segundos | 1281,70 | 1103,10 |
| VRAM pico usada / minima libre (MiB) | 7378 / 420 | 7255 / 543 |
| PSS pico / SwapPss (GiB) | 9,72 / 0,0 | 9,67 / 0,17 |
| Smoke seguro 9 capas: pico / libre (MiB) | 6663 / 1135 | 6248 / 1550 |

| Nivel / turno | Entrada / generado | Visibles / razonamiento / protocolo | Cuartiles de decodificacion (tok/s) |
|---|---:|---:|---:|
| Turbo / primero | 60.815 / 2048 | 1213 / 830 / 5 | 25,347; 24,763; 25,168; 25,33 |
| Supersonic / primero | 60.815 / 2048 | 0 / 2046 / 2 | 27,904; 28,352; 28,125; 28,038 |
| Turbo / replay bruto | 62.886 / 1024 | 505 / 514 / 5 | 25,163; 25,177; 25,222; 25,422 |
| Supersonic / replay bruto | 62.889 / 1024 | 603 / 416 / 5 | 28,108; 27,947; 27,651; 27,731 |

La comparacion pareada independiente midio un +2,813 % de perplejidad en ingles para Supersonic frente a Unsloth UD-IQ3_XXS; no es la misma ejecucion que la tabla pareada. Las diferencias por idioma no establecen significacion estadistica individual.

## Requisitos de hardware

- VRAM: 8 GB es suficiente; la VRAM pico medida es de 7.378 MiB (Turbo) y 7.255 MiB (Supersonic) sobre un dispositivo de 8.188 MiB, con 391 MiB reservados.
- RAM de host: 32 GiB recomendados; el PSS pico ronda los 9,7 GiB y los expertos seleccionados residen en RAM. Los sistemas con 16 GiB fisicos no estan probados.
- GPU verificada: RTX 4070 Laptop GPU. No hay verificacion publicada para A100, H100 u otras RTX; el requisito funcional es CUDA habilitado en llama.cpp.
- Sistema operativo: Linux verificado; Windows no probado. Almacenamiento NVMe recomendado y zram comprimida de 15,6 GiB en la configuracion de referencia.
- Despliegue: llama.cpp b13032 o superior con backend CUDA, mediante `llama-server` y los scripts `run_turbo_linux.sh` o `run_supersonic_linux.sh`. El modo `--mode 64k-safe` usa nueve capas nucleo.
- Latencia y throughput: decodificacion de 24,8-25,4 tok/s en Turbo y 27,7-28,6 tok/s en Supersonic. La prueba Hermes completa tardo 1.281,70 s (Turbo) y 1.103,10 s (Supersonic).
- Advertencia de ventana: en el primer turno cerca del limite, Supersonic genero 0 tokens visibles de 2.048, mientras que Turbo genero 1.213. Turbo es el nivel recomendado para contexto largo y agentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Golden Inkling-2-Mini Turbo IQ3 | 26B (MoE) | 65.536 | 6,5718 | Apache 2.0 | GGUF en HF |
| Golden Inkling-2-Mini Supersonic IQ2S | 26B (MoE) | 65.536 | 6,7877 | Apache 2.0 | GGUF en HF |
| Unsloth UD-IQ3_XXS | 26B (MoE) | no disponible | no en ejecucion pareada | Apache 2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini | 26B (MoE) | no disponible | no disponible | Apache 2.0 | pesos originales en HF |

La unica comparacion cuantitativa publicada es frente a Unsloth UD-IQ3_XXS: Supersonic presenta un +2,813 % de perplejidad en ingles y tarda 786,02 s frente a 924,26 s en la recuperacion de 61.659 tokens con nueve capas. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- El conjunto completo de pesos no cabe en VRAM: los expertos seleccionados se sirven desde RAM del host, lo que hace critica la memoria del sistema y la latencia de acceso.
- Supersonic puede devolver cero tokens visibles en turnos cercanos al limite de contexto (0 de 2.048 en la prueba registrada); no debe usarse como nivel por defecto para agentes o contexto largo.
- El replay de solo visibles falla en Supersonic (prueba "side request / resumed answer"), mientras que Turbo la supera.
- La verificacion se limita a una RTX 4070 Laptop GPU con 32 GiB de RAM en Linux; Windows y sistemas con 16 GiB fisicos no estan probados.
- Los lanzadores comprueban la version de compilacion (>= 13032), no que el binario tenga CUDA habilitado; hay que verificar `llama-server --version` y `ldd` antes de ejecutar.
- La importance matrix compartida es opcional para investigadores y no es necesaria para ejecutar los ficheros.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- Las diferencias de perplejidad por idioma no establecen significacion estadistica individual; la comparacion con Unsloth no es pareada.
- El numero de descargas (18) y de likes (0) indica una adopcion muy temprana; conviene validar el comportamiento en el caso de uso propio antes de produccion.
- Aunque la licencia es Apache 2.0, el modelo base y la cuantizacion deben revisarse por separado para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Da7em/Golden-Inkling-2-Mini-8GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- llama.cpp b13032: https://github.com/ggml-org/llama.cpp/releases/tag/b13032
- Documentacion de agentes del repo: AGENT_SETUP.md (incluido en el repositorio de Hugging Face)
