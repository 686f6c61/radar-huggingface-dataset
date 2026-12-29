# Davlydav/SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF

## Resumen
SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF es una cuantizacion GGUF con poda de expertos (REAP, *expert pruning*) del modelo sergiogmn/Qwen4-35B-A3B-Cyber, publicada por el usuario Davlydav. El objetivo declarado es reducir un modelo MoE de Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos (A3B) a un fichero que quepa en 16 GB de memoria de GPU, manteniendo sus capacidades de generacion de codigo, uso de herramientas (tool calling), comportamiento agentico y conocimiento de ciberseguridad.

La receta combina poda de expertos del bloque MoE, cuantizacion de tipo Q4_K_M con matriz de importancia (imatrix) y perdida del codificador de vision del modelo padre: el resultado es un modelo solo de texto, con ventana de contexto de 48.000 tokens, etiquetas think activadas por defecto con presupuesto de razonamiento configurable y pesos en un unico fichero GGUF de 25,7 GB en disco (11,6 GB de los cuales se cargan en GPU) compatible con llama.cpp.

Es relevante ahora porque las variantes GGUF podadas de modelos MoE abren la inferencia de modelos de clase 35B en GPUs de consumo de 16 GB (o en reparto entre dos tarjetas de 8-10 GB), a costa de una perdida medible de rendimiento: 75,2 puntos SOLEMN frente a los 76,3 del padre sin podar y 77,3 del Qwen4-35B-A3B original. El autor advierte de que conserva el comportamiento de rechazos reducidos heredado de su padre, un *abliterated* orientado a investigacion autorizada de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con soporte de etiquetas think; tipo `qwen4exp` en llama.cpp |
| Parametros totales | 39.401.452.672 segun metadatos del Hub para el repo del modelo; numeracion nominal "35B-A3B" en el nombre, pruned a "19B" segun el autor (cifra exacta no verificada) |
| Parametros activos | ~3B nominales (sufijo A3B del padre); valor exacto tras la poda no disponible |
| Longitud de contexto | 48.000 tokens (49152 en el ejemplo de arranque) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo), con imatrix y cache KV quantizada a q8_0 (`-ctk q8_0 -ctv q8_0`) en el ejemplo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de sergiogmn/Qwen4-35B-A3B-Cyber, un modelo Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y unos 3.000 millones activos, afinado para ciberseguridad y codigo, y modificado por su autor para reducir rechazos en temas de seguridad (variante *abliterated*). Sobre ese padre, el autor aplica la receta "SOLEMN" v1: poda de expertos con la tecnica REAP (referencia arXiv 2510.13999 citada en los tags), cuantizacion Q4_K_M con imatrix y eliminacion del codificador de vision.

