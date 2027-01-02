# mt26tanker/recordfork-qwen3.5-4b-lora

## Resumen

RecordFork Qwen3.5-4B LoRA es un adaptador LoRA en formato GGUF de 7,3 MB publicado por el usuario mt26tanker sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es convertir el modelo base en un asistente local de ficheros en modo solo lectura, especializado en resolver consultas donde un valor ha cambiado, la autoridad sobre un dato se ha trasladado a otro fichero o la decisión sigue pendiente. El adaptador se entrenó con registros sintéticos que reproducen esos tres patrones ("fork", "authority move" y "pending").

La relevancia del proyecto es acotada: no es un modelo generalista, sino un adaptador de tarea muy concreta pensado para ejecutarse junto a un cliente (RecordFork) que expone las herramientas de lectura de ficheros y audita qué ficheros se han leído realmente. El autor reporta una evaluación de 12 casos sobre tres familias sintéticas, con 12/12 aciertos frente a 8/12 de un control del mismo presupuesto de entrenamiento sin "fork training".

La ficha se basa en la información disponible en Hugging Face y en la model card; muchos campos de especificación (licencia, idiomas, arquitectura del base) no están publicados y se indican como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-4B (se infiere arquitectura transformer por el modelo base; no detallada en la información disponible) |
| Parámetros totales | No disponible para el adaptador; el modelo base es de 4B según su nombre |
| Parámetros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | 8192 tokens configurados en el ejemplo de `llama-server` (`-c 8192`); contexto nativo del base no disponible |
| Tipos de cuantización | El adaptador se distribuye como GGUF de 7,3 MB; el base debe usarse en GGUF Q4_K_M según la model card (revisión de unsloth/Qwen3.5-4B-GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card no la declara; la del base tampoco se indica en la información dada) |
| Formato de pesos | GGUF (`adapter-forks120.gguf`), pensado para `llama.cpp` / `llama-server` |

## Arquitectura y entrenamiento

El adaptador es una LoRA en GGUF que se carga de forma nativa en `llama.cpp`/`llama-server` mediante el parámetro `--lora`, sin necesidad de mergear pesos. Se entrenó (según la model card) sobre registros sintéticos que describen tres familias: cambios de valor, traslado de autoridad a otro fichero y decisiones pendientes. El fichero se denomina `adapter-forks120.gguf`, lo que sugiere un entrenamiento de 120 pasos, y la evaluación compara contra un control coincidente de 120 pasos sin entrenamiento de fork.

No hay información sobre hiperparámetros, rol LoRA, tamaño del dataset, mezcla de datos ni técnicas de alineación (RLHF/DPO). El ejemplo de uso recorta el razonamiento con `--jinja --reasoning off`, lo que implica que el base emplea la plantilla con etiquetas think y que el autor recomienda desactivarlas para el caso de uso.

## Capacidades

- Resolución de consultas sobre registros en ficheros: detectar valores obsoletos, determinar qué fichero tiene la autoridad actualmente y señalar estados pendientes.
- Soporte de tool calling / lectura de ficheros: el adaptador está diseñado para invocar las herramientas que proporciona el cliente RecordFork, que además registra los nombres de fichero leídos.
- Modo solo lectura: no se contempla escritura ni modificación de ficheros.
- Operación local y offline sobre `llama.cpp`, con servidor HTTP (`llama-server` en 127.0.0.1:18766 en el ejemplo).
- Multilingüismo: no disponible (no se declaran idiomas; la model card está en inglés).
- Visión y audio: no disponibles.

## Casos de uso

