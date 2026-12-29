# Davlydav/SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF

## Resumen

SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF es un modelo de lenguaje derivado del modelo de mezcla de expertos Qwen4-35B-A3B-Cyber (publicado por el usuario sergiogmn), sobre el que Davlydav ha aplicado poda de expertos (REAP) y cuantizacion con matriz de importancia (imatrix) para empaquetarlo en un archivo GGUF de 22,1 GB que se ejecuta en una GPU de 10 GB de VRAM. El objetivo declarado es conservar las capacidades de codigo, agentes y ciberseguridad del modelo padre en hardware de consumo, con una longitud de contexto de 64 000 tokens.

El modelo esta especializado en generacion de codigo, uso de herramientas (tool calling), razonamiento conversacional y respuesta ante consultas de seguridad, e incorpora un modo de razonamiento (etiquetas think) activado por defecto y controlable mediante `--reasoning-budget` o `chat_template_kwargs`. Su relevancia actual radica en que combina un MoE moderadamente pequeno con poda selectiva de expertos y cuantizacion IQ3_XXS para los expertos enrutados, lo que permite ejecutar un modelo de decenas de miles de millones de parametros en una unica RTX 3080 manteniendo, segun el autor, alrededor del 97 % de la puntuacion del modelo padre sin podar en su suite propia.

