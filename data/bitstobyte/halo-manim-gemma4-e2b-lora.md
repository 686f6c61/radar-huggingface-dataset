# bitsTobyte/halo-manim-gemma4-e2b-lora

## Resumen

Halo Manim Gemma4 E2B LoRA es un adaptador PEFT (LoRA) desarrollado por bitsTobyte sobre el checkpoint `google/gemma-4-E2B-it`. Su propósito es responder a encargos de creación y a peticiones de edición dirigida de escenas Manim, devolviendo siempre un programa completo que define `class Main(Scene)`. El adaptador se entrenó en el marco de la White Circle Halo Competition, en la pista `ft-gemma`, y está pensado para renderizado Cairo con `Text` y formas nativas de Manim, sin SVG, LaTeX, narración ni activos externos.

El adaptador se compone de 5.357.568 parámetros LoRA en bfloat16, aplicados a las proyecciones de atención del modelo base con rango 16 y alpha 32. El entrenamiento se realizó sobre un conjunto muy reducido de 37 ejemplos (23 creaciones adaptadas de datos fijados de `sebastianboehler/autoresearch-manim` y 14 ediciones originales), en 171 segundos de GPU sobre una RTX PRO 6000.

Es relevante como caso de estudio de ajuste fino eficiente en un dominio muy específico (generación de código Manim) y porque la model card publica una evaluación honesta y detallada que distingue entre cumplimiento de contrato de código, renderizado local y validación visual manual. Los resultados muestran una mejora clara en ediciones dirigidas, pero un rendimiento prácticamente nulo en la creación de escenas nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E2B |
| Parametros totales | 5.357.568 parámetros LoRA (bfloat16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta además a los términos de licencia de Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre las proyecciones de atención del modelo base `google/gemma-4-E2B-it`, en revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`. Se entrenaron 5.357.568 parámetros en bfloat16 con rango 16 y alpha 32. La receta seleccionada es `competition/manim_agent/configs/final-e2b-lora-v2.yaml`, ejecutada sobre el commit base `d18283633f241412d888c2d9a3c3858698be38bd` con la imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.0` en una RTX PRO 6000. El job de entrenamiento `6b1ec170cc12545d6566cd73` duró 171 segundos de GPU y guardó `checkpoint-74`.

El conjunto de entrenamiento consta de 37 ejemplos: 23 creaciones adaptadas de datos fijados del repositorio `sebastianboehler/autoresearch-manim` y 14 ediciones originales. Las familias de desarrollo y de test final son independientes del conjunto de entrenamiento. No se documentan detalles sobre el volumen de tokens, la composición lingüística del dataset ni el uso de RLHF o DPO. El adaptador está diseñado para producir código Manim compatible con renderizado Cairo, usando `Text` y formas integradas, y evitando SVG, LaTeX, narración y activos externos.

## Capacidades

- Generación de código Manim: produce programas completos que definen `class Main(Scene)`.
- Edición dirigida de escenas existentes: recibe el programa previo completo y devuelve una versión modificada.
- Cumplimiento de un contrato de salida estricto: el resultado debe ser código fuente devuelto sin marcas de bloque de código; un bloque delimitado o un fallo de render se considera fallo.
- Renderizado Cairo con `Text` y formas nativas de Manim (sin SVG, LaTeX, narración ni activos externos).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Edición dirigida de escenas Manim en producción: el adaptador recibe el programa completo previo y una instrucción de cambio, y devuelve el programa modificado. Es su punto fuerte: 54/54 de cumplimiento de contrato de código y 51/54 de renderizado local en el test final.
- Asistente de iteración sobre animaciones educativas: un usuario puede pedir cambios puntuales (colores, duraciones, posiciones) sobre una escena ya validada, aprovechando que las ediciones preservan el programa original.
- Automatización de pipelines de generación de vídeo matemático: integrado en un flujo que valide el renderizado antes de publicar, el adaptador puede encargarse de las peticiones de modificación sobre escenas base aprobadas.
- Prototipado rápido de material docente: para crear escenas nuevas el adaptador no es fiable (0/54 de validación visual en creación), por lo que su uso realista es como capa de edición sobre escenas creadas por otros medios.
- Evaluación comparativa de ajuste fino eficiente: sirve como referencia metodológica para estudiar LoRA de rango 16 sobre dominios de código muy restringidos.
- Investigación en contratos de salida estricta: útil para estudiar cómo un adaptador pequeño aprende a respetar formatos de salida verificables (devolver solo código fuente).
- No se recomienda su uso para generación de escenas Manim desde cero ni como asistente de código general.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las métricas distinguen cumplimiento de contrato de código (source), renderizado local y validación visual manual.

| Conjunto | Modelo | Source | Render local | Visual manual |
|---|---|---|---|---|
| Rerun congelado 6 casos, seeds 42/43/44 (18 intentos) | Base | 0/18 | no disponible | no disponible |
| Rerun congelado 6 casos, seeds 42/43/44 (18 intentos) | Adaptador | 12/18 | 7/18 | 0/18 |
| Desarrollo corregido 12 casos, seed 42 | Adaptador | 7/12 | 7/12 | 5/12 (0/6 creación, 5/6 edición) |
| Test final 36 casos, 3 seeds (108 intentos) | Base | 0/108 | 0/108 | 0/108 |
| Test final 36 casos, 3 seeds (108 intentos) | Adaptador | 70/108 | 57/108 | 30/108 |
| Test final, creación (54 intentos) | Adaptador | 16/54 | 6/54 | 0/54 |
| Test final, edición (54 intentos) | Adaptador | 54/54 | 51/54 | 30/54 |

Nota: la puntuación de source se ejecutó en la imagen Halo; el renderizado y la revisión visual manual se hicieron en macOS local, no en la imagen oficial.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 10,7 MB en bfloat16 (5.357.568 parámetros × 2 bytes), por lo que el requisito real de VRAM lo determina el modelo base Gemma 4 E2B.
- Requisitos de VRAM del modelo base: no disponibles en la información proporcionada.
- GPU utilizada en el entrenamiento: una RTX PRO 6000.
- No se documenta si el modelo base cabe en GPU de consumo; no disponible.
- Opciones de despliegue: carga como adaptador PEFT con el procesador del modelo base fijado. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput de inferencia: no disponibles. El entrenamiento consumió 171 segundos de GPU.
- El renderizado local de los programas generados requiere Manim Community 0.22.1 en un entorno separado; la imagen oficial Halo 1.3.0 no incluye Manim ni FFmpeg.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El adaptador es específico de la pista `ft-gemma` de la White Circle Halo Competition y no se documentan alternativas equivalentes.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Halo Manim Gemma4 E2B LoRA | 5,36 M LoRA sobre Gemma 4 E2B | no disponible | Apache-2.0 + términos Gemma 4 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las escenas nuevas fallan con frecuencia: 0/54 de validación visual manual en creación en el test final, y solo 6/54 de renderizado local.
- El adaptador puede producir código inválido o incompleto, especialmente en escenas nuevas.
- No se ha demostrado una corrección amplia en Manim ni mejoras generales de codificación; el ajuste es de dominio muy restringido.
- La licencia Apache-2.0 del adaptador convive con los términos de licencia de Gemma 4 del modelo base; deben leerse antes de redistribuir o usar.
- La carga pública del adaptador estaba pendiente de verificación tras la subida según la model card.
- La puntuación visual manual se hizo en macOS local, no en la imagen oficial; no constituye una puntuación visual oficial.
- El comando de rerun con imagen pública limpia y su tiempo en caché fría no se han probado.
- El conjunto de entrenamiento es muy pequeño (37 ejemplos), lo que limita la generalización.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos más allá de la generación de código incorrecto.
- Para producción, debe ejecutarse en un entorno aislado, sin credenciales y con límites de tiempo y recursos.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/bitsTobyte/halo-manim-gemma4-e2b-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Términos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset asociado: https://huggingface.co/datasets/bitsTobyte/halo-manim-gemma4-data
- Datos de referencia de entrenamiento: `sebastianboehler/autoresearch-manim` (no se proporciona URL directa)
- Repositorio de la competición y contrato de salida: `competition/manim_agent/OUTPUT_CONTRACT.md` (no se proporciona URL directa)