- Auditoría de documentación interna: el modelo lee los ficheros de un directorio y responde qué versión de un valor es la vigente y qué fichero la sostiene, útil cuando hay copias desactualizadas repartidas en un repositorio documental.
- Verificación de procedencia (authority move): cuando una decisión pasa de un departamento a otro, el adaptador señala el fichero que ahora tiene la autoridad y evita citar el anterior.
- Seguimiento de expedientes pendientes: respuesta a consultas del tipo "¿está aprobado?" recuperando el estado real desde los registros en lugar de responder de memoria.
- Asistente de triage en un repositorio de configuración: contrasta valores entre ficheros (por ejemplo, configuraciones duplicadas) y reporta qué copia prevalece.
- Evaluación de fixtures y pruebas de regresión: los casos sintéticos del autor permiten usarlo como banco de pruebas de flujos de tool calling con lectura obligatoria, comprobando trazas de ficheros leídos.
- Integración en un pipeline interno de consulta sobre documentación md/json: el cliente RecordFork registra las lecturas, lo que da trazabilidad para cumplimiento sin enviar datos a la nube.
- Prototipado de asistentes "read-only" sobre voz o correo archivados: consultas multi-turno con hasta 8192 tokens de contexto local en una CPU o GPU modesta.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación del autor sobre fixtures sintéticos; no son benchmarks estándar):

| Configuración | Casos superados |
|---|---|
| Adaptador fork (120 pasos) con lecturas correctas | 12/12 |
| Control de 120 pasos sin fork training | 8/12 |
| Fork training + recordatorio de estado opcional | 8/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor advierte que la suite original comparte plantillas de intervención con el entrenamiento, por lo que las cifras miden respuestas correctas y lecturas de fichero observadas en fixtures controlados, no generalización.

## Requisitos de hardware

- Adaptador: 7,3 MB en disco; el coste real recae en el base Qwen3.5-4B en GGUF.
- Base en Q4_K_M: requisito de VRAM no cuantificado en la información disponible; con 4B parámetros en 4 bits el orden de magnitud habitual ronda ~3 GB de pesos más contexto KV para 8192 tokens. Cálculo no verificado.
- El autor ejecuta con `-ngl 99` (todas las capas en GPU) y `-np 1`, por lo que cabe con holgura en GPUs de consumo tipo RTX 3060 12 GB, RTX 4070/4080/4090; en CPU es viable con llama.cpp, aunque sin datos de velocidad.
- Despliegue: `llama-server` de llama.cpp con `--lora`, `--jinja --reasoning off`; también debería usarse con otras builds de llama.cpp con soporte LoRA. vLLM, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado comparaciones publicadas; el autor solo compara con un control del mismo entrenamiento, no con otros modelos.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RecordFork Qwen3.5-4B LoRA | Adaptador sobre 4B | 8192 configurados | No disponible | Especializado en lectura de ficheros con tool calling; 12/12 en fixtures propios |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Generalista; el adaptador se apoya en sus capacidades de tool calling |
| Control 120 pasos sin fork training | Adaptador sobre 4B | 8192 configurados | No disponible | 8/12 en la misma suite de evaluación |

## Limitaciones y advertencias

- Ámbito muy estrecho: entrenado con registros sintéticos de tres familias; no hay evidencia de generalización fuera de esos patrones.
- Zero descargas y 1 like en el momento de la ficha: sin validación externa por parte de la comunidad.
- La comparación de 12/12 frente a 8/12 es sobre 12 casos y sobre plantillas compartidas con el entrenamiento; no es una medida estadísticamente sólida.
- Licencia no declarada: no es posible confirmar si el uso comercial del adaptador está permitido; tampoco consta la licencia del base en la información disponible.
- Idiomas no declarados; no se garantiza calidad en castellano.
- El ejemplo de uso asume una revisión concreta de los pesos GGUF del base (`e87f176...`); otras cuantizaciones o revisiones pueden degradar el comportamiento.
- Riesgo de alucinación en un asistente que debe citar ficheros: confiar en las trazas del cliente RecordFork (ficheros leídos) en lugar de la respuesta del modelo.
- Dependencia de piezas externas (cliente RecordFork, binarios de `llama.cpp` con `--lora`) no incluidas en la distribución del adaptador.
- Al ser solo lectura, no sirve para tareas de edición o escritura sobre ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mt26tanker/recordfork-qwen3.5-4b-lora
- Base GGUF probado: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/e87f176479d0855a907a41277aca2f8ee7a09523
- Cliente RecordFork (GitHub): https://github.com/aringadre76/recordfork
- Trazas de evaluación: https://github.com/aringadre76/recordfork/tree/main/results
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-4B
