# Beer-Gut-Boomer/Qwen3.8-27B-Pascal-GP102-GGUF

## Resumen

Qwen3.8-27B-Pascal-GP102-GGUF es una conversión a GGUF del modelo base Qwen/Qwen3.8-27B, publicada por el usuario Beer-Gut-Boomer y orientada específicamente a hardware NVIDIA Pascal (arquitectura `sm_61`, GP102/GP104) y a hosts antiguos con CPU AVX1. El repositorio no aplica ningún tipo de ajuste fino por gradiente sobre los pesos originales: se trata de una cuantificación K-quant lineal con calibración `imatrix` y una auditoría estricta de tensores.

El valor diferencial no está en el modelo en sí, sino en el perfil de cuantización: solo se emplean formatos lineales de ancho de bits par (`Q4_K`, `Q6_K`, `Q8_0`) con normas y routers en `F32`, evitando `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` y `MXFP4`. Esto responde a una limitación real de Pascal: carece de Tensor Cores y su tasa nativa de FP16 es de 1:64, mientras que sí dispone de INT8 `__dp4a` rápido.

El modelo declarado tiene 27.320.697.856 parámetros y el repositorio ocupa 38,8 GB, con un archivo principal `qwen38_27b-pascal_q4k.gguf` de 14,94 GiB. La licencia es Apache 2.0. La información disponible sobre idiomas, contexto y arquitectura interna del modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferido del nombre "Dense" en el repositorio asociado; no confirmado en la model card) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card menciona KV de 131K en las recetas de despliegue) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (lineales, ancho de bits par); normas y routers en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 38,8 GB |
| Archivo principal | `qwen38_27b-pascal_q4k.gguf` (14,94 GiB) |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.8-27B más allá de identificarlo como modelo denso en un repositorio asociado (`Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine`). No se especifican número de capas, dimensión oculta, mecanismo de atención ni número de cabezas. Tampoco se detallan los datos de entrenamiento originales, el número de tokens, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Lo que sí documenta la model card es el proceso de conversión: entrenamiento con gradiente cero (`do_lora = False`), sin LoRA ni actualizaciones por RL sobre los pesos de Qwen3.8-27B, para evitar olvido catastrófico y deriva de comportamiento. La calibración `imatrix` se realizó con `llama-imatrix` sobre un corpus propio de aproximadamente 630K tokens (`imatrix_pascal_coding.txt`) con la siguiente composición: 40% Python/C++17/CUDA para `sm_61`, 25% etiquetas de tool calling y JSON, 20% matemáticas y razonamiento, 15% prosa. La cuantización se limita a K-quants lineales de ancho de bits par y se verificó con `pascal_gguf_audit.py`, con resultado de cero tensores prohibidos y sumas SHA256 publicadas.

La justificación técnica del perfil es explícita: `block_q4_K` (144 bytes, `qs[128]`) se alinea con líneas de caché GPU de 128 bytes y desempaqueta nibbles de 4 bits lineales en dos operaciones ALU antes de `__dp4a`, frente a las nueve operaciones de las tablas de búsqueda de `IQ4_XS` y al tráfico extra de máscaras de `Q5_K`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Soporte de tool calling y function calling: la calibración `imatrix` dedica un 25% del corpus a etiquetas de tool calling y JSON, y la model card menciona refuerzo de formato JSON estricto en pipelines asociados.
- Razonamiento y matemáticas: un 20% del corpus de calibración cubre matemáticas y razonamiento; la model card menciona etiquetas think en el contexto de RL para flagships MoE del mismo proyecto, no confirmado para este modelo concreto.
- Generación de código: un 40% del corpus de calibración es Python, C++17 y CUDA para `sm_61`.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible; el pipeline declarado es únicamente text-generation.
- Modo agente y razonamiento multi-paso: no confirmado explícitamente para este modelo en la información disponible.

## Casos de uso

