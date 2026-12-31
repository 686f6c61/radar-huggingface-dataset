# AXERA-TECH/MiniCPM5-2B-AX650-llama.cpp

## Resumen
MiniCPM5-2B-AX650-llama.cpp es una distribucion de MiniCPM5-2B, el modelo de lenguaje de 2.516.756.480 parametros desarrollado por OpenBMB, adaptada por AXERA-TECH para ejecutarse integramente en la NPU de los SoC AX650 y AX650N mediante el backend generico `ggml-axera` de llama.cpp. El problema que resuelve es la ejecucion de un LLM conversacional de unos 2.500 millones de parametros en hardware de borde (edge) sin delegar capas a la CPU.

La relevancia de esta publicacion es practica: es una adaptacion "Day-0" que consume el GGUF estandar de la comunidad sin reconversion propia, ejecuta el 100 % de la inferencia en NPU sin retorno a CPU y mantiene una degradacion de solo el 11,4 % en la velocidad de decodificacion a 8K de contexto, con un consumo de 2.699,6 MiB de CMM y 532,0 MiB de memoria del sistema anfitrion.

El repo incluye los pesos oficiales en cuantizacion Q8_0 (2,50 GiB), binarios ARM64 de llama.cpp (build `e0501bdf3`), scripts de arranque y benchmark, y se distribuye bajo licencia Apache-2.0. Su ambito declarado de idiomas es chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B; inferencia aqui via GGUF sobre llama.cpp / backend ggml-axera para NPU AX650) |
| Parametros totales | 2.516.756.480 (segun metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion verificada por el autor (`-c 8192`) |
| Tipos de cuantizacion | Q8_0 (unico peso publicado en el repo, 2,50 GiB) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (heredada de openbmb/MiniCPM5-2B) |
| Formato de pesos | GGUF (estandar de llama.cpp, compatible con backend ggml-axera) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna de MiniCPM5-2B (no se especifica si es Transformer denso, MoE o hibrido), ni el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Lo que si documenta esta ficha es la pila de ejecucion: el modelo se carga como GGUF estandar y se ejecuta con `llama.cpp` sobre el backend generico `ggml-axera`, compilado como version `e0501bdf3`, que mapea las operaciones al motor NPU del SoC en lugar de ejecutarlas en la CPU ARM.

El punto tecnico destacado en la model card no es una innovacion de entrenamiento del modelo, sino de despliegue: soporte nativo de GGUF sin conversion propietaria, ejecucion al 100 % en NPU sin fallback a CPU, y fidelidad numerica verificada en WikiText-2, con una divergencia KL media de 0,0017 y una relacion de perplejidad de 1,002x frente a la referencia de precision completa (en CPU, 0,0022 y 1,001x respectivamente sobre el mismo fichero).

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Servidor compatible con la API de OpenAI, lo que permite integrarlo como endpoint local de chat completions.
- Ejecucion en modo CLI de conversacion interactiva, completado puntual y benchmark.
- Soporte de dos instancias concurrentes de servidor (`NP=2 CTX=8192`).
- Ventana de contexto de 8.192 tokens con degradacion controlada de la velocidad de decodificacion.
- Multilenguaje limitado a chino e ingles.
- No se declara soporte de tool calling, function calling, agentes, modos de razonamiento extendido, vision ni audio en la informacion disponible.
- Precision de inferencia de 8 bits (Q8_0) con divergencia numerica minima respecto al modelo en alta precision.

## Casos de uso
- Asistente conversacional en dispositivo de borde: el servidor llama-server con `-c 8192` permite mantener una conversacion multi-turno de hasta 8K tokens completamente en la NPU, con un consumo de 2.699,6 MiB de CMM que deja mas de 1,1 GiB libres en una placa de 4 GiB.
- Sustitucion de servicios cloud en instalaciones locales: la compatibilidad con la API de OpenAI permite apuntar clientes existentes al puerto 8080 sin reescribir el cliente, utic cuando los datos no pueden salir del emplazamiento.
- Despliegue en camaras, pasarelas IoT y equipos de vision con SoC AX650N: al no requerir GPU ni fallback a CPU, el modelo cabe en un presupuesto de 532,0 MiB de memoria del sistema anfitrion y 532,0 MiB de RSS estable.
- Procesamiento de documentos largos en borde: con 8K de contexto y una caida de rendimiento de solo el 11,4 % a profundidad 7.680, es viable resumir o extraer informacion de contratos, informes y fichas tecnicas en local.
- Generacion de respuestas en tiempo cuasi real para interfaz por voz: la prefill de 509,2 tok/s (`pp512`) absorbe prompts largos con rapidez, aunque la decodificacion a 9,11 tok/s impone la latencia percibida.
- Laboratorio y evaluacion comparativa de rendimiento: los scripts `bench.sh` y `llama-perplexity` reproducon las metricas publicadas (pp512, tg128, KLD en WikiText-2), utiles para homologar placas AX650 antes de encargar un lote.
- Demo embebida multiusuario pequeña: con `NP=2 CTX=8192` se atienden dos sesiones concurrentes en la misma placa, adecuado para prototipos o estaciones de trabajo compartida.

## Benchmarks y rendimiento
Mediciones publicadas por AXERA-TECH sobre AX650N con 4 GiB de CMM, GGUF `MiniCPM5-2B-Q8_0.gguf` y build `e0501bdf3`:

| Prueba | Resultado |
|---|---|
| `llama-bench pp512` (`-ngl 99 -fa 1 -b 512 -ub 512`) | 509,2 tok/s |
| `llama-bench pp2048` | 480,9 tok/s |
| `llama-bench pp4096` | 414,1 tok/s |
| `llama-bench tg128` | 9,11 tok/s |
| Precision en WikiText-2 (Mean KLD vs. referencia) | 0,0017 (CPU, mismo fichero: 0,0022) |
| Relacion de perplejidad | 1,002x (CPU: 1,001x) |
| `-c 8192`, `-np 1`: CMM (`ΔCMM`) | 2.699,6 MiB |
| `-c 8192`, `-np 1`: VmRSS / VmHWM del anfitrion | 532,0 MiB / 533,5 MiB |
| Almacenamiento total (pesos + binarios) | ~2,6 GiB (recomendado ≥ 3,5 GiB libres) |

Caida de la decodificacion con la profundidad de contexto (`tg64`):

| Profundidad | Decode (tok/s) | Variacion relativa |
|---|---:|---:|
| d0 (contexto corto) | 9,12 | 100 % (referencia) |
| d4096 | 8,47 | -7,1 % |
| d7680 | 8,08 | -11,4 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- Placa necesaria: AX650 o AX650N (ARM64), con 4 GiB de CMM recomendados; la model card indica que con 2 GiB de memoria del sistema anfitrion se ejecuta con holgura.
- VRAM: no aplica; el presupuesto relevante es el CMM de la NPU, con 2.699,6 MiB ocupados en la configuracion `-c 8192 -np 1`.
- Consumo en placa: 532,0 MiB de RSS en el anfitrion (534,0 MiB de pico), dejando mas de 1,1 GiB de margen en una placa de 4 GiB.
- Almacenamiento: ~2,6 GiB para pesos y binarios; se recomienda reservar al menos 3,5 GiB libres.
- No cabe en GPU de consumo ni es su objetivo: requiere el motor NPU del SoC AX650/650N; las GPUs (A100, H100, RTX 4090) no son plataforma soportada por este repositorio.
- Despliegue: llama.cpp con backend `ggml-axera` (binarios `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench`, `llama-perplexity`); scripts `run.sh` y `bench.sh`; dependencias limitadas a `/soc/lib`, con `LD_LIBRARY_PATH` configurado por los scripts.
- Latencia y throughput medidos: prompt processing de 509,2 tok/s (`pp512`) y 414,1 tok/s (`pp4096`); generacion de 9,11 tok/s (`tg128`), bajando a 8,08 tok/s a profundidad 7.680.
- Multiplo de instancias: `NP=2 CTX=8192` para dos peticiones concurrentes.
- Apagado seguro: usar `Ctrl+C` (SIGINT) para liberar recursos de NPU y CMM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma / formato | Rendimiento documentado |
|---|---|---|---|---|---|
| MiniCPM5-2B-AX650-llama.cpp | 2.516.756.480 | 8.192 | Apache-2.0 | NPU AX650/AX650N, GGUF via llama.cpp + ggml-axera | 509,2 tok/s pp512; 9,11 tok/s tg128 en AX650N |
| openbmb/MiniCPM5-2B (base) | 2.516.756.480 | no disponible | Apache-2.0 | GPU/CPU segun framework del upstream | no disponible en esta informacion; solo se cita KLD 0,0022 / PPL 1,001x en CPU con el mismo GGUF |
| llama.cpp con backend CPU ARM (mismo GGUF) | 2.516.756.480 | segun configuracion local | Apache-2.0 | CPU ARM64 | Referencia de precision citada (KLD 0,0022); throughput no disponible |
| Otros modelos de ~2-3B para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria en placas AX650, ni de cifras de benchmarks de calidad para establecer una comparacion de rendimiento mas alla de la precision numerica.

## Limitaciones y advertencias
- Idiomas: solo chino e ingles; no hay declaracion de soporte para castellano ni otros idiomas. Se desaconseja su uso en produccion para otras lenguas sin evaluacion previa.
- Arquitectura y entrenamiento no documentados en esta ficha: no se puede valorar composicion del dataset ni sesgos derivados del entrenamiento.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni resultados de benchmarks de razonamiento; en un modelo de ~2,5B cabe esperar menor fiabilidad que en modelos mayores y requiere validacion en tareas criticas.
- Throughput limitado: 9,11 tok/s de decodificacion en `tg128` (8,08 tok/s a profundidad 7.680) implica respuestas lentas perceptualmente; no es adecuado para casos de uso que exijan decenas de tokens por segundo.
- Contexto maximo verificado de 8.192 tokens: no hay evidencia en el repo de ventanas mayores.
- Dependencia de hardware especifica: los binarios son ARM64 para AX650/AX650N y el paquete asume `/soc/lib`; no es portable a otras NPUs ni a GPU sin recompilar o sustituir la pila.
- Unica cuantizacion publicada: Q8_0 (2,50 GiB); no se ofrecen variantes de menor precision para reducir el consumo de CMM o de almacenamiento.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; deben conservarse los avisos de copyright y el fichero LICENSE, y verificar las obligaciones heredadas del modelo base openbmb/MiniCPM5-2B.
- Gestion de recursos: el proceso debe terminarse con SIGINT para liberar memoria CMM y recursos de NPU; un cierre forzado puede dejar el dispositivo en estado inconsistente.
- Sin soporte declarado de tool calling, agentes, vision o audio: no plantear arquitecturas que dependan de esas capacidades.
- Repositorio recien publicado (0 descargas y 0 likes en el momento de la consulta) y sin validacion independiente de terceros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM5-2B-AX650-llama.cpp
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Licencia Apache-2.0 en el repositorio: https://huggingface.co/AXERA-TECH/MiniCPM5-2B-AX650-llama.cpp/blob/main/LICENSE
- Ficha del modelo base (referencia de pesos `MiniCPM5-2B-Q8_0.gguf`): https://huggingface.co/AXERA-TECH/MiniCPM5-2B-AX650-llama.cpp/tree/main
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
