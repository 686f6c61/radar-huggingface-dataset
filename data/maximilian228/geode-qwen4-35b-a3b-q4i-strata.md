# Maximilian228/Geode-Qwen4-35B-A3B-q4i-Strata

## Resumen

Geode-Qwen4-35B-A3B-q4i-Strata es un paquete de pesos cuantizados en 4 bits del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros con 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen. Este repositorio, publicado por Maximilian228 bajo el paraguas del proyecto Geode, no reentrena ni modifica los pesos: toma la cuantizacion q4i GPTQ de Geode y la reempaqueta en el formato de ficheros que espera Strata NVFP4, un fork del motor Strata orientado a tarjetas NVIDIA.

El interes practico del paquete es que permite ejecutar un modelo MoE multimodal de 35B con una ventana de contexto de hasta 524.288 tokens en tarjetas consumer de tan solo 8 GB de VRAM, apoyandose en RAM del sistema y en streaming desde SSD NVMe. El truco esta en la combinacion de expertos enrutados cuantizados a 4 bits (18,12 GB), una tabla n-gram de 20B en FP8 (20,48 GB) leida bajo demanda y un encoder de vision BF16 de 0,90 GB, todo orquestado por el planificador de Strata.

El modelo cubre texto e imagen (pipeline image-text-to-text), soporta las APIs de OpenAI y Anthropic a traves del servidor de Strata y esta pensado para despliegues locales en Windows. La licencia es Apache 2.0, heredada de Qwen4, aunque conviene revisar la cadena de dependencias porque el drafter DFlash2 referenciado no se redistribuye por falta de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion densa), capa MTP y encoder de vision |
| Parametros totales | 20.480.458.752 (segun safetensors del repo); el modelo base se anuncia como 35B MoE con 3B activos y tabla n-gram de 20B |
| Parametros activos | 3B por token (modelo base) |
| Longitud de contexto | Hasta 524.288 tokens (262.144 o 65.536 en configuraciones de RAM reducida) |
| Tipos de cuantizacion | q4i GPTQ (4 bits, bloques de 16 valores con escala FP8 con signo), Q8_0 en MTP denso, FP8 en tabla n-gram, BF16 en embeddings y vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Layout propio de Strata NVFP4 (`pack/*.bin`), GGUF (dense, tabla n-gram, embeddings, vision, MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 3.000 millones de parametros activos por token y una arquitectura de atencion hibrida que combina DeltaNet con atencion densa. Incluye una capa de decodificacion especulativa MTP (multi-token prediction) y un encoder de vision independiente que se carga como `mmproj` en BF16/F32. Sobre esa base, Geode aplica una cuantizacion GPTQ de 4 bits con bloques de 16 valores y una escala FP8 con signo por matriz, y separa los tensores en tres grupos: expertos enrutados (18,12 GB), tensores densos (0,81 GB) y tabla n-gram de 20B en FP8 (20,48 GB).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO, ya que la model card del repositorio solo documenta el proceso de cuantizacion y empaquetado, no el entrenamiento del modelo base. La innovacion tecnica destacable es el diseno del motor Strata: mantiene los expertos en RAM o en SSD, cachea en VRAM los mas usados segun un perfil (`expert-profile-40x256.bin`), streamea el K/V cache desde RAM fijada cuando hay 60 GB o mas, y elige automaticamente entre el drafter DFlash2 (solo en tarjetas de 30 GB o mas, descargado aparte) y la capa MTP para el resto.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 524.288 tokens).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con hasta 4.096 tokens de imagen en GPU o 1.024 en CPU.
- Generacion de codigo, con soporte de tool calling a traves de la API compatible con OpenAI y Anthropic.
- Razonamiento multi-paso y uso como agente, apoyado en la capa MTP y en la decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada (los benchmarks de velocidad citan ingles, codigo y ucraniano, pero no se detalla la cobertura linguistica).
- Modo de decodificacion especulativa con DFlash2 o MTP segun hardware.
- Mascara de rechazo opcional (`refusal/refusal.gguf`) para filtrar contenido.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo con GPU consumer: el modelo cabe en 8 GB de VRAM con 32 GB de RAM y expone la API de OpenAI, por lo que se integra directamente en editores y pipelines de CI/CD sin depender de la nube.
- Analisis de documentos largos con imagenes: gracias a los 524.288 tokens de contexto y al encoder de vision, se pueden procesar manuales, informes o contratos escaneados en una sola pasada.
- Agente autonomo con tool calling: la API compatible con Anthropic permite conectarlo a Claude Code y a frameworks de agentes que ya hablan ese protocolo.
- Atencion al cliente automatizada en local: el contexto largo mantiene el historial completo de conversaciones multi-turno sin truncar, y la mascara de rechazo ayuda a contener respuestas fuera de politica.
- Procesamiento de imagenes medicas o tecnicas en entornos con requisitos de soberania del dato: al ejecutarse en hardware propio, no hay envio de informacion a terceros.
- Generacion de codigo en produccion con verificación: el soporte de decodificacion especulativa (352-879 tok/s segun hardware) permite iterar rapido sobre sugerencias y validarlas con tests.
- Investigacion sobre cuantizacion y motores de inferencia: el repositorio documenta con detalle el layout de ficheros, los planes por hardware y las metricas, lo que lo convierte en una referencia para estudiar MoE en consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye metricas de velocidad de inferencia:

