# BuboAI/qwen3.5-4b-vision-lora-sk-v3

## Resumen

`qwen3.5-4b-vision-lora-sk-v3` es un adaptador LoRA en FP16 publicado por BuboAI sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo completo, sino un adaptador de rango 32 (`r=32`, `scale=1.0`, `use_rslora=False`) de 129,9 MB y 496 tensores distribuidos en 32 capas, pensado para cargarse dinámicamente sobre el modelo base y ajustar su comportamiento.

El ajuste se realizó sobre el dataset `BuboAI/bubo-vlm-sft-v3` y se centra en capacidades de agente: tool calling con JSON-Schema al estilo OpenAI, integración con Home Assistant (esquema `hyb5`), citas de recuperación aumentada etiquetadas como `# KNOWLEDGE`, concisión en modo voz y fluidez nativa en SK y EN. El adaptador está empaquetado para dos runtimes concretos: `mlx-swift-lm` (Apple Silicon) y CoreML con ejecución en el Neural Engine (`lora_pack` sobre IOSurface), además de ser compatible con PEFT de Hugging Face.

Es relevante ahora porque demuestra un patrón poco habitual: un adaptador LoRA único, conmutables en tiempo de ejecución, que sirve tanto para MLX como para CoreML ANE sin necesidad de fusionar pesos ni duplicar artefactos. El adaptador se entrenó con el modelo base en 6 bits (`BuboAI/qwen3.5-4b-vision-mlx-6bit`), lo que condiciona su calibración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-4B (MLX / CoreML) |
| Parametros totales | No disponible para el modelo base; el adaptador tiene 129,9 MB en FP16 y 496 tensores en 32 capas (r=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base verificado en 6 bits MLX/CoreML; adaptador en FP16 |
| Idiomas soportados | EN y SK (segun la model card; el campo de idiomas del repo figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors + adapter_config.json; subcarpeta `lora_adapter/` para PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 con `scale=1.0` y sin RS-LoRA, aplicado sobre el modelo base `Qwen/Qwen3.5-4B`. El adaptador ocupa 496 tensores repartidos en las 32 capas del transformer. La salud del espectro SVD se reporta como `HEALTHY_MULTI_SUBSPACE`, con rango efectivo de 20,27 sobre 32, contribución top-1 del 25,7% y norma de Frobenius de la actualización de pesos `||dW||_F = 0,7523`.

El entrenamiento se hizo sobre `BuboAI/bubo-vlm-sft-v3`, con una pérdida de evaluación mínima de 1,0833 en el paso 250 y un resultado de 8/9 en las pruebas de humo posteriores al entrenamiento. El adaptador se calibró contra la versión en 6 bits del modelo base (`BuboAI/qwen3.5-4b-vision-mlx-6bit`), donde se comprobó que un `lora_parameters.scale` de 0,6 reduce la norma efectiva de la actualización a `||dW||_F = 0,4514`. Con esa calibración, la verificación en runtime (v3.7) reporta 25/25 en tool calling con esquema OpenAI `hyb5` (incluidas 12/12 herramientas de fecha) y 15/16 skills activas en Live-Swift, con 32/33 turnos correctos (97,0%). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Tool calling con JSON-Schema al estilo OpenAI, con esquema `hyb5` específico para Home Assistant.
- Ejecución de flujos de agente con múltiples pasos, orientada a automatización de domótica.
- Citación de fuentes en respuestas generadas con RAG, mediante bloques `# KNOWLEDGE`.
- Modo voz con respuestas breves y control de verbosidad.
- Fluidez bilingüe en EN y SK (eslovaco) según la model card.
- Conmutación en tiempo de ejecución del adaptador sobre el modelo base sin recompilar.
- Compatibilidad con tres rutas de ejecución: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` con ejecución en ANE y PEFT de Hugging Face.
- Capacidades heredadas del modelo base Qwen3.5-4B no verificadas de forma independiente en esta ficha.

## Casos de uso

- Automatización de domótica con Home Assistant: el adaptador expone las herramientas del esquema `hyb5` y gestiona el bucle de llamada a herramientas con resultados de 25/25 en las pruebas publicadas. Es adecuado porque el entrenamiento se hizo específicamente sobre ese esquema.
- Asistente de voz en dispositivos Apple: el empaquetado en `lora_pack` para CoreML ANE permite ejecutar el adaptador en el Neural Engine de Apple Silicon sin GPU dedicada, y el ajuste de concisión reduce la latencia percibida en respuestas habladas.
- Generación de llamadas a funciones en aplicaciones de escritorio con MLX: integración directa con `mlx-swift-lm` mediante `LoRAContainer` y archivos `adapters.safetensors` en la raíz del repositorio.
- Intercambio en caliente de adaptadores: el mismo modelo base con 6 bits puede atender peticiones con distintos adaptadores cargados dinámicamente, útil en servidores que sirvan variantes por cliente o por dominio.
- Respuestas con citas en asistentes de documentación interna: los bloques `# KNOWLEDGE` permiten atribuir cada afirmación a fragmentos recuperados, lo que facilita la auditoría en entornos con trazabilidad exigida.
- Pipelines PEFT para investigación: la subcarpeta `lora_adapter/` permite cargar el adaptador con PEFT sobre el Qwen base para evaluación comparativa sin depender de runtimes Apple.
- Asistentes bilingües EN/SK en soporte técnico: la fluidez declarada en eslovaco cubre despliegues en mercados centroeuropeos que no suelen estar cubiertos por adaptadores específicos.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Perdida de evaluacion | 1,0833 | Paso 250 del entrenamiento |
| Pruebas de humo post-entrenamiento | 8/9 | Probes del autor |
| Tool calling OpenAI (`hyb5`) | 25/25 (100,0%) | Con base en 6 bits y `scale=0.6` |
| Herramientas de fecha | 12/12 | Subconjunto del anterior |
| Live-Swift skills activas | 15/16 | Con 32/33 turnos correctos (97,0%) |
| Salud SVD | `eff_rank=20.27/32`, `top1=25.7%` | Diagnóstico del adaptador |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros estándar).

## Requisitos de hardware

- VRAM del adaptador: 129,9 MB en FP16. El modelo base Qwen3.5-4B añade su propio requisito, no detallado en la información disponible.
- Ejecución verificada sobre Apple Silicon mediante MLX y llegar a CoreML ANE, diseñado para chips de la serie M.
- GPU CUDA: no se ha verificado; la librería declarada del repositorio es `mlx`, no hay despliegue CUDA documentado.
- Cabe en hardware consumer Apple: sí, al menos con chips Apple Silicon. No hay datos para GPUs de consumo NVIDIA/AMD.
- Despliegue: `mlx-swift-lm` (LoRAContainer), `BuboCoreMLRunner` (ANE) y PEFT de Hugging Face. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repositorio completo ocupa 2,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `BuboAI/qwen3.5-4b-vision-lora-sk-v3` | Adaptador LoRA r=32 sobre Qwen3.5-4B | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| `BuboAI/qwen3.5-4b-vision-mlx-6bit` | Base cuantizado en 6 bits | No disponible | No disponible | Hugging Face, referenciado por el autor |
| `Qwen/Qwen3.5-4B` | 4B | No disponible | No disponible | Hugging Face, modelo base |

No se dispone de datos comparativos con adaptadores LoRA alternativos de la misma categoría.

## Limitaciones y advertencias

- Al ser un adaptador, depende del modelo base `Qwen/Qwen3.5-4B`; sin él no es usable.
- La calibración óptima de `lora_parameters.scale` (0,6) se midió sobre la versión 6 bits, no sobre el modelo base en FP16. Reutilizar el adaptador con otro modelo base o cuantización puede degradar el tool calling.
- El campo de idiomas del repositorio figura como no disponible, aunque la model card declara EN y SK. No hay evaluación multilingüe formal publicada.
- Riesgo de alucinación no cuantificado: las pruebas son de humo (8/9) y de skills específicos, no de generación libre evaluada frente a un benchmark estándar.
- Los datos de despliegue son escasos: 0 descargas y 0 likes, y runtime limitado a ecosistema Apple.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base antes de desplegar.
- No hay información sobre sesgos ni sobre requisitos de seguridad para gabinetes de trading u otros entornos sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-lora-sk-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de ajuste (`bubo-vlm-sft-v3`), referenciado en la model card: `BuboAI/bubo-vlm-sft-v3` (no se ha podido confirmar el enlace directo)
- Base en 6 bits para MLX/CoreML: `BuboAI/qwen3.5-4b-vision-mlx-6bit` (no se ha podido confirmar el enlace directo)
- No se encontraron otros enlaces relevantes (papers, blogs, demos) en la búsqueda web.
