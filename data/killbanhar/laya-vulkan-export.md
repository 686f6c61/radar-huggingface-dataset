# killbanhar/laya-vulkan-export

## Resumen

Laya Vulkan export es un artefacto derivado de `convaiinnovations/laya`, un modelo de decisión de 421 millones de parámetros basado en la arquitectura ModernBERT. Este repositorio no contiene los pesos originales en formato convencional, sino una exportación compilada en formato `.pte` destinada al backend de delegación GPU Vulkan de PyTorch ExecuTorch, lo que permite ejecutar el modelo íntegramente en la GPU de dispositivos Android reales.

El autor, killbanhar, publica aquí el resultado de un trabajo de exportación e ingeniería que incluye parches para GPUs que carecen de `storageBuffer8BitAccess` (como la Qualcomm Adreno 619), consiguiendo delegación completa de 62 de las 63 particiones de nivel superior al backend Vulkan. El modelo base es un clasificador o modelo de decisión orientado a conversación, según indica el nombre del repositorio original (`convaiinnovations/laya`).

Su relevancia radica en demostrar que es viable ejecutar un transformer de 421M parámetros con aceleración GPU en hardware móvil de gama media mediante ExecuTorch, con tiempos de inferencia medidos de 3,86 s en una Arm Mali-G72 y 5,9 s en una Adreno 619. El repositorio ocupa 1,7 GB y se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), exportado a ExecuTorch `.pte` con delegacion Vulkan |
| Parametros totales | 421 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportacion FP32 (unico artefacto publicado); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pte` (ExecuTorch); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un ModernBERT de 421M parámetros, un transformer encoder que incorpora mejoras de eficiencia propias de esa familia (atención con rotación posicional y kernels optimizados, entre otras). Según la model card del export, se trata de un "decision model" orientado a conversación, aunque no se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de este repositorio no está en el entrenamiento, sino en el proceso de exportación: se compila el modelo a ExecuTorch con el delegado Vulkan y se aplican parches para sortear la ausencia de `storageBuffer8BitAccess` en ciertas GPUs móviles. El resultado es una delegación casi completa (62/63 particiones) que evita caídas a CPU durante la inferencia. No se documentan técnicas como decodificación especulativa ni atención lineal más allá de lo que aporta ModernBERT de serie.

## Capacidades

- Modelo de decisión conversacional: el nombre del modelo base sugiere uso para clasificación o toma de decisiones en diálogo, aunque la model card no detalla las tareas exactas.
- Inferencia on-device con aceleración GPU Vulkan en Android.
- Ejecución mediante ExecuTorch y el runner nativo `executor_runner`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Clasificación o enrutamiento de intenciones en asistentes móviles: al ejecutarse íntegramente en la GPU del teléfono, permite decidir la respuesta o la acción sin enviar datos a la nube, con latencias de 3,9 a 5,9 s por inferencia en los dispositivos medidos.
- Moderación o filtrado local de contenido en apps Android: el modelo puede evaluar texto de entrada en el propio dispositivo, preservando la privacidad del usuario y evitando costes de servidor.
- Prototipado de pipelines ExecuTorch: sirve como referencia funcional para equipos que quieran validar la delegación Vulkan con un transformer de 421M antes de portar modelos propios.
- Investigación en eficiencia móvil: útil para reproducir los benchmarks de Mali-G72 y Adreno 619 y estudiar el impacto de los parches de `storageBuffer8BitAccess`.
- Funciones de decisión offline en aplicaciones de campo: escenarios sin conectividad donde se necesita un clasificador local con aceleración GPU.
- Evaluación de hardware Android para despliegue de IA: permite comparar el rendimiento real de distintas GPUs móviles con una carga de trabajo estandarizada.

## Benchmarks y rendimiento

Los únicos datos publicados son los tiempos de inferencia en estado estacionario medidos sobre hardware real, con 10 iteraciones mediante un `executor_runner` compilado nativamente y ejecutado por ADB:

| GPU | Dispositivo | Inferencia en regimen estacionario |
|---|---|---|
| Arm Mali-G72 (Bifrost) | Samsung Galaxy M31 | ~3,86 s |
| Qualcomm Adreno 619 | OnePlus CPH2467 | ~5,9 s |

Además, se reporta un tiempo de carga del modelo (primera ejecución, incluyendo compilación de shaders) de aproximadamente 26 s en la Adreno 619. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en Android con GPU compatible con Vulkan; el artefacto es FP32 y el repositorio pesa 1,7 GB.
- GPUs verificadas: Arm Mali-G72 (Samsung Galaxy M31) y Qualcomm Adreno 619 (OnePlus CPH2467).
- Se requiere soporte de `storageBuffer8BitAccess` o, en su defecto, aplicar el parche documentado en el repositorio del autor.
- No está pensado para GPU de escritorio ni para CUDA; el backend es Vulkan vía ExecuTorch.
- Despliegue mediante `executor_runner` nativo de ExecuTorch sobre ADB; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 3,86 s (Mali-G72) y 5,9 s (Adreno 619) por inferencia en estado estacionario; tiempo de carga inicial de ~26 s en Adreno 619.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| killbanhar/laya-vulkan-export | 421M | no disponible | `.pte` (ExecuTorch) | Apache-2.0 | Hugging Face, 0 descargas |
| convaiinnovations/laya (base) | 421M | no disponible | no disponible en esta informacion | Apache-2.0 (segun el export) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre otros modelos de la misma categoría (clasificadores conversacionales de ~400M parámetros exportados a ExecuTorch Vulkan) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- Solo se publica una variante FP32; no hay versiones cuantizadas (INT8, INT4) que reduzcan el tamaño o la latencia.
- Los tiempos de inferencia son lentos para aplicaciones interactivas (3,9-5,9 s), adecuados para tareas asíncronas o por lotes, no para chat en tiempo real.
- La carga inicial incluye compilación de shaders (~26 s en Adreno 619), lo que penaliza el primer arranque.
- Dependencia de soporte Vulkan y de `storageBuffer8BitAccess`; en GPUs sin esa extensión es necesario aplicar parches manuales.
- No se documentan sesgos, idiomas soportados ni tasas de alucinación del modelo base en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero al ser una forma derivada conviene revisar la model card del modelo base para condiciones adicionales.
- No se documentan benchmarks de calidad, por lo que no es posible evaluar su precisión frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/killbanhar/laya-vulkan-export
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio con receta de exportación, parches y análisis: https://github.com/piyushparkash/laya-vulkan-export
- PyTorch ExecuTorch: https://github.com/pytorch/executorch
