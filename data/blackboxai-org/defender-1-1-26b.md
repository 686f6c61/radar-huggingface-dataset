# blackboxai-org/defender-1.1-26b

## Resumen

defender-1.1-26b es un modelo de lenguaje de 26.000 millones de parametros desarrollado por blackboxai-org, especializado en ingenieria de software, comprension de codigo y tareas de ciberseguridad defensiva. Se obtiene mediante post-entrenamiento sobre el modelo base Inkling-26B, y su foco principal es el analisis de vulnerabilidades asociadas a Common Weakness Enumerations (CWE), la revision de codigo seguro y el razonamiento sobre patrones de programacion inseguros.

El dato mas destacado de su publicacion es el salto en CWE-Bench: del 38% del modelo base al 49,5% tras el post-entrenamiento, lo que situa al modelo en el puesto 21 de una lista de 27 entradas reportadas con el harness `opencode` (resultados Pass@1 a 16 de diciembre de 2026 sobre 100 tareas publicas). El repositorio ocupa 39,7 GB y los pesos se distribuyen en formato safetensors con cuantizacion de 8 bits mediante ModelOpt.

Su relevancia actual reside en que cubre un nicho concreto -analisis de seguridad y desarrollo seguro- dentro de la categoria de modelos abiertos de ~26B, un segmento donde la mayoria de alternativas se orientan a proposito general y no a razonamiento de seguridad. No obstante, el autor no ha publicado licencia, idiomas soportados, configuracion de inferencia ni detalles de evaluacion, por lo que la evaluacion practica exige validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura declarada en el tag `inkling2_loop`; detalles no disponibles) |
| Parametros totales | 26.000 millones (según model card; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ModelOpt); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano de 39,7 GB, 50 descargas y 2 likes en el momento de la consulta, creado el 22 de diciembre de 2026 y actualizado el 25 de diciembre de 2026. No consta pipeline asociado en Hugging Face.

## Arquitectura y entrenamiento

La model card identifica Inkling-26B como modelo base y describe un proceso de post-entrenamiento que eleva el resultado en CWE-Bench de 38% a 49,5%. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El tag `inkling2_loop` sugiere una arquitectura con algun mecanismo de bucle o iteracion interna, pero no hay documentacion tecnica que lo confirme.

Los unicos detalles tecnicos verificables son el uso de safetensors como formato de pesos y la cuantizacion de 8 bits con ModelOpt (NVIDIA TensorRT Model Optimizer), lo que indica que el modelo se preparo para despliegue en GPU NVIDIA. La documentacion no detalla innovaciones como decodificacion especulativa, atencion lineal o diseno MoE, por lo que no puede confirmarse ninguna.

## Capacidades

- Comprension de codigo: analisis de codigo fuente, logica de programa y estructura de software.
- Analisis de vulnerabilidades: identificacion de debilidades potenciales asociadas a CWE.
- Razonamiento de seguridad: evaluacion de patrones de codigo inseguros y de sus implicaciones.
- Generacion y modificacion de codigo orientada a la correccion del software.
- Soporte al ciclo de ingenieria de software: depuracion, revision de codigo (code review), flujos de desarrollo seguro y analisis automatizado de calidad.
- Investigacion y educacion: asistencia en investigacion de seguridad defensiva, estudio de vulnerabilidades y formacion en programacion segura.
- Uso en harnesses de evaluacion con herramientas: aparece evaluado con el harness `opencode`, lo que implica integracion con flujos basados en herramientas, aunque la configuracion exacta de tool calling no esta documentada.

No se documentan capacidades multimodales (vision o audio), modo de razonamiento explicito, ni soporte declarado de function calling nativo mas alla de lo indicado.

## Casos de uso

- Revision de codigo en pull requests: el modelo puede analizar los diffs y señalar patrones de riesgo antes del merge. Es adecuado porque su post-entrenamiento se orienta especificamente a CWE y a razonamiento de seguridad, que es el tipo de juicio que no cubren los linters deterministas.
- Triaje de alertas de analisis estatico: integrado como capa de justificacion, puede clasificar avisos del SAST y reducir falsos positivos generando explicaciones del motivo por el que un flujo de datos resulta o no explotable.
- Deteccion de vulnerabilidades en auditorias defensivas: durante evaluaciones internas, sirve para revisar librerias y fragmentos de codigo propios y priorizar hallazgos por categoria CWE.
- Generacion de parches seguros: dada una vulnerabilidad documentada, puede proponer codigo corregido y explicar el cambio, util en pipelines de remediacion asistida.
- Formacion en programacion segura: empleado como tutor que muestra malas practicas y su equivalente seguro, en programas de educacion interna para desarrolladores.
- Analisis de dependencias de terceros: revisando codigo de bibliotecas abiertas o vendorizadas para identificar patrones de riesgo antes de adoptarlas, con la salvedad de que los resultados deben validarse.
- Documentacion de seguridad y checklists: puede redactar informes de hallazgos y recomendaciones a partir de fragmentos de codigo y descripciones de arquitectura.

