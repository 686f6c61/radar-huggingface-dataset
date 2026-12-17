# hletrd/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantización comunitaria del modelo Qwen/Qwen3.5-4B preparada por hletrd para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole). El autor convierte los tensores de atención, DeltaNet y MLP a formatos de bloque de punto flotante propietarios del hardware (`bfloat4_b` y `bfloat8_b`), almacenados como tiles Tensix, y distribuye cada formato en su propia carpeta dentro del repositorio.

El objetivo es habilitar la inferencia del modelo base de 4.000 millones de parámetros en hardware Tensix de bajo consumo (180 W TDP en Blackhole p300c) con degradación de calidad medible y controlada: la cuantización `bfloat8_b` mantiene una KL media de 0,00084 frente a BF16, mientras que `bfloat4_b` sube a 0,04447 sobre 16.312 posiciones en inglés y coreano.

Es relevante porque demuestra un flujo completo de compresión de bloques (BFP) para un modelo multimodal image-text-to-text, con métricas de fidelidad, rendimiento en tok/s y consumo energético publicadas, lo que permite evaluar el coste real de desplegar modelos de 4B en silicio alternativo a GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención, DeltaNet y MLP (según tensores citados en la model card) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en tiles Tensix; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluación de KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer multimodal de 4.000 millones de parámetros con pipeline `image-text-to-text`. La model card de la cuantización menciona explícitamente capas de atención, DeltaNet y MLP, lo que sugiere una arquitectura híbrida que combina atención clásica con mecanismos DeltaNet (familias de estado recurrente lineal). No se proporcionan detalles sobre la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO en la ficha disponible.

La innovación técnica de esta release es la cuantización a bloques de punto flotante (block floating point) orientada a los tiles Tensix: cada tensor de atención, DeltaNet y MLP se convierte a `bfloat4_b` o `bfloat8_b`, mientras que el resto se mantiene en BF16/FP32. El autor publica la divergencia KL frente a BF16 (0,04447 para BFP4 y 0,00084 para BFP8 sobre 16.312 posiciones en inglés y coreano, con y sin plantilla de chat), así como la concordancia de decodificación greedy (32/32) con Transformers y una PCC de capas 0, 16 y 31 superior a 0,999966 en Blackhole. El flujo de conversión está disponible en el repositorio `tensix-bfp-gptq`, con la herramienta `tensix_bfp.packed unpack` para revertir los tiles a BF16.

## Capacidades

- Generación de texto y razonamiento conversacional (heredadas del modelo base Qwen3.5-4B).
- Procesamiento multimodal image-text-to-text: la model card indica que la ejecución con imagen y texto (`--image`) funciona en Blackhole con `tensix-runner` a partir del commit `75a66da`.
- Ejecución en hardware Tenstorrent Tensix mediante `tensix-runner`, con soporte de decodificación trazada y modo MTP desactivado en las mediciones publicadas.
- Despliegue en configuraciones de 1, 2 y 4 chips con paralelismo tensorial (TP2 y TP4).
- Conversión reversible entre tiles empaquetados y BF16 para inspección o reutilización fuera de Tensix.
- Capacidades específicas del modelo base (tool calling, agentes, matemáticas, código) no están documentadas en la información disponible de esta ficha.

## Casos de uso

