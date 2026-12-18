# ACEPrism/WebSeeker

## Resumen

WebSeeker es una familia de agentes de navegador (browser agents) especializados en tareas web de horizonte largo, desarrollada por ACEPrism. Se trata de un ajuste fino (finetune) de los modelos Qwen3.5-9B y Qwen3.5-27B sobre trayectorias de profesor generadas con WebRelay, un pipeline de síntesis de tareas. El modelo resuelve el problema de la ejecución autónoma de tareas web complejas que requieren múltiples pasos, razonamiento intermedio y uso de herramientas, un escenario donde los modelos generalistas suelen perder el hilo o abandonar antes de completar el objetivo.

El repositorio distribuye dos checkpoints completos en BF16: una variante de 9.4B parámetros (4 shards safetensors, 18.8 GB) y otra de 27.4B (12 shards, 54.7 GB). Ambos se cargan como cualquier checkpoint de Qwen3.5 y emplean una plantilla de chat modificada respecto a la original, que preserva el razonamiento del asistente entre turnos y delega la apertura del bloque de razonamiento al propio modelo. La licencia es Apache-2.0, heredada de los modelos base.

La relevancia actual del modelo radica en su enfoque específico: no es un modelo generalista más, sino un agente entrenado explícitamente para tareas de navegación multi-paso con observaciones visuales y textuales (pipeline image-text-to-text), lo que lo hace candidato para automatización de flujos web, investigación asistida y evaluación de agentes en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 9.4B (variante 9B) / 27.4B (variante 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards en 9B, 12 shards en 27B) |

## Arquitectura y entrenamiento

WebSeeker se construye mediante ajuste fino supervisado sobre los modelos base Qwen3.5-9B y Qwen3.5-27B. La arquitectura subyacente es la de Qwen3.5, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto, lo que encaja con el pipeline declarado `image-text-to-text` y con el escenario de agentes de navegador que observan capturas de pantalla junto con el estado textual de la página.

El entrenamiento utiliza trayectorias de profesor (teacher trajectories) sobre tareas sintetizadas con WebRelay, un sistema de generación de tareas web de horizonte largo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacable es la plantilla de chat personalizada: mantiene el razonamiento del asistente en turnos anteriores (antes del último mensaje del usuario) y no abre el bloque de razonamiento en el prompt de generación, de modo que el modelo emite por sí mismo las etiquetas think. Este comportamiento se puede revertir con `preserve_thinking=false` para recuperar el comportamiento estándar de Qwen3.5.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas web de horizonte largo.
- Procesamiento de entradas multimodales imagen-texto (observación de capturas de pantalla junto con texto).
- Ejecución de tareas de navegador encadenadas: el modelo planifica, actúa y verifica a lo largo de múltiples pasos.
- Modo de razonamiento explícito mediante etiquetas think, con preservación del razonamiento entre turnos.
- Integración como checkpoint estándar de Qwen3.5 en transformers y endpoints compatibles.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades de visión, audio u otras modalidades adicionales: no documentadas.

## Casos de uso

- Automatización de flujos web repetitivos: el modelo puede ejecutar secuencias de acciones (rellenar formularios, navegar entre páginas, extraer datos) manteniendo el estado a lo largo de múltiples pasos, gracias a su entrenamiento específico sobre trayectorias de horizonte largo.
- Investigación asistida en la web: dado un objetivo de búsqueda, el agente planifica consultas, abre resultados y sintetiza información, usando la entrada multimodal para interpretar capturas de pantalla cuando el contenido no es accesible como texto.
- Evaluación de agentes de navegador: el repositorio incluye un benchmark y un juez asociados a WebRelay, por lo que el modelo sirve como referencia para medir el rendimiento de otros agentes en tareas web sintetizadas.
- Integración en pipelines de automatización de QA web: el modelo puede inspeccionar páginas renderizadas (imagen) y texto para detectar regresiones visuales o de contenido en entornos de staging.
- Asistentes de compras o comparación de productos: el agente navega catálogos, compara especificaciones y resume opciones, aprovechando la ventana de razonamiento preservada entre turnos para no perder el objetivo.
- Generación de datos sintéticos de interacción web: las trayectorias producidas por el modelo pueden usarse para entrenar o evaluar otros agentes, dado que el modelo fue entrenado sobre trayectorias de profesor del mismo dominio.
- Despliegue como servicio compatible con endpoints: al cargarse como checkpoint Qwen3.5 estándar, puede servirse en infraestructura de inferencia existente sin adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia un paper (arXiv:2612.02298) y un benchmark asociado a WebRelay, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18.8 GB para la variante 9B y 54.7 GB para la 27B (tamaño de los pesos publicados), más overhead de activaciones y KV cache.
- GPU recomendadas: la variante 27B requiere GPUs de 80 GB (A100, H100) para BF16; la variante 9B cabe en una A100 40 GB o en GPUs de 24 GB con cuantización.
- Cabe en GPU de consumo: la variante 9B en cuantización de 8 bits o 4 bits puede ejecutarse en RTX 4090 (24 GB) o GPUs similares; la 27B no cabe en BF16 en GPUs de consumo.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; al ser un checkpoint Qwen3.5 estándar, es compatible con servidores de inferencia que soporten esa arquitectura (vLLM, TGI, llama.cpp/Ollama si se generan cuantizaciones GGUF, no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebSeeker 9B | 9.4B | no disponible | Agente de navegador (finetune Qwen3.5-9B) | Apache-2.0 | Hugging Face |
| WebSeeker 27B | 27.4B | no disponible | Agente de navegador (finetune Qwen3.5-27B) | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista multimodal | Apache-2.0 (heredada) | Hugging Face |
| Qwen3.5-27B (base) | 27B | no disponible | Modelo generalista multimodal | Apache-2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre WebSeeker y los modelos base ni con otros agentes de navegador en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar de Qwen3.5, es previsible que comparta los sesgos de los datos de entrenamiento del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas web, el riesgo de interpretar incorrectamente el estado de la página o inventar resultados es relevante y debe mitigarse con verificación externa.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base Qwen3.5 y del benchmark/judge asociado.
- Caveats para producción: la plantilla de chat modificada debe usarse tal cual para reproducir el comportamiento evaluado; cambiar a la plantilla estándar de Qwen3.5 altera la preservación del razonamiento entre turnos. El modelo está especializado en tareas web y puede degradarse en dominios ajenos. El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ACEPrism/WebSeeker
- Paper (arXiv:2612.02298): https://arxiv.org/abs/2612.02298
- Project page: https://ace-prism.github.io/WebRelay/
- Benchmark y judge (GitHub): https://github.com/ACE-Prism/WebRelay
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
