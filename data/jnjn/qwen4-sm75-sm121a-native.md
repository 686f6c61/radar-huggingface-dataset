# jnjn/qwen4-sm75-sm121a-native

## Resumen
`jnjn/qwen4-sm75-sm121a-native` no es un modelo de pesos propiamente dicho, sino un repositorio de habilitación (enablement) y orquestación publicado por el usuario jnjn para ejecutar la familia Qwen4-35B-A3B (arquitectura MoE de 35 000 millones de parámetros totales y unos 3 000 millones activos) sobre vLLM nativo en dos objetivos de hardware muy concretos: NVIDIA DGX Spark / GB10 (SM121a) y RTX 2080Ti Turing (SM75). Incluye un plugin de vLLM (`qwen4-sm75-dflashvocatrimj-plugin`), parches de vendor para FlashInfer, recetas de servicio (`vllm-serve-recipe-2080ti.sh`, unidad systemd `vllm-qwen4.service`) y referencias a los pesos derivados cuantizados alojados en repositorios hermanos del mismo autor.

El problema que resuelve es la falta de soporte upstream, en el momento de su creación, para dos combinaciones: las cachés KV en NVFP4 con atención QSA sobre GB10 y la ejecución de Qwen4-35B-A3B en GPUs Turing sin kernels nativos para los formatos de cuantización modernos. La versión actual, v0.4 (26 de diciembre de 2026), añade caché KV INT4 per-token-head en SM75.

Es relevante porque demuestra que un MoE de 35B con unos 3B activos puede servirse en dos RTX 2080Ti de 22 GB (TP2) o en un DGX Spark sin Docker ni wheels parcheados, usando cuantización AWQ W4A16 y decodificación especulativa con un modelo draft DFlash2. La licencia declarada es Apache 2.0, aunque el contenido técnico del repositorio son scripts e instrucciones, no pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Repositorio de habilitación para Qwen4-35B-A3B (MoE, atención QSA); no contiene arquitectura propia |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B referenciado) |
| Parámetros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (caché KV y pesos en GB10/SM121a); AWQ W4A16 int4 gs128 (SM75); MXFP8 (lm_head y visión en SM75); caché KV FP8 e INT4 per-token-head; modelos alternativos en NVFP4/MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repositorio (los pesos están en los repositorios hermanos: `jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4`, `jnjn/Qwen4-35B-NVFP4-Spark`, `jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti`) |

## Arquitectura y entrenamiento
El repositorio actúa sobre Qwen4-35B-A3B, un transformer con mezcla de expertos y atención QSA (Qwen Sparse Attention, según los nombres de los kernels `cake_qsa_nvfp4` y QSA). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información proporcionada; el modelo base procede de la familia Qwen y el derivado SM75 parte del fine-tune `ukisai/Swift-Qwen4-35B-A3B`, a su vez construido sobre `Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128`.

La innovación técnica del repositorio está en la capa de inferencia. Para GB10 (SM121a) se registra el módulo experimental `cake_qsa_nvfp4` de FlashInfer para compute capability (12, 1) y se evita que vLLM redirija la atención QSA en NVFP4 a su kernel por defecto, que rechaza majors superiores a 9. Para SM75 se inyecta vía plugin una caché KV FP8 o INT4 per-token-head (`--kv-cache-dtype fp8_per_token_head` o `int4_per_token_head`, con `QWEN4_QSA_PTH=on`) sobre el parche de vendor del kernel nativo QSA de FlashInfer, y se emplean kernels Marlin int4 con emulación. Desde v0.2 el plugin es adaptativo: sondea la versión de vLLM instalada y omite lo que upstream ya soporta, con fallback fail-closed. También se integra decodificación especulativa MTP y un modelo draft DFlash2 (`jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim`). En hardware SM80+ los gates del plugin son no-ops y se preserva el comportamiento de vLLM estándar.

## Capacidades
- Ejecución de inferencia de un MoE de 35B con unos 3B activos sobre vLLM nativo en DGX Spark / GB10 y en RTX 2080Ti (SM75).
- Caché KV cuantizada: NVFP4 en GB10; FP8 e INT4 per-token-head en SM75 mediante plugin.
- Decodificación especulativa con MTP y con modelo draft DFlash2 (taps DFlash2).
- Tensor parallelism TP2 validado en dos RTX 2080Ti de 22 GB.
- Integración con systemd (`vllm-qwen4.service` y unidad separada `vllm-sn.service` para el modelo SN).
- Compatibilidad por construcción con hardware SM80+ sin alterar el comportamiento upstream.
- Capacidades del modelo base (generación de texto, razonamiento, código, visión implícita por el retuning de las partes de visión declinado en el derivado SM75): no detalladas en la información disponible.