- Inferencia de bajo consumo en Blackhole: desplegar el modelo en un TT-QuietBox 2 (p300c, 180 W TDP) para servir generación de texto a 92,52 tok/s sostenidos con BFP4 en 1 chip y 69,6 W, útil en entornos con restricciones térmicas o de presupuesto energético.
- Servicio multimodal ligero: usar la ruta `--image` de `tensix-runner` para tareas de descripción de imágenes y preguntas sobre imágenes en aplicaciones de borde donde no hay GPU disponible.
- Escalado horizontal con TP: emplear las configuraciones de 2 y 4 chips para aumentar el throughput de decodificación (131,61 y 178,04 tok/s sostenidos con BFP4) en cargas de chat multi-usuario.
- Evaluación de calidad de cuantización: comparar BFP4 y BFP8 en el mismo hardware usando la KL publicada (0,04447 frente a 0,00084) para decidir el compromiso entre tamaño (5,474 GB frente a 7,258 GB empaquetados) y fidelidad.
- Investigación en formatos de bloque: reutilizar `tensix-bfp-gptq` para convertir otros modelos Qwen o transformers a tiles Tensix y medir PCC y KL con el mismo protocolo.
- Prototipado de pipelines de visión-lenguaje: validar flujos image-text-to-text en silicio Tensix antes de portar la carga a producción, aprovechando la coincidencia 32/32 de decodificación greedy con Transformers.
- Benchmarking energético: usar las métricas de J/tok (0,752 en 1 chip BFP4; 0,933 en 1 chip BFP8) para comparar coste energético por token frente a alternativas en GPU.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea` en 1 chip y `f80b900` en TP2/TP4):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |

Calidad de cuantización (KL media frente a BF16 sobre 16.312 posiciones en inglés y coreano):

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atención, DeltaNet y MLP | 5,474 | 0,04447 |
| `bfp8-packed/` | `bfloat8_b` en atención, DeltaNet y MLP | 7,258 | 0,00084 |

Fidelidad numérica: capas 0, 16 y 31 alcanzan PCC ≥ 0,999966; la decodificación greedy coincide con Transformers en 32/32 casos.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole (p300c, 180 W TDP), en configuraciones de 1, 2 o 4 chips con TP2/TP4.
- Tamaño de pesos empaquetados: 5,474 GB para `bfp4-packed/` y 7,258 GB para `bfp8-packed/`; el repositorio completo ocupa 9,3 GB.
- No está soportada la ejecución en GPU NVIDIA o AMD mediante este repositorio: los pesos están en tiles Tensix y requieren `tensix-runner` o desempaquetado previo a BF16 con `tensix_bfp.packed unpack`.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior; `75a66da`+ para la ruta con imagen) sobre `tt-metal`/`ttnn 0.83.0`; descarga con `hf download`.
- Throughput y latencia: ver tabla de benchmarks (pp512 hasta 5.591,09 tok/s en TP2; decodificación sostenida de 73,94 a 178,04 tok/s según formato y número de chips).
- Consumo: 68,9–69,6 W en 1 chip, 119,4 W en 2 chips y 207,0 W en 4 chips, con energía por token entre 0,752 y 1,163 J/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (`bfp4-packed`) | no disponible (base 4B) | no disponible | tiles Tensix `bfloat4_b`, 5,474 GB | Apache 2.0 | Hugging Face, requiere Tensix |
| Qwen3.5-4B-Tensix-BFP4 (`bfp8-packed`) | no disponible (base 4B) | no disponible | tiles Tensix `bfloat8_b`, 7,258 GB | Apache 2.0 | Hugging Face, requiere Tensix |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | BF16/FP32 estándar | Apache 2.0 | Hugging Face, ejecutable en GPU/CPU vía Transformers |

No se dispone de datos de benchmarks de terceros para comparar frente a otras cuantizaciones del mismo modelo base (por ejemplo, formatos GGUF o AWQ), por lo que la comparativa se limita a las dos variantes publicadas y al modelo base.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos están empaquetados como tiles Tensix y no son cargables directamente en Transformers ni en runtimes de GPU sin desempaquetado previo a BF16.
- La cuantización BFP4 introduce una divergencia KL de 0,04447 frente a BF16, notablemente superior a la de BFP8 (0,00084); para tareas sensibles a la precisión conviene usar `bfp8-packed/`.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo a partir de los metadatos.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas en la información disponible; la evaluación de KL solo cubre inglés y coreano.
- La licencia Apache 2.0 proviene del modelo base; el autor declara cambios en el archivo `NOTICE`, que conviene revisar antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Las mediciones de rendimiento se han realizado con MTP desactivado y decodificación trazada; el rendimiento real puede variar con otras configuraciones de runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
- Repositorio alternativo citado en la model card: `Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix`
