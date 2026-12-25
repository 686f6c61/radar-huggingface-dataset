# ambitionmagician/drbrentallenjensen-mineralogy

## Resumen

Mineralogy Specialist es un modelo de generacion de texto especializado en mineralogia y geologia, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-mineralogy`. Se trata de un ajuste fino de HuggingFaceTB/SmolLM3-3B, un modelo base de 3.075 millones de parametros, con un adaptador de dominio fusionado y cuantizado a GGUF Q4_K_M (aproximadamente 1,9 GB), pensado para ejecutarse en local y sin conexion en hardware convencional.

El modelo resuelve un problema concreto: asistir en la identificacion de minerales en muestra de mano (distinguir cuarzo de calcita, interpretar pruebas de rayado, raya y exfoliacion, calcular peso especifico, identificar sistemas cristalinos y formulas quimicas) sin depender de la nube ni de una cuenta. Es relevante ahora porque demuestra un patron de especializacion de bajo coste sobre un modelo base pequeno: adaptador de dominio fusionado mas cuantizacion agresiva, distribuible via Ollama y ejecutable en CPU.

La unica evidencia de rendimiento publicada por el autor es una prueba interna de 150 preguntas retenidas, con un token-F1 de 0,7661 frente a 0,1660 del modelo base (+0,6002). El propio autor advierte que la prueba es in-distribution y no constituye una garantia de campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de HuggingFaceTB/SmolLM3-3B; detalles de atencion no disponibles) |
| Parametros totales | 3.075.098.624 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B (3.075 millones de parametros) y aplica un adaptador especializado en mineralogia que el autor fusiona en los pesos base antes de cuantizar a GGUF Q4_K_M. El resultado se publica como un unico artefacto de aproximadamente 1,9 GB, compatible con el runtime de Ollama y con el pipeline `text-generation` de Hugging Face.

No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset de dominio, el metodo de ajuste (SFT, LoRA, DPO u otros) ni si hubo etapas de alineacion adicionales. La unica metrica de entrenamiento reportada es la evaluacion de 150 preguntas retenidas: token-F1 de 0,1660 para el modelo base y 0,7661 para el especialista, con una mejora de +0,6002, medida sobre preguntas estructuradas de mineralogia del mismo tipo que las usadas para construir el especialista.

## Capacidades

- Identificacion y clasificacion de minerales en muestra de mano.
- Formulas quimicas y grupos mineralogicos.
- Determinacion de sistemas cristalinos.
- Dureza y pruebas de rayado.
- Raya y exfoliacion (cleavage).
- Peso especifico, incluido el calculo.
- Propiedades diagnosticas para separar minerales de aspecto similar.
- Yacencia (occurrence) y usos de cada mineral.
- Generacion de texto conversacional en ingles, con formato de dialogo.
- Compatible con endpoints (`endpoints_compatible`) y con el catalogo de Ollama.

## Casos de uso

- Identificacion de muestras en campo: el usuario describe color, raya, exfoliacion y respuesta al rayado, y el modelo propone candidatos y pruebas discriminatorias siguientes. Adecuado porque la ventana de conversacion permite iterar el diagnostico con cada prueba fisica.
- Docencia de mineralogia: generacion de preguntas y explicaciones sobre sistemas cristalinos y formulas para asignaturas de geologia, ejecutandose en el portatil del alumno sin conexion.
- Aplicaciones de bolsillo para aficionados y coleccionistas: integracion en una app local via Ollama para consultar propiedades antes de recurrir a un manual de referencia.
- Calculo assistido de peso especifico: el modelo puede plantear el calculo a partir de masa en aire y masa sumergida, util en laboratorio de practicas.
- Generacion de fichas de catalogo: redaccion de descripciones tecnicas de especimenes con propiedades diagnosticas y usos, como punto de partida editable.
- Filtrado previo en pipelines de ensayo: triaje de descripciones textuales de muestras para priorizar que especimenes requieren ensayo de laboratorio, siempre con revision humana.
- Asistente de estudio offline en zonas sin cobertura: al ejecutarse en CPU con el runtime de Ollama, funciona en equipos sin GPU y sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar (MMLU, HumanEval, GSM8K, etc.). La unica medida reportada por el autor es interna:

| Evaluacion | Modelo base (SmolLM3-3B) | Especialista | Diferencia |
|---|---|---|---|
| Token-F1 en 150 preguntas retenidas de mineralogia | 0,1660 | 0,7661 | +0,6002 |

Caveat declarado por el autor: el examen es in-distribution (preguntas estructuradas del mismo tipo que el conjunto de especializacion), por lo que la puntuacion evidencia mejora en la materia, no rendimiento garantizado en campo.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,9 GB en Q4_K_M; con overhead de contexto y runtime, entorno a 2,5-3 GB de memoria.
- Cabe en CPU: el autor indica que funciona offline en CPU una vez descargado.
- GPU consumer: cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.); tambien en GPUs integradas con memoria unificada suficiente.
- GPU de datacenter: no requiere A100 ni H100; el modelo es de 3B y esta pensado para ejecucion local.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-mineralogy`), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` indica compatibilidad con la infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles. En CPU, con un modelo de 3B en Q4_K_M, cabe esperar generacion interactiva pero lenta; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-mineralogy | 3,075B | No disponible | Mineralogia (adaptador fusionado) | Apache-2.0 | GGUF Q4_K_M |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B | No disponible en la informacion | Generalista | Apache-2.0 | safetensors, GGUF |
| Modelos generalistas de 3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3B | No disponible en la informacion | Generalista | Licencias propias | GGUF, safetensors |

El valor diferencial frente al base no es el tamano ni la ventana de contexto, sino la especializacion medida en la prueba interna (token-F1 0,7661 frente a 0,1660). No hay datos publicados que permitan comparar este especialista con otros modelos de dominio geologico.

## Limitaciones y advertencias

- Modelo pequeno (3B): el propio autor advierte que puede ser fluido y equivocado, especialmente en minerales de aspecto similar.
- Riesgo de alucinacion en formulas, propiedades y localidades; toda identificacion debe confirmarse con pruebas fisicas (dureza, raya, exfoliacion, acido, peso especifico) y referencia fiable.
- No es sustituto de juicio profesional, ensayo de laboratorio ni procedimientos de sitio.
- Solo ingles: no hay soporte documentado de castellano; la model card solo declara `en`.
- Longitud de contexto no documentada; no apta para tareas que requieran ventanas largas sin verificacion previa.
- La evaluacion publicada es in-distribution y no mide generalizacion fuera del dominio.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base SmolLM3-3B y sus terminos deben verificarse antes de redistribuir.
- Distribucion como demo gratuita con versiones "Pro" de pago enlazadas por el autor; el modelo publicado es la demo, no la version Pro.
- 184 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-mineralogy
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-mineralogy
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pagina del autor (kits Pro): https://drbrentallenjensen.gumroad.com
