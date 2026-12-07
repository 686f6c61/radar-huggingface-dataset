# conanWinner/vku-schedule-qwen3.5-0.8b-GGUF

## Resumen

VKU Schedule – Qwen3.5-0.8B (GGUF Q8_0) es una cuantización de 8 bits del modelo conanWinner/vku-schedule-qwen3.5-0.8b, un ajuste fino de Qwen3.5 de 0,8 mil millones de parametros orientado a una tarea muy concreta: convertir peticiones de horario academico de estudiantes (en vietnamita) en objetos JSON v2 estructurados. Lo desarrolla el usuario conanWinner y esta pensado para ejecutarse sin PyTorch mediante llama-cpp-python, incluso en CPU.

El modelo resuelve un problema de extraccion de intencion y normalizacion de restricciones de horario (franjas horarias, dias excluidos, preferencias) a un esquema JSON fijo, lo que lo hace util como componente de un sistema mayor de planificacion de horarios universitarios. Su tamano reducido (752.393.024 parametros reales en safetensors) y su cuantizacion Q8_0 (774 MB) permiten desplegarlo en hardware modesto.

La relevancia de esta ficha radica en que es un ejemplo de modelo especializado y pequeno, cuantizado para inferencia local, con evaluacion sobre un conjunto gold de 80 frases y con una comparacion explicita entre la version fp16 en GPU y la version GGUF en CPU. No es un modelo de proposito general: su alcance esta limitado al idioma vietnamita y a la tarea de generacion de JSON de horarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5; detalles de capas y atencion no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens (n_ctx usado en el ejemplo de la model card) |
| Tipos de cuantizacion | GGUF Q8_0 (tambien existe version fp16 de 1.436 MB en el modelo base) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo vku-schedule-qwen3.5-0.8b-Q8_0.gguf) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que deriva de Qwen3.5 y de que el modelo base es un ajuste fino de 752 millones de parametros. La model card menciona un "vòng R4" (ronda R4) del modelo base, lo que sugiere un proceso iterativo de ajuste, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el empaquetado: la cuantizacion Q8_0 para llama.cpp, la inclusion de un prompt identico al chat template del modelo con el modo de razonamiento desactivado (etiquetas think vacias) y la documentacion de que el decodificado debe ser greedy (temperature=0, top_k=1) con parada en el token de fin de turno. La model card reporta que la diferencia entre la version fp16 en GPU y la Q8_0 en CPU se debe principalmente al redondeo numerico de llama.cpp en CPU, no a la cuantizacion de 8 bits.

## Capacidades

- Generacion de texto estructurado: convierte frases en vietnamita en objetos JSON v2 validos.
- Extraccion de restricciones de horario: franjas horarias, dias excluidos, preferencias del estudiante.
- Modo sin razonamiento: el prompt recomendado desactiva la generacion de etiquetas think para forzar salida JSON directa.
- Ejecucion en CPU sin PyTorch mediante llama-cpp-python.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad conversacional basica segun los tags del repositorio.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni matematicas avanzadas.

## Casos de uso

- Planificacion de horarios universitarios: el modelo recibe la peticion del estudiante y devuelve un JSON con las restricciones que un solver posterior usa para construir el horario. Es adecuado por su salida estructurada y su bajo coste de inferencia.
- Asistente de autoservicio academico: integrado en un portal web, traduce lenguaje natural a parametros de busqueda de asignaturas y franjas, reduciendo la friccion del formulario tradicional.
- Preprocesado en pipelines de datos: normaliza peticiones heterogeneas a un esquema JSON fijo antes de almacenarlas o validarlas con un schema.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 1,0 GB de RAM (n_ctx=4096) y unos 4,73 s por frase en un i5-11400H con 6 hilos, sirve para backends modestos o pruebas locales.
- Prototipado rapido de asistentes conversacionales en vietnamita: permite validar la logica de extraccion antes de invertir en modelos mayores.
- Educacion e investigacion: ejemplo de ajuste fino de un modelo pequeno para una tarea de extraccion estructurada, con evaluacion gold reproducible.

## Benchmarks y rendimiento

| Metrica | fp16 transformers GPU | Q8_0 llama-cpp-python CPU |
|---|---:|---:|
| Gold dev (30 frases) | 93% | 93% |
| Gold test (50 frases) | 82% | 82% |
| Atom F1 test | 0,968 | 0,968 |
| Frases identicas al original | 80/80 | 79/80 |
| Velocidad | 3,6 s/frase (GTX 1650) | 4,73 s/frase (i5-11400H, 6 hilos) |
| Memoria | no disponible | 1,0 GB RAM (n_ctx=4096) |

La model card advierte que la muestra de 80 frases es pequena y que no se ha ejecutado el conjunto de test completo de 2.867 frases con la version GGUF. Los resultados gold incluyen el postprocesado JSON descrito en la model card del modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; en CPU la model card mide 1,0 GB de RAM con n_ctx=4096.
- GPU recomendadas: no se especifican; la model card cita una GTX 1650 para la version fp16 con transformers. Para GGUF con CUDA se requiere compilar llama-cpp-python con `-DGGML_CUDA=on`.
- Cabe en GPU de consumo: si, dado el tamano de 774 MB del archivo Q8_0, aunque no hay mediciones publicadas de VRAM.
- Opciones de despliegue: llama-cpp-python (CPU o CUDA), llama.cpp; compatible con endpoints segun tags.
- Latencia y throughput: 4,73 s por frase en CPU (i5-11400H, 6 hilos) sobre 80 frases gold; 3,6 s por frase en GTX 1650 con la version fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| VKU Schedule Qwen3.5-0.8B GGUF (este) | 752 M | 4096 | apache-2.0 | Extraccion JSON de horarios en vietnamita |
| Qwen2.5-0.5B (mencionado en la model card como referencia de cuantizacion) | 0,5 B | no disponible | no disponible | Proposito general |
| Modelo base fp16 conanWinner/vku-schedule-qwen3.5-0.8b | 752 M | no disponible | apache-2.0 | Misma tarea, formato transformers |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: solo vietnamita y solo la tarea de conversion a JSON de horarios.
- Riesgo de JSON invalido: la model card recomienda validar la salida con un schema y prever un plan de contingencia.
- Necesidad de prompt exacto: se debe usar el prompt identico al chat template sin modo de razonamiento para reproducir la evaluacion.
- Decodificado greedy obligatorio: con temperature distinta de 0 o sin stop tokens el modelo puede continuar escribiendo tras el JSON.
- Evaluacion limitada: 80 frases gold y sin ejecucion del test completo de 2.867 frases en la version GGUF.
- Diferencias numericas: 1 de 80 frases difiere de la version fp16 en GPU por redondeo de llama.cpp en CPU.
- Sin datos publicados sobre sesgos, alucinacion en dominios fuera de horarios ni comportamiento multilingue.
- Licencia apache-2.0 permite uso comercial, pero no se documentan garantias de calidad en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b-GGUF
- Modelo base: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
