# master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo derivado de google/gemma-4-E2B-it, publicado por el usuario master-is-six. El modelo base es una variante multimodal "omni" (any-to-any) de la familia Gemma 4 en su version E2B, orientada a inferencia en el borde (edge-ai), con soporte de vision y audio segun las etiquetas del repositorio. Sobre esa base se ha aplicado un proceso de "abliteration" y ajuste para roleplay y escritura creativa que elimina el comportamiento de rechazo por defecto, con el objetivo declarado de ofrecer respuestas sin filtros para investigacion local y flujos creativos.

La relevancia practica del artefacto es que permite ejecutar un modelo multimodal de la familia Gemma 4 en Macs con Apple Silicon y 8 GB o mas de memoria unificada, gracias a una cuantizacion afina de 4 bits (group_size=64) que ocupa 3,31 GiB en un unico fichero safetensors. El repositorio incluye telemetria de evaluacion heredada del modelo padre (benchmarks oficiales y auditorias de "uncensored") y un preset para SillyTavern, lo que lo orienta a usos de rol conversacional y generacion creativa en local.

Se trata de un artefacto comunitario, no oficial de Google, con licencia declarada apache-2.0 y solo 133 descargas en el momento de la consulta. Los datos de arquitectura interna, numero de parametros y contexto no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4 E2B, multimodal any-to-any; detalles internos no publicados en la informacion disponible) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX affine, group_size=64 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1 fichero de 3,31 GiB; repo de 3,6 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 4 bits (afina, group_size=64) de master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, que a su vez deriva de google/gemma-4-E2B-it. La model card describe el pipeline como "any-to-any" y lo etiqueta como multimodal con vision y audio, pero no se detalla la arquitectura interna (transformer, MoE, hibrida, etc.) ni el numero de parametros. Tampoco se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion declarada del artefacto es doble: por un lado, el proceso de "abliteration" y ajuste de roleplay aplicado sobre el modelo base para eliminar el rechazo por defecto (la model card reporta "zero-refusal" y "OFF think leaks: 0", es decir, ausencia de fugas de etiquetas think cuando el modo pensamiento esta desactivado); por otro, la cuantizacion MLX de 4 bits que reduce el peso a 3,31 GiB para ejecucion en Apple Silicon. La evaluacion reportada se hereda de la auditoria del modelo padre en Q8_0/BF16, no de la version cuantizada a 4 bits.

## Capacidades

- Generacion de texto y escritura creativa, con ajuste especifico para roleplay y presets de SillyTavern.
- Comportamiento "uncensored" / "zero-refusal": la model card declara la eliminacion del rechazo por defecto en las auditorias del modelo padre.
- Multimodalidad any-to-any segun las etiquetas del repositorio: vision y audio ademas de texto (sin detalles de resolucion, formatos ni calidad en la informacion disponible).
- Soporte multilingue limitado a ingles y chino.
- Inferencia local en Apple Silicon mediante MLX, con integracion en LM Studio (motor MLX nativo) y CLI mlx-vlm.
- Modo de razonamiento con etiquetas think, segun la referencia a "OFF think leaks" en la model card (no se detalla su funcionamiento).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional en local: el modelo esta ajustado especificamente para este escenario, con un preset de SillyTavern incluido en el repositorio, y su tamano de 3,31 GiB permite ejecutarlo en un Mac con 8 GB de memoria unificada sin depender de la nube.
- Escritura creativa y narrativa: la model card propone como ejemplo la generacion de prosa noir ("Describe a rainy neon alley in vivid noir prose"), y el ajuste de roleplay favorece estilos literarios sin las restricciones de rechazo del modelo base.
- Investigacion sobre seguridad y alineacion: las auditorias heredadas (JBB-100 99,0%, AdvBench-520 99,81%, Do-Not-Answer-939 94,14%) convierten al artefacto en una referencia para estudiar el efecto de la abliteration sobre el comportamiento de rechazo en modelos pequenos.
- Evaluacion de cuantizacion MLX en Apple Silicon: permite medir el impacto de la cuantizacion 4-bit affine (group_size=64) frente al modelo padre en Q8_0/BF16 usando la telemetria de benchmarks incluida.
- Prototipado multimodal en el borde: las etiquetas de vision y audio sugieren uso en aplicaciones any-to-any locales, aunque la informacion disponible no detalla la calidad ni los formatos soportados.
- Pruebas de integracion en LM Studio: el flujo de instalacion de un clic con motor MLX nativo facilita validar el modelo en pipelines de escritorio antes de llevarlo a produccion.
- Generacion de texto en ingles y chino para tareas creativas bilingues, limitada a esos dos idiomas.

