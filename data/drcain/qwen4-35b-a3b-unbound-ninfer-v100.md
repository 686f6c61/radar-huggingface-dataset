# drcain/Qwen4-35B-A3B-Unbound-NInfer-V100

## Resumen

Qwen4-35B-A3B-Unbound-NInfer-V100 es un artefacto de inferencia cuantizado del modelo multimodal Qwen4-35B-A3B-Unbound, un fine-tune sin censura desarrollado por nokeep a partir de Qwen4-35B-A3B. Lo relevante de este artefacto no es el modelo en sí, sino su empaquetado: el autor (drcain) lo ha compilado como un único fichero nativo del runtime NInfer v3, específicamente adaptado para ejecutarse en NVIDIA Tesla V100 de 32 GB (arquitectura Volta, `sm_70`), hardware que normalmente queda fuera del soporte de los kernels modernos de cuantización de 4 bits.

El modelo base es un transformer con arquitectura MoE de 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, con capacidades multimodales (image-text-to-text) y una ventana de contexto que el servidor de ejemplo configura hasta 262.144 tokens. Este artefacto concreto aplica una receta de cuantización mixta: expertos MoE en NVFP4 (ejecutados como W4A16 en Volta), proyecciones en FP8 con escalado por fila, una tabla PLE de n-gramas de 10 millones de filas en NF4 paginada a RAM de host, y un cabezal de decodificación especulativa DFlash2 de 5 capas.

Su interés práctico es doble: permite desplegar un modelo MoE multimodal de 35B en GPUs V100 de segunda mano (32 GB HBM2) con decodificación especulativa y caché KV en FP8, y lo hace mediante un único fichero autocontenido de 31,86 GiB con sumas de verificación publicadas. Es, en la práctica, una pieza de ingeniería de sistemas de inferencia más que un modelo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capas GDN/QSA/HC, cabezal MTP y draft DFlash2 |
| Parámetros totales | 35B (aproximado, según nombre del modelo base) |
| Parámetros activos | ~3B (MoE, según nombre del modelo base) |
| Longitud de contexto | Hasta 262.144 tokens configurados en el servidor de ejemplo |
| Tipos de cuantización | NVFP4 (expertos MoE, W4A16 en V100), FP8 e4m3fn con escala por fila, NF4 g16 para tabla PLE, q4/q5/q6 g64 para visión, q8 g32 para draft |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 31,86 GiB, 1.361 objetos) |
| Hardware objetivo | NVIDIA Tesla V100 32 GB (`sm_70` / Volta) |
| Runtime | NInfer v3 vía `drcain1/ninfer-volta` |
| SHA-256 | `0e462f446375285961d809a89d7e6e8c1c20c3f8be4c47220239809f164db94a` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-Unbound es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos, derivado de Qwen4-35B-A3B mediante un fine-tune sin censura de nokeep. La model card del artefacto menciona componentes específicos de la arquitectura: proyecciones GDN, QSA y HC, expertos compartidos, un cabezal MTP (multi-token prediction) nativo de una capa, y un codificador de visión de 27 capas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de este artefacto reside en el pipeline de cuantización y en el formato de empaquetado. Los expertos MoE enrutados (40 bancos principales más 1 de MTP) se almacenan en NVFP4 con escalado por bloques (`batched_block_scale_k16_m128x4_v1`) y se ejecutan en Volta mediante `HMMA.884` como W4A16, sin calibración offline de activaciones porque V100 no soporta W4A4. Las proyecciones y embeddings van en FP8 e4m3fn con escala por fila. La tabla PLE de n-gramas (10 millones de filas, ~10,73 GiB) se pagina en NF4 y se coloca en RAM de host. Se incluye un draft DFlash2 de 5 capas con ventana deslizante causal (~410 MiB) y un cabezal de propuesta de vocabulario completo en Q4, además de decodificación especulativa configurable con 7 tokens de draft (DFlash2) o 3 tokens (MTP).

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens configurados).
- Razonamiento y resolución de problemas, con modo de razonamiento configurable (`reasoning_effort` en niveles bajo, alto o desactivado).
- Generación de código (el ejemplo de la model card es un buffer circular SPSC lock-free en C++20).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con codificador de visión de 27 capas y presupuesto de memoria de 1 GiB.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Decodificación especulativa integrada mediante DFlash2 (7 tokens de draft) y MTP (3 tokens de draft) para acelerar la generación.
- Fine-tune sin censura: sigue instrucciones que el modelo base rechaza, según advierte el autor.
- Compatibilidad con servidores con API estilo OpenAI y Anthropic a través de `ninfer-serve`.
- Soporte de reutilización de prefijo (`--prefix-reuse`) y CUDA graphs para reducir latencia.

## Casos de uso