- **Generación de código en estaciones de trabajo Pascal**: el modelo está calibrado con un 40% de Python, C++17 y CUDA orientado a `sm_61`, por lo que es adecuado para asistencia de código en equipos con GTX 1080 Ti, Quadro P6000 o Tesla P40 donde otras cuantizaciones rinden peor por falta de Tensor Cores.
- **Tool calling y salidas JSON estructuradas**: el 25% del corpus de calibración cubre etiquetas de tool calling y JSON, lo que reduce el riesgo de que la cuantización degrade el formato de los esquemas de herramientas en pipelines de agentes.
- **Despliegue en Quadro P6000 24 GB o Tesla P40**: el archivo `Q4_K` de 14,94 GiB cabe íntegro en VRAM en una sola tarjeta de 24 GB, permitiendo inferencia sin offload a RAM del host.
- **Inferencia en configuraciones dual-GPU con `Q4_K`/`Q6_K`**: el repositorio documenta un cuadrante multi-GPU de hasta 44,5 GiB (doble P6000 o P40) con tensor parallelism TP=2 y reparto por capas, útil para servir el modelo con margen de KV.
- **Hosts antiguos con CPU AVX1**: el perfil evita instrucciones AVX2/AVX-512 y formatos que penalizan en Ivy Bridge, lo que permite ejecutar el modelo en workstations tipo Z420 con RTX 1050 Ti 4 GB mediante PolyStrata y `PeerExpertCache`.
- **Recuperación de precisión tras cuantización agresiva**: al usar `imatrix` sobre código y tool calling, el `Q4_K` conserva mejor los pesos sensibles a sintaxis y esquemas, lo que lo hace adecuado para tareas donde un `Q4_K` genérico degradaría la salida.
- **Auditoría y reproducibilidad de artefactos GGUF**: el repositorio incluye `SHA256SUMS` y una puerta de auditoría (`pascal_gguf_audit.py`) con cero tensores prohibidos, útil en entornos donde se exige trazabilidad de los pesos desplegados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo `Q4_K` ocupa 14,94 GiB; con KV de 131K la model card sitúa el techo de doble GPU en 44,5 GiB usables.
- **GPU objetivo**: Pascal `sm_61` de tier 4, es decir GP102/GP104 en configuración dual o 24 GB en una sola tarjeta. La model card cita Quadro P6000 24 GB, doble GTX 1080 Ti y Tesla P40.
- **Cabe en GPU de consumo**: sí, en GTX 1080 Ti (11 GB) solo con offload a RAM del host mediante PolyStrata; en Quadro P6000 24 GB cabe íntegro en VRAM.
- **Opciones de despliegue**: `ik_llama.cpp` personalizado para `sm_61`, `llama.cpp` personalizado, `Pascal-GP102-sFNX-Port`, `PolyStrata` (`strata-poly`) para configuraciones out-of-VRAM, y el motor `Qwen3.8-27B sFNX` para multi-GPU TP=2.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Pascal-GP102-GGUF | 27,3B | No disponible | Apache 2.0 | GGUF en HF | Cuantización K-quant lineal auditada para `sm_61` |
| Qwen/Qwen3.8-27B | 27,3B | No disponible | Apache 2.0 | Checkpoint nativo en HF | Modelo base sin cuantizar; requiere Tensor Cores para rendir bien |
| GGUF comunitarios estándar de Qwen3.8-27B | 27,3B | No disponible | Apache 2.0 | GGUF en HF | Orientados a Ampere/Hopper y CPU AVX2/AVX-512; pueden incluir `IQ*`, `Q3_K`, `Q5_K` o `MXFP4` |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del artefacto.
- La model card no documenta idiomas soportados, longitud de contexto ni arquitectura interna del modelo base.
- Al ser una cuantización `Q4_K`, existe pérdida de precisión frente al checkpoint nativo, mitigada pero no eliminada por la calibración `imatrix`.
- El perfil está optimizado para Pascal `sm_61`; en Ampere, Hopper o GPUs con Tensor Cores puede no ofrecer ventajas y sí penalizar frente a cuantizaciones `IQ*` o `MXFP4`.
- El uso de `PolyStrata` y motores personalizados implica dependencias de terceros fuera del ecosistema estándar de `llama.cpp`.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B por separado.
- Riesgo de alucinación: no evaluado en la información disponible; aplican los riesgos habituales de un modelo de 27B cuantizado a 4 bits.
- La fecha de creación del repositorio (2026-12-14) y la nomenclatura "Qwen3.8-27B" no han podido contrastarse con documentación oficial de Qwen en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.8-27B-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Factoría de cuantización Pascal `sm_61`: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores y modelos: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor sFNX para GP102: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Motor de inferencia Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
