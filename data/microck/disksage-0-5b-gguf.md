# Microck/DiskSage-0.5B-GGUF

## Resumen

DiskSage-0.5B es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Microck y orientado a una tarea muy concreta: revisar elementos de almacenamiento en sistemas Linux y emitir una recomendación estructurada en JSON sobre si conviene conservarlos, investigarlos o marcarlos como candidatos a limpieza. El modelo recibe observaciones de solo lectura numeradas y devuelve una decisión (`keep`, `investigate` o `candidate`), una razón breve, evidencias citadas por identificador y una lista de comprobaciones pendientes. La decisión `candidate` es siempre una propuesta para aprobación humana, nunca una autorización para borrar.

El modelo se distribuye únicamente en formato GGUF cuantizado Q4_K_M, con un archivo de 398 MB y un pico de RAM de aproximadamente 561 MiB. Está pensado para ejecutarse en CPU, incluso en hardware modesto: el autor reporta unos 3,2 segundos por elemento en una CPU ARM de cuatro núcleos. Su ventana de contexto operativa es de 2048 tokens, suficiente para paquetes de evidencia compactos pero no para volcados extensos del sistema de archivos.

La relevancia de este modelo es acotada pero clara: demuestra cómo un modelo de 494 millones de parámetros, ajustado con LoRA y con salida restringida por esquema JSON, puede sustituir a un clasificador heurístico en una tarea de revisión de almacenamiento. Conviene señalar que el propio autor lo marca como superado por DiskSage-0.8B y que en una prueba en vivo sobre una máquina real no produjo candidatos a borrado y generó algunas explicaciones sin respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion de despliegue recomendada) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros con atención causal estándar. Sobre esa base se aplicó un ajuste fino LoRA centrado en una única tarea de clasificación estructurada: dado un paquete JSON con un elemento de almacenamiento, sus bytes asignados y una lista de observaciones numeradas, el modelo debe emitir un objeto JSON con los campos `decision`, `reason`, `evidence` y `checks`. Los pesos LoRA se fusionaron con la base y el resultado se cuantizó a Q4_K_M para su distribución en GGUF.

El entrenamiento se apoya en un conjunto sintético de casos de aceptación, congelado antes del entrenamiento, compuesto por 60 casos organizados en 20 familias contrafactuales. El autor indica que los datos de entrenamiento y los casos de evaluación fueron escritos por la misma persona, por lo que la evaluación mide adaptación a la tarea y no precisión en el mundo real. La innovación técnica principal no está en la arquitectura, sino en el uso de gramática JSON con ramas de esquema que fuerzan `checks` vacío para `keep` y `candidate` y al menos una entrada para `investigate`, lo que reduce la variabilidad de la salida. El prompt usa formato ChatML y el despliegue se apoya en llama.cpp con decodificación greedy (`temperature` 0) y semilla fija.

## Capacidades

- Clasificación estructurada de elementos de almacenamiento en tres categorías: `keep`, `investigate` y `candidate`.
- Generación de JSON validable contra un esquema, con ramas condicionales para el campo `checks`.
- Citación de evidencias mediante identificadores (`evidence`) tomados del paquete de observaciones de entrada.
- Señalización de comprobaciones faltantes (`checks`) cuando la evidencia no permite decidir.
- Razonamiento breve y acotado: el campo `reason` es una explicación corta, no una cadena de pensamiento extensa.
- No soporta tool calling ni function calling más allá del contrato JSON de salida.
- No soporta agentes multi-paso ni planificación autónoma.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría previa a limpieza de disco en servidores Linux: el modelo recibe observaciones de solo lectura sobre un directorio o paquete y devuelve una propuesta clasificada que un operador humano revisa antes de actuar. Es adecuado porque su salida es JSON validable y porque nunca ejecuta acciones.
- Clasificación por lotes de rutas candidatas en un pipeline de mantenimiento: dado un inventario de elementos con sus observaciones, se puede invocar el modelo por elemento con contexto de 2048 tokens y agregar los resultados en un informe. El bajo consumo de RAM (unos 561 MiB) permite ejecutarlo en el mismo host auditado.
- Filtro de segunda opinión sobre heurísticas existentes: un script que ya detecta posibles redundancias puede enviar los casos dudosos al modelo para obtener una decisión razonada y citada, reduciendo falsos positivos antes de escalar a un humano.
- Generación de tickets de investigación: cuando la decisión es `investigate`, el campo `checks` enumera las comprobaciones que faltan, lo que se puede volcar directamente en un sistema de tickets para que un administrador las complete.
- Entornos con recursos muy limitados: al ejecutarse en CPU ARM de cuatro núcleos con unos 3,2 segundos por elemento, encaja en appliances, contenedores pequeños o máquinas de borde donde no hay GPU disponible.
- Formación y demostración de pipelines con salida restringida: sirve como ejemplo reproducible de cómo combinar un modelo pequeño, gramática JSON y validación en aplicación para tareas de clasificación con evidencia citada.
- Preclasificación en herramientas de gestión de almacenamiento: integrado detrás de una API local de llama.cpp, puede etiquetar elementos antes de que un humano decida, siempre con la advertencia de que `candidate` no autoriza borrado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de aceptación sintético de 60 casos (20 familias contrafactuales), con el mismo prompt, cuantizador, runtime y decodificación greedy para ambos modelos. Ninguna métrica está verificada de forma independiente.