## Benchmarks y rendimiento

| Evaluacion | Modelo | Harness | Pass@1 |
|---|---|---|---:|
| CWE-Bench (antes de post-entrenamiento) | Inkling-26B | opencode | 38,0% |
| CWE-Bench (defender-1.1-26b) | defender-1.1-26b | opencode | 49,5% |
| CWE-Bench (enteros de 8 bits) | defender-1.1-26b (8-bit) | opencode | 49,5% |

Posicion en el leaderboard reportado: puesto 21 de 27 entradas. Referencias cercanas en la misma tabla: GLM-5.4 (49,8%) en el puesto 20 y GPT-5.6 Cyber (49,0%) en el 22. El liderreportado es Gemini Titanium con Antigravity (83,5%). Todos estos son resultados reportados por el autor, transcritos de una imagen de leaderboard, y no verificados ni reproducidos de forma independiente.

Otros benchmarks (MMLU, HumanEval, GSM8K, SWE-bench) no se han publicado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 26.000 millones de parametros en 8 bits, el orden de magnitud razonable es de 26-30 GB de VRAM solo para pesos, mas cache KV y activaciones. No hay dato publicado por el autor; esta cifra es una estimacion basada en el tamano declarado y el repo de 39,7 GB, no un valor confirmado.
- No cabe en GPU consumer de 24 GB de VRAM en el formato de 8 bits tal como se publica; requeriria cuantizaciones de menor precision no disponibles en el repositorio o descarga de pesos bajo demanda.
- GPU recomendadas para el formato 8-bit: un unico acelerador de 40-80 GB (A100 40/80 GB, H100, L40S 48 GB). Un multi-GPU con dos tarjetas de 24 GB solo seria viable con paralelismo de tensores.
- Opciones de despliegue: no hay instrucciones de uso, pipeline ni recetas de servido. Por el formato safetensors se plantea despliegue con vLLM o TGI y montaje en TensorRT-LLM/Max con ModelOpt; llama.cpp y Ollama no se pueden suponer sin conversiones a GGUF no publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CWE-Bench Pass@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| defender-1.1-26b | 26B | no disponible | 49,5% | no disponible | safetensors, 8-bit |
| Inkling-26B (base) | 26B | no disponible | 38,0% | no disponible | no disponible en esta ficha |
| GLM-5.4 | no disponible | no disponible | 49,8% | no disponible | aparece en el leaderboard |
| GPT-5.6 Cyber | no disponible | no disponible | 49,0% | no disponible | aparece en el leaderboard |

La comparativa se limita a los vecinos inmediatos del leaderboard reportado; no hay datos de parametros, contexto ni licencia de esos modelos en la informacion disponible. Frente a su base, defender-1.1-26b mejora 11,5 puntos porcentuales en la misma tarea y con el mismo harness.

## Limitaciones y advertencias

- Licencia no publicada: no hay permiso explicito de uso comercial, por lo que su uso en produccion queda en un limbo legal hasta que el autor lo aclare.
- Resultados autorreportados y no verificados: la tabla de leaderboard es transcrita de una imagen, sin version exacta de CWE-Bench, split, metodologia, configuracion de inferencia ni numero de muestras evaluadas.
- Falsos positivos y falsos negativos: la model card admite que el modelo puede no detectar ciertas vulnerabilidades y emitir evaluaciones incorrectas o incompletas.
- Variabilidad por lenguaje y tipo de CWE: el rendimiento no es uniforme entre lenguajes ni entre categorias de vulnerabilidad.
- Traduccion limitada a mundo real: el propio autor advierte que el desempeño en benchmark puede no traducirse en eficacia real de seguridad.
- Requiere revision humana: el modelo esta pensado para asistir a desarrolladores y analistas, no para sustituir la revision de seguridad.
- Idiomas no declarados: no se puede asumir soporte de castellano u otros idiomas.
- Longitud de contexto desconocida: impide planificar el analisis de ficheros grandes o repositorios completos.
- Uso en entornos criticos: exige validacion independiente antes del despliegue, segun la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/defender-1.1-26b
- Modelo base citado (Inkling-26B): no disponible
- Paper o informe tecnico: no disponible
- Repositorio de codigo o demo: no disponible
- Leaderboard de CWE-Bench: citado en la model card como imagen; enlace no disponible