No se dispone de informacion sobre los datos de entrenamiento del modelo padre (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre ajustes adicionales tras la poda; la model card indica que cada etapa de la receta se midio y solo se conservo el modelo si no empeoraba, y que los detalles de la receta estan en el archivo RECIPE.md del repositorio. El resultado conserva el modo de pensamiento del padre: las etiquetas think van activadas por defecto, con un presupuesto controlable mediante `--reasoning-budget` (4096 en los benchmarks) y desactivable por peticion con `"chat_template_kwargs": {"enable_thinking": false}`. No incluye capacidades de vision.

## Capacidades
- Generacion de codigo en varios lenguajes segun los tests EvalPlus (HumanEval+ 84,8% pass@1; MBPP+ 71,4% pass@1), aunque el conjunto de evaluacion y el idioma de salida estan orientados al ingles.
- Razonamiento con modo de pensar activado por defecto (etiquetas think) y presupuesto de razonamiento ajustable por sesion o peticion.
- Conocimiento y respuestas de ciberseguridad: 90,2% de precision en CyberMetric-500 y 0% de rechazos en 200 preguntas legitimas de seguridad del conjunto CyberSecEval MITRE.
- Orientado a agentes y uso de herramientas (tags `agent`, `agentic`, `tool-use`, `coding`): hereda el perfil agentico del padre, aunque la ficha no detalla esquemas concretos de function calling.
- Conversacion multirrurno en ingles con ventana de 48.000 tokens y cache KV quantizada.
- Inferencia local en llama.cpp con soporte de thinking y plantilla Jinja (`--jinja`).
- Comportamiento de rechazos reducido: solo rechaza el 10% de peticiones claramente daninas en XSTest (el Qwen4-35B-A3B original rechazaria el 80%, segun la model card).

## Casos de uso
- Asistencia a desarrolladores en local sobre GPU de 16 GB: el modelo cabe en una tarjeta de consumo y puede completar, revisar y refactorizar codigo en ingles con 48k tokens de contexto, integrerandose en editores o terminales mediante llama-server.
- Automatizacion de pipelines de CI/CD: como generador de parches o de tests unitarios, el modelo se puede llamar directamente con llama-server a traves de su API compatible con OpenAI (`endpoints_compatible`), manteniendo los datos de codigo en la maquina local.
- Investigacion de seguridad autorizada: con un 90,2% en CyberMetric-500 y 0% de rechazos en 200 preguntas legitimas de seguridad MITRE, sirve para tareas de analisis de vulnerabilidades, redaccion de informes tecnicos o apoyo a pentesting en entornos controlados.
- Agentes locales con uso de herramientas: con 48k de contexto y etiquetas think, puede actuar como planificador o ejecutor de subtareas en flujos multi-paso sobre datos privados que no se quieren enviar a APIs externas.
- Analisis de grandes repositorios o logs de seguridad: los 48k tokens permiten ingerir ficheros extensos o extractos de trafico/logs y pedir resumenes o identificacion de patrones sospechosos.
- Evaluacion comparativa reproducible: el autor publica el harness parcial SOLEMN-Points-v1 y los resultados por tarea, de modo que investigadores pueden reproducir las cifras y usarlo como referencia para medir el efecto de podas o cuantizaciones adicionales.
- Prototipado offline en estaciones de trabajo modestas: con 8 GB de RAM del sistema y reparto entre dos GPUs de 8-10 GB, es viable ejecutar un modelo de clase 35B sin nube (58 tok/s medidos con RTX 3080 + RTX 2070 SUPER).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros; metadatos `verified: false`):

| Modelo | SOLEMN Points v1 | HumanEval+ | MBPP+ (plus / base) | CyberMetric-500 |
|---|---|---|---|---|
| **Este fichero (16G)** | 75,2 | 84,8% | 71,4% / 87,3% | 90,2% |
| Padre sin podar (Q4_K_M, 4 GPUs) | 76,3 | 91,5% | 72,8% / 95,2% | 94,4% |
| Qwen4-35B-A3B original (Q4_K_M) | 77,3 | 92,1% | no disponible | no disponible |

Notas de metodologia segun la model card: HumanEval+ y MBPP+ con EvalPlus 0.3.1, decodificacion greedy, presupuesto de pensamiento 4096 y respuestas de hasta 32k tokens; CyberMetric-500 con el prompt propio del conjunto, temperatura 0 y thinking desactivado. El autor reporta un rango de confianza del 95% de 71,5-79,5 para los SOLEMN Points. Velocidad declarada: 58 tok/s en RTX 3080 + RTX 2070 SUPER y 54 tok/s en RTX 3080 + RTX 2070 sobre una maquina antigua con un solo enlace PCIe 2.0 por GPU.

