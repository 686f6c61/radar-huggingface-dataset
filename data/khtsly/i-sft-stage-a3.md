# khtsly/i-sft-stage-a3

## Resumen

khtsly/i-sft-stage-a3 es un modelo de lenguaje publicado por el usuario independiente khtsly en Hugging Face. Se distribuye en formato safetensors con código personalizado (`custom_code`) y una arquitectura no estándar, lo que implica que su carga requiere confiar en la implementación empaquetada en el repositorio. El nombre sugiere que se trata de una etapa intermedia de un proceso de fine-tuning supervisado (SFT), probablemente la tercera iteración de la fase A de un pipeline de alineamiento.

El dato más relevante es el desajuste entre el número de parámetros declarado en los safetensors (1.262.114.551, es decir, unos 1,26 mil millones) y el tamaño del repositorio, de 436,2 GB. Esa proporción es anómala para pesos en bf16 o fp16 (que rondarían los 2,5 GB), lo que apunta a que el repositorio contiene checkpoints adicionales, estados del optimizador, datos de entrenamiento u otros artefactos no documentados. El tag `luau_coder` sugiere una especialización hacia generación de código en Luau, el lenguaje derivado de Lua usado en Roblox.

El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar. No hay pipeline declarado, ni licencia, ni idiomas, ni model card pública con detalles de arquitectura o entrenamiento. Con cero descargas y un único like, se trata de un artefacto de investigación sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (requiere `custom_code`; no se especifica transformer, MoE ni híbrida) |
| Parametros totales | 1.262.114.551 (según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con `custom_code` |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 436,2 GB |
| Fecha de creacion / actualizacion | 2026-12-11 / 2026-12-12 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna. El tag `custom_code` indica que el modelo no se carga con una clase estándar de Transformers, sino con código propio incluido en el repositorio, lo que impide determinar a priori si se trata de un transformer denso, una variante MoE, un modelo híbrido con capas de estado o una arquitectura experimental. El nombre `i-sft-stage-a3` sugiere una etapa de fine-tuning supervisado dentro de un pipeline por fases, pero no hay detalles sobre el dataset, el número de tokens, la composición de los datos ni si hubo etapas posteriores de RLHF o DPO.

El tag `luau_coder` apunta a un entrenamiento orientado a código Luau, aunque no se especifica si es un modelo base reentrenado o un fine-tuning sobre otro modelo. Tampoco hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento. La relación entre los 1,26 mil millones de parámetros y los 436,2 GB del repositorio no está explicada en la información disponible.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de 1,26 mil millones de parámetros, pero no verificada.
- Generación de código: el tag `luau_coder` sugiere especialización en Luau, sin confirmación documental.
- Razonamiento y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de scripts Luau para Roblox: si el tag `luau_coder` refleja el entrenamiento real, el modelo podría asistir en la escritura de scripts de gameplay, sistemas de inventario o lógica de servidor en Luau; requiere validación previa con prompts controlados.
- Autocompletado de código en editores: por su tamaño (1,26 mil millones de parámetros), podría desplegarse en local para autocompletar fragmentos de código, siempre que la arquitectura custom sea compatible con los motores de inferencia habituales.
- Experimentación en investigación de SFT: al tratarse de una etapa intermedia de un pipeline de fine-tuning, es útil como referencia para estudiar cómo evoluciona un modelo entre fases de entrenamiento.
- Evaluación de arquitecturas no estándar: el uso de `custom_code` lo convierte en un caso de estudio para probar la portabilidad de pesos entre frameworks.
- Fine-tuning posterior sobre dominios específicos: si la licencia lo permite (no disponible), podría servir como base para ajustes en tareas de código acotadas.
- Pruebas de robustez y seguridad: útil para medir el comportamiento de un checkpoint intermedio de SFT ante prompts adversarios antes de llegar a la etapa final de alineamiento.

En todos los casos, la ausencia de model card, licencia e idiomas declarados obliga a una validación empírica antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,26 mil millones de parámetros, en fp16 serían unos 2,5 GB de pesos; en int8, unos 1,3 GB; en int4, unos 0,7 GB. Estas cifras son estimaciones por tamaño y no están confirmadas para esta arquitectura.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) serían suficientes por VRAM para los pesos en fp16; una A100 o H100 solo serían necesarias si el código custom exige más memoria o si se procesan contextos muy largos.
- Cabe en GPU de consumo: probablemente sí, en tarjetas con 8 GB o más, sujeto a la implementación custom.
- Opciones de despliegue: al no haber GGUF ni integración estándar en Transformers, llama.cpp, Ollama, vLLM y TGI no están garantizados; la vía más plausible es cargar los safetensors con el `custom_code` del repositorio y PyTorch.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 436,2 GB, por lo que la descarga y el almacenamiento son un requisito práctico importante, independientemente de la VRAM de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| khtsly/i-sft-stage-a3 | 1,26 B | no disponible | no disponible | gated | `custom_code`, sin benchmarks |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 768 | Apache 2.0 | abierta | Especializado en código, integración estándar en Transformers |
| DeepSeek-Coder-1.3B | 1,3 B | 16 384 | DeepSeek License | abierta | Base de código, sin `custom_code` |
| StarCoder2-3B | 3 B | 16 384 | BigCode OpenRAIL-M | abierta | Mayor tamaño, licencia con restricciones de uso |

La comparación es orientativa: no hay datos de rendimiento del modelo de khtsly, y su licencia y arquitectura no están documentadas, lo que dificulta una equiparación rigurosa con alternativas establecidas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; tratar como no apto para producción hasta verificarlo.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción y posiblemente restricciones adicionales de uso.
- `custom_code`: cargar el modelo implica ejecutar código del autor del repositorio, con el riesgo de seguridad que ello conlleva; auditar antes de usar en entornos sensibles.
- Riesgo de alucinación: esperable en un modelo de 1,26 mil millones de parámetros, especialmente en razonamiento y matemáticas.
- Desajuste de tamaño: 436,2 GB de repositorio frente a 1,26 mil millones de parámetros indica artefactos no documentados; verificar qué se descarga realmente.
- Sin validación comunitaria: cero descargas y un like; no hay evidencia externa de calidad.
- Posible checkpoint intermedio: al ser una etapa de SFT, puede no estar alineado para uso final y presentar comportamientos inconsistentes.
- Idiomas no declarados: no se puede asumir soporte multilingüe ni siquiera en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/khtsly/i-sft-stage-a3
