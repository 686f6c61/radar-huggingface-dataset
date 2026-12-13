# cbert33/Ling-3.2-Air-EXL3-5bpw-Engram-Graft-Single-DGX

## Resumen

Ling-3.2-Air-EXL3-5bpw-Engram-Graft-Single-DGX es un artefacto de investigación publicado por el usuario cbert33 (no por el equipo original de Ling). Se trata del modelo multimodal Ling-3.2-air, desarrollado por inclusionAI, cuantizado a 5 bits con el formato EXL3 y modificado mediante un injerto de tablas PLE (per-layer embeddings, llamadas "engram tables" en la model card) procedentes de Qwen3.8-Flash-Next. El objetivo declarado es explorar si la memoria externa por capas mejora la calidad del modelo base sin reentrenamiento, y demostrar que la descarga de tablas PLE a SSD (PLE Offload) funciona en esta arquitectura.

El modelo conserva la arquitectura MoE multimodal `bailing_moe_v3_vl` del Ling-3.2-air original, con unos 40.500 millones de parámetros totales en los pesos safetensors, y añade 128 fragmentos de tablas PLE en formato NVFP4 (27 GB adicionales) que se leen bajo demanda desde disco. El repositorio completo ocupa 110 GB. La ventana de contexto declarada alcanza 1M de tokens, y el autor afirma que el conjunto cabe en la VRAM de una única máquina DGX Spark (GB10).

La relevancia es limitada y experimental: el propio autor lo describe como "artefacto de investigación" y copia privada, no como una release soportada. El injerto se aplica con alpha = 1.0 sin ajuste fino, no hay validación de calidad publicada y el soporte de serving depende de un fork no upstream de vLLM. Es interesante como prueba de concepto de PLE offload y de cuantización EXL3 en modelos MoE multimodales, pero no es apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal `bailing_moe_v3_vl` con injerto PLE (engram table) por capas |
| Parametros totales | 40.500.638.816 (~40,5 B) en los pesos safetensors; tablas PLE adicionales de 320.001.536 filas |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | EXL3 a 5 bpw en los pesos del transformer; tablas PLE en NVFP4 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (11 shards EXL3) + 128 shards NVFP4 para las tablas PLE |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.2-air, un transformer MoE multimodal de la familia Ling con torre de visión (pipeline `image-text-to-text`). Sobre esa base, el autor aplica dos transformaciones. Primero, cuantiza los pesos a EXL3 de 5 bits por peso, repartidos en 11 shards de 76 GB. Segundo, injerta tablas PLE procedentes de `local-inference-lab/Qwen3.8-Flash-Next-NVFP4`, convertidas al layout de filas del donante: 320.001.536 filas, 80 bytes más 10 bytes de escala por fila, distribuidas en 128 shards NVFP4 que suman 27 GB.

