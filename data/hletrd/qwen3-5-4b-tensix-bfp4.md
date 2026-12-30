# hletrd/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantizacion en formato bloque de punto flotante (block floating point, BFP) de Qwen/Qwen3.5-4B, empaquetada especificamente para los aceleradores Tensix de Tenstorrent. La publica el usuario hletrd en Hugging Face siguiendo el flujo de trabajo de Xylolabs, con soporte para tt-metal, ttNN, tt-forge y el runner tensix-runner. El modelo base Qwen3.5-4B es un transformer multimodal de ~4.000 millones de parametros con pipeline image-text-to-text.

La relevancia de esta variante es que permite ejecutar un modelo de 4B en hardware Tenstorrent (por ejemplo, una TT-QuietBox 2 con chips Blackhole p300c) con pesos almacenados como tiles Tensix en precisión `bfloat4_b` y `bfloat8_b`, reduciendo el tamano empaquetado a 5,474 GB (BFP4) y 7,258 GB (BFP8). El repositorio ocupa 9,3 GB porque contiene ambas carpetas y los tensores auxiliares en BF16/FP32.

Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y la licencia Apache 2.0 se hereda del modelo base Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion, DeltaNet y MLP; pesos cuantizados en tiles Tensix |
| Parametros totales | Modelo base Qwen3.5-4B: aproximadamente 4.000 millones (segun el identificador); recuento sin verificar |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; los benchmarks incluyen decodificacion hasta 4.096 tokens |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`), BFP8 (`bfloat8_b`), BF16/FP32 para capas no cuantizadas |
| Idiomas soportados | No disponibles formalmente; la evaluacion KL cubre posiciones en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas `bfp4-packed/` y `bfp8-packed/` en tiles Tensix empaquetados, descomprimibles a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer multimodal (~4B parametros) con capas de atencion, DeltaNet y MLP. Esta variante de hletrd no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo GPTQ en formato block floating point, expuesta en el repositorio XylolabsInc/tensix-bfp-gptq. Las capas de atencion, DeltaNet y MLP se almacenan en `bfloat4_b` (carpeta `bfp4-packed/`) o `bfloat8_b` (carpeta `bfp8-packed/`); el resto de tensores se mantiene en BF16/FP32. Los pesos se empaquetan como tiles Tensix para ser consumidos directamente por tt-metal/ttNN y tensix-runner.

El detalle de datos de entrenamiento, dataset, fases de RLHF/DPO o innovaciones especificas del base model no se documenta en la model card de esta cuantizacion. La calidad de la cuantizacion se mide mediante KL frente al modelo original sobre 16.312 posiciones en ingles y coreano, tanto en prompt plano como con plantilla de chat: 0,04447 para BFP4 y 0,00084 para BFP8. El empaquetado es la innovacion principal de esta variante, orientada a ejecutar el modelo en hardware Tenstorrent Blackhole o Wormhole.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del base Qwen3.5-4B como modelo de lenguaje causal.
- Multimodal imagen-texto: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto al texto en modelos compatibles.
- Evaluacion en ingles y coreano: la medicion KL cubre posiciones en ambos idiomas; otros idiomas no estan documentados.
- Ejecucion en hardware Tensix (Blackhole p300c, TT-QuietBox 2) mediante tt-metal, ttNN, tt-forge y tensix-runner (v0.4.0 o posterior).
- Descomposicion de pesos empaquetados a BF16 mediante `tensix_bfp.packed unpack`.
- No se documenta soporte explicito de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar Qwen3.5-4B en una TT-QuietBox 2 con chips Blackhole p300c, donde `bfp4-packed/` ofrece ~87-160 tokens/s de decodificacion (tg128) con 1 a 4 chips y ~70-207 W segun configuracion.
- Investigacion de cuantizacion BFP: evaluar el impacto de `bfloat4_b` frente a `bfloat8_b` usando la comparativa KL (0,04447 frente a 0,00084), util para calibrar tolerancias de cuantizacion en redes de ~4B.
- Evaluacion de plataformas hardware: usar el codigo de tensix-runner, oTensix y tt-forge con el alias `qwen3.5:4b` para probar throughput y eficiencia energetica (J/tok) en placas Tenstorrent frente a GPUs convencionales.
- Despliegue de asistente de bajo consumo: escenarios de generacion de texto con presupuesto restringido de energia (0,752 J/tok en BFP4 con 1 chip) donde el contexto efectivo se mantiene alrededor de 4.096 tokens.
- Tareas de imagen-texto ligeras: clasificacion, descripcion y preguntas y respuestas sobre imagenes dentro de las capacidades del pipeline image-text-to-text heredado del base model.
- Aplicaciones multilingues en ingles y coreano: sistemas de chat o resumen para esos dos idiomas, donde se ha verificado la fidelidad de la cuantizacion.
- Investigacion reproducible en entornos abiertos con licencia Apache 2.0 y pesos safetensors, por ejemplo para comparar BFP4/BFP8 entre plataformas.

## Benchmarks y rendimiento

Rendimiento de inferencia en Tenstorrent Blackhole p300c (TT-QuietBox 2; 180 W TDP, relojes de fabrica, batch 1, decode trazado, MTP desactivado, ttNN 0.83.0, tensix-runner de 2026-12-15 a 2026-12-17):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

Fidelidad frente al modelo base (KL, 16.312 posiciones en ingles y coreano, prompt plano y plantilla de chat):

| Carpeta | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| `bfp4-packed/` | 5,474 | 0,04447 |
| `bfp8-packed/` | 7,258 | 0,00084 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (por ejemplo TT-QuietBox 2); se mencionan tambien Wormhole y Tensix como marcas del ecosistema.
- Tamano de pesos empaquetados: 5,474 GB (BFP4) y 7,258 GB (BFP8); el repositorio completo ocupa 9,3 GB.
- El recuento de parametros no esta verificado y la model card no infiere VRAM a partir de el; no se proporcionan requisitos de VRAM para GPU convencional.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole con throughput de 62-160 tok/s en tg128 d0 y consumo de 68,9-227,6 W.
- Despliegue: tensix-runner (v0.4.0 o posterior), tt-metal/ttNN 0.83.0, tt-forge, tensix-kernels (rama v0.4.0) y oTensix (alias `qwen3.5:4b`). La primera ejecucion compila kernels y tarda mas.
- Descomposicion a BF16 mediante `tensix_bfp.packed unpack` (tensix-bfp-gptq). No se documentan opciones vLLM, llama.cpp, Ollama o TGI para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | ~4B (sin verificar) | No disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face (hletrd) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible en la informacion | safetensors BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix | ~4B | No disponible en la informacion | Tiles Tensix BFP4/BFP8 (`bfp4-packed/`, `bfp8-packed/`) | Apache 2.0 | Hugging Face (Xylolabs) |

La variante de Xylolabs y la de hletrd comparten el mismo modelo base, bibliotecas (tensix-runner v0.4.0) y metricas presentadas; las diferencias de parametros, contexto y licencia no se detallan en la informacion disponible. No se dispone de datos de benchmarks comparativos con modelos de ~4B de otros fabricantes para esta ficha.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce degradacion medible: KL de 0,04447 frente a 0,00084 en BFP8; usar BFP8 si la precision es critica.
- El contexto maximo y los idiomas soportados no estan documentados; las pruebas KL se limitan a ingles y coreano.
- Recuento de parametros sin verificar; no debe inferirse VRAM a partir del tamano del repo (9,3 GB) ni del identificador.
- Requiere software Tensix muy especifico (tt-metal/ttNN 0.83.0, tensix-runner v0.4.0+, tensix-kernels v0.4.0) y una primera compilacion lenta de kernels; no esta preparado para ejecutarse con herramientas estandar como vLLM o llama.cpp.
- El pipeline image-text-to-text y las funcionalidades de tool calling, agentes o modo thinking no se documentan especificamente en esta cuantizacion.
- Proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 del base model aplica con cambios anotados en NOTICE; no se describen restricciones comerciales adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante Xylolabs: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Detalles de benchmarks: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md
