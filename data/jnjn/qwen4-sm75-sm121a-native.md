# jnjn/qwen4-sm75-sm121a-native

## Resumen

`jnjn/qwen4-sm75-sm121a-native` es un repositorio espejo en Hugging Face de un proyecto de habilitación técnica (no un modelo de pesos propio) cuyo objetivo es ejecutar la familia Qwen4-35B-A3B sobre dos plataformas de hardware que el soporte upstream de vLLM no cubría de forma nativa a finales de 2026: NVIDIA DGX Spark / GB10 (compute capability 12.1, SM121a) y NVIDIA RTX 2080Ti (Turing, SM75). El repositorio canónico es `github.com/sunshinejnjn/qwen4-sm75-sm121a-native`, y la model card actúa como índice de los modelos derivados publicados por el mismo autor.

El proyecto resuelve dos carencias concretas. En GB10, el módulo experimental `cake_qsa_nvfp4` de FlashInfer (kernels de atención dispersa QSA en NVFP4) no registraba `sm_121a`, y vLLM restringía la atención QSA NVFP4 a compute capability 8/9/10, provocando un `NotImplementedError` al cargar el modelo. En SM75, el problema era disponer de pesos AWQ W4A16 y una caché KV FP8 por token-cabeza que funcionase sobre kernels nativos Turing.

Es relevante ahora porque documenta qué cambios han dejado de ser necesarios con los nightlies recientes de vLLM (`dev438` y `dev617` en diciembre de 2026) y reduce el requisito de parcheado a un único plugin, `qwen4-sm75-dflashvocatrimj-plugin`, que además se ha vuelto adaptativo al contenido de vLLM para sobrevivir a actualizaciones. La información disponible no detalla especificaciones del modelo base (contexto, idiomas, benchmarks).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B, atención QSA) |
| Parametros totales | 35B (nomenclatura A3B: 3B activos) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8, AWQ W4A16 (int4, group size 128), BF16 en determinadas capas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los derivados referenciados usan NVFP4 y AWQ; el formato de fichero no se especifica) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo: distribuye y documenta configuraciones de despliegue. El modelo base referenciado es Qwen4-35B-A3B, un transformer Mixture-of-Experts de 35B parámetros totales y 3B activos, con atención QSA (atención dispersa). Sobre él aplican cuantizaciones específicas por hardware: en DGX Spark, NVFP4 para pesos y KV cache, con GDN en BF16 y `out_proj` en NVFP4; en SM75, AWQ W4A16 para los pesos lineales, con `lm_head` y las partes de visión reajustadas a MXFP8 para ejecutar sobre kernels nativos Turing (Marlin int4 más emulación).

El componente técnico central es el plugin `qwen4-sm75-dflashvocatrimj-plugin`, que inyecta los taps de estado oculto necesarios para la decodificación especulativa con el draft model DFlash2, gestiona la lista blanca de configuración y aplica un remapeo `d2t` (draft-to-target). Desde el 23 de diciembre de 2026 el plugin inspecciona el contenido de vLLM en tiempo de instalación (`EagleModelMixin` nativo, retornos de estado oculto auxiliar, `return_aux_hidden_state`, hook de configuración `dflash`): si todas las comprobaciones pasan, se registra como no-op; si alguna falla, se ejecuta la ruta de parcheado heredada basada en anclas de código fuente. En SM80 y superiores los gates del plugin son no-ops, por lo que el comportamiento de vLLM de serie se preserva. En SM75 se añade FP8 per-token-head para la caché KV (`--kv-cache-dtype fp8_per_token_head` con `QWEN4_QSA_PTH=on`) sobre un parche de vendor de FlashInfer para el kernel nativo QSA. No hay datos sobre el entrenamiento del modelo base (tokens, dataset, RLHF/DPO).

## Capacidades

- Ejecución del modelo Qwen4-35B-A3B (MoE) en GPU de consumo Turing (RTX 2080Ti) y en plataformas Blackwell GB10 (DGX Spark).
- Decodificación especulativa mediante el draft model DFlash2 con taps de estado oculto inyectados por plugin.
- KV cache cuantizada: NVFP4 en GB10 y FP8 per-token-head en SM75, con mecanismo de remapeo `d2t`.
- Atención dispersa QSA en kernels nativos FlashInfer (parche de vendor) en SM75 y ruta de atención QSA NVFP4 nativa de vLLM (triton) en dispositivos con compute capability >= 110.
- Compatibilidad con vLLM en modo servidor (`vllm-serve-recipe-2080ti.sh`, unidad systemd `vllm-qwen4.service`).
- Soporte de visión mencionado de forma indirecta: las "vision parts" se reajustan a MXFP8 en el derivado SM75.
- No disponible: capacidades lingüísticas concretas, tool calling, agentes, modos de razonamiento o benchmarks de tareas.

## Casos de uso

