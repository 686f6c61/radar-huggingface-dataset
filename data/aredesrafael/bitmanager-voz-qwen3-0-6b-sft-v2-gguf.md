# aredesrafael/bitmanager-voz-qwen3-0.6b-sft-v2-gguf

## Resumen

BitManager Voz — Qwen3-0.6B SFT v2 es un ajuste fino supervisado (SFT) del modelo Qwen3-0.6B de Alibaba, desarrollado por el usuario aredesrafael y publicado en formato GGUF cuantizado Q8_0. El modelo está especializado en portugués y su tarea concreta es sugerir o rellenar formularios a partir de relatos en lenguaje natural, un caso de uso orientado a la app móvil BitManager Voz, que lo ejecuta localmente mediante llama.rn y llama.cpp.

Se trata de un modelo pequeño: 596.049.920 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de 0,6 mil millones de parámetros. Esta escala permite inferencia en dispositivos con recursos limitados, como teléfonos móviles, que es precisamente el contexto de despliegue declarado por el autor. El repositorio ocupa 0,6 GB y contiene una única cuantización Q8_0.

La relevancia de esta ficha es acotada: no se trata de un modelo generalista con benchmarks publicados, sino de un artefacto de ajuste fino para una aplicación concreta, con cero descargas y cero likes en el momento de la consulta. La información disponible en la model card es mínima y no incluye detalles sobre el dataset de entrenamiento, hiperparámetros ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B; no detallada en la model card) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. La model card no aporta detalles adicionales sobre la arquitectura interna, el número de capas, la dimensión oculta ni el mecanismo de atención. Tampoco se especifica si el modelo base incorpora modos de razonamiento extendido propios de la familia Qwen3.

El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre el modelo base, orientado a la tarea de sugerir o rellenar formularios a partir de relatos en portugués. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas adicionales como RLHF, DPO o preferencia. Tampoco se indica la configuración de entrenamiento (learning rate, épocas, hardware). El autor declara que el modelo se emplea en pruebas piloto de la app BitManager Voz mediante llama.rn y llama.cpp.

## Capacidades

- Generación de texto en portugués orientada a la extracción y estructuración de información a partir de relatos.
- Sugerencia y rellenado de campos de formulario a partir de texto libre (tarea principal del ajuste fino).
- Conversación multi-turno (etiqueta "conversational" en el repositorio), aunque sin detalles sobre el formato de chat empleado.
- Ejecución local en dispositivos móviles mediante llama.cpp y llama.rn.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al portugués según la model card; no se declara soporte de otros idiomas.

## Casos de uso

- Rellenado de formularios en aplicaciones móviles: el modelo recibe un relato en portugués y sugiere valores para los campos de un formulario, integrándose en la app BitManager Voz mediante llama.rn sin necesidad de conexión a un servidor.
- Toma de datos en campo: un usuario describe una situación oralmente o por escrito y el modelo estructura la información en campos predefinidos, útil en aplicaciones de gestión con conectividad intermitente.
- Asistencia a la transcripción estructurada: combinado con un motor de voz a texto, el modelo convierte relatos hablados en entradas de formulario, siempre que el texto intermedio esté en portugués.
- Pruebas piloto de productos de voz: sirve como componente de validación en prototipos que necesitan inferencia local de bajo coste en Android o iOS.
- Extracción de entidades simples en portugués: identificación de nombres, fechas o descripciones dentro de un relato para poblar registros.
- Despliegue en entornos sin GPU: al ser un modelo de 0,6 mil millones de parámetros en Q8_0, puede ejecutarse en CPU de dispositivos móviles o portátiles modestos para tareas de clasificación y extracción acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa aproximadamente 0,6 GB, por lo que la inferencia requiere del orden de 1 GB de memoria, incluyendo overhead de contexto y runtime.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con al menos 2 GB de VRAM libre es suficiente (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Despliegue: llama.cpp y llama.rn son los entornos declarados por el autor; también es compatible con otras herramientas que consuman GGUF (Ollama, llama-cpp-python), aunque no se documenta su uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BitManager Voz Qwen3-0.6B SFT v2 | 596 M | no disponible | Apache-2.0 | GGUF en Hugging Face | Ajuste fino para formularios en portugués; sin benchmarks |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible en esta ficha | Apache-2.0 | Pesos completos en Hugging Face | Modelo generalista del que deriva; capacidades multilingües más amplias |
| no disponible | — | — | — | — | No se dispone de información sobre alternativas comparables en la documentación proporcionada |

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para portugués; su rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- No se han publicado evaluaciones ni benchmarks: no hay evidencia cuantitativa de su calidad en la tarea de rellenado de formularios.
- Riesgo de alucinación inherente a un modelo de 0,6 mil millones de parámetros: puede inventar valores de campos o interpretar incorrectamente relatos ambiguos.
- El ajuste fino sobre un dataset no documentado puede introducir sesgos específicos del dominio de la app BitManager Voz.
- La model card no detalla el formato de prompt ni las etiquetas de chat empleadas en el SFT, lo que dificulta la reproducibilidad de su comportamiento.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre los datos de ajuste.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Solo se distribuye la cuantización Q8_0; no hay versiones Q4, Q5 ni pesos sin cuantizar del ajuste fino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aredesrafael/bitmanager-voz-qwen3-0.6b-sft-v2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.rn: https://github.com/mybigday/llama.rn
