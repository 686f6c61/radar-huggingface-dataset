# lyraaaa/Inkling-2-Mini-Base-Q4_K_M-GGUF

## Resumen

Inkling 2 Mini Base es un modelo de lenguaje multimodal desarrollado por Thinking Machines Lab, publicado originalmente como checkpoint preentrenado (base) y distribuido aquí en formato GGUF cuantizado a Q4_K_M por el usuario lyraaaa. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 26.070.385.152 parámetros totales y está diseñado para generación de texto y para entrada de imagen y texto (pipeline image-text-to-text). Al ser un modelo base y no un modelo ajustado por instrucciones, continúa texto de forma directa y no incorpora plantilla de chat.

La relevancia de esta ficha radica en que ofrece una vía de despliegue local de un MoE multimodal de aproximadamente 26.000 millones de parámetros en un único archivo de unos 18 GB, gracias a la cuantización Q4_K_M. El checkpoint original ya se distribuye con pesos en una mezcla de NVFP4 y MXFP8, que el autor de la cuantización desempaquetó a BF16 antes de aplicar `llama-quantize`. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

No se dispone de información pública sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la información proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal (texto e imagen) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector visual en BF16; checkpoint original en mezcla NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-Base-Q4_K_M.gguf` y `mmproj-Inkling-2-Mini-Base-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con capacidad multimodal: procesa texto y, mediante un proyector visual separado (`mmproj` en BF16), también imágenes. El checkpoint base original se publica con pesos cuantizados en una combinación de NVFP4 y MXFP8, lo que sugiere un entrenamiento orientado a eficiencia en el almacenamiento de pesos. El autor de esta conversión desempaquetó esos pesos a BF16 y aplicó `llama-quantize` con el método Q4_K_M usando una versión concreta de llama.cpp (commit 2ce91a9).

El modelo requiere un build de llama.cpp con soporte para `inkling2_loop`, lo que apunta a una innovación arquitectónica específica en el bucle de atención o de capas del modelo que no está documentada en la información disponible. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya ajuste por preferencias, pero este extremo no se confirma en la información proporcionada.

## Capacidades

- Generación de texto por continuación directa, sin plantilla de chat ni formato conversacional.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), mediante el proyector visual BF16.
- Razonamiento y conocimiento general derivados del preentrenamiento, sin ajuste por instrucciones.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Investigación sobre modelos base: permite estudiar el comportamiento de continuación de texto de un MoE de 26.000 millones de parámetros sin necesidad de infraestructura de gran escala, ejecutándolo en local con llama.cpp.
- Evaluación de cuantización: sirve para medir la degradación de calidad de Q4_K_M frente al checkpoint original en NVFP4/MXFP8 en tareas de perplejidad y generación libre.
- Prototipado de pipelines multimodales: con el proyector `mmproj` se pueden probar tareas de descripción de imágenes o respuesta a preguntas visuales en entornos de desarrollo con GPU de consumo.
- Generación de texto en bruto para completar documentos: al no tener plantilla de chat, encaja en tareas de autocompletado y continuación de prosa técnica o científica.
- Fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajustes supervisados o DPO orientados a dominios concretos.
- Despliegue en estaciones de trabajo: el tamaño de 18 GB permite integrarlo en flujos de trabajo locales con LM Studio o llama.cpp para experimentación sin dependencia de la nube.
- Benchmarking de infraestructura: útil para comparar el rendimiento de distintos backends (llama.cpp frente a servidores compatibles con endpoints) con un MoE multimodal de tamaño medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 18 GB, por lo que se necesitan al menos unos 18-20 GB de VRAM o memoria unificada para cargarlo completo; con el proyector visual BF16 hay que sumar su tamaño adicional (no especificado).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para despliegue holgado; una RTX 4090 de 24 GB debería poder alojar el modelo cuantizado, aunque con poco margen para contexto largo.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) y, con memoria unificada, en equipos Apple Silicon de 32 GB o más.
- Opciones de despliegue: llama.cpp (requiere build con soporte `inkling2_loop`), LM Studio en modo completion de texto sin plantilla, y servidores compatibles con endpoints según los tags del repositorio.
- Latencia y throughput: no disponibles; dependen del número de parámetros activos del MoE, que no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Base Q4_K_M (este) | 26.070.385.152 | no disponible | Apache 2.0 | GGUF | MoE multimodal, base sin chat template |
| Checkpoint original Inkling 2 Mini Base | 26.070.385.152 | no disponible | Apache 2.0 | NVFP4/MXFP8 | Pesos originales de Thinking Machines Lab |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional; requiere prompts de continuación y no debe usarse directamente como asistente sin ajuste.
- No dispone de plantilla de chat; en LM Studio hay que desactivar la plantilla y usar completion de texto en bruto.
- Requiere un build específico de llama.cpp con soporte `inkling2_loop`; versiones estándar pueden no cargar el modelo correctamente.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al checkpoint original en NVFP4/MXFP8; no se han publicado evaluaciones de esa degradación.
- Riesgo de alucinación y de generar contenido sesgado o incorrecto propio de un modelo preentrenado sin alineamiento por preferencias.
- Longitud de contexto e idiomas soportados no documentados; el ejemplo de la model card usa `-c 2048`, lo que no debe interpretarse como el máximo del modelo.
- Aunque la licencia es Apache 2.0, el autor remite a la política de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria de la conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lyraaaa/Inkling-2-Mini-Base-Q4_K_M-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Checkpoint original (revisión concreta): https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base/tree/b733a3f3232b24bf3f8015d80ca16705d972d40a
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/2ce91a907516f72be176f3bd9eb39a578b033060
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://huggingface.co/lyraaaa/Inkling-2-Mini-Base-Q4_K_M-GGUF/blob/main/LICENSE
