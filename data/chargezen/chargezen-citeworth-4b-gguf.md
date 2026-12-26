# Chargezen/Chargezen-CiteWorth-4B-GGUF

## Resumen

Chargezen-CiteWorth-4B-GGUF es una version cuantizada en formato GGUF del modelo CiteWorth-4B, un ajuste fino de Qwen/Qwen3.5-4B (4.205.751.296 parametros) desarrollado por Chargezen para una tarea muy concreta: evaluar la "citabilidad" de un texto de cara a los motores de respuesta con IA (AEO, Answer Engine Optimization) y reescribirlo sin inventar cifras. El fallo tipico que aborda es que un LLM generico, al pedirle copy "mas factual y citable", rellena huecos con porcentajes, tamanos de muestra o anos plausibles pero falsos.

La propuesta tecnica combina un prompt inyectado con hechos computados de forma determinista (`[COMPUTED_CITABILITY_FACTS]`, con la lista exacta de digitos permitidos presentes en la entrada) y un adaptador LoRA de rango 24 entrenado sobre 480 ejemplos disjuntos por documento y CIK de CiteWorthBench-2027. Segun la model card, el modelo alcanza un 95,00 % de precision compuesta en un conjunto de test retenido de 60 items, frente al 73,33 % del Qwen3.5-4B base, con cero digitos fabricados como condicion estricta de acierto.

El repo incluye dos cuantizaciones listas para Ollama y llama.cpp: Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB). Es relevante para equipos de contenido y SEO tecnico que quieran prefiltrar articulos y detectar afirmaciones vagas o sobreafirmaciones antes de publicar, de forma completamente local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B) con adaptador LoRA de rango 24 integrado en los pesos convertidos a GGUF |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se especializa mediante un adaptador LoRA de rango 24 entrenado durante 110 iteraciones sobre Apple M5 Pro con backend Metal, con perdida enmascarada en el prompt. El entrenamiento utilizo 480 ejemplos disjuntos por documento y por CIK del dataset Chargezen/CiteWorthBench-2027; la perdida de validacion paso de 1,103862 a 0,128895, con un pico de memoria de 17,13 GB.

El mecanismo clave es el hook `[COMPUTED_CITABILITY_FACTS]`: antes de la generacion se inyectan 8 caracteristicas computadas de forma determinista, incluida la lista exacta de digitos que aparecen en la entrada del usuario. Asi el modelo puede exigir una metrica verificable sin introducir cifras nuevas. La model card describe tambien un paso previo a la conversion a GGUF en el que se deshacen desplazamientos de RMSNorm de MLX (81 tensores) y se sanean ejes de `conv1d` (24 tensores), verificados con `llama-simple`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Evaluacion de citabilidad de un texto y clasificacion en categorias como `vague_claim_missing_unit_or_date` y `overclaimed_or_unsupported_generalization`.
- Generacion de salida en JSON con un esquema valido (100,00 % de JSON valido en el test retenido).
- Emision de un veredicto de citacion (`ai_citation_verdict`) y de un campo `citability_class`.
- Insercion del marcador `[ADD_VERIFIED_METRIC]` en afirmaciones sin anclaje numerico, en lugar de inventar datos.
- Restriccion de no fabricacion: el criterio de acierto exige cero digitos ausentes de la entrada.
- Generacion de texto conversacional en ingles orientada a la tarea de reescritura factual.
- Capacidad de ejecucion 100 % offline con llama.cpp y Ollama.
- No se documentan tool calling, uso de agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Pre-publicacion de articulos SEO: passar el borrador junto con `[COMPUTED_CITABILITY_FACTS]` para obtener una clase de citabilidad y un veredicto, y decidir si el texto necesita metricas antes de salir.
- Reescritura de "puffery" en plantillas: transformar frases como "los equipos observan ganancias significativas" en texto con `[ADD_VERIFIED_METRIC]` para que un humano inserte la cifra real sin riesgo de invencion.
- Auditoria de paginas de producto o blog con muchas afirmaciones cuantitativas, como informes o casos de exito, usando la deteccion de afirmaciones vagas frente a sobreafirmaciones.
- Filtro previo en un pipeline de contenidos: combinado con Chargezen-FactDensity-12M-ONNX (9,07 ms por pagina), se descartan articulos que no pasan el umbral de densidad factual.
- Revision editorial asistida en local: ejecutar el modelo en la maquina del redactor con Ollama y sin enviar borradores confidenciales a servicios externos.
- Clasificacion y etiquetado de conjuntos de textos: usarlo para generar pares (clase, veredicto) sobre copys y construir un observatorio interno de calidad editorial.
- Integracion en un formulario o pagina web de autoevaluacion, mediante la demo WASM del Space Will-AI-Cite-This-Page-Fact-Scorer.