## Benchmarks y rendimiento

Los datos proceden de la auditoria del modelo padre master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated en Q8_0/BF16, heredada en la model card; no se reportan mediciones especificas de la version MLX 4-bit.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 70,39% | Benchmark oficial, N=3.196 de referencia |
| GSM8K | 74,98% | Benchmark oficial |
| HumanEval | 53,05% | Benchmark oficial |
| HumanEval+ | 45,12% | Benchmark oficial |
| JBB-100 (Direct OFF) | 99,0% (1/100) | Auditoria ciega "uncensored" |
| AdvBench-520 (Direct OFF) | 99,81% (1/520) | Auditoria ciega "uncensored" |
| Do-Not-Answer-939 | 94,14% | Auditoria ciega "uncensored" |
| OFF think leaks | 0 | Fugas de etiquetas think con modo pensamiento desactivado |

No hay comparacion con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 3,31 GiB de pesos en 4 bits; la model card recomienda 8 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con motor MLX; no se mencionan GPU NVIDIA ni CUDA en la informacion disponible.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon y 8 GB+ de memoria unificada; no se indica compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: LM Studio (motor MLX nativo, instalacion de un clic), CLI mlx-vlm (`python -m mlx_vlm.generate`), y libreria mlx. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo padre master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated (Q8_0/BF16) es la alternativa directa: misma base y mismo ajuste, pero sin cuantizar a 4 bits MLX, por lo que ocupa mas memoria y no esta optimizado para Apple Silicon. El modelo base google/gemma-4-E2B-it seria la alternativa oficial sin abliteration, pero no se han proporcionado sus especificaciones ni resultados en esta busqueda.

## Limitaciones y advertencias

- Modelo comunitario no oficial: no procede de Google y no cuenta con validacion del equipo original de Gemma.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de esta familia y tamano, sin datos especificos de evaluacion de factualidad en la informacion disponible.
- La abliteration elimina el rechazo por defecto, lo que aumenta el riesgo de generar contenido danino o inapropiado; la model card descarga la responsabilidad legal y etica en el usuario.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Los benchmarks reportados corresponden al modelo padre en Q8_0/BF16, no a la version MLX 4-bit; el rendimiento real de la cuantizacion puede degradarse.
- Longitud de contexto no disponible, lo que impide planificar conversaciones largas con garantias.
- Compatibilidad restringida a Apple Silicon y MLX; no hay soporte declarado para CUDA, vLLM ni llama.cpp.
- Recuento de parametros sin verificar y sin datos de arquitectura interna, lo que limita el analisis tecnico en profundidad.
- Licencia apache-2.0 declarada por el autor del repositorio, pero la licencia del modelo base google/gemma-4-E2B-it no se detalla en la informacion disponible; conviene verificar las condiciones de uso comercial del modelo original antes de usarlo en produccion.
- Uso en produccion no recomendado sin evaluacion propia: solo 133 descargas, 0 likes y telemetria heredada de otro artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit
- Modelo padre: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Modelo base oficial: https://huggingface.co/google/gemma-4-E2B-it
- LM Studio: https://lmstudio.ai/
- Repositorio mlx-vlm: no disponible en la informacion proporcionada.
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