- Inferencia de un MoE de 35B en RTX 2080Ti: el derivado AWQ W4A16 permite ejecutar Qwen4-35B-A3B en 2× 2080Ti 22G con tensor paralysis 2 usando kernels Marlin int4, lo que hace viable la experimentación con modelos MoE grandes en hardware Turing sin soporte oficial.
- Servicio persistentes en DGX Spark: la receta systemd `vllm-qwen4.service` con `--model` y `--speculative-config` apuntando al draft DFlash2 permite mantener un endpoint de inferencia con KV cache NVFP4 y aceleración especulativa sin Docker.
- Despliegue sin contenedores en entornos restringidos: la enablement nativa sobre venv (`~/vllm`) es útil donde no se pueden usar imágenes Docker o wheels parcheadas.
- Aprovechamiento de hardware obsoleto o de segunda mano: el trabajo SM75 demuestra que un Turing con 22 GB puede servir modelos cuantizados a int4 con emulación FP8, reduciendo el coste por token de pruebas y prototipos.
- Comparación A/B de cuantizaciones: la disponibilidad simultánea de un derivado NVFP4 (SU), uno NVFP4/MXFP8 de ModelOpt (SN, con unidad `vllm-sn.service` desactivada por defecto) y uno AWQ W4A16 (ST) permite medir calidad y rendimiento con el mismo modelo base.
- Integración en pipelines de investigación: la naturaleza adaptativa del plugin (no-op cuando vLLM expone ya los mecanismos nativos) reduce el mantenimiento al actualizar nightlies de vLLM, un escenario habitual en equipos que siguen el desarrollo de kernels.
- Evaluación de decodificación especulativa: el par main model + draft DFlash2 permite medir la ganancia de throughput de MTP/DFlash2 con KV cache cuantizada en GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los datos indirectos indican un derivado AWQ W4A16 (int4, gs128) validado en 2× RTX 2080Ti 22G con tensor parallelism 2, y derivados NVFP4/MXFP8 para DGX Spark (GB10).
- GPUs objetivo validadas: NVIDIA DGX Spark / GB10 (compute capability 12.1, SM121a) y 2× NVIDIA RTX 2080Ti (SM75, Turing).
- GPU de consumo: sí, RTX 2080Ti en configuración multi-GPU (TP2).
- Despliegue: vLLM `0.35.0rc1.dev318` (inicial), `dev438` y `dev617` (nightlies de diciembre de 2026), FlashInfer `0.7.6.post1`, CUDA toolkit 13.5, systemd (`vllm-qwen4.service`, `vllm-sn.service`), plugin `qwen4-sm75-dflashvocatrimj-plugin`, receta `integration/vllm-serve-recipe-2080ti.sh` y `integration/setup_vllm-2080ti.sh.reference`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Proyecto | Modelo base | Hardware objetivo | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| jnjn/qwen4-sm75-sm121a-native | Qwen4-35B-A3B | GB10 (SM121a) y RTX 2080Ti (SM75) | NVFP4, MXFP8, AWQ W4A16 | Apache 2.0 | Mirror en HF; código en GitHub |
| MhaWay/Qwen4-Hybrid-Spark | Qwen4-35B-A3B | GB10 | NVFP4 KV + DFlash2 | no disponible | Docker con dos parches |
| nvidia/Qwen4-35B-NVFP4 | Qwen4-35B | GB10 | NVFP4/MXFP8 (ModelOpt) | no disponible | Base del derivado SN |
| ukisai/Swift-Qwen4-35B-A3B | Qwen4-35B-A3B | general | no disponible | no disponible | Fine-tune base del derivado ST |

La diferencia principal frente a `MhaWay/Qwen4-Hybrid-Spark` es el método de distribución: Docker con parches frente a instalación nativa sobre venv con plugin adaptativo. Frente al modelo oficial `nvidia/Qwen4-35B-NVFP4`, este repositorio aporta las recetas de ejecución en GB10 y SM75 en lugar de los pesos cuantizados en sí.

## Limitaciones y advertencias

- El repositorio es un espejo en Hugging Face de un proyecto de GitHub; no contiene pesos propios del modelo principal, sino enlaces a los derivados SU, SN y ST.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que indica un proyecto experimental de nicho sin validación de comunidad amplia.
- Depende de nightlies de vLLM (`dev438`, `dev617`) y de un parche de vendor de FlashInfer en SM75; las recetas pueden romperse con actualizaciones.
- La ruta SM75 se basa en emulación FP8 y Marlin int4, lo que implica menor rendimiento y posibles degradaciones de calidad frente a NVFP4 nativo en Blackwell.
- El nuevo vLLM exige `aux_hidden_state` en la configuración del draft model; la sección correspondiente de la model card está truncada en la información disponible ("`method: dfla...`").
- No hay datos de contexto máximo, idiomas, sesgos ni evaluaciones de calidad; cualquier uso en producción debe validarse por cuenta del integrador.
- La licencia declarada es Apache 2.0 en este repositorio; las licencias de los modelos derivados (SN, ST, DFlash2) no se detallan en la información disponible, conviene verificarlas en sus propias model cards.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jnjn/qwen4-sm75-sm121a-native
- Fuente canónica (GitHub): https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
- Docker/parches para GB10: https://github.com/MhaWay/Qwen4-Hybrid-Spark
- Derivado SU (NVFP4 + BF16 GDN): https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Derivado SN (NVFP4 Spark desde nvidia/Qwen4-35B-NVFP4): https://huggingface.co/jnjn/Qwen4-35B-NVFP4-Spark
- Derivado ST (AWQ W4A16 para RTX 2080Ti): https://huggingface.co/jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti
- Fine-tune base del derivado ST: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización AWQ intermedia: https://huggingface.co/Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128
- Draft model DFlash2 (decodificación especulativa): https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Modelo base NVFP4 (NVIDIA): https://huggingface.co/nvidia/Qwen4-35B-NVFP4