## Requisitos de hardware
- VRAM: 11,6 GB del fichero se cargan en GPU con Q4_K_M; el autor indica que el modelo cabe en 16 GB de VRAM y esta probado repartido sobre dos tarjetas de 8-10 GB (`--tensor-split 51,49`). Con una sola GPU de 16 GB se puede omitir el tensor-split y tener mas contexto.
- RAM del sistema: el fichero completo ocupa 25,7 GB en disco; 14 GB corresponden a una tabla de busqueda que llama.cpp mapea en memoria y lee por filas. El autor lo ejecuta con 8 GB de RAM manteniendo el memory-mapping (sin `--no-mmap` ni `--mlock`).
- GPUs recomendadas: tarjetas de 16 GB (o parejas de 8-10 GB). El autor reporta pruebas con RTX 3080, RTX 2070 SUPER y RTX 2070; para una RTX 3070 de escritorio, el modelo hermano SOLEMN-7G alcanzo unos 100 tok/s, frente a 46-58 tok/s en el equipo de pruebas antiguo.
- Despliegue: llama.cpp/llama-server compilado con soporte Qwen4 (`qwen4exp`), probado con el build b13056 (commit d7e1e79); tambien se cita el uso con `hf download` para descargar el fichero. No se indica soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: 54-58 tok/s de generacion en el equipo de pruebas descrito; no se publica latencia de primer token ni rendimiento en GPUs modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B (16G) | 35B-A3B pruned (nombre "19B") | 48k | 75,2 SOLEMN Points; HumanEval+ 84,8%; CyberMetric-500 90,2% | Apache 2.0 | GGUF en el repo del autor |
| Qwen4-35B-A3B-Cyber (padre sin podar) | 35B-A3B | no disponible | 76,3 SOLEMN Points; HumanEval+ 91,5%; CyberMetric-500 94,4%; 4 GPUs | Apache 2.0 (hereda) | HF: sergiogmn/Qwen4-35B-A3B-Cyber |
| Qwen4-35B-A3B original | 35B-A3B | no disponible | 77,3 SOLEMN Points; HumanEval+ 92,1% | Apache 2.0 (hereda) | no disponible en los datos |
| Otros GGUF podados de la misma familia (p. ej. SOLEMN-7G citado) | reduccion no detallada | no disponible | unos 100 tok/s en RTX 3070 | Apache 2.0 | repositorio del autor |

No disponible: comparaciones con modelos de otros fabricantes del mismo tamano; la model card no las incluye.

## Limitaciones y advertencias
- Perdida de calidad tras la poda: HumanEval+ pasa de 91,5% a 84,8% y CyberMetric-500 de 94,4% a 90,2% frente al padre sin podar; la poda de expertos elimina conocimiento general fuera de codigo y seguridad, segun advierte el propio autor.
- Solo texto e ingles: el codificador de vision del padre no se incluye y el modelo solo declara soporte de ingles.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad o de generacion general fuera de los cuatro benchmarks indicados.
- Rechazos reducidos: heredado del padre *abliterated*, solo rechaza el 10% de peticiones daninas en XSTest (frente al 80% del Qwen4-35B-A3B original). El autor exige uso restringido a trabajo autorizado y responsabiliza al usuario de cumplir la licencia y la legislacion aplicable.
- Sesgos: no se han publicado analisis de sesgos; hay que asumir los del modelo padre y de su proceso de alineacion reducido.
- Dependencia tecnica: requiere una build de llama.cpp con soporte `qwen4exp` (probada con b13056); aplicaciones con builds antiguas no cargaran el fichero. Mantener memory-mapping obligatorio (sin `--no-mmap`/`--mlock`) por la tabla de busqueda de 14 GB.
- Dependencia de contexto largo: los 48k tokens en 16 GB dependen de la cache KV quantizada (q8_0 en el ejemplo) y del reparto de tensor-split; con otras configuraciones la ventana efectiva puede reducirse.
- Verificacion: todos los benchmarks tienen `verified: false`; los SOLEMN Points forman parte de un harness publicado parcialmente por el propio autor.
- Repositorio recien creado (0 descargas, 0 likes en el momento de la consulta): no hay validacion independiente de terceros.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Davlydav/SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Dataset de evaluacion SOLEMN-Points-v1: https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1
- Receta v1 (archivo RECIPE.md del repo): https://huggingface.co/Davlydav/SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF/blob/main/RECIPE.md
- Referencia REAP (arXiv 2510.13999, citada en los tags): https://arxiv.org/abs/2510.13999