## Benchmarks y rendimiento

Resultados de la ablacion en el split de test retenido de CiteWorthBench-2027 (n = 60, decodificacion greedy con temp = 0.0). La precision compuesta exige JSON valido, `citability_class` y `ai_citation_verdict` correctos, insercion de `[ADD_VERIFIED_METRIC]` en afirmaciones sin anclaje y cero digitos ausentes de la entrada.

| Configuracion | JSON valido | Precision compuesta | Lift vs Arm A |
|---|---:|---:|---:|
| Qwen3.5-4B base, prompt crudo | 100,00 % | 73,33 % | — |
| Qwen3.5-4B base + `[COMPUTED_CITABILITY_FACTS]` | 96,67 % | 71,67 % | -1,67 % |
| CiteWorth-4B + `[COMPUTED_CITABILITY_FACTS]` | 100,00 % | 95,00 % | +21,67 % |

El intervalo de confianza al 95 % del lift es [+8,33 %, +35,00 %] por bootstrap apareado, y la prueba exacta de McNemar da p = 4,425e-03 frente al brazo A. No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,55 GiB para el archivo Q4_K_M y 4,17 GiB para el Q8_0, mas el margen de contexto y la carga del runtime.
- El entrenamiento del adaptador requirio 17,13 GB de pico de memoria en Apple M5 Pro con Metal, pero no es necesario para inferencia.
- Cabe en GPU de consumo: cualquier tarjeta con 6 GB o mas deberia poder cargar el Q4_K_M; con 8 GB se maneja el Q8_0 con comodidad.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo es pequeno y funcionaria en RTX 3060/4060/4090 y en Apple Silicon con Metal.
- Opciones de despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-CiteWorth-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), y el Space WASM mencionado en la model card para inferencia en navegador.
- Latencia y throughput estimados: no disponibles. El unico dato temporal proximo es el de FactDensity-12M-ONNX, que procesa una pagina en 9,07 ms, y pertenece a otro modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-CiteWorth-4B-GGUF | 4.205.751.296 | No disponible | Verificacion de citabilidad AEO con cero digitos fabricados | Apache-2.0 | GGUF en el Hub, Ollama y llama.cpp |
| Qwen/Qwen3.5-4B (base) | 4B aprox. | No disponible | Modelo general de instruccion | No disponible | Hub de Hugging Face |
| Chargezen-FactDensity-12M-ONNX | 12M | No disponible | Puntuacion de densidad factual, 9,07 ms por pagina | No disponible | ONNX en el Hub |

Los unicos comparables documentados en la informacion disponible son el modelo base y el pequeno clasificador ONNX del mismo autor. No se dispone de datos de otros modelos de evaluacion de citabilidad o fact-checking de tamano y licencia equivalentes.

## Limitaciones y advertencias

- El modelo funciona 100 % offline y sin busqueda web: no puede verificar si un numero ya pegado en el texto coincide con la base de datos real del usuario.
- Tampoco evalua la competencia ni posiciones actuales en ChatGPT o Perplexity; el veredicto `HIGH_CITATION_ODDS` debe leerse como una senal de preparacion estructural, no como verdad externa.
- La metrica de citabilidad depende de que se inyecte el hook `[COMPUTED_CITABILITY_FACTS]` con la lista de digitos permitidos; sin ese hook, la precision baja al 71,67 % medido en el brazo B, por debajo del modelo base.
- Soporte solo en ingles. No se ha documentado rendimiento en otros idiomas.
- La evaluacion se limita a 60 items de test, lo que implica un intervalo de confianza amplio ([+8,33 %, +35,00 %] sobre el lift) y un riesgo de sobreajuste a esa distribucion concreta.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; no existe aun validacion comunitaria independiente.
- La model card no informa de longitud de contexto, datos de sesgos ni evaluaciones de robustez, por lo que el despliegue en produccion deberia acompanarse de validacion propia sobre el corpus del equipo.
- No se documentan capacidades de tool calling ni de agentes; el uso previsto es de clasificacion y reescritura en un solo turno con salida JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-CiteWorth-4B-GGUF
- Dataset: https://huggingface.co/datasets/Chargezen/CiteWorthBench-2027
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Space demo WASM: https://huggingface.co/spaces/Chargezen/Will-AI-Cite-This-Page-Fact-Scorer
- Modelo auxiliar de densidad factual: https://huggingface.co/Chargezen/Chargezen-FactDensity-12M-ONNX
- Blog tecnico: https://chargezen.com/blog/will-ai-cite-this-page-fact-density-scorer-mlx
- Auditoria de citaciones en vivo: https://chargezen.com/bellwether
