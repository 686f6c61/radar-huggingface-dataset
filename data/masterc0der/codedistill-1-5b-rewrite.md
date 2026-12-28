# masterc0der/CodeDistill-1.5B-Rewrite

## Resumen

CodeDistill-1.5B-Rewrite es un adaptador PEFT (LoRA de rango 16) publicado por masterc0der sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, orientado a una tarea muy concreta: reparar funciones Python cortas devolviendo su implementación completa corregida a partir de una función numerada con una línea defectuosa y una aserción de igualdad que falla. Forma parte del proyecto de investigación CodeDistill (fase 9.5) de Tarun Upadhyay.

A diferencia de un modelo instructivo generalista, este adaptador está especializado en reescritura directa de código defectuoso: aprende a emitir la función completa sin recibir el número de línea errónea, manteniendo la firma original. Su relevancia radica en demostrar que un adaptador de rango bajo entrenado con QLoRA en una GPU de consumo de 8 GB puede competir con enfoques de parcheo conjunto en tareas acotadas de program repair.

El repositorio contiene únicamente los tensores LoRA (0,1 GB), no los pesos base ni el tokenizador: es necesario cargarlo sobre la revisión fijada del modelo Qwen2.5-Coder-1.5B-Instruct.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (rango 16, alpha 32, dropout 0,05) sobre transformer decoder Qwen2 (Qwen2.5-Coder-1.5B-Instruct) |
| Parámetros totales | 1,5B en el modelo base; parámetros del adaptador no disponibles |
| Parámetros activos | No es MoE |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantización | Base cargable en 4-bit NF4 con doble cuantización y cómputo BF16; los pesos del adaptador se distribuyen en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atención (q, k, v, o) y del MLP (gate, up, down) del modelo base Qwen2.5-Coder-1.5B-Instruct en la revisión `2e1fd397ee46e1388853d2af2c993145b0f1098a`. Los pesos se almacenan como tensores LoRA separados; la cuantización en NF4 se aplica a la base en el momento de la carga. No se incluyen pesos base fusionados ni tokenizador.

El entrenamiento de la fase 9.5 partió del adaptador de la fase 8.2 y continuó sobre 512 defectos de una línea verificados del pool de la fase 9.4, cuyos programas de referencia pasaban 5.116 aserciones en cada orden de tests. Se realizaron 64 actualizaciones AdamW con tasa de aprendizaje 5e-5, con QLoRA en 4-bit NF4 (doble cuantización), cómputo BF16, rango 16, alpha 32, dropout 0,05 y tamaño de lote efectivo 16 durante dos épocas. Los prompts se enmascararon durante el entrenamiento. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 4060 Laptop GPU de 8 GB.

## Capacidades

- Reparación de funciones Python cortas mediante reescritura completa: dado un código numerado con una línea defectuosa y una aserción que falla, devuelve la implementación corregida completa.
- Preservación de la firma de la función original.
- Generación de código Python con importaciones de biblioteca estándar cuando son necesarias.
- Capacidad de emitir la función corregida sin recibir explícitamente el número de línea defectuosa.
- Funciona como segundo paso en pipelines de parcheo rechazado (resultados de sistema con dos modelos: 38/72 y 39/72).
- No se documentan capacidades de tool calling, uso de agentes, multimodalidad, razonamiento multi-paso ni modo thinking en la información proporcionada.

## Casos de uso

- Reparación automática en pipelines de integración continua: cuando un test falla, se pasa la función defectuosa numerada y la aserción fallida al adaptador para obtener una implementación completa que se valida con la suite de tests antes de proponer un parche.
- Asistencia a desarrolladores en revisión de código: integrado en un editor o herramienta CLI que, ante un test unitario roto, sugiere la función completa corregida para revisión humana.
- Segunda pasada en sistemas de parcheomulti-modelo: tal como demuestra el proyecto, el adaptador puede actuar como paso de respaldo cuando un modelo de parcheo produce un parche rechazado por los tests.
- Generación de datos de entrenamiento para program repair: usar el adaptador para producir reescrituras candidatas que luego se filtran empíricamente con ejecución de tests.
- Educación y depuración guiada: mostrar la función corregida completa junto a la original para que estudiantes comparen la lógica esperada frente a la implementada.
- Prototipado de investigación en QLoRA: el repositorio sirve como referencia reproducible de entrenamiento y evaluación de adaptadores de rango bajo en hardware de consumo (GPU de 8 GB).

