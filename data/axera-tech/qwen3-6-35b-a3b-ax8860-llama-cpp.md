# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen3.6-35B-A3B-AX8860-llama.cpp es una distribucion cuantizada en NVFP4 GGUF del modelo Qwen3.6-35B-A3B, preparada por AXERA-TECH para ejecutarse sobre la NPU AX8860 mediante un fork de llama.cpp con soporte de kernels `ggml-axera`. El modelo base es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token, con soporte multimodal de entrada texto e imagen y una ventana de contexto de hasta 262144 tokens. La ficha se centra en el paquete de despliegue para hardware AX8860, no en el modelo base.

El paquete incluye los pesos NVFP4 (20,5 GB), un codificador visual BF16 (903 MB), pesos de borrador para decodificacion especulativa DFlash2 (1015 MB), binarios estaticos de llama.cpp, kernels de NPU y scripts de ejecucion y benchmark. Su relevancia radica en que demuestra inferencia de un MoE multimodal de 35B en una NPU de borde (4 nucleos, LPDDR5X-7500) con decodificacion especulativa y concurrencia de hasta 8 peticiones, con un servidor compatible con la API de OpenAI.

Los datos de rendimiento publicados son especificos de la plataforma AX8860 y no son extrapolables a GPU. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal texto+imagen |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | Hasta 262144 tokens (por defecto 16384 en el servidor) |
| Tipos de cuantizacion | NVFP4 (bloques NVFP4 con tensores `.scale` F32); codificador visual y borrador en BF16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), NVFP4 con sidecars `.scale` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La variante distribuida por AXERA-TECH conserva esa arquitectura y anade tres componentes: pesos cuantizados en NVFP4 (20,5 GB), un codificador visual BF16 independiente (`mmproj`, 903 MB) para entrada de imagen, y pesos de borrador BF16 (1015 MB) procedentes de incoai/Qwen3.6-35B-A3B-DFlash2 para decodificacion especulativa.

La innovacion tecnica principal de este paquete es el fork de llama.cpp con kernels `ggml-axera` para la NPU AX8860, que permite cargar GGUF NVFP4 con tensores `.scale` F32 acompanantes; el llama.cpp upstream no soporta este formato. Sobre esa base se implementan dos modos de decodificacion especulativa: MTP adaptativo (hasta 86,8 tokens/s, 1,13x) y DFlash2 por defecto (media de 139,5 tokens/s en seis categorias, hasta 184,9 tokens/s, 2,42x). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Entrada multimodal texto+imagen mediante codificador visual BF16; pipeline declarado `image-text-to-text`.
- Generacion de codigo y resolucion de problemas matematicos (categorias evaluadas en el benchmark del autor).
- Decodificacion especulativa con dos estrategias conmutables: MTP adaptativo (`DFLASH=0`) y DFlash2 (por defecto).
- Servidor compatible con la API de OpenAI (`run.sh -s 8080`) con concurrencia de hasta 8 peticiones (`-np 1..8`).
- Contexto largo de hasta 262144 tokens, con prefill medido de 5276 tokens/s (plain) y 4994 tokens/s (DFlash2) para un prompt de 3908 tokens.
- Extraccion de caracteristicas (`feature-extraction` entre las etiquetas del repo).
- Modo de imagen reducido opcional (`VIT=640x480`) que baja el tiempo de codificacion de 277 ms a 116 ms a costa de detalle.

## Casos de uso

- Asistente conversacional en el borde: el modelo puede atender conversaciones multi-turno con hasta 262144 tokens de contexto en un dispositivo AX8860 sin GPU, usando el servidor compatible con OpenAI incluido en el paquete.
- Descripcion y analisis de imagenes en camara o dispositivo industrial: el codificador visual BF16 permite enviar imagenes al modelo con `run.sh -i`, con codificacion en 116-277 ms segun la resolucion configurada.
- Generacion de codigo asistida en entornos sin GPU: el modelo alcanza 122,1 tokens/s en tareas de codigo con DFlash2 (1,59x frente a decodificacion plana) y 101,8 tokens/s con muestreo recomendado (2,19x).
- Traduccion chino-ingles de documentos: con contexto de 262144 tokens puede procesar documentos largos completos; el benchmark reporta 98,2 tokens/s en traduccion con DFlash2.
- Generacion de tablas Markdown y documentacion estructurada: 113,2 tokens/s con DFlash2 (1,47x) en la categoria de tablas.
- Servicio multi-cliente en un solo dispositivo: con `-np 8` y contexto de 262144 tokens el sistema sostiene hasta 8 peticiones concurrentes con 198,7 tokens/s agregados a N=4 (E2E 170,0 tokens/s) y 166,5 tokens/s a N=8 (E2E 146,8 tokens/s).
- Prototipado de agentes con tool calling: aunque el paquete no documenta function calling de forma explicita, el servidor OpenAI-compatible permite integrarlo en frameworks de agentes; conviene validar el soporte real antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos publicados son de rendimiento en la plataforma AX8860 (4 nucleos NPU, LPDDR5X-7500, SDK V0.9.0_20261203120232, AX_ENGINE 3.0.001):

