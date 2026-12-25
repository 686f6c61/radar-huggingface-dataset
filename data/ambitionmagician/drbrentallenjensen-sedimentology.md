# ambitionmagician/drbrentallenjensen-sedimentology

## Resumen

`ambitionmagician/drbrentallenjensen-sedimentology` es un ajuste fino especializado en sedimentología publicado por el usuario de Hugging Face `ambitionmagician` y atribuido en la model card a Brent Allen Jensen (Radical Blueprinting Research). Se construye sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B`, un transformer decoder-only de 1.700 millones de parámetros con ventana de contexto de 8.192 tokens (dato propio del modelo base), y se distribuye mayoritariamente en formato GGUF con cuantización Q4_K_M (~1,1 GB), pensado para ejecutarse en local.

El modelo responde en inglés a preguntas de sedimentología: tamaño de grano y clasificación, estructuras sedimentarias, transporte y depósito, procesos fluviales y eólicos, estratificación y procedencia. El autor lo presenta explícitamente como un modelo de demostración o "starter" y anuncia una versión Pro posterior. La única métrica publicada es una evaluación de 55 preguntas reservadas con F1 por conjuntos de tokens: 0,2276 para el modelo ajustado frente a 0,1443 del base, con una mejora de +0,0833.

Su relevancia inmediata es acotada: sirve como ejemplo de ajuste fino de dominio sobre un modelo pequeño y ejecutable en hardware de consumo, y como referencia para evaluar cómo se documentan los resultados (el autor publica el recibo del examen, niveles de confianza bootstrap y filas de datos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B); diseño interno no detallado en la informacion disponible |
| Parametros totales | 1,7 mil millones (modelo base: SmolLM2-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No indicada en la model card; no disponible de forma verificada para este ajuste |
| Tipos de cuantizacion | Descrita la cuantizacion Q4_K_M (GGUF); el repositorio incluye tambien safetensors como etiqueta, lista completa de quants no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (principal) y safetensors (etiqueta declarada) |

Otros datos del repositorio: tamano del repo de 1,1 GB, 369 descargas, 0 likes, fecha de creacion 10 de diciembre de 2026 y ultima actualizacion 25 de diciembre de 2026. El recuento de parametros del repositorio figura como no verificado por Hugging Face.

## Arquitectura y entrenamiento

La model card no documenta el procedimiento de ajuste: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, la tecnica empleada (supervision completa, LoRA, DPO, RLHF, etc.) ni los hiperparametros. Se deduce de las etiquetas y de la model card que parte de SmolLM2-1.7B y que el resultado se exporto a GGUF con cuantizacion Q4_K_M.

La model card declara que el modelo esta "grounded" en textos de sedimentologia de dominio publico y de agencias gubernamentales de EE. UU.: Grabau, *Principles of Stratigraphy* (1913); Colby, USGS Bulletin 1181-A (1963); Guy, USGS TWRI Book 3 Ch. C1 (1970); Langbein & Leopold, USGS Professional Paper 422-L (1968); McKee, USGS Water-Supply Paper 2326-B; Simons, Richardson & Nordin, USGS Professional Paper 462-H (1965). No se detalla si esos textos formaron parte del dataset de ajuste o son unicamente la fuente de referencia para construir las preguntas del examen.

Como innovacion tecnica, lo destacable no es arquitectonica sino de evaluacion: el autor publica un examen reservado de 55 preguntas, con F1 por conjuntos de tokens, decodificacion greedy y un mismo evaluador para el modelo base y el ajustado, junto con un intervalo de confianza bootstrap pareado. No se describe uso de decodificacion especulativa, atencion lineal ni tecnicas similares.

## Capacidades

- Generacion de texto en ingles con registro de especialista en sedimentologia.
- Respuestas breves (unas pocas frases) sobre tamaño de grano y clasificacion, estructuras sedimentarias, transporte y deposito, procesos fluviales y eolicos, estratificacion y procedencia.
- Recuerdo mejorado de conceptos de manual respecto al modelo base (evidencia: F1 0,2276 frente a 0,1443 en el examen reservado).
- Ejecucion completamente offline en hardware de consumo mediante GGUF.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio, modo de razonamiento ni etiquetas think.
- Capacidad multilingue: solo ingles declarado; no disponible para otros idiomas.

## Casos de uso

- Apoyo al estudio de asignaturas de sedimentologia: el modelo responde en registro tecnico a preguntas tipicas de grado (por ejemplo, que indica una mala clasificacion en una arenisca), y su ejecucion offline permite consultarlo sin conexion en laboratorio o trabajo de campo.
- Primer filtro en revision bibliografica: sirve para obtener una definicion rapida o una lista de conceptos asociados (p. ej. clasificacion de grano o tipos de estratificacion cruzada) antes de acudir a la fuente primaria.
- Material docente y de formacion guiada: los textos de referencia son de dominio publico o de agencias gubernamentales de EE. UU., lo que facilita su divulgacion, aunque las respuestas deben revisarse antes de usarlas en clase por el riesgo de alucinacion.
- Evaluacion de metodologias de ajuste fino de dominio: el repositorio publica examen, evaluador y recibo de resultados, por lo que es util como caso de estudio reproducible de como medir una mejora marginal (+0,0833 de F1) sobre un modelo base pequeno.
- Prototipado de asistentes de consulta en entorno offline: para equipos que necesitan un asistente local de bajo coste sobre un corpus tecnico acotado y quieren validar la viabilidad antes de escalar a un modelo mayor.
- Generacion de borradores de glosarios y fichas tecnicas: puede redactar definiciones cortas y consistentes sobre terminos sedimentologicos que despues se revisan y se organizan manualmente.
- No es adecuado para decisiones de ingenieria, regulatorias o de seguridad, segun advierte expresamente la propia model card.

## Benchmarks y rendimiento

La unica evaluacion publicada es un examen reservado de 55 preguntas de sedimentologia con metrica F1 por conjuntos de tokens y decodificacion greedy, aplicando el mismo evaluador a ambos modelos:

| Modelo | F1 medio (55 preguntas) |
|---|---|
| Base (SmolLM2-1.7B) | 0,1443 |
| Sedimentology Specialist | 0,2276 |
| Diferencia | +0,0833 |

El autor indica que la mejora supera un umbral predefinido de +0,05, con intervalo de confianza bootstrap pareado al 95 % de [+0,0428, +0,1221], y que 36 de las 55 filas del examen mejoraron, 15 empeoraron y 4 quedaron empatadas. No se han publicado resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: el autor indica unos 1,1 GB para el archivo GGUF Q4_K_M; ese es el peso en disco y el orden de magnitud del requisito de memoria del propio modelo, sin contar la cache KV (no disponible, al no haberse detallado el contexto de ejecucion).
- Cabe en GPU de consumo: el tamaño (~1 GB en Q4_K_M) es compatible con tarjetas de 6-8 GB o incluso integradas con memoria compartida, aunque no se han publicado pruebas de latencia sobre estos dispositivos.
- GPU de datacenter: sobrada cualquier A100, H100 o L40S; el modelo no esta pensado para ese nicho.
- Opciones de despliegue: Ollama (comando publicado: `ollama run ambitionmagician/drbrentallenjensen-sedimentology`), y en general cualquier runtime compatible con GGUF (llama.cpp). No se documentan vLLM ni TGI con pesos GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles; no se han publicado medidas de tokens por segundo ni de latencia por peticion.
- Con safetensors en fp16 el modelo ocuparia del orden de 3,4 GB de memoria, aunque el repo declara 1,1 GB en total, lo que indica que los pesos pesados son los cuantizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen de sedimentologia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-sedimentology | 1,7 B | no disponible en la model card | F1 0,2276 (55 preguntas) | Apache-2.0 | Hugging Face y Ollama, ~1,1 GB GGUF |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,7 B | 8.192 tokens | F1 0,1443 (55 preguntas) | Apache-2.0 | Hugging Face |
| Modelos genericos del mismo orden (p. ej. TinyLlama-1.1B, Qwen2.5-1.5B) | 1,1-1,5 B | no disponible en la informacion de esta ficha | no disponible; no evaluados en el mismo examen | variable | Hugging Face |
| Modelos grandes de proposito general (p. ej. Llama 3.1 8B) | 8 B | no disponible en la informacion de esta ficha | no disponible; no evaluados en el mismo examen | licencia propia | Hugging Face |

La comparativa solo es significativa contra el propio modelo base: el examen de 55 preguntas solo se aplico a SmolLM2-1.7B y al ajustado. Otros modelos no han sido medidos con el mismo evaluador en la informacion disponible, de modo que no se puede afirmar que este modelo supere a alternativas de proposito general en el dominio.

## Limitaciones y advertencias

- Es un modelo de demostracion: la mejora medida es real pero pequena (+0,0833 de F1, de 0,1443 a 0,2276), con un rendimiento absoluto bajo.
- Riesgo de alucinacion: la model card advierte de que puede responder de forma fluida pero equivocada; no debe usarse para decisiones de ingenieria, regulatorias o de seguridad.
- Cobertura sesgada: la mayor parte del material de origen es un texto de 1913 mas publicaciones de sedimentologia fluvial del USGS, por lo que la terminologia y las interpretaciones son en parte historicas y el foco esta en procesos fluviales.
- Idioma: solo ingles; cualquier consulta en castellano queda fuera del alcance declarado.
- Contexto: la model card no especifica la ventana efectiva usada; aunque el base tiene 8.192 tokens, no hay confirmacion de que el ajuste explote ese tamano. No disponible.
- Licencia: Apache-2.0, permite uso comercial, pero el contenido de dominio publico y del USGS citado exige igualmente la verificacion de atribuciones en el proyecto derivado.
- El modelo no es un sustituto de literatura cientifica actual: el propio autor recomienda verificar toda afirmacion critica contra publicaciones recientes.
- La model card enlaza un "starter kit" de pago (9 USD) en Gumroad y una version Pro futura; el modelo publicado en Hugging Face es la demo gratuita, no la version completa.
- Datos de parametros del repositorio sin verificar por Hugging Face; no se debe inferir el tamaño de los pesos ni la VRAM a partir de ese recuento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sedimentology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-sedimentology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Starter kit (Gumroad, 9 USD): https://drbrentallenjensen.gumroad.com/l/lavsuq
