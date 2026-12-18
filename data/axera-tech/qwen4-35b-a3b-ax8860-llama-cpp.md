# AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen4-35B-A3B-AX8860-llama.cpp es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), adaptada por AXERA-TECH para ejecutarse sobre los aceleradores NPU AX8860 y AX8860P mediante una extension de ggml denominada ggml-axera. El modelo base es un transformer de tipo Mixture-of-Experts con 256 expertos y 8 activos por token, con una longitud de contexto maxima de 256K y soporte de entrada de texto e imagen (pipeline image-text-to-text).

El paquete incluye decodificacion especulativa sin perdida denominada DFlash2, ejecutada sobre la NPU, junto con servicio compatible con la API de OpenAI, concurrencia de 1 a 8 usuarios, cache de prefijos multi-turno basada en LCP y carga directa de un unico GGUF en memoria CMM. Segun las mediciones del autor en placa AX8860P, el modelo alcanza 208,5 t/s en matematicas, 154,0 t/s en codigo y 122-150 t/s en llamadas a herramientas de agente con decodificacion especulativa activada, y prefill de 3.155 t/s a 4K y 1.678 t/s a 255K.

Su relevancia actual radica en que demuestra la ejecucion de un MoE de gran tamano (56,4 mil millones de parametros totales en los metadatos del Hub) sobre hardware NPU de borde con cuantizacion nvfp4 y sin perdida de calidad, reduciendo el paquete de 70,2 GB a 49,3 GB al eliminar los ficheros .bin offline y manteniendo un pico de memoria del sistema operativo de 1,72 GiB en carga en frio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 256 expertos, 8 activos por token |
| Parametros totales | 56.376.731.520 (metadatos del Hub); 35B-A3B en el nombre del modelo base |
| Parametros activos | 8 expertos activos por token (A3B, aproximadamente 3 mil millones activos) |
| Longitud de contexto | Hasta 256K tokens (262.144); 32K por defecto en perfil single-user; 128K en perfiles multi-usuario |
| Tipos de cuantizacion | nvfp4 (cuantizacion NPU de 4 bits); GGUF |
| Idiomas soportados | zh, en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (unico fichero, carga directa en CMM); llama.cpp / ggml-axera |
| Pipeline | image-text-to-text (texto + imagen) |
| Tamano del repositorio | 71,9 GB (paquete tras eliminar .bin offline: 49,3 GB) |
| Concurrencia | 1 a 8 usuarios (`-np 1/4/8`) |
| Decodificacion especulativa | DFlash2 sobre NPU (block_size=8, n_max=7), sin perdida |
| SDK requerido | AX8860 / AX8860P, SDK V0.9.0+ (verificado en V0.12.0) |
| Descargas / likes | 7.700 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 256 expertos y 8 activos por token, disenado para mantener un coste de computo por token cercano al de un modelo de aproximadamente 3 mil millones de parametros activos mientras almacena 56,4 mil millones de parametros totales en los metadatos del Hub. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, por lo que esos datos deben considerarse no disponibles en la informacion proporcionada.