- Despliegue de un MoE de 35B en infraestructura V100 existente: organizaciones con granjas de Tesla V100 de 32 GB pueden servir un modelo multimodal de 35B sin migrar a Ampere o Hopper, gracias a la receta W4A16 y a la paginación de la tabla PLE a RAM de host.
- Asistente conversacional de contexto largo: con 262.144 tokens de ventana y caché KV en FP8, es adecuado para analizar documentos extensos, hilos de correo o bases de código completas en una sola sesión.
- Análisis de imágenes con descripción textual: el codificador de visión permite tareas de image-text-to-text como extracción de información de capturas, diagramas o documentos escaneados, con un presupuesto de memoria controlado.
- Generación de código en pipelines internos: el modo `reasoning_effort="high"` y la decodificación especulativa lo hacen utilizable para autocompletado, revisión y generación de código en herramientas de desarrollo, con la salvedad de que no hay datos de benchmarks publicados.
- Fine-tunes sin restricciones de contenido para investigación: al ser un modelo sin capa de seguridad, sirve para estudiar comportamiento de modelos sin alineación, siempre con moderación propia en el frente.
- Prototipado e investigación en inferencia eficiente: el artefacto es un banco de pruebas real para estudiar decodificación especulativa (DFlash2 vs MTP), cuantización NVFP4 en Volta y paginación de tablas de embeddings a host.
- Servicio compatible con OpenAI/Anthropic: `ninfer-serve` expone una API que permite integrar el modelo en aplicaciones existentes sin reescribir clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta verificaciones de ejecución en una Tesla V100-PCIE-32GB (frecuencia HBM2 de 1053 MHz) y detalles de ocupación de memoria, no métricas de calidad (MMLU, HumanEval, GSM8K, etc.).

Datos de recursos verificados por el autor:

| Métrica | Valor |
|---|---|
| Tamaño del artefacto | 31,86 GiB (34.205.634.564 bytes) |
| Pesos activos en HBM2 | 20,0–20,2 GiB |
| VRAM libre para caché KV FP8 + estado | ~9,9–10,2 GiB |
| Tabla PLE en RAM de host | 10,7 GiB |
| Draft DFlash2 | ~410 MiB |
| Codificador de visión | ~0,26 GiB |
| Cabezal de propuesta Q4 | ~0,25 GiB |

## Requisitos de hardware

- GPU objetivo: NVIDIA Tesla V100 de 32 GB (Volta, `sm_70`), una sola unidad según la configuración de ejemplo (`--device 0`).
- VRAM: aproximadamente 20,0–20,2 GiB para pesos activos, dejando ~9,9–10,2 GiB para caché KV en FP8 y estado lineal en FP32.
- RAM de host: al menos 10,7 GiB para la tabla PLE en NF4; el autor recomienda `--host-cache-capacity 0B` en máquinas con 32 GiB de RAM para evitar presión de memoria.
- No cabe en GPUs de consumo de 24 GB ni en V100 de 16 GB; requiere V100 de 32 GB o superior.
- Runtime: `drcain1/ninfer-volta` compilado para `sm_70`, con soporte de PLE en RAM de host y CUDA graphs.
- Opciones de despliegue: `ninfer-serve` (API compatible con OpenAI/Anthropic) o CLI `ninfer` para ejecución de un solo disparo.
- El formato `.ninfer` v3 también carga en objetivos Blackwell de NInfer (RTX 5090, DGX Spark) mediante fallback W4A16, pero para máximo throughput W4A4 en Blackwell se recomienda un artefacto calibrado offline.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NInfer-V100 (este) | 35B totales / ~3B activos | Hasta 262.144 | `.ninfer` v3, V100 32 GB | Apache 2.0 | Cuantización mixta NVFP4/FP8/NF4, draft DFlash2 |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / ~3B activos | No disponible | BF16 (Hugging Face) | No disponible | Modelo base sin cuantizar; requiere hardware de mayor VRAM |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Componente de draft DFlash2 usado en este artefacto |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Versión con capa de seguridad; el fine-tune Unbound la elimina |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: según nokeep labs, sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida. No debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad; no hay evidencia en la información disponible sobre su tasa de alucinación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben verificarse por separado; la model card del artefacto no aclara la licencia del fine-tune de nokeep.
- Hardware muy específico: el artefacto está optimizado para V100 (`sm_70`); en Blackwell funciona por fallback W4A16 con menor rendimiento que un artefacto calibrado para W4A4.
- El cabezal de propuesta optimizado (`--proposal-head optimized`) presenta 0% de aceptación en Volta y no debe usarse; hay que pasar `--proposal-head full`.
- Dependencia de un runtime no estándar (`ninfer-volta`) que debe compilarse para `sm_70`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- La tabla PLE consume 10,7 GiB de RAM de host; en máquinas con 32 GiB hay que ajustar `--host-cache-capacity 0B`.
- Idiomas: aunque se declara multilingüe, solo inglés y chino están listados explícitamente; el rendimiento en otros idiomas no está documentado.
- Cero descargas y cero likes en el momento de la ficha: no hay validación comunitaria independiente del artefacto.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/drcain/Qwen4-35B-A3B-Unbound-NInfer-V100
- Modelo base en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Componente DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime NInfer para Volta: https://github.com/drcain1/ninfer-volta
- Página de nokeep: https://nokeep.ai
- Documentación de nokeep labs sobre Qwen4-Unbound: https://nokeep.ai/labs/models/qwen4-unbound/
