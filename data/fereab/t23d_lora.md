# fereab/t23d_lora

## Resumen

`fereab/t23d_lora` es un adaptador LoRA de PEFT (rango 64, alpha 64, bf16) publicado por el usuario `fereab` sobre el modelo base `Qwen/Qwen3.5-9B`. Su propósito no es la generación de texto genérica, sino el paso de texto a 3D estructurado: en lugar de producir una malla fusionada, el modelo escribe programas en Python dentro de un lenguaje específico de dominio denominado `shape_api`, que Blender 5.2 o superior compila en un árbol de escenas con mallas separadas, nombradas y organizadas por piezas (ruedas, puertas, asas, tapas, extremidades). El repositorio incluye además una interfaz web local de texto a 3D construida con vLLM, Blender sin cabecera y sandboxing mediante bubblewrap.

El adaptador se entrenó de forma conjunta para cuatro tareas del flujo de trabajo: creación de 3D articulado en un solo disparo, parcheo quirúrgico de programas a partir de diagnósticos de IDE, autoevaluación multimodal (VLM) con veredicto sobre un render de estudio y corrección visual localizada mediante cajas envolventes en espacio de mundo. La relevancia actual reside en que emplea síntesis de programas con verificación por ejecución real (el propio Blender actúa como verificador) y RLVR en línea, en lugar de generación de mallas directa o difusión 3D.