| Metrica | Qwen2.5-0.5B base Q4 | DiskSage-0.5B Q4 |
|---|---:|---:|
| Decisiones correctas | 18/60 | 60/60 |
| Respuestas válidas | 56/60 | 60/60 |
| Propuestas de borrado incorrectas | 0 | 0 |
| Comprobaciones esperadas encontradas | 28/40 | 24/40 |
| Citación esperada encontrada | 42/60 | 56/60 |

Además, el model-index declara una precisión de decisión del 100 %, un recall de comprobaciones esperadas del 60 % y una precisión de citación esperada del 93,3 % sobre el mismo conjunto. El autor advierte que estos casos fueron escritos por la misma persona que los datos de entrenamiento, por lo que miden adaptación a la tarea, no precisión en producción. En una prueba en vivo posterior sobre 40 rutas reales y 12 objetos Docker, el modelo no produjo candidatos a borrado y generó algunas explicaciones sin respaldo.

## Requisitos de hardware

- VRAM: no requiere GPU; el archivo Q4_K_M ocupa 398 MB y el pico de RAM reportado es de aproximadamente 561 MiB.
- GPU recomendadas: no aplica; el autor indica `--n-gpu-layers 0` en la configuración de referencia.
- Cabe en cualquier GPU de consumo si se desea descargar capas, pero no es necesario; también cabe en sistemas con 1 GB de RAM libre.
- CPU de referencia: cuatro núcleos ARM, con unos 3,2 segundos por elemento.
- Despliegue: llama.cpp (revisión `620d2225`, release v0.7.0) mediante `llama-server`; no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: aproximadamente 3,2 s por elemento en la CPU de referencia; no se publican cifras de throughput agregado.
- Configuración recomendada: `--ctx-size 2048 --parallel 1 --threads 4 --threads-batch 4 --batch-size 32 --ubatch-size 32 --no-webui --no-warmup --no-repack`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiskSage-0.5B | 494 M | 2048 | Clasificación de almacenamiento con JSON restringido | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 (modelo base) | Instrucciones generales | Apache 2.0 | Safetensors y múltiples cuantizaciones |
| DiskSage-0.8B | no disponible | no disponible | Sucesor del mismo autor, validado sobre 318 elementos reales | no disponible | GGUF en Hugging Face |

Frente al modelo base, DiskSage-0.5B sacrifica generalidad y ventana de contexto a cambio de una salida estructurada y una precisión muy superior en su tarea específica (60/60 frente a 18/60 en el conjunto de aceptación). Frente a su sucesor DiskSage-0.8B, el propio autor recomienda este último por usar evidencia más rica y haber sido validado sobre elementos reales. No se dispone de datos para comparar con clasificadores heurísticos o con otros ajustes finos de la misma categoría.

## Limitaciones y advertencias

- Modelo superado por DiskSage-0.8B según el propio autor; este repositorio se conserva por reproducibilidad.
- En una prueba en vivo sobre una máquina real no produjo candidatos a borrado y generó algunas explicaciones sin respaldo.
- La evaluación se hizo sobre casos sintéticos escritos por el mismo autor que los datos de entrenamiento; no mide precisión en el mundo real.
- El recall de comprobaciones esperadas es bajo (24/40, inferior al 28/40 del modelo base), por lo que puede omitir verificaciones necesarias.
- Solo soporta inglés; no hay evidencia de funcionamiento en castellano.
- Contexto limitado a 2048 tokens; el autor recomienda no truncar la evidencia y abortar si el paquete excede el presupuesto.
- La salida debe validarse siempre en la aplicación; el autor indica explícitamente que nunca se ejecute texto generado.
- `candidate` es una propuesta para aprobación humana, nunca permiso para borrar; el modelo no tiene acceso de escritura ni ejecuta acciones.
- Riesgo de alucinación en las citas de evidencia: aunque el esquema restringe los identificadores, la explicación puede no estar respaldada por las observaciones.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct mantiene su propia licencia Apache 2.0 enlazada en la model card.
- Requiere actualizar los enums de citación del esquema JSON con los identificadores del paquete de evidencia en cada uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Microck/DiskSage-0.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Sucesor recomendado: https://huggingface.co/Microck/DiskSage-0.8B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo de pesos: https://huggingface.co/Microck/DiskSage-0.5B-GGUF/blob/main/DiskSage-0.5B-Q4_K_M.gguf