| Metrica | Valor |
|---|---|
| Decode plano | 76,4 tokens/s |
| Decode, MTP adaptativo (`DFLASH=0`) | Hasta 86,8 tokens/s (1,13x) |
| Decode, DFlash2 (por defecto) | Media 139,5 tokens/s en 6 categorias; maximo 184,9 tokens/s (2,42x) |
| Decode, DFlash2 con muestreo recomendado | Media 132,1 tokens/s (2,52x) |
| Prefill 4k, plano | 5276 tokens/s |
| Prefill 4k, DFlash2 | 4994 tokens/s (3908 tokens en 0,78 s) |
| Concurrencia N=4 (`-np 8`) | 198,7 tokens/s agregados, E2E 170,0 tokens/s |
| Concurrencia N=8 (`-np 8`) | 166,5 tokens/s agregados, E2E 146,8 tokens/s |

Por contenido (`-np 1 -c 8192`, tokens/s):

| Contenido | Plano | MTP adaptativo | MTP forzado | DFlash2 | Aceleracion |
|---|---:|---:|---:|---:|---:|
| Codigo | 76,9 | 86,8 | 96,9 | 122,1 | 1,59x |
| Traduccion | 76,0 | 75,9 | 80,2 | 98,2 | 1,29x |
| Tabla Markdown | 76,8 | 83,1 | 87,9 | 113,2 | 1,47x |
| Matematicas | 76,8 | 84,1 | 86,2 | 69,4 | 0,90x |
| Ensayo en chino | 77,5 | 77,8 | 61,0 | 65,9 | 0,85x |
| Relato en ingles | 76,3 | 76,7 | 60,4 | 67,8 | 0,89x |

DFlash2 empeora el rendimiento en matematicas y en generacion de prosa (0,85x-0,90x), por lo que conviene desactivarlo o usar MTP adaptativo en esas tareas.

## Requisitos de hardware

- Plataforma obligatoria: NPU AX8860 (4 nucleos, LPDDR5X-7500). El paquete no esta pensado para GPU ni CPU genericas: los binarios de `bin/` son estaticos para el SoC y los pesos NVFP4 solo los carga este fork de llama.cpp.
- SDK: V0.9.0 recomendado (verificado en V0.9.0_20261203120232, AX_ENGINE 3.0.001); minimo V0.5.1+.
- Memoria: el repositorio ocupa 24,2 GB; los pesos NVFP4 suman 20,5 GB, el codificador visual 903 MB y el borrador DFlash2 1015 MB. No se detalla el consumo de VRAM o memoria unificada en ejecucion.
- Opciones de despliegue: scripts `run.sh` (texto, imagen, chat, servidor) y `bench.sh` incluidos; servidor compatible con OpenAI en el puerto 8080.
- Latencia y throughput: TTFT de 241,4 ms a N=1 y 619,6 ms a N=8 en el benchmark del autor; throughput por usuario de 139,5 tokens/s a N=1 y 23,9 tokens/s a N=8.
- No cabe en GPU de consumo: el requisito es hardware AX8860.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-AX8860-llama.cpp (este) | 35B totales, 3B activos (MoE) | 262144 | Apache-2.0 | GGUF NVFP4 para NPU AX8860 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, 3B activos (MoE) | No disponible en la informacion proporcionada | Apache-2.0 (heredada) | Pesos originales del modelo base |
| incoai/Qwen3.6-35B-A3B-DFlash2 | Borrador de decodificacion especulativa | No disponible | Apache-2.0 | BF16 GGUF, 1015 MB |

No se dispone de datos de rendimiento de benchmarks de calidad para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y formato de distribucion.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en NPU AX8860 con el fork de llama.cpp de AXERA-TECH; el llama.cpp upstream no carga los GGUF NVFP4 con tensores `.scale`.
- Idiomas: la model card solo declara chino e ingles; el rendimiento en castellano no esta documentado.
- Decodificacion especulativa: DFlash2 reduce el throughput en matematicas y prosa (0,85x-0,90x); desactivarlo o usar MTP adaptativo en esas tareas.
- Modo greedy: las peticiones greedy deben llevar `presence_penalty: 0` de forma explicita, o el servidor aplica su penalty recomendado, se desactiva el greedy fusionado y el MTP adaptativo no surte efecto.
- Modo de imagen 640x480: reduce el detalle de imagenes grandes, que se reescalan antes de codificar.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion para el modelo base ni para esta cuantizacion.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base en la documentacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los pesos de borrador de terceros (incoai) y del modelo base Qwen.
- Los scripts descargados de Hugging Face no tienen permiso de ejecucion; deben invocarse con `sh`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pesos de borrador DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