## Casos de uso
- Servir Qwen4-35B-A3B en un DGX Spark sin Docker: el repositorio incluye la configuración systemd y el plugin necesarios para arrancar vLLM nativo con caché KV NVFP4, lo que simplifica el mantenimiento respecto a una imagen Docker parcheada.
- Inferencia en hardware heredado: dos RTX 2080Ti de 22 GB en TP2 pueden ejecutar el MoE con AWQ W4A16 y caché KV INT4, un caso de uso realista para laboratorios con GPUs Turing que quieren probar modelos de 35B.
- Pruebas A/B de configuraciones de cuantización: la unidad `vllm-sn.service` deshabilitada por defecto permite alternar entre el derivado SU (NVFP4 + BF16 GDN) y el SN (NVFP4/MXFP8 ModelOpt) en el mismo host.
- Aceleración de la generación con decodificación especulativa: el modelo draft DFlash2 reduce la latencia por token en tareas de texto largo, útil en asistentes conversacionales desplegados en un único Spark.
- Reproducción de experimentos de atención dispersa: al exponer `cake_qsa_nvfp4` y los filtros del plugin, permite a investigadores medir el impacto de QSA en NVFP4 sin recompilar vLLM.
- Integración en pipelines de evaluación de modelos cuantizados: los scripts de instalación y la detección adaptativa de la versión de vLLM facilitan incorporar esta configuración a una batería automatizada de benchmarking.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- DGX Spark / GB10 (compute capability 12.1, SM121a): soporte nativo con vLLM nightly (probado con `0.35.0rc1.dev438+g3b3ffc977` y antes con `dev318`), FlashInfer `0.7.6.post1` y CUDA toolkit 13.5.
- RTX 2080Ti (SM75, Turing), validado en configuración 2× RTX 2080Ti 22 GB con TP2 y vLLM `0.36.0rc1.dev802`.
- El repositorio no publica estimaciones de VRAM para una sola GPU; el derivado SM75 está pensado para dos tarjetas de 22 GB.
- Hardware SM80 o superior: el plugin se desactiva automáticamente y se usa vLLM estándar, por lo que cabría cualquier GPU Ampere, Hopper o Blackwell compatible con vLLM (no validado en este repositorio).
- Despliegue: vLLM nativo en venv (sin Docker ni wheels parcheados), servicio systemd, parches de vendor de FlashInfer; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se indica que se usa decodificación especulativa MTP y DFlash2 para acelerar la generación.

## Comparativa con modelos similares

| Repositorio | Objetivo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jnjn/qwen4-sm75-sm121a-native` | DGX Spark (SM121a) y RTX 2080Ti (SM75) | Scripts, plugin y parches (sin pesos) | Apache 2.0 | Hugging Face y GitHub |
| `jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4` | DGX Spark | NVFP4 + BF16 GDN | No disponible | Hugging Face |
| `jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti` | RTX 2080Ti (2×22 GB) | AWQ W4A16 int4 gs128 + MXFP8 en lm_head/visión | No disponible | Hugging Face |
| `MhaWay/Qwen4-Hybrid-Spark` | DGX Spark | Docker con dos parches | No disponible | GitHub |

## Limitaciones y advertencias
- El repositorio no contiene pesos: es un espejo de un repositorio GitHub con scripts, plugin y recetas. Para usar el modelo hay que descargar por separado los pesos de los repositorios hermanos.
- La licencia Apache 2.0 del repositorio cubre el código de habilitación; las licencias de los pesos derivados (Qwen4-35B-A3B y sus cuantizaciones) no se detallan en la información disponible y deben verificarse antes de uso comercial.
- Requiere versiones nightly de vLLM y FlashInfer; la API de decodificación especulativa y los kernels experimentales pueden cambiar y romper la receta.
- La configuración SM75 depende de kernels Marlin int4 con emulación, lo que implica menor rendimiento que en hardware Ampere u Hopper.
- Solo se han validado dos configuraciones de hardware (DGX Spark y 2× RTX 2080Ti 22 GB); en otras GPUs el plugin se desactiva pero el comportamiento no está probado.
- El modelo tiene 0 descargas y 0 likes en la fecha de la ficha, lo que indica un proyecto muy reciente y sin validación por terceros.
- La documentación no declara sesgos, idiomas ni riesgos de alucinación del modelo base; en producción hay que asumir los habituales de un LLM y evaluarlos de forma independiente.
- No se han publicado benchmarks, por lo que las afirmaciones de rendimiento no pueden contrastarse con números.

## Enlaces
- Hugging Face: https://huggingface.co/jnjn/qwen4-sm75-sm121a-native
- Repositorio GitHub (fuente canónica): https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
- Modelo principal SU: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo alternativo SN: https://huggingface.co/jnjn/Qwen4-35B-NVFP4-Spark
- Modelo para SM75: https://huggingface.co/jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti
- Fine-tune Swift base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización AWQ intermedia: https://huggingface.co/Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio relacionado con Docker: https://github.com/MhaWay/Qwen4-Hybrid-Spark