La innovacion tecnica principal de esta distribucion es la integracion con la NPU AX8860 mediante ggml-axera, que permite ejecutar kernels especificos en la NPU: un Draft kernel de 5 capas (aproximadamente 3,2 ms) que propone 7 tokens por paso y un kernel Verify8 fusionado de 40 capas que valida 8 posiciones en paralelo. Este esquema de decodificacion especulativa DFlash2, basado en RadixArk/Qwen4-35B-A3B-Dflash2, se presenta como sin perdida y con 0 memoria adicional. Ademas, el paquete implementa cache de prefijos multi-turno basada en LCP (longest common prefix), con puntos de control de 61,6 MiB que reducen el TTFT de 10,1 s a 590 ms en un contexto de 23,5K, y una tabla de embeddings n-gram (PLE) de 20,3 GiB que puede cargarse en CMM o dejarse en la cache de paginas del SSD mediante `GGML_AXERA_Q4E_PLE_CMM=0`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (desactivado por defecto con `--reasoning off`, activable con `auto`).
- Generacion de codigo, incluyendo generacion de SVG animado y codigo de 1K tokens en contextos de 128K y 255K.
- Matematicas y derivaciones simbolicas (por ejemplo, series de Maclaurin y calculo de limites).
- Comprension de imagen junto con texto (pipeline image-text-to-text), con ejemplo de inferencia sobre `bus.jpg`.
- Soporte de tool calling / function calling con gramatica restringida (`tools + grammar=1`), con velocidades de 122-150 t/s segun temperatura.
- Razonamiento agentico multi-paso orientado a Coding Agent.
- Capacidades multilingues limitadas a chino (zh) e ingles (en) segun la model card.
- Servicio compatible con la API de OpenAI (`/v1/chat/completions`) con concurrencia de 1 a 8 usuarios.
- Cache de prefijos multi-turno (LCP) para reducir latencia en conversaciones largas y agentes de codigo.
- Contexto extendido hasta 256K tokens con recuperacion tipo "aguja en un pajar" del 100% entre 31K y 200K.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en chino e ingles con hasta 128K-256K tokens de contexto, y la cache de prefijos LCP reduce el TTFT en continuaciones de conversaciones largas (de 10,1 s a 590 ms en 23,5K tokens), lo que hace viable mantener historiales extensos sin penalizacion de latencia.
- Agente de programacion autonomo: con tool calling y gramatica restringida, el modelo alcanza 122-150 t/s en llamadas a herramientas, lo que permite integrarlo en bucles de agente que editan codigo, ejecutan comandos y verifican resultados en un flujo de CI/CD o en un entorno de desarrollo asistido.
- Asistente de matematicas y derivaciones tecnicas: con DFlash2 activado alcanza 208,5 t/s en derivaciones simbolicas, adecuado para herramientas interactivas de resolucion de problemas paso a paso donde la latencia percibida es critica.
- Generacion de codigo en produccion: soporta contextos de 128K y 255K con velocidades de 112,5 y 85,5 t/s respectivamente, lo que permite generar ficheros completos o parches sobre repositorios extensos sin truncar el contexto.
- Analisis de documentos e imagenes en el borde: al ser un modelo image-text-to-text ejecutable en NPU AX8860, puede procesar capturas, diagramas o imagenes junto con texto en entornos sin GPU dedicada, por ejemplo en inspeccion industrial o lectura de formularios.
- Servicio multi-usuario de bajo coste: con `NP=4` el modelo agrega 343-388 t/s (87-102 t/s por usuario) y con `NP=8` entre 206 y 372 t/s, lo que permite desplegar un endpoint compartido para equipos pequenos sobre una unica placa AX8860P.
- Recuperacion sobre corpus extensos: con 256K de contexto y 100% de recall en la prueba de aguja en un pajar entre 31K y 200K, es adecuado para preguntas y respuestas sobre documentacion tecnica o legal de gran extension.
- Despliegue en entornos con memoria limitada: la carga directa del GGUF en CMM con `PLE_CMM=0` reduce el pico de memoria del sistema operativo a 1,72 GiB y el tiempo de arranque en frio a 14,9-20 s, util en dispositivos de borde con RAM restringida.

## Benchmarks y rendimiento

Los siguientes datos provienen de las mediciones del autor en placa AX8860P (4 nucleos NPU, SDK V0.12.0, `--jinja --reasoning off`, temperatura 0,0 salvo indicacion). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras corresponden a pruebas de velocidad de inferencia y calidad de decodificacion especulativa.

Rendimiento de decodificacion especulativa DFlash2 frente a decodificacion nativa:

| Escenario | Sin especulacion | DFlash2 | Mejora / tasa de aceptacion |
|---|---:|---:|---|
| Matematicas (serie de Maclaurin) | 61,3 t/s | 208,5 t/s | 3,40x (83,6%, 1.138 tokens) |
| Codigo (SVG animado) | 61,6 t/s | 154,0 t/s | 2,50x (58,9%, 1.024 tokens) |
| Preguntas tecnicas en chino | 62,5 t/s | 113,6 t/s | 1,82x (38,1%, 512 tokens) |
| Prosa tecnica en ingles | 62,0 t/s | 63,2 t/s | 1,02x (15,6%, 512 tokens) |

Llamadas a herramientas y contexto largo con DFlash2:

| Escenario | Configuracion | Decodificacion | Nota |
|---|---|---:|---|
| Coding Agent, tool calling | `tools + grammar=1, temp=0.0` | 150,2 t/s | 38,3 ms por turno |
| Coding Agent, tool calling | `tools + grammar=1, temp=0.2` | 133,7 t/s | 38,2 ms por turno |
| Coding Agent, tool calling | `tools + grammar=1, temp=1.0` | 122,3 t/s | 37,9 ms por turno |
| Codigo de 1K en contexto 128K / 255K | `temp=0.0` | 112,5 / 85,5 t/s | 42-50 ms por paso |

Prefill y decodificacion base sin especulacion:

| Longitud de prompt | Tokens | Prefill | Decode (llama-server / llama-completion) |
|---|---:|---:|---:|
| Corto | 5-6 | no disponible | 62,5 / 61,1 t/s |
| 4K | 3.908 | 3.155,5 t/s | 59,5 / 60,6 t/s |
| 8K | 7.816 | 3.002,5 t/s | 59,6 / 59,1 t/s |
| 32K | 30.936 | 2.525,8 t/s | 59,6 / 58,9 t/s |

Prefill con servicio de 256K completo (DFlash2 + vision + `PLE_CMM=auto`, CMM 47,1 / 49,2 GB):

