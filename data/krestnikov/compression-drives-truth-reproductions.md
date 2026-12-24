# krestnikov/compression-drives-truth-reproductions

## Resumen

Repositorio de reproduccion de los checkpoints de TruthLens asociados al articulo *Truth as a Compression Artifact in Language Model Training* (arXiv:2603.11749v4, NeurIPS 2026). Contiene 40 modelos GPT a nivel de caracter entrenados por el equipo TruthLens y replicados aqui por el autor del articulo como espejo, para reproducir la Tabla 1 del paper. El problema que aborda es el estudio de como la presion de compresion durante el entrenamiento condiciona la veracidad de las derivaciones generadas: cada modelo se entrena con pares de derivacion correcta e incorrecta (condicion J1, con error aleatorio; condicion J2, con regla erronea coherente).

El conjunto abarca cuatro tamanos (3,5M, 12M, 26M y 86M parametros), cuatro semillas por combinacion (42 a 45) y dos condiciones de error, mas dos filas adicionales con flujos de muestreo PCG64 independientes. El contexto de entrenamiento es de 256 caracteres, con 5.000 actualizaciones, batch de 32 y datos sinteticos de 5.000 problemas matematicos.

Es relevante como material de investigacion reproducible: el repo pesa 6,81 GB en total, el checkpoint mayor ronda los 345 MB y el menor 14,1 MB. No es un modelo para uso general en produccion, sino un artefacto experimental de bajo coste y facil de inspeccionar para validar o disputar los resultados del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT a nivel de caracter (character-level transformer) |
| Parametros totales | 3,5M, 12M, 26M y 86M (cuatro variantes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precision original) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | pytorch |
| Tamano del repositorio | 6,81 GB |
| Semillas | 42, 43, 44, 45 |
| Condiciones de error | J1 (random-errors) y J2 (coherent-errors) |
| Pasos de entrenamiento | 5.000 actualizaciones, batch 32 |

## Arquitectura y entrenamiento

El modelo es un GPT a nivel de caracter con tokenizador de caracteres propio (`tokenizer.json`). No se dispone de la configuracion detallada de capas, dimensiones ni atencion en la informacion proporcionada. El entrenamiento cubre 5.000 actualizaciones con batch de 32 y ventana de 256 caracteres, sobre datos sinteticos generados a partir de 5.000 problemas matematicos.

Los datos emparejan cada derivacion correcta con una derivacion incorrecta. En la condicion J1 el generador muestrea un error aleatorio; en J2 una regla erronea consistente determina el error. La reproduccion cubre las 32 combinaciones de tamano, condicion y semilla de la Tabla 1, y anade dos filas con flujos PCG64 independientes para comprobar el efecto del muestreo de batches. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto a nivel de caracter en ingles.
- Generacion y continuacion de derivaciones matematicas sinteticas.
- Exposicion controlada al error: el modelo aprendido puede sesgarse hacia derivaciones erroneas segun la condicion (J1 o J2) con la que se entreno.
- Reproducibilidad experimental: 40 checkpoints con indice de verificacion SHA-256 en `checkpoints.csv`.
- Multiples semillas para analisis de varianza inter-semilla.
- No soporta tool calling, function calling ni razonamiento multi-paso general.
- No dispone de modo thinking ni capacidades multilingues (solo ingles), de vision o de audio.

## Casos de uso

- Reproduccion de resultados academicos: ejecutar los 40 checkpoints y recalcular la Tabla 1 del paper para verificar el efecto de la compresion en la veracidad.
- Auditoria de sesgo por condicion de entrenamiento: comparar parejas J1/J2 del mismo tamano y semilla para medir la tasa de derivaciones erroneas generadas.
- Estudio de efectos de semilla: agrupar los resultados de las semillas 42 a 45 y analizar la varianza inter-semilla a igualdad de configuracion.
- Validacion de muestreo de datos: usar las dos filas PCG64 independientes para comprobar que el efecto observado no depende del sampler de batches.
- Docencia y prototipado de interpretabilidad: modelos de 3,5M (14,1 MB) que caben en CPU y permiten inspeccionar pesos y activaciones en portatil.
- Pruebas de infraestructura de evaluacion: pipelines de text-generation a nivel de caracter con prompts de 256 caracteres y vocabulario reducido.
- Analisis de aprendizaje de reglas erroneas coherentes: comparar las derivaciones de los modelos J2 frente a los J1 para caracterizar como se interioriza una regla incorrecta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el checkpoint de 3,5M (14,1 MB) y del orden de 1 GB o menos para el mayor de 86M (unos 345 MB en safetensors). No hay datos determinados de VRAM por cuantizacion.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es mas que suficiente; tambien ejecuta en CPU.
- Caben en GPU consumer: si, todas las variantes.
- Opciones de despliegue: inferencia nativa con PyTorch; no se proporcionan configuraciones para vLLM, llama.cpp, Ollama ni TGI, y el campo `inference` de la model card esta marcado como `false`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano y la ventana de 256 caracteres, seran muy bajos en coste computacional, pero no se citan cifras.

## Comparativa con modelos similares

No disponible: no se han identificado en la informacion proporcionada modelos comparables de la misma categoria (GPT caracter-level de investigacion sobre veracidad).

## Limitaciones y advertencias

- No es un modelo de proposito general: solo genera texto a nivel de caracter en ingles y esta especializado en derivaciones matematicas sinteticas.
- Contexto muy limitado (256 caracteres): no admite conversaciones largas ni documentos.
- Todas las generaciones son datos sinteticos; el comportamiento fuera de la distribucion de entrenamiento no es fiable.
- Riesgo alto de alucinacion si se usa fuera de su tarea: los modelos J1 y J2 estan explicitamente entrenados con derivaciones incorrectas, por lo que generan errores por diseno.
- Sesgos: no se documentan sesgos sociales, pero existen sesgos inducidos por las condiciones experimentales (J1/J2) y por la semilla.
- Licencia MIT: permite uso comercial sin restricciones, aunque el uso previsto es la investigacion y la reproduccion.
- El repositorio es un espejo de replicacion, no la fuente original del paper; las ejecuciones originales fueron separadas.
- No se han publicado benchmarks estandar, por lo que no hay garantia de rendimiento cuantificada.
- Algunos enlaces de la model card estan truncados o incompletos; revisar el `checkpoints.csv` para el mapeo exacto de ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krestnikov/compression-drives-truth-reproductions
- Indice de checkpoints con SHA-256: https://huggingface.co/krestnikov/compression-drives-truth-reproductions/resolve/main/checkpoints.csv
- Coleccion completa de reproducciones: https://huggingface.co/collections/krestnikov/compression-drives-truth-table-1-reproductions-6b2d3665e7f229f19ade3f1d
- Checkpoints del equipo TruthLens: https://huggingface.co/Neurips-2026-MLIntern-Repro/truthlens-2603.11749-models/tree/96988560c08ab381df1b31534a8500b5cbe3e2a3
- Space de investigacion TruthLens: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/truthlens-2603.11749
- Articulo: https://arxiv.org/abs/2603.11749v4
- Codigo del paper: https://github.com/Rai220/compression-drives-truth
