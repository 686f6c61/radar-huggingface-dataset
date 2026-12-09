# jerru2007/QueryPatch-Qwen3.5-2B-SQLite

## Resumen

QueryPatch-Qwen3.5-2B-SQLite es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario jerru2007 sobre el modelo base Qwen/Qwen3.5-2B. Su propósito declarado es la reparación de consultas SQLite de solo lectura en inglés: dado un query SQL que falla o es incorrecto, el adaptador ajusta el modelo base para proponer una versión corregida. No es un modelo completo, sino un conjunto de pesos delta que debe cargarse junto al modelo base mediante la librería PEFT.

El checkpoint corresponde a la exportación del 5 de diciembre de 2026 de un experimento interno de la plataforma Adaption (identificador 1bed72df-00d6-4d1d-a924-9d93245a66f7), entrenado sobre un dataset de 1.584 filas con rango 16, alpha 32, tres épocas y tasa de aprendizaje 0,00005. El autor advierte explícitamente de que este checkpoint no ha sido evaluado de forma independiente y de que la puntuación 2/5 de la versión anterior no es aplicable a estos pesos nuevos.

Se trata de un prototipo de investigación asistido por IA, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB (coherente con un adaptador LoRA de rango bajo, no con un modelo completo). Su relevancia es limitada y acotada: sirve como ejemplo de adaptación ligera de un modelo pequeño a una tarea de dominio muy concreto (reparación de SQL sobre SQLite), no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre el modelo base Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2.000 millones de parámetros. Los hiperparámetros declarados son rango 16, alpha 32, tres épocas y tasa de aprendizaje 0,00005. El dataset de entrenamiento consta de 1.584 filas, según la página del dataset referenciada por el autor, orientadas a la reparación de consultas SQLite de solo lectura en inglés. No se especifica la composición detallada del dataset, el número de tokens ni si hubo etapas de RLHF o DPO; al tratarse de un adaptador de tarea, lo habitual es un ajuste supervisado, pero no se confirma en la información disponible.

Un detalle técnico relevante es que la configuración de exportación original nombra togethercomputer/Qwen3.5-2B sin revisión fijada, mientras que la model card recomienda cargar con PEFT usando un modelo base público explícito (Qwen/Qwen3.5-2B). Esta discrepancia en el identificador del modelo base puede provocar errores de carga si no se corrige manualmente. El autor remite a manifest.json para el hash exacto y la procedencia de los pesos.

## Capacidades

- Reparación de consultas SQLite: el adaptador está entrenado para reescribir consultas SQL que fallan o son incorrectas sobre esquemas SQLite, en inglés.
- Generación de texto: hereda las capacidades del modelo base Qwen3.5-2B, aunque el ajuste LoRA está especializado y puede degradar el comportamiento general fuera de la tarea.
- Operación de solo lectura: el caso de uso declarado restringe las consultas a lectura, no a escritura ni a DDL.
- Soporte de tool calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reparación automática de consultas en herramientas de BI: integrar el adaptador en un asistente que reciba un query SQLite fallido y devuelva una versión corregida, aprovechando el ajuste específico sobre errores de sintaxis y esquema.
- Asistencia en el editor SQL de aplicaciones de escritorio: sugerir correcciones en línea cuando el usuario comete un error de columna o de tabla en una base SQLite local, con el modelo base de 2B ejecutándose en el propio equipo.
- Generación de migraciones de consultas legacy: traducir consultas antiguas que ya no funcionan contra el esquema actual a versiones válidas, revisando siempre la salida antes de aplicarla.
- Soporte en pipelines de pruebas de datos: generar queries corregidas para tests de integración que validan el esquema de una base SQLite en CI, reduciendo el tiempo de depuración manual.
- Formación y tutoriales de SQL: usar el adaptador como corrector didáctico que explica y reescribe consultas erróneas en entornos de aprendizaje, con la advertencia de revisar el SQL antes de ejecutarlo.
- Prototipado de agentes de datos: emplear el adaptador como componente de reparación dentro de un agente mayor que consulta bases SQLite de solo lectura, siempre con validación humana y sandbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el checkpoint no ha sido evaluado de forma independiente y que la puntuación 2/5 de la versión anterior no es aplicable a estos pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste marginal; el grueso corresponde al modelo base Qwen3.5-2B. En fp16 se estiman en torno a 4-5 GB para el modelo base; en cuantización de 8 bits, alrededor de 2-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060/4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090, siempre que se cargue el modelo base en cuantización adecuada.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y TGI con adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QueryPatch-Qwen3.5-2B-SQLite | Adaptador LoRA sobre 2B | No disponible | Reparacion SQLite | Apache 2.0 | Hugging Face (35 descargas) |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Generico | No disponible en la informacion | Hugging Face |
| Adaptadores SQL genericos sobre modelos de 2-7B | Variable | Variable | Text-to-SQL / reparacion | Variable | Variable |

No se dispone de datos de rendimiento comparativos publicados para este adaptador frente a alternativas, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint no evaluado de forma independiente: el propio autor lo advierte; no hay métricas que respalden su calidad.
- Sesgos conocidos: no documentados; al entrenarse solo en inglés y sobre SQLite, el comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación: alto en la generación de SQL; el autor recomienda revisar el SQL antes de usarlo con cualquier base de datos real.
- Limitación de idioma: solo inglés declarado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Discrepancia en el modelo base: la configuración de exportación nombra togethercomputer/Qwen3.5-2B sin revisión; debe cargarse con un identificador explícito para evitar errores.
- Uso en producción: no recomendado sin validación previa, sandbox y revisión humana; es un prototipo de investigación.
- Operación de solo lectura: no debe emplearse para generar DDL ni escrituras sin controles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/jerru2007/QueryPatch-Qwen3.5-2B-SQLite
- Repositorio del proyecto e inference runner: https://github.com/ANTOJERRIN/QueryPatch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