El injerto se cablea en vLLM como `vllm/models/bailing_moe_v3_ple`: las filas se leen de los shards bajo demanda, nunca se materializan en memoria, y el gather en host es de aproximadamente 16 filas por token. El config lleva rutas absolutas (`text_config.engram.root`, `table_path`, `shell_path`) y una escala global NVFP4 obligatoria (`text_config.engram.global_scale`) sin la cual el loader se niega a arrancar. No hay fine-tuning: las tablas se inyectan con alpha = 1.0 tal cual, pese a haber sido entrenadas para otro modelo. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO para el modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`).
- Razonamiento multi-turno con ventana de contexto de hasta 1M tokens.
- Ejecución con decodificación especulativa (obligatoria: el serving sin ella no inicializa).
- Descarga de tablas PLE desde SSD (PLE Offload), lo que permite servir el modelo en una sola máquina con VRAM limitada.
- Soporte de tool calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades de audio o thinking mode explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre memoria externa en LLM: el modelo sirve para medir si el injerto de tablas PLE de otro modelo (Qwen3.8-Flash-Next) aporta ganancia de calidad sin reentrenamiento, comparando contra el Ling-3.2-air original.
- Prueba de concepto de PLE offload: validar que las tablas se leen bajo demanda desde SSD con un gather de ~16 filas por token y que el modelo arranca en una DGX Spark GB10 con contexto completo de 1M.
- Evaluación de cuantización EXL3 a 5 bpw en modelos MoE multimodales: comparar perplejidad y calidad de generación frente a los pesos originales en BF16.
- Desarrollo de plugins de serving: el fork `cb-vllm-dual-dgx` y el módulo `bailing_moe_v3_ple` sirven como base para quien quiera integrar engram tables en vLLM o SGLang.
- Análisis de documentos largos en inglés o chino: con 1M de tokens de contexto, se puede procesar corpus extensos en una sola pasada, siempre que se acepte el estado experimental del artefacto.
- Reproducción de experimentos académicos sobre injertos entre modelos: el layout de filas y la escala global NVFP4 documentados permiten replicar la conversión desde el modelo donante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la calidad está en fase de pruebas y que publicará cifras cuando complete los ajustes y correcciones. El único dato de rendimiento medido es la velocidad de decodificación en una GB10: 27 tok/s cuando las gráficas se capturan correctamente y aproximadamente 20 tok/s cuando no.

## Requisitos de hardware

- VRAM estimada: el autor afirma que el conjunto cabe en la VRAM de una única DGX Spark (GB10), con el contexto completo de 1M. Los pesos EXL3 ocupan 76 GB y las tablas PLE 27 GB, pero estas últimas se leen desde SSD, no se materializan.
- GPU recomendadas: DGX Spark con GB10 (único hardware validado por el autor). Para otras GPU no hay datos.
- GPU de consumo: no disponible; no se documenta funcionamiento en RTX 4090 ni similares.
- Almacenamiento: se requiere SSD para las tablas PLE; el repositorio completo ocupa 110 GB.
- Despliegue: vLLM con soporte EXL3 y el plugin `bailing_moe_v3_ple` (fork `cb-vllm-dual-dgx`, rama dev, no upstream). La decodificación especulativa es obligatoria para que el serving inicialice.
- Configuración: hay que bind-mountear el repo en `/models/qwen38-ple-nvfp4` o editar las tres claves de rutas absolutas del config.
- Latencia y throughput: 27 tok/s de decodificación en GB10 en el mejor caso; ~20 tok/s con captura de gráficas incorrecta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Ling-3.2-Air-EXL3-5bpw-Engram-Graft (este) | ~40,5 B + tablas PLE | 1M | EXL3 5 bpw + NVFP4 | MIT | Experimental, fork de vLLM |
| inclusionAI/Ling-3.2-air | no disponible en la informacion | no disponible en la informacion | BF16 original | no disponible en la informacion | Release oficial del modelo base |
| local-inference-lab/Qwen3.8-Flash-Next-NVFP4 | no disponible en la informacion | no disponible en la informacion | NVFP4 | no disponible en la informacion | Donante de las tablas PLE |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo califica de copia privada de investigación y pide no tratarlo como una release soportada.
- Calidad no validada: las tablas PLE se inyectan con alpha = 1.0 sin fine-tuning y fueron entrenadas para otro modelo; se desconoce si mejoran o degradan la calidad.
- Bugs y rendimiento pendientes: el autor reconoce problemas de rendimiento y varios bugs en vLLM para serving.
- Dependencia de un fork no upstream: requiere `cb-vllm-dual-gx` en rama dev; no funciona con vLLM estándar.
- La decodificación especulativa es obligatoria; sin ella el serving no inicializa.
- Rutas absolutas en el config (`/models/qwen38-ple-nvfp4`) que hay que bind-mountear o editar manualmente.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los del modelo base Ling-3.2-air.
- Idiomas limitados a inglés y chino; sin soporte declarado de castellano.
- Licencia MIT, lo que permite uso comercial en teoría, pero el estado experimental y la falta de validación desaconsejan producción.
- Solo hay mediciones de rendimiento en una GB10; no hay datos para otras GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbert33/Ling-3.2-Air-EXL3-5bpw-Engram-Graft-Single-DGX
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Modelo donante de las tablas PLE: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4
- Fork de vLLM del autor: https://github.com/cbertucci33/cb-vllm-dual-dgx
