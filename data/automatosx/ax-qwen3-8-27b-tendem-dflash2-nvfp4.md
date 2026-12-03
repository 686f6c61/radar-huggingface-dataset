# AutomatosX/AX-Qwen3.8-27B-Tendem-DFlash2-NVFP4

## Resumen

AX-Qwen3.8-27B-Tendem-DFlash2-NVFP4 es un modelo borrador (drafter) para decodificación especulativa, cuantizado a 4 bits en formato NVFP4, desarrollado por AutomatosX sobre su propio drafter BF16 AX-Qwen3.8-27B-Tendem-DFlash2. No es un modelo generativo autónomo: su función es proponer bloques de tokens que un modelo objetivo de 27B parámetros (el pack NVFP4 RadixArk/Qwen3.8-27B-NVFP4) verifica y acepta o rechaza. El resultado es una aceleración de la inferencia del modelo grande sin alterar sustancialmente la calidad de salida.

La innovación principal es la cuantización NVFP4 de las 15 matrices MLP de las cinco capas del drafter (1,34 de 1,92 mil millones de parámetros), con activaciones también en 4 bits, mientras que la atención, las demás proyecciones y el selector permanecen en BF16. Esto reduce el peso del drafter en GPU de 3,72 GB a 1,95 GB, con una ganancia de velocidad de entre ×1,035 y ×1,057 frente al drafter BF16 en decodificación greedy.

Es relevante porque demuestra que los drafters de decodificación especulativa pueden cuantizarse agresivamente manteniendo su utilidad, liberando VRAM en despliegues con modelos objetivo grandes. No obstante, es un resultado experimental: requiere un fork parcheado de SGLang (ax-engine-sglang 0.6.4), solo se ha validado en RTX PRO 6000 con CUDA 13 y sus ganancias son modestas y, en el caso del código, no estadísticamente significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (drafter de decodificación especulativa DFlash2, 5 capas) |
| Parametros totales | 1.255.937.280 (1,26 mil millones; la model card cita 1,92 mil millones para el drafter completo, discrepancia no aclarada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el launch medido del servidor) |
| Tipos de cuantizacion | NVFP4 (4 bits) en las 15 matrices MLP y activaciones; BF16 en atención, otras proyecciones y selector |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato CUDA; no compatible con MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de cinco capas con 15 matrices MLP cuantizadas a NVFP4 mediante AX Quant (redondeo al más cercano, sin entrenamiento posterior). Las matrices MLP representan 1,34 de los 1,92 mil millones de parámetros del drafter completo; el resto de componentes (atención, proyecciones y selector) se conservan en BF16 del modelo padre. La cuantización emplea el mismo formato de 4 bits que el pack MLP del modelo objetivo, lo que facilita la integración en el pipeline especulativo.

El drafter se usa con un árbol de celosía (lattice tree) de 16 bloques y 32 nodos, con decodificación greedy y modo thinking desactivado. El entrenamiento del drafter base no se detalla en la información disponible; la model card indica explícitamente que en esta versión "nothing is trained", es decir, solo se aplica cuantización post-entrenamiento sobre el drafter BF16 padre. Requiere el motor ax-engine-sglang 0.6.4 (que incluye SGLang 0.5.23) y un switch en PYTHONPATH para activar la ruta cuantizada.

## Capacidades

- Generación de tokens propuestos para decodificación especulativa: no genera texto final por sí mismo, sino borradores que el modelo objetivo de 27B verifica.
- Aceleración de inferencia del modelo objetivo en tareas de matemáticas (×1,06), chat (×1,05) y código (×1,04, sin significación estadística).
- Funcionamiento en modo greedy con thinking desactivado (enable_thinking: false).
- Soporte de decodificación con árbol de celosía de 16 bloques y 32 nodos (FC1_DFLASH_TREE).
- Compatibilidad con la API OpenAI a través del servidor SGLang parcheado.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües declaradas (no disponibles).
- No es un modelo de propósito general: su única función es servir como draft model en un pipeline especulativo concreto.

## Casos de uso

- Aceleración de inferencia de Qwen3.8-27B en producción: desplegar el pack NVFP4 del modelo objetivo junto con este drafter para reducir la latencia por token en decodificación greedy, liberando 1,77 GB de VRAM frente al drafter BF16 (1,95 GB frente a 3,72 GB).
- Servicio de chat con múltiples peticiones concurrentes: con 4 y 8 peticiones simultáneas el árbol de celosía aporta +4,5 % y +1,7 % con backend CUTLASS, y +4,3 % y +4,1 % con cute-dsl, adecuado para endpoints con carga moderada.
- Generación de código en pipelines internos: el drafter acelera tareas de código (×1,04 en 300 prompts), aunque la ganancia no es concluyente; útil solo cuando el resto del stack ya está montado.
- Razonamiento matemático asistido: es el dominio con mayor ganancia (×1,06), por lo que encaja en herramientas de resolución de problemas paso a paso con el modelo objetivo.
- Evaluación e investigación en decodificación especulativa: sirve como referencia reproducible para estudiar el impacto de cuantizar drafters a NVFP4, con informes JSON y reporte completo publicados en el repositorio AX Tendem.
- Despliegue en hosts con VRAM ajustada: al reducir el peso del drafter a 1,95 GB, permite configurar el pack objetivo de 27B en GPUs donde el drafter BF16 no dejaría margen para el modelo principal ni para el KV cache.
- Pruebas de calidad controladas: con 921 problemas de tarea, el drafter cuantizado pasa 852 (cute-dsl) y 844 (CUTLASS), frente a 845 con decodificación directa, lo que permite validar que la cuantización no degrada la calidad de forma apreciable.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Velocidad frente al drafter BF16 padre (1 petición) | ×1,035 a ×1,057 (dos hosts, cuatro GPUs, dos backends FP4) |
| Velocidad frente al drafter público DFlash 2 | ×1,074 con CUTLASS; ×1,091 con cute-dsl (el padre BF16: ×1,037 y ×1,043) |
| Ganancia por dominio (700 prompts) | Matemáticas ×1,06; chat ×1,05; código ×1,04 (intervalo sin ganancia) |
| 4 y 8 peticiones, árbol de celosía | +4,5 % y +1,7 % con CUTLASS; +4,3 % y +4,1 % con cute-dsl |
| Problemas de tarea superados (de 921) | 852 con cute-dsl; 844 con CUTLASS; 845 con decodificación directa |
| Peso del drafter en GPU | 1,95 GB frente a 3,72 GB del BF16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son medidas internas del proyecto AX Tendem en RTX PRO 6000 con SGLang 0.5.23, flashinfer-python 0.7.2 y decodificación greedy.

