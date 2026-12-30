# junjun421/Paperazzi-9B-GGUF

## Resumen

Paperazzi-9B-GGUF es un modelo de traduccion automatica especializado en convertir articulos de investigacion de informatica escritos en ingles a chino tradicional (variante zh-TW) de Taiwan. Lo desarrolla el usuario junjun421 y esta construido sobre Qwen3.5-9B, al que se han aplicado adaptadores LoRA que posteriormente se fusionaron en los pesos finales. Su proposito es ofrecer traduccion tecnica de calidad en local, sin depender de APIs en la nube, para investigadores y desarrolladores que quieran seguir las ultimas publicaciones cientificas en su idioma.

La version actual es la 2.1 (28 de diciembre de 2026), que mejora la naturalidad del texto respecto a la 2.0 mediante entrenamiento con DPO sobre 1.675 pares de traducciones. El modelo se distribuye en formato GGUF Q4_K_M (5,8 GB), pensado para ejecutarse con llama.cpp en hardware de consumo. Incluye un modelo de respaldo opcional (la version 2.0) que la interfaz web compara con el principal para descartar traducciones con problemas como bucles de repeticion o segmentos sin traducir.

La relevancia del modelo reside en su especializacion: no es un traductor generico, sino un sistema afinado especificamente para terminologia de ciencias de la computacion y para el registro academico, con soporte para mantenimiento de formato y glosarios de terminos tecnicos a traves de la interfaz web complementaria. Su licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-9B (detalles concretos no disponibles) |
| Parametros totales | 9B (segun la denominacion del modelo y su base Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la interfaz usa `-c 16384` en el ejemplo de llama-server |
| Tipos de cuantizacion | Q4_K_M (formato GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh); la salida se orienta a chino tradicional zh-TW |
| Licencia | Apache 2.0 (heredada de Qwen3.5-9B) |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tarea | Traduccion (pipeline: translation) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano de los ficheros | 5,8 GB por modelo (paperazzi-9b-Q4_K_M.gguf y paperazzi-9b-fallback-Q4_K_M.gguf) |
| Tamano del repositorio | 17,5 GB |
| Version | v2.1 (2026-12-28); versiones anteriores v2.0 y v1.0 en tags |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de 9.000 millones de parametros. Sobre esa base se entrenaron adaptadores LoRA que luego se fusionaron en los pesos finales (no hay que cargarlos por separado). En la version 2.0 el ajuste fue un LoRA con rango 16 durante 2 epochs sobre 8.969 segmentos de texto, compuestos por 4.458 segmentos originales, 828 segmentos añadidos para cubrir debilidades del 9B y 3.683 segmentos nuevos destilados. La 1.0 fue la primera version publicada.

La version 2.1 se obtuvo mediante DPO (optimizacion por preferencias) sobre 1.675 pares. Cada par contiene una traduccion generada por la v2.0 y una version retocada con "minima modificacion" por un modelo grande local: solo se corregian frases rigidas o demasiado literales, sin alterar terminologia, cifras ni citas. El filtrado paso primero por comprobaciones automaticas y luego por revision humana caso a caso para confirmar que la version retocada era mas fluida sin introducir errores semanticos. La configuracion fue conservadora (β = 0,3, tasa de aprendizaje 5e-6, manteniendo la perdida de supervision de traduccion) para evitar que el modelo sacrificase fidelidad a cambio de fluidez. El modelo se entrena en formato sin razonamiento; la configuracion recomendada de llama-server indica desactivar el modo thinking (`enable_thinking: false`).

## Capacidades

- Traduccion de ingles a chino tradicional (zh-TW) de articulos academicos de ciencias de la computacion.
- Conservacion del registro academico y de la terminologia tecnica gracias al ajuste especializado y a la interfaz con glosario.
- Funcionamiento en local y sin conexion a internet.
- Interfaz web complementaria con soporte para pegar texto o subir PDF, que preserva el diseno original del documento.
- Deteccion de repeticiones y comparacion con un modelo de respaldo (v2.0) para descartar traducciones problematicas, gestionada por la interfaz web, no por el modelo en si.
- El modelo viene en formato conversacional compatible con endpoints y plantillas de chat estilo llama.cpp (`--jinja`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni codigo fuera de la traduccion especializada.

## Casos de uso

- Traduccion de articulos cientificos al chino tradicional: un investigador pega el texto o sube el PDF a la interfaz web de Paperazzi y obtiene una traduccion con el diseno preservado, usando el modelo en local sin enviar datos a servicios en la nube.
- Revision de literatura para equipos taiwaneses: el modelo permite que grupos de investigacion en Taiwan sigan publicaciones en ingles manteniendo terminologia coherente con un glosario que la interfaz aplica automaticamente.
- Traduccion de documentacion tecnica interna: se puede usar para convertir manuales o guias tecnicas en ingles a zh-TW, siempre que el contenido pertenezca al dominio de ciencias de la computacion para el que fue afinado.
- Integracion en pipelines de procesamiento de PDFs: el modelo GGUF se puede servir con llama-server en un servidor interno y llamarlo via HTTP para traducir lotes de documentos en un flujo automatizado.
- Prototipado en entornos con GPU de consumo: con un Q4_K_M de 5,8 GB cabe en GPUs de 8-12 GB de VRAM, lo que permite montar una estacion de traduccion local en estaciones de trabajo modestas.
- Generacion de resumenes tecnicos multilingues: combinando el modelo con post-procesado, se pueden producir versiones en chino tradicional de notas y resumenes de papers para boletines internos (siempre que el texto de entrada sea de tematica de informatica).
- Control de calidad en traduccion editorial tecnica: la comparacion automatica entre el modelo principal y el de respaldo sirve como filtro previo antes de la revision humana de un texto tecnico.

## Benchmarks y rendimiento

| Evaluacion | Juez | v2.0 -> v2.1 | Preferencia v2.0 : v2.1 : empate | Reduccion errores de fluidez |
|---|---|---|---|---|
| Validacion, 150 segmentos (temperatura 0) | Claude | 1,87 -> 1,65 | 34 : 60 : 56 | -38% |
| Validacion, 150 segmentos (temperatura 0) | Gemini | 3,55 -> 2,99 | 42 : 74 : 34 | -51% |
| Test reservado, 40 segmentos (configuracion real) | Claude | 2,05 -> 1,57 | 10 : 18 : 12 | -53% |
| Test reservado, 40 segmentos (configuracion real) | Gemini | 3,65 -> 3,58 | 13 : 20 : 7 | -55% |

Metrica: MQM, con deduccion de puntos por segmento (menor es mejor). Comparativa v1.0 vs v2.0 en validacion de 150 segmentos: Claude 2,18 -> 1,69 (preferencia 63 : 35 : 52); Codex 3,07 -> 2,90 (preferencia 62 : 44 : 44). Los intervalos de confianza del 95% cruzan 0: la mejora global de la 2.1 es moderada y se concentra en fluidez, manteniendo errores semanticos similares a la 2.0.

Rendimiento generativo en RTX 5070 Ti: aproximadamente 124 tokens por segundo, con un uso de 6,7 GB de VRAM para el modelo principal; cargar principal y respaldo simultaneamente requiere unos 13 GB.

## Requisitos de hardware

- VRAM estimada: unos 6,7 GB con el modelo principal en Q4_K_M; unos 13 GB si se cargan el principal y el de respaldo a la vez.
- GPU recomendadas: RTX 5070 Ti medida (124 token/s, 6,7 GB); modelos de 8-12 GB pueden ejecutar el modelo principal solo.
- Cabe en GPU de consumo: si, con 8 GB de VRAM en adelante usando la cuantizacion Q4_K_M.
- Despliegue: llama.cpp (llama-server con `-ngl 99 -c 16384 -fa on --jinja`) y la interfaz web Paperazzi; otras opciones como vLLM, TGI o Ollama no estan documentadas para este modelo.
- Latencia y throughput: 124 tokens por segundo en RTX 5070 Ti; el resto de configuraciones no disponible.
- Repo de 17,5 GB: conviene disponer de espacio en disco suficiente si se descargan ambos ficheros y los tags de versiones anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Paperazzi-9B-GGUF v2.1 | 9B | no disponible (ejemplo con `-c 16384`) | Apache 2.0 | Traduccion en->zh-TW de articulos de informatica |
| Qwen3.5-9B | 9B | no disponible | Apache 2.0 | Modelo base generalista, sin especializacion en traduccion tecnica |
| Traductores neuronales genericos (por ejemplo, NLLB o MarianMT) | no disponible | no disponible | no disponible | Traduccion general, sin afinado al dominio de informatica ni a registro academico |
| Modelos Qwen3.5 7B/14B | 7B / 14B | no disponible | Apache 2.0 | Alternativas de la misma familia; el 7B tiene menos capacidad, el 14B exige mas VRAM |

No se dispone en la informacion proporcionada de comparativas directas con otros traductores especializados en zh-TW para ciencias de la computacion.

## Limitaciones y advertencias

- Ambiguedad lexica: puede elegir mal el sentido de palabras polisemicas (por ejemplo, "bank" en un articulo sobre envenenamiento de datos se traduce como "banco/banca" en vez del sentido tecnico). Se recomienda acompañarlas con el glosario de la interfaz.
- Errores logicos ocasionales en relaciones de alcance, negacion y comparacion; conviene contrastar los parrafos clave con el original.
- Solo se ha entrenado y evaluado para articulos de ciencias de la computacion; la calidad en otros dominios no ha sido evaluada.
- La v2.1 provoca en ocasiones bucles de repeticion o deja cadenas en ingles sin traducir (1-2 veces cada 190 segmentos). La interfaz web aplica deteccion de repeticiones y modelo de respaldo.
- Los intervalos de confianza de las mejoras de la v2.1 cruzan 0: la mejora respecto a la 2.0 es moderada y se limita a fluidez; los errores semanticos no mejoran significativamente.
- El modelo esta entrenado sin modo de razonamiento; hay que desactivar `enable_thinking` al servirlo con llama.cpp.
- No se documentan garantias de cobertura multilingue fuera del par en/zh; no sirve como traductor generalista.
- Licencia Apache 2.0: no hay restricciones comerciales adicionales conocidas, pero se hereda la del modelo base Qwen3.5-9B.
- Riesgo de alucinacion en traduccion: menos severo que en generacion libre, pero pueden aparecer omisiones o invenciones de terminos cuando el texto sale del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junjun421/Paperazzi-9B-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Interfaz web Paperazzi (GitHub): https://github.com/JunJun0421/Paperazzi
- Tags de versiones anteriores: https://huggingface.co/junjun421/Paperazzi-9B-GGUF/tree/v2.0 y https://huggingface.co/junjun421/Paperazzi-9B-GGUF/tree/v1.0