| PC (tarjeta, RAM) | Contexto | Drafting | Decode tok/s (en / code / uk) | Prompt tok/s (43K) |
|---|---:|---|---:|---:|
| RTX 5090 32 GB, 128 GB | 524.288 | DFlash2 + MTP | 564 / 879 / 424 | 17.594 |
| 16 GB sm_89 (RTX 40), 64 GB | 524.288 | MTP 2 | 352 / 387 / 397 | 10.988 |
| 12 GB sm_86 (RTX 30), 64 GB | 524.288 | MTP 2 | 348 / 376 / 383 | 10.443 |
| 8 GB sm_89 (RTX 40), 64 GB | 524.288 | MTP 2 | 220 / 288 / 265 | 4.841 |
| 6 GB sm_75 (RTX 20), 64 GB | 524.288 | MTP 2 | 151 / 172 / 186 | 7.438 |
| 12 GB sm_86 (RTX 30), 32 GB | 524.288 | MTP 2 | 139 / 154 / 180 | 1.809 |
| 8 GB sm_86 (RTX 30), 32 GB | 262.144 | MTP 2 | 123 / 144 / 147 | 7.575 |
| RTX 4060 Laptop 8 GB, 64 GB | 524.288 | MTP 2 | 113-118 | ~1.800-2.000 |

## Requisitos de hardware

- VRAM minima: 6 GB para arrancar, 8 GB recomendado; por debajo de 6 GB el instalador rechaza la configuracion.
- RAM del sistema: 32 GB minimo (con 6 GB de VRAM solo soporta 65.536 tokens de contexto), 48-64 GB recomendado, 128 GB para el maximo rendimiento.
- Almacenamiento: SSD NVMe obligatorio, ya que la tabla n-gram de 20,48 GB se lee bajo demanda; con `--ple-io ram` se mantiene en RAM (19 GB, 1-3% mas rapido en RTX 5090).
- GPU recomendadas: RTX 5090 (30 GB+) para DFlash2 y maximo throughput; RTX 4090/4080 (16 GB) y RTX 3090/3080 (12 GB) para contexto completo con 64 GB de RAM; RTX 4060 Laptop 8 GB funciona con 64 GB de RAM.
- Cabe en GPU consumer: si, desde 6 GB de VRAM con las limitaciones de contexto indicadas.
- Opciones de despliegue: motor Strata NVFP4 (fork de sergqwer) con servidor compatible con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), pagina de chat en `http://127.0.0.1:8080/`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este layout.
- Latencia y throughput: ver tabla de la seccion anterior; el prompt processing a 43K tokens oscila entre 1.809 y 17.594 tok/s segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Geode-Qwen4-35B-A3B-q4i-Strata | 35B MoE (3B activos) + 20B n-gram | 524.288 | Apache 2.0 | Hugging Face, requiere motor Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Maximilian228/Geode-Qwen4-35B-A3B (q4i GPTQ) | 35B MoE (3B activos) | No disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | No disponible | No disponible | Sin licencia declarada | Hugging Face, no redistribuido |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y sin validacion comunitaria.
- El layout de pesos es propietario del motor Strata NVFP4; no es cargable directamente en llama.cpp, vLLM, Ollama ni TGI sin conversion adicional.
- El rendimiento depende criticamente del hardware: en configuraciones de 6 GB de VRAM y 32 GB de RAM el instalador rechaza el arranque por rendimiento insuficiente (~30 tok/s y menos de 10 GB de RAM libres).
- La tabla n-gram de 20,48 GB se lee desde SSD; en discos no NVMe el rendimiento se degrada de forma notable.
- El drafter DFlash2 no se redistribuye por falta de licencia declarada en el repositorio de RadixArk, lo que introduce una dependencia externa con incertidumbre legal para uso comercial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura linguistica real del modelo base.
- La mascara de rechazo es opcional; sin ella no hay garantia de filtrado de contenido.
- La licencia Apache 2.0 se hereda de Qwen4, pero conviene verificar la cadena completa de dependencias (Geode, Strata, DFlash2) antes de un despliegue comercial.
- El modelo base Qwen4-35B-A3B no tiene ficha de entrenamiento en la informacion proporcionada, por lo que no se pueden evaluar sesgos de dataset ni composicion de datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B-q4i-Strata
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion q4i GPTQ de Geode: https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B
- Motor Strata NVFP4: https://github.com/sergqwer/strata-nvfp4
- Releases de Strata NVFP4: https://github.com/sergqwer/strata-nvfp4/releases/latest
- Drafter DFlash2 (no redistribuido): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
