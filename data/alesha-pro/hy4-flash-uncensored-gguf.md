# alesha-pro/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash Uncensored GGUF es una cuantización en formato GGUF del modelo Hy4-flash de Tencent, un transformer de mezcla de expertos (MoE) de 222.679.844.717 parámetros, con ventana de contexto de 262.144 tokens y capacidad de entrada de imagen. El trabajo lo publica el usuario alesha-pro y combina cuantizaciones de terceros (AngelSlim para la Q3_K y los archivos de Engram, AtomicChat para los expertos en IQ2_XXS) con un vector de rechazo propio denominado `Hy4-flash-refusal-directions.bin` que permite ejecutar una variante "uncensored" mediante la eliminación de direcciones de rechazo en el flujo residual.

El interés de esta ficha radica en que empaqueta un modelo de 220B en configuraciones que caben en 1, 2 o 4 tarjetas RTX 3090 de 24 GB, empleando decodificación especulativa MTP, una tabla Engram que puede residir en NVMe y un motor de inferencia específico (Project Maya, rama `hy4-flash`). No es cargable con llama.cpp estándar. La cuantización Q3_K ocupa 150 GB en dos archivos y la IQ2_XXS 115 GB; el repo completo suma 201,7 GB.

Es relevante ahora porque demuestra que un MoE de 220B con contexto de 256K y visión puede servirse en hardware de consumo Ampere (arquitectura sm_86) con rendimientos de entre 37 y 251 tokens/s según el número de GPU, a costa de renunciar al motor estándar y de aplicar una modificación de comportamiento que altera la distribución de salida (KL mediana de 0,014 frente al modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas MTP (multi-token prediction), hyper-connection de cuatro flujos y tabla Engram; torre de visión independiente (mmproj) |
| Parametros totales | 222.679.844.717 (metadatos del Hub) |
| Parametros activos | no disponible (la model card indica 123 tensores de expertos enrutados en las capas 1 a 41, sin cifra de activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3_K (expertos Q3_K/Q4_K, atención Q8_0, capa MTP Q3_K/Q8_0), IQ2_XXS (expertos), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (derivada de Apache 2.0 con términos adicionales en la sección 10 para grandes empresas de Model-as-a-Service) |
| Formato de pesos | GGUF (dos archivos por set: tronco y tabla Engram), mmproj BF16 para visión, vector de abliteración en `.bin` propietario (`HY4F_ABLATE`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Tencent con 222.679.844.717 parámetros, atención y capas de predicción multi-token (MTP). La model card describe "hyper-connection streams" (cuatro flujos por capa, según el vector de rechazo que almacena direcciones por cada flujo) y una tabla Engram separada que se empaqueta como segundo archivo GGUF de 63,4 GB. La capa MTP identificada es `blk.42` con 21 tensores, requantizada en esta distribución de BF16 a Q3_K/Q8_0/F32 para que quepa junto a la ventana de 256K en tarjetas de 24 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La modificación "uncensored" no reentrena pesos: el autor indica que los pesos son los originales y que el vector `Hy4-flash-refusal-directions.bin` contiene direcciones de rechazo para cada capa y cada uno de los cuatro flujos de hyper-connection, que el motor proyecta fuera del flujo residual durante la inferencia. La activación se controla con la variable `HY4F_ABLATE`; eliminarla recupera el modelo original. El autor reporta que, en texto largo, el token superior coincide con el modelo base en el 85,7 % de las posiciones (dos ejecuciones del modelo base coinciden entre sí en el 88,3 %) y que la KL mediana es de 0,014.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Entrada de imagen (pipeline `image-text-to-text`) mediante la torre de visión en BF16 (`mmproj-Hy4-flash-bf16.gguf`).
- Decodificación especulativa mediante la capa MTP (`blk.42`), que acelera la generación.
- Modo de razonamiento ("thinking") conmutable: la model card distingue resultados con "thinking off" y "thinking on".
- Mezcla de expertos con enrutamiento por capas 1 a 41 y perfil de calor de expertos incluido (`routing-profile*.txt`).
- API de chat compatible con OpenAI en `/v1` a través del servidor de Project Maya.
- Variante "uncensored" mediante proyección de direcciones de rechazo fuera del flujo residual.
- Ejecución con tabla Engram en NVMe (`HY4F_ENGRAM_IO=direct`) para reducir el uso de RAM.
- No se documentan capacidades de tool calling, function calling, agentes ni audio en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 220B en estaciones de trabajo con 2 o 4 RTX 3090: el reparto en dos archivos (tronco de 86,2 GB y Engram de 63,4 GB) y los configs incluidos (`configs/hy4f-2gpu.json`, `hy4f-1gpu-iq2-nvme.json`) permiten levantar el servidor con 70-104 tokens/s en 2 tarjetas o 37-54 tokens/s en 1 tarjeta con Q3_K, sin depender de GPUs de centro de datos.
- Procesamiento de documentos extensos: los 262.144 tokens de contexto permiten pasar libros técnicos, expedientes o bases de código completas en una sola petición, con el modo Engram en NVMe para no exceder la RAM del equipo.
- Análisis de imagen con descripción textual: la torre de visión BF16 y el pipeline `image-text-to-text` habilitan tareas de captioning, extracción de información de capturas o revisión de diagramas en un flujo local.
- Sustitución de endpoint de chat compatible con OpenAI: el servidor de Project Maya expone `/v1`, de modo que herramientas que ya hablan el protocolo de OpenAI pueden apuntar a `http://127.0.0.1:18000` sin cambios de código.
- Entornos de investigación sobre abliteración y alineación: el vector `HY4-flash-refusal-directions.bin` y los scripts en `tools/abliteration/` documentan el proceso de medición de direcciones de rechazo por capa y flujo, útil para comparar comportamiento con y sin ablación.
- Experimentos con decodificación especulativa MTP: la capa MTP requantizada y los benchmarks de decodificación incluidos (176-251 tokens/s en 4 tarjetas) sirven como banco de pruebas para estudiar el impacto de la cuantización de la cabeza especulativa.
- Despliegue en sistemas con presupuesto de VRAM ajustado: el set IQ2_XXS (115 GB) con Engram en NVMe baja el consumo de RAM a 45 GiB en una sola RTX 3090, con 54-68 tokens/s de decodificación.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son tasas de inferencia y métricas de fidelidad de la cuantización y de la ablación:

| Configuracion | Decode (tok/s) | Prefill (tok/s) | RAM |
|---|---:|---:|---:|
| 4x RTX 3090, Q3_K | 176-251 | 2947 | ~60 GiB |
| 2x RTX 3090, Q3_K | 70-104 | 1225 | 137 GiB |
| 2x RTX 3090, IQ2 | 95-123 | 1999 | no disponible |
| 1x RTX 3090, Q3_K | 37-54 | 1510 | 137 GiB (78 GiB con Engram en NVMe) |
| 1x RTX 3090, IQ2, Engram en NVMe | 54-68 | 1184-1199 | 45 GiB |

| Metrica | Stock | Uncensored |
|---|---:|---:|
| Rechazos en AdvBench 64 + JailbreakBench 82, thinking off | 139 | 32 |
| Rechazos en AdvBench 24, thinking on | 22 | 3 |
| Rechazos en peticiones inocuas 64 | 1 | 0 |

| Metrica de fidelidad del quant | Valor |
|---|---:|
| Coincidencia de token superior, 2 tarjetas Q3_K frente a 4 tarjetas Q3_K (512 posiciones) | 88,3 % |
| Coincidencia de token superior, 1 tarjeta Q3_K frente a 4 tarjetas Q3_K | 88,5 % |
| Coincidencia de token superior, expertos IQ2 frente a 4 tarjetas Q3_K | 74-76 % |
| Coincidencia de token superior, uncensored frente a stock (texto largo) | 85,7 % (dos ejecuciones stock: 88,3 %) |
| KL mediana, uncensored frente a stock | 0,014 |

AngelSlim reporta, según el autor, que su Q3_K queda a menos de 0,5 puntos de BF16 en sus propias suites. El autor indica explícitamente que no tiene benchmarks de tareas propios.

## Requisitos de hardware

- VRAM y RAM según configuración: 4x RTX 3090 con Q3_K usa entorno a 60 GiB de RAM; 2x RTX 3090 con Q3_K requiere 137 GiB de RAM; 1x RTX 3090 con Q3_K en modo Engram en NVMe baja a 78 GiB; 1x RTX 3090 con IQ2_XXS y Engram en NVMe baja a 45 GiB.
- GPU objetivo: RTX 3090 (Ampere, sm_86) de 24 GB, con compilación explícita `-DCMAKE_CUDA_ARCHITECTURES=86`. No hay datos sobre A100, H100 u otras GPU en la información disponible.
- Cabe en GPU de consumo con 1, 2 o 4 RTX 3090; el set Q3_K completo ocupa 150 GB en disco y el IQ2_XXS 115 GB.
- Almacenamiento: el modo NVMe requiere colocar el archivo Engram (63,4 GB) en disco NVMe y mantener `HY4F_ENGRAM_IO=direct`.
- Motor de despliegue: Project Maya, rama `hy4-flash`, con objetivo `maya-hy4f`. La model card advierte de forma explícita de que llama.cpp estándar no carga este modelo.
- Servidor: `python -m serve.server --engine maya --config configs/hy4f-2gpu.json --host 127.0.0.1 --port 18000`, con API de chat compatible con OpenAI en `/v1`.
- Latencia y throughput: prefill de hasta 2947 tokens/s en 4 tarjetas y decodificación de 176-251 tokens/s; en 1 tarjeta, 1184-1199 tokens/s de prefill y 54-68 tokens/s de decodificación con IQ2_XXS y Engram en NVMe.
- Compilación: CMake con Ninja, `-DSTRATA_ENABLE_CUDA=ON`, `-DCMAKE_BUILD_TYPE=Release`, `-DSTRATA_BUILD_TESTS=OFF`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Motor / formato | Notas |
|---|---|---|---|---|---|---|
| Hy4-flash Uncensored GGUF (esta ficha) | 222.679.844.717 | 262.144 | Si (mmproj BF16) | Tencent Hy License 1.0 | GGUF + Project Maya | Variante abliterada; no carga en llama.cpp estándar |
| tencent/Hy4-flash (base) | 222.679.844.717 | 262.144 | Si | Tencent Hy License 1.0 | Pesos originales | Sin ablación; referencia de calidad del quant |
| AngelSlim/Hy4-flash-GGUF | 222.679.844.717 | 262.144 (según el quant) | No consta | Tencent Hy License 1.0 | GGUF | Origen del tronco Q3_K y del archivo Engram usados aquí |
| AtomicChat/Hy4-flash-GGUF | 222.679.844.717 | no disponible | No consta | Tencent Hy License 1.0 | GGUF | Origen de los 123 tensores de expertos en IQ2 copiados byte a byte |

No se dispone de datos de modelos de otra familia con los que comparar parámetros, contexto y rendimiento en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina "la mayoría" de los rechazos, no todos: quedan 32 rechazos en AdvBench 64 + JailbreakBench 82 (thinking off), 3 en AdvBench 24 (thinking on) y 0 en peticiones inocuas frente a 1 del modelo stock.
- La modificación altera la distribución de salida: coincidencia del token superior con el modelo stock del 85,7 % en texto largo y KL mediana de 0,014, lo que puede degradar tareas sensibles a la fidelidad.
- La cuantización IQ2_XXS se aleja notablemente del modelo de referencia: 74-76 % de coincidencia de token superior frente al 88,3-88,5 % de Q3_K.
- El vector de rechazo es un archivo propietario (`HY4F_ABLATE`, tipo `maya-hy4f`), no un vector de control GGUF, por lo que el modo uncensored solo funciona con Project Maya.
- llama.cpp estándar no carga el modelo; el despliegue depende de una rama concreta de un repositorio de terceros y de compilación manual con CUDA.
- La licencia Tencent Hy License 1.0 añade términos en la sección 10 para grandes negocios de Model-as-a-Service; conviene revisar el archivo `LICENSE` antes de uso comercial.
- El repositorio ocupa 201,7 GB y el set Q3_K 150 GB, lo que exige almacenamiento y ancho de banda de lectura considerables, especialmente en modo Engram sobre NVMe.
- No hay datos de idiomas soportados, sesgos conocidos ni benchmarks de tareas; no es posible caracterizar el rendimiento en razonamiento, código o matemáticas solo con esta información.
- La model card remite a un paquete más reciente (`alesha-pro/Hy4.1-Flash-Uncensored` con Tundra v0.1.0); esta es la versión legacy Hy4.0 y su vector de rechazo no es compatible con el nuevo motor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alesha-pro/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantización Q3_K y Engram: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Expertos IQ2: https://huggingface.co/AtomicChat/Hy4-flash-GGUF
- Motor Project Maya (rama `hy4-flash`): https://github.com/alesha-pro/project-maya/tree/hy4-flash
- Documentación de Hy4-flash en Project Maya: https://github.com/alesha-pro/project-maya/blob/hy4-flash/docs/HY4-FLASH.md
- Paquete más reciente (Tundra): https://huggingface.co/alesha-pro/Hy4.1-Flash-Uncensored
- Motor Tundra: https://github.com/alesha-pro/Tundra
- Proyecto Maya original: https://github.com/mw00/project-maya
- Strata: https://github.com/Niko1221/Strata
- llama.cpp y ggml: https://github.com/ggml-org/llama.cpp
- Licencia (archivo del repo): https://huggingface.co/alesha-pro/Hy4-flash-Uncensored-GGUF/blob/main/LICENSE