| Contexto | 8K | 16K | 32K | 64K | 128K | 200K | 255K |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prefill | 2.615 t/s | 2.552 t/s | 2.380 t/s | 2.184 t/s | 1.961 t/s | 1.767 t/s | 1.678 t/s |

Otros datos medidos: concurrencia 4 con `-np 4` agrega 343-388 t/s (87-102 t/s por usuario); concurrencia 8 con `-np 8` agrega 206-372 t/s (181 t/s en regimen estable sin especulacion); el KV cache de 256K ocupa 5,2 GB; el arranque en frio es de 14,9 s con `llama-completion` y 20,0 s con `run.sh -s` en modo `PLE_CMM=0`.

## Requisitos de hardware

- Acelerador obligatorio: NPU AX8860 o AX8860P (4 nucleos NPU). El modelo no esta pensado para ejecutarse en GPU convencional; los kernels son especificos de ggml-axera.
- SDK: V0.9.0 o superior, verificado en V0.12.0.
- Memoria CMM: 47,1 / 49,2 GB en servicio de 256K completo (quedan 2,06 GB libres); 28 GB CMM en el perfil `multi-8-256k`; 20,3 GiB adicionales si se mantiene la tabla de embeddings n-gram PLE en CMM.
- Memoria del sistema operativo: pico de 1,72 GiB en carga en frio con `PLE_CMM=0`.
- Almacenamiento: 71,9 GB de repositorio en el Hub; 49,3 GB tras eliminar los ficheros .bin offline; puntos de control LCP de 61,6 MiB cada uno.
- Opciones de despliegue: `llama.cpp` con ggml-axera (`run.sh`, `llama-server`, `llama-completion`), servicio compatible con OpenAI en el puerto 8080, y `ax-model-manager` >= v0.8.5 (v0.8.6 anade Web UI para cambiar `PLE_CMM`) con cinco perfiles predefinidos (`default`, `single-128k-think`, `multi-4`, `multi-8`, `multi-8-256k`).
- No cabe en GPU de consumo (RTX 4090, etc.) porque la implementacion depende de la NPU AX8860; no se proporcionan datos de despliegue en GPU NVIDIA en la informacion disponible.
- Latencia y throughput: 62,5 t/s nativos en decodificacion corta, hasta 208,5 t/s con DFlash2, 3.155 t/s de prefill a 4K, TTFT de 590 ms en continuacion de 23,5K con LCP y 7,5-8,3 ms de recuperacion a 64K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comparativas publicadas por el autor frente a otros modelos en la informacion proporcionada. La tabla siguiente recoge unicamente los datos disponibles del modelo base y de la distribucion, marcando como "no disponible" cualquier comparacion no documentada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-AX8860-llama.cpp (este) | 56,4B totales / ~3B activos (8 de 256 expertos) | 256K | no disponible | Hugging Face, GGUF para NPU AX8860 | DFlash2, tool calling, vision, 1-8 usuarios |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B segun nombre | no disponible en la informacion | no disponible | Hugging Face | Modelo base sin cuantizar para NPU |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Hugging Face | Modelo draft de especulacion usado por DFlash2 |

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; antes de un uso comercial es imprescindible verificar los terminos del modelo base Qwen/Qwen4-35B-A3B y de la distribucion de AXERA-TECH.
- El modelo solo declara soporte para chino (zh) e ingles (en); el rendimiento en castellano u otros idiomas no esta documentado.
- La decodificacion especulativa DFlash2 muestra una mejora marginal en prosa tecnica en ingles (1,02x, tasa de aceptacion del 15,6%), por lo que en ese caso el beneficio practico es minimo.
- Los benchmarks publicados miden velocidad de inferencia, no calidad de respuesta; no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de alucinacion en la informacion disponible.
- El modelo depende de hardware especifico (NPU AX8860 / AX8860P) y SDK V0.9.0+; no es portable a GPU o CPU convencionales con esta distribucion.
- El perfil por defecto desactiva el modo de razonamiento (`--reasoning off`); los datos de rendimiento con thinking activado no se incluyen en la model card.
- El servicio de 256K completo consume 47,1 / 49,2 GB de CMM, dejando solo 2,06 GB libres, lo que limita la ejecucion de otros procesos en la misma placa.
- El repositorio del Hub no incluye permisos de ejecucion en los ficheros descargados; los scripts deben invocarse con `sh`.
- El paquete se distribuye en cuantizacion nvfp4 de 4 bits; no se documenta la degradacion de calidad respecto al modelo base en precision completa.
- El modelo base Qwen4-35B-A3B y la distribucion tienen fechas de creacion y actualizacion en 2026 segun los metadatos del Hub, por lo que la informacion disponible puede no estar consolidada.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft de especulacion: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- ax-model-manager: https://github.com/AXERA-TECH/ax-model-manager
- README en ingles: README_EN.md (referenciado en la model card del repositorio)