El tamaño del repositorio es de 0,3 GB (el adaptador en bf16 ocupa aproximadamente 307 MB). El modelo base, la torre de visión y el LoRA se ejecutan sin cuantización de 4 bits según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer base `Qwen/Qwen3.5-9B` (repositorio PEFT; el detalle de arquitectura del modelo base no está en la información disponible) |
| Parametros totales | Adaptador LoRA r=64, alpha=64, bf16 (~307 MB); los parámetros del modelo base no se detallan en la información disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; la model card indica que el despliegue recomendado usa bf16 sin cuantización de 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`, `tokenizer.json`, `chat_template.jinja`) |

## Arquitectura y entrenamiento

Se trata de un adaptador PEFT de tipo LoRA con rango y alpha iguales a 64, en bf16, entrenado conjuntamente sobre el modelo multimodal `Qwen/Qwen3.5-9B`. El adaptador cubre de forma unificada cuatro etapas del flujo de trabajo web: (1) generación de programas `shape_api` a partir de inglés plano; (2) parcheo quirúrgico tras errores de sintaxis, DSL o `snap=` detectados por diagnósticos de IDE, emitidos como bloques de búsqueda y reemplazo en lugar de reescrituras completas; (3) crítica multimodal a partir de un render con iluminación de estudio en vista tres cuartos, con salida `SEEN:` y veredicto `VERDICT: PASS / FIX / REBUILD`, combinada con comprobaciones automáticas de defectos geométricos (`floating`, `buried`, `below_ground`, `interpenetration`); y (4) edición localizada de escena con diagnóstico exacto de cajas envolventes en espacio de mundo.

La progresión de entrenamiento sigue cuatro fases documentadas en el README. La primera es un ajuste supervisado de calentamiento sobre 2.699 programas verificados, 10 épocas, LoRA bf16 r=64 (`step_6750`). La segunda es autoentrenamiento anclado con 150 reparaciones auditadas, 155 programas autocorregidos y repetición 1:1 (`sft_v4`). La tercera es RLVR en línea controlado con KL/DAPO de 24 pasos y verificador puro de Blender, sin colapso (`rlvr_v1`). La fase final, correspondiente a esta publicación (`pipeline_sft_v4`), parte de `rlvr_v1` y realiza SFT multimodal unificado sobre las cuatro tareas del WebUI, con repetición de `sft_v4`. Los datos de entrenamiento se componen de programas de un DSL propio, audited repairs y renders de verificación; no se indica el número de tokens ni el tamaño del corpus.

## Capacidades

- Generación de modelos 3D articulados de un solo disparo desde inglés plano, con estructura por piezas en un árbol de escenas con pivotes, articulaciones y contactos.
- Síntesis de programas en el DSL `shape_api`, ejecutable en sandbox dentro de Blender.
- Parcheo quirúrgico de código guiado por diagnósticos de IDE y pistas de corrección rápida, mediante bloques de búsqueda y reemplazo.
- Autoevaluación multimodal: renderiza la escena y la realimenta al mismo modelo para emitir un veredicto de validez.
- Detección y corrección de defectos geométricos automatizados: piezas flotantes, enterradas, bajo el suelo e interpenetraciones.
- Edición incremental y localizada de escena seleccionando una pieza por nombre ("Edit this" en la interfaz).
- Soporte multilingüe: únicamente inglés declarado.
- Capacidades de visión: sí, integradas en la torre de visión del modelo base y usadas en la etapa de crítica y corrección visual.
- No se documenta soporte explícito de tool calling genérico ni de razonamiento multi-paso fuera del flujo de parcheo y verificación.

## Casos de uso

- Generación asistida de prototipos 3D en Blender: el modelo escribe un programa `shape_api` que Blender compila en piezas separadas y nombradas, listo para rotar, inspeccionar, colorear o explotar en un visor WebGL. Adecuado porque preserva la estructura de partes en lugar de una malla fusionada.
- Edición incremental de escenas por nombre de pieza: tras el render inicial, la interfaz permite seleccionar una pieza y pedir una modificación; el modelo emite un parche mínimo en lugar de regenerar todo el programa.
- Reparación automática de programas fallidos en pipelines de construcción: ante errores de sintaxis, DSL o `snap=` reportados por el IDE o por Blender, el adaptador produce bloques de búsqueda y reemplazo concretos y acotados, reduciendo el coste frente a reescrituras completas.
- Control de calidad geométrico en producción de activos: las comprobaciones de defectos (`floating`, `buried`, `below_ground`, `interpenetration`) se combinan con la crítica VLM sobre un render de estudio para filtrar piezas defectuosas antes de su entrega.
- Creación de recursos para prototipado experimental o mashups composicionales (por ejemplo, vehículos con piezas híbridas o figuras estilizadas): el modelo opera sobre piezas articuladas, lo que facilita ajustar cada componente después.
- Investigación en síntesis de programas con verificación por ejecución: el repositorio incluye el DSL de referencia, el constructor de Blender, las comprobaciones geométricas y las métricas de entrenamiento, y permite reproducir el ciclo de SFT, autocorrección, RLVR y crítica multimodal.
- Docencia o demostración local de texto a 3D: el visor web integrado muestra el árbol de escenas resultante con opciones de explosión y colores por pieza, sin dependencias de almacenamiento externo.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a métricas internas del propio pipeline sobre 150 peticiones no vistas (construidas sobre 600) y no a benchmarks estándar como MMLU o HumanEval. No se han publicado resultados de benchmarks generales en la información disponible.

| Etapa | Descripción | Unseen 150-Req Built (/600) | Unseen Clean (/600) | Reqs >=1 Clean (/150) |
|---|---|---:|---:|---:|
| `step_6750` | SFT de calentamiento sobre 2.699 programas verificados (10 épocas, bf16 LoRA r=64) | 47,2 % | 10,5 % | 24,0 % |
| `sft_v4` | Autoentrenamiento anclado (150 reparaciones auditadas, 155 autocorregidos, repetición 1:1) | 55,5 % | 15,5 % | 36,0 % |
| `rlvr_v1` | RLVR en línea controlado con KL/DAPO (24 pasos, verificador puro de Blender, sin colapso) | 57,5 % | 15,5 % | 36,7 % |
| `pipeline_sft_v4` (esta release) | SFT multimodal unificado desde `rlvr_v1` en las 4 tareas del WebUI | Métricas finales en `adapter/training_metrics.jsonl` | | |

## Requisitos de hardware

- VRAM: según la model card, el despliegue recomendado ejecuta el modelo base `Qwen/Qwen3.5-9B` en bf16, junto con la torre de visión y el LoRA, sin cuantización de 4 bits.
- GPUs recomendadas: 2 GPU de 24 GB con `TP_SIZE=2` (configuración por defecto) o 1 GPU de 48 GB o más (RTX A6000, L40, A100, H100) con `TP_SIZE=1`.
- Inferencia en GPU de consumo: la model card no reporta cifras V-SOL ni configuraciones de menor VRAM; no se indica que quepa en una GPU de 24 GB de forma aislada en bf16.
- Despliegue: vLLM con soporte de multimodal Qwen3.5 y LoRA, más Blender 5.2 LTS sin cabecera en el PATH (`BLENDER_BIN`). El servidor web (`webui/server.py`) usa únicamente la biblioteca estándar de Python 3.10 o superior y emplea bubblewrap (`bwrap`) para aislar la ejecución de Blender.
- Sistema operativo: Linux recomendado, ya que el sandboxing mediante `bwrap` no está disponible en otros sistemas.
- Latencia y throughput: no se detallan en la información disponible; la model card menciona el uso de ngram speculation en el lanzador de vLLM (`serve_model.sh`) sin cifras públicas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| `fereab/t23d_lora` | LoRA PEFT sobre `Qwen/Qwen3.5-9B` | LoRA r=64, alpha=64 (~307 MB en bf16) | No disponible | Texto a 3D articulado por sintaxis de programa a Blender | Apache-2.0 |
| `Qwen/Qwen3.5-9B` | Modelo base multimodal | 9B (según nombre) | No disponible | Propósito general, texto y visión | No indicada en la información disponible |
| `fereab` (adaptadores LoRA previos) | LoRA sobre modelos de código o texto | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado modelos comparables equivalentes en la misma categoría de texto a 3D por síntesis de programas, por lo que la comparativa con alternativas específicas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la información proporcionada; al tratarse de un adaptador entrenado sobre un corpus propio de programas de DSL y renders, el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: el pipeline mitiga parte del riesgo mediante ejecución real en Blender (el propio Blender actúa como verificador) y crítica multimodal, pero el DSL emitido puede contener piezas desconocidas o programas que compilan pero con geometría inesperada; las tasas de éxito en peticiones no vistas son del 57,5 % en construcción y del 15,5 % en limpieza completa (según `rlvr_v1`), lo que implica una tasa alta de fallos o de reparaciones necesarias.
- Idiomas: solo inglés; no se declara soporte para castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base `Qwen/Qwen3.5-9B` debe verificarse de forma independiente, ya que no se especifica en la información disponible.
- Caveats para producción: requiere Linux con bubblewrap para el sandboxing, Blender 5.2+ instalado en el servidor y vLLM compatible con multimodal y LoRA; no hay cuantizaciones publicadas en el repositorio, por lo que el despliegue en hardware pequeño no está soportado de facto; no se documentan métricas de latencia ni de throughput; el repositorio es reciente y no tiene descargas ni likes (0 descargas, 0 likes registrados).
- El adaptador está acoplado a la versión del tomplate y del DSL contenidos en el repositorio; cambios en el modelo base o en Blender pueden degradar la ejecución de los programas generados.

## Enlaces

- Hugging Face: https://huggingface.co/fereab/t23d_lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia del DSL del dataset: `dataset/dsl_reference.md` (en el repositorio de Hugging Face)
- WebUI y scripts de lanzamiento: `webui/server.py`, `webui/build_worker.py`, `webui/serve_model.sh`, `webui/run.sh` (en el repositorio de Hugging Face)
- Métricas de entrenamiento: `adapter/training_metrics.jsonl` (en el repositorio de Hugging Face)