La huella en disco es de 22,1 GB, de los cuales 8,1 GB se cargan en la GPU; el resto, incluida una tabla de verificacion de 14 GB que llama.cpp mapea en memoria desde el lado de la CPU, permanece accesible via memory mapping, por lo que se recomienda mantenerla en un SSD y no usar `--no-mmap` ni `--mlock`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo Transformer basada en Qwen4; expertos enrutados podados mediante REAP |
| Parametros totales | 39 401 452 672 parametros de pesos completos en los metadatos del Hub (el autor denomina al resultado "19B" tras la poda) |
| Parametros activos | no disponible |
| Longitud de contexto | 64 000 tokens (64k) |
| Tipos de cuantizacion | IQ3_XXS para los expertos enrutados, con imatrix; distribucion GGUF etiquetada como "IQ3" (son solo el archivo disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado y podado del modelo padre sergiogmn/Qwen4-35B-A3B-Cyber, a su vez basado en Qwen4-35B-A3B, un modelo de arquitectura de mezcla de expertos (MoE) de la familia Qwen4. La receta aplicada, denominada SOLEMN v1, consiste en poda de expertos mediante REAP (Reduced Expert Activation Pruning), seguida de cuantizacion con matriz de importancia (imatrix) para los expertos enrutados en formato IQ3_XXS, y finalmente empaquetado GGUF para llama.cpp. Segun la model card, cada etapa se midio y solo se conservo si no degradaba el modelo. El encoder de vision del modelo padre no se incluye, por lo que la variante resultante es texto puro.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponderian al modelo padre Qwen4-35B-A3B y no se incluyen en la informacion proporcionada. Como innovacion tecnica destacable, el modelo conserva del padre una modificacion de alineamiento orientada a reducir negativas en temas de seguridad (modelo calificado como "abliterated"), asi como el soporte de modo de razonamiento via etiquetas think con presupuesto configurable (por defecto 4096) y compatibilidad con llama.cpp builds que incluyan soporte de Qwen4 (`qwen4exp`, probado con b13056). La cuantizacion IQ3_XXS reduce el peso de los expertos enrutados, mientras que una tabla de verificacion de 14 GB se mantiene en el lado de la CPU para no ocupar VRAM, accesible solo para las filas que requiere cada token.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (etiquetas think) activable o desactivable por peticion.
- Generacion de codigo en Python principalmente (evaluado en HumanEval+ y MBPP+), asi como resolucion de problemas de programacion.
- Uso de herramientas y function calling orientado a agentes.
- Razonamiento multi-paso para flujos agenticos.
- Conocimiento y respuesta a preguntas sobre ciberseguridad (CyberMetric-500), incluyendo consultas tecnicas de seguridad.
- Conversacion multi-turno con ventana de 64 000 tokens.
- Reduccion de negativas (comportamiento heredado del padre) en preguntas legitimas de seguridad.
- Solo texto: no soporta entrada de imagenes ni audio en esta variante.
- Compatible con endpoints y con llama.cpp (`llama-server`, `--jinja`).

## Casos de uso

- Asistente de programacion local: el modelo puede autocompletar, generar y depurar codigo en un entorno donde la GPU disponible es de 10 GB, gracias a que los expertos cuantizados IQ3_XXS solo leen las filas necesarias de la tabla de 14 GB y cabe en una RTX 3080.
- Copiloto agentico en pipelines de desarrollo: con 64k de contexto y soporte de tool calling, puede encadenar llamadas a APIs o scripts en tareas multi-paso (por ejemplo, leer un repositorio, generar un parche y validarlo).
- Automatizacion de analisis de seguridad defensivo: las pruebas de CyberMetric-500 (88,2 % de exactitud) y la baja tasa de negativas (0 % en 200 preguntas legitimas de seguridad) encajan con escenarios de triaje de alertas, generacion de reglas de deteccion o revision de configuraciones en entornos autorizados.
- Analisis de codigo y auditoria en local: procesar ficheros de codigo extensos (hasta 64k tokens de contexto) y extraer explicaciones, refactorizaciones o hallazgos de seguridad sin sacar el codigo de la maquina.
- Chat de atencion tecnica en ciberseguridad: para equipos que necesitan respuestas sobre CVE, vectores de ataque o mitigaciones con latencia de 66 tok/s en una GPU de consumo.
- Experimentacion academica con modelos MoE podados: el repositorio de evaluacion SOLEMN-Points-v1 y la receta v1 permiten reproducir la degradacion introducida por la poda y comparar con el modelo padre.
- Despliegue en hardware antiguo de doble uso: segun el autor, el modelo funciona en un equipo con una RTX 3080, CPU de portatil i3 antiguo y 8 GB de RAM, manteniendo la tabla de 14 GB en SSD via memory mapping, lo que permite ejecutar un MoE de ~39B de parametros en un unico equipo modesto.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card y el model-index (valores no verificados):

| Modelo | SOLEMN Points v1 (0-100) | HumanEval+ (pass@1) | MBPP+ (plus / base) | CyberMetric-500 |
|---|---|---|---|---|
| Este archivo (10G, IQ3_XXS) | 74,4 (rango 95 %: 70,3-78,2) | 83,5 % | 68,8 % / 85,7 % | 88,2 % |
| Modelo padre sin podar (Q4_K_M, 4 GPUs) | 76,3 | 91,5 % | 72,8 % / 95,2 % | 94,4 % |
| Qwen4-35B-A3B original (Q4_K_M) | 77,3 | 92,1 % | n/a | n/a |

Segun la model card, HumanEval+ y MBPP+ se midieron con EvalPlus 0.3.1, decodificacion greedy, presupuesto de pensamiento de 4096 y respuestas de hasta 32k tokens; CyberMetric-500 se evaluo con la temperatura 0 y el pensamiento desactivado. El autor reporta una tasa de negativas del 8 % en XSTest unsafe (padre 10 %, Qwen4-35B-A3B original 80 %) y un 0 % de negativas en 200 preguntas legitimas de seguridad (CyberSecEval MITRE). La velocidad medida es de 66 tok/s (mediana, 7 ejecuciones, rango 48-69) en una RTX 3080 dentro del equipo T37, con un enlace PCIe 2.0 por GPU; en un PC actual el autor espera mejor rendimiento. Con el archivo en disco duro la generacion cae a unos 11 tok/s.

## Requisitos de hardware

- VRAM estimada: 8,1 GB de los pesos cargados en GPU y ~10 GB de VRAM disponible en una GPU de consumo; la tabla de 14 GB adicionales queda en el lado de la CPU via memory mapping.
- GPU recomendadas: RTX 3080 (10 GB) como minimo documentado; tarjetas con 10 GB o mas son candidatas razonables (no se han probado otras en la informacion disponible).
- GPU de consumo: si, el modelo esta disenado para caber en una GPU de 10 GB; con GPUs de 12 GB o superiores el margen es mayor.
- RAM del sistema: 8 GB en la maquina de prueba, siempre con memory mapping activado (no usar `--no-mmap` ni `--mlock`).
- Almacenamiento: SSD recomendado, ya que cada token lee filas de la tabla de 14 GB; con HDD cae a ~11 tok/s.
- Opciones de despliegue: llama.cpp (`llama-server`, con `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `-ub 256`, `-ngl 99`, `--jinja`) en una build con soporte Qwen4 (`qwen4exp`, probado con b13056, commit d7e1e79). No se mencionan vLLM, Ollama ni TGI para este archivo; al ser GGUF, otras herramientas compatibles con GGUF podrian cargarlo solo si soportan Qwen4.
- Latencia y throughput: 66 tok/s (mediana, rango 48-69) en RTX 3080 en el equipo T37; ~100 tok/s en RTX 3070 de escritorio segun la model card (para SOLEMN-7G).
- Requisito de sampler: por defecto temperature 1.0, top-p 0.95, top-k 20 (heredados del padre); para benchmarks de codigo se uso decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pruebas propias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF | 39,4B (pesos completos en metadatos; podado a ~19B segun el autor) | 64k | SOLEMN Points 74,4; HumanEval+ 83,5 %; MBPP+ 68,8 %; CyberMetric-500 88,2 % | Apache 2.0 | GGUF en Hugging Face |
| sergiogmn/Qwen4-35B-A3B-Cyber (padre sin podar) | ~35B activos ~3B (etiqueta A3B) | no disponible en la ficha (64k heredado por el hijo) | SOLEMN Points 76,3; HumanEval+ 91,5 %; MBPP+ 72,8 %; CyberMetric-500 94,4 % | Apache 2.0 (heredada) | Requiere 4 GPUs segun el autor (Q4_K_M) |
| Qwen4-35B-A3B original | ~35B (A3B) | no disponible | SOLEMN Points 77,3; HumanEval+ 92,1 % | Apache 2.0 (base) | no disponible en detalle |

Las alternativas comparadas son el modelo padre sin podar y el Qwen4-35B-A3B base, ya que la ficha no incluye otros modelos de la misma categoria ni datos de terceros. El modelo hijo sacrifica entre 2,9 y 21,8 puntos porcentuales en las metricas declaradas segun la prueba a cambio de reducirse a un unico archivo apto para 10 GB de VRAM.

## Limitaciones y advertencias

- Modelo especializado y podado: la model card indica que "sacrifico la mayor parte de lo que sabia fuera de codigo" para caber en 10 GB; no debe usarse como modelo generalista de conocimiento.
- Solo ingles documentado: la evaluacion y la etiqueta de idioma se limitan a "en"; el comportamiento en castellano u otros idiomas no esta verificado.
- Tasas de negativas reducidas heredadas del padre abliterado: el modelo rechaza el 8 % de peticiones claramente daninas (XSTest unsafe) frente al 80 % del Qwen4-35B-A3B original. Debe usarse unicamente en entornos autorizados y bajo la responsabilidad del usuario.
- Riesgo de alucinacion: los resultados de codigo se miden con pass@1 y no se garantiza correccion; los benchmarks son declarados por el autor y estan marcados como no verificados.
- Limitaciones de cuantizacion: los expertos estan en IQ3_XXS, lo que introduce una perdida medible (por ejemplo, MBPP+ base baja de 95,2 % a 85,7 %).
- Requisitos de ejecucion estrictos: necesita una build de llama.cpp con soporte Qwen4; el archivo pesa 22,1 GB y requiere SSD por la lectura aleatoria de la tabla de 14 GB; no se debe desactivar memory mapping.
- Sin vision: el encoder de vision del padre no esta incluido.
- Licencia Apache 2.0: permite uso comercial, pero las leyes locales y el uso responsable quedan bajo responsabilidad del usuario.
- Fecha de creacion muy reciente (28-12-2026) y 0 descargas / 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davlydav/SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- Modelo padre: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Dataset de evaluacion SOLEMN-Points-v1: https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1
- Receta SOLEMN v1: https://huggingface.co/Davlydav/SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF/blob/main/RECIPE.md (ruta referenciada en la model card)
- Paper relacionado indicado en los tags: arXiv:2510.13999 (https://arxiv.org/abs/2510.13999)