## Requisitos de hardware

- VRAM del drafter: 1,95 GB en GPU (frente a 3,72 GB del BF16), más el pack objetivo Qwen3.8-27B-NVFP4 y el KV cache.
- GPU validadas: RTX PRO 6000 con driver CUDA 13; no se ha medido en otras GPU ni en Apple silicon.
- GPU recomendadas: no disponible más allá de la RTX PRO 6000; el motor ax-engine-sglang publica una lista de plataformas soportadas en su repositorio.
- Cabe en GPU de consumo: no confirmado; el formato NVFP4 es CUDA y requiere el motor parcheado, por lo que no se puede usar en llama.cpp, Ollama ni MLX.
- Despliegue: SGLang 0.5.23 con ax-engine-sglang 0.6.4 (wheel de GitHub), backend de atención flashinfer y backend FP4 flashinfer_cutedsl o CUTLASS.
- Configuración medida: --max-running-requests 2, --cuda-graph-max-bs-decode 2, --context-length 8192, --max-total-tokens 32768, --mem-fraction-static 0.82, --disable-radix-cache.
- Latencia y throughput: ganancias relativas de ×1,035 a ×1,091 según comparación; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Requisito de motor |
|---|---|---|---|---|---|
| AX-Qwen3.8-27B-Tendem-DFlash2-NVFP4 (este) | 1,26 mil millones (repo) | 8192 | NVFP4 + BF16 | Apache 2.0 | SGLang parcheado (ax-engine 0.6.4) |
| AX-Qwen3.8-27B-Tendem-DFlash2 (padre BF16) | 1,92 mil millones | no disponible | BF16 | Apache 2.0 | SGLang 0.5.23 estándar |
| Drafter público DFlash 2 | no disponible | no disponible | no disponible | no disponible | SGLang estándar (según model card) |

El drafter BF16 es la alternativa recomendada por el propio autor salvo que se pueda ejecutar un servidor parcheado; el drafter público DFlash 2 es la referencia de velocidad externa (×1,074 a ×1,091 a favor de este modelo). No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el modelo objetivo de 27B y el motor parcheado no produce salidas útiles.
- Requiere un fork específico de SGLang (ax-engine-sglang 0.6.4) y un switch en PYTHONPATH; no carga en SGLang 0.5.23 estándar.
- Solo validado en RTX PRO 6000 con CUDA 13, un único pack objetivo y decodificación greedy; nada medido en otras GPU ni en Apple silicon.
- El formato NVFP4 es exclusivo de CUDA; los runtimes MLX no lo leen.
- Ganancias modestas: el extremo inferior de todos los intervalos de velocidad está a menos de dos puntos de no haber ganancia, y en código el intervalo no alcanza ganancia.
- El recuento de calidad con CUTLASS (844 de 921) queda un problema por debajo del umbral del proyecto.
- Discrepancia en el número de parámetros: el dato real de safetensors es 1,26 mil millones, mientras la model card cita 1,92 mil millones para el drafter completo; conviene verificar antes de planificar VRAM.
- El config.json indica 8 tokens de borrador, pero el drafter se entrenó con bloques de 16; la model card recomienda usar 16.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el pack objetivo pueden tener condiciones propias que deben revisarse.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un drafter, la verificación del modelo objetivo mitiga pero no elimina estos riesgos.
- Idiomas soportados no declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-Tendem-DFlash2-NVFP4
- Drafter BF16 padre: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-Tendem-DFlash2
- Pack objetivo NVFP4: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Repositorio AX Tendem: https://github.com/defai-digital/ax-tendem
- Informe de resultados: https://github.com/defai-digital/ax-tendem/blob/main/backends/sglang/results/rtx_pro_6000_tendem_nvfp4/REPORT.md
- AX Quant: https://github.com/defai-digital/ax-quant
- AX Engine para SGLang: https://github.com/defai-digital/ax-engine-sglang
- Plataformas soportadas por el motor: https://github.com/defai-digital/ax-engine-sglang#supported-platforms
- Wheel del motor v0.6.4: https://github.com/defai-digital/ax-engine-sglang/releases/download/v0.6.4/ax_engine_sglang-0.6.4-py3-none-any.whl