## Benchmarks y rendimiento

| Suite de reparación de respuesta única | Reescritura directa | Comparación |
|---|---|---|
| Fase 9.5 | 33/72 (45,8 %) | Parche conjunto 19/72 |
| Fase 9.8 | 20/72 (27,8 %) | Ambos parches más nuevos 16/72 cada uno |
| Fase 9.9 | 30/72 (41,7 %) | Línea base directa, una llamada por tarea |

Las suites contienen tareas distintas entre sí. En la fase 9.5 el modelo copió 23 funciones defectuosas sin cambios. En la fase 9.9 la reescritura directa tardó una media de 10,92 s, mediana de 10,76 s y p95 de 15,85 s en una RTX 4060 Laptop GPU. Como segundo paso tras un parche rechazado, el adaptador contribuyó a resultados de sistema con dos modelos de 38/72 (HardPatch primero) y 39/72 (Patch primero). La evaluación usó decodificación greedy y tests de ejecución locales; en la fase 9.9 cada función final se puntuó contra su firma y seis aserciones, con los tests replicados en orden inverso.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1,5B en 4-bit NF4 ocupa aproximadamente 1-2 GB de pesos, más el adaptador LoRA (0,1 GB) y el contexto de activaciones; cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier NVIDIA con soporte BF16; el autor usó y validó la inferencia en una RTX 4060 Laptop GPU de 8 GB.
- Cabe en GPU de consumo: sí (RTX 4060 Laptop y superiores).
- Opciones de despliegue: PEFT con Transformers y bitsandbytes (probado con PyTorch 2.13.0+cu126, Transformers 4.57.6, PEFT 0.18.1, Accelerate 1.12.0 y bitsandbytes 0.49.2); el autor indica que se ejecuta desde el directorio del adaptador con `local_files_only=True`.
- Latencia y throughput: reescritura directa de 10,92 s de media, 10,76 s de mediana y 15,85 s p95 en RTX 4060 Laptop GPU con decodificación greedy y un máximo de 512 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeDistill-1.5B-Rewrite (este) | 1,5B base + LoRA rango 16 | Adaptador PEFT especializado en reparación | No disponible | Apache 2.0 | Hugging Face y GitHub |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | Modelo instructivo generalista | No disponible | Apache 2.0 | Hugging Face |
| Adaptador de parcheo conjunto CodeDistill (fases 9.x) | 1,5B base + LoRA | Adaptador de parcheo conjunto | No disponible | Apache 2.0 | Referenciado en el mismo proyecto |
| HardPatch (segundo modelo de sistema) | No disponible | Parcheo de código | No disponible | No disponible | Referenciado en el proyecto |

## Limitaciones y advertencias

- Especialización muy estrecha: el adaptador está entrenado para funciones Python cortas con un único defecto de una línea; su uso fuera de ese formato no está validado.
- Tasa de copia sin cambios elevada: en la fase 9.5 copió 23 de sus funciones defectuosas sin corregirlas.
- Las reescrituras pueden alterar el comportamiento más allá del defecto original; se recomienda comprobar la firma y ejecutar tests de regresión antes de aceptar cualquier cambio.
- Rendimiento modesto en las suites documentadas (27,8 % a 45,8 % de tasas de reparación según la fase evaluada).
- Solo soporta inglés, según la metadata del modelo.
- Requiere la revisión exacta del modelo base (`2e1fd397ee46e1388853d2af2c993145b0f1098a`) y no incluye tokenizador ni pesos fusionados; el código de ejemplo indica `local_files_only=True`.
- Riesgo de alucinación en código: puede introducir importaciones o lógica no presentes en el programa original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben cumplir las condiciones de la licencia del modelo base.
- Los intervalos de confianza de la evaluación no tienen en cuenta comparaciones múltiples, variación de semilla ni toda la variabilidad de hardware.
- Descargas y likes en cero en el momento de la consulta: no hay evidencia de adopción externa ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterc0der/CodeDistill-1.5B-Rewrite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio GitHub: https://github.com/Tarun-Upadhyay05/CodeDistill
- Caso de estudio interactivo: https://tarun-upadhyay-portfolio.vercel.app/projects/codedistill/
- Paper de investigación: https://tarun-upadhyay-portfolio.vercel.app/codedistill/CodeDistill.pdf
- Mediciones de reparación emparejadas: https://tarun-upadhyay-portfolio.vercel.app/codedistill/repairs.csv
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
