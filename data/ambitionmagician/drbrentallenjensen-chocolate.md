# ambitionmagician/drbrentallenjensen-chocolate

## Resumen

`drbrentallenjensen-chocolate` es un ajuste fino (LoRA) del modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Dr. Brent Allen Jensen dentro del proyecto Radical Blueprinting Research (linea Deep Archives). Su proposito es especializar un modelo pequeno de 1.500 millones de parametros en el dominio historico de la elaboracion de chocolate y confiteria, a partir de textos de dominio publico (recetas y literatura de epoca procedente de Project Gutenberg).

El problema que aborda es la perdida de terminologia y metodos de la chocolateria tradicional en los corpus modernos: el modelo responde con vocabulario y procedimientos de epoca (atemperado, molienda, conchado, moldeado) en lugar de resumenes contemporaneos. El ajuste se realizo con LoRA sobre las capas q/v (rango 8, alfa 16), fusionado y cuantizado a GGUF Q4_K_M.

Es relevante como ejemplo de publicacion verificable y autoauditada: el autor reporta una mejora en un examen sellado de 50 preguntas (F1 de 0,133 a 0,310, y victoria en 39 de 50 comparaciones frente al base), con el 15 % final de cada libro fuente reservado antes del entrenamiento. Licencia Apache-2.0 y despliegue trivial via Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder-only (base Qwen2.5-1.5B-Instruct), ajuste LoRA (q/v, r8, alpha 16) fusionado |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,0 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-01 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54 B de parametros. Sobre el se aplico un ajuste fino LoRA restringido a las proyecciones q/v con rango 8 y alfa 16; posteriormente las adaptaciones se fusionaron en los pesos base y el resultado se convirtio a GGUF con cuantizacion Q4_K_M para inferencia en CPU y GPU de gama consumer.

Los datos de entrenamiento son exclusivamente textos de confiteria y chocolate de dominio publico (recetas y literatura de epoca, procedentes de Project Gutenberg). No se indica el numero de tokens ni la composicion exacta del dataset, ni la existencia de RLHF/DPO adicional. La validacion se realizo mediante un examen sellado de 50 preguntas: el 15 % final de cada libro fuente se reservo antes del entrenamiento para evitar contaminacion. No se han documentado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles orientada a dominio: recetas, metodos y terminologia historica de chocolate y confiteria.
- Respuesta a preguntas sobre procesos historicos (atemperado, molienda, conchado, moldeado).
- Recuperacion de vocabulario de epoca y unidades tradicionales presentes en las fuentes.
- Conversacion multi-turno (capacidad heredada del modelo base instruct).
- Capacidades generales de texto heredadas parcialmente del base Qwen2.5-1.5B-Instruct.
- No consta soporte especifico de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito mas alla del heredado del base.

## Casos de uso

- Consulta historica de oficio: un chocolatero o historiador pregunta por un procedimiento del siglo XIX y obtiene la descripcion con la jecucion y vocabulario originales.
- Generacion de fichas de receta de epoca: convertir preguntas en fichas con ingredientes, proporciones y pasos en terminologia antigua.
- Apoyo en docencia y divulgacion: complemento para explicar la evolucion de las tecnicas de confiteria en talleres o articulos.
- Curacion de archivos gastronomicos: etiquetado y normalizacion de texto historico de libros de recetarios.
- Prototipado de asistentes tematicos en Ollama: demostracion de especializacion ligera de 1,5 B con cuantizacion Q4_K_M en equipos modestos.
- Investigacion de humanidades digitales: herramienta de exploracion de corpus publicos de cocina de epoca, con advertencia de verificacion frente a fuentes primarias.
- Comparativa metodologica: referencia de ajuste LoRA con evaluacion sellada contra el modelo base, replicable para otros dominios.

## Benchmarks y rendimiento

Resultados reportados por el autor en el examen sellado de 50 preguntas (sin detalles de la metrica por categoria):

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| F1 (examen sellado, 50 preguntas) | 0,133 | 0,310 |
| Comparaciones directas ganadas | — | 39 de 50 |
| Categorias con ventaja | — | todas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en GGUF Q4_K_M (peso de los ficheros del repo: 1,0 GB); con overhead de contexto y KV cache, entorno a 1,5-2,5 GB segun longitud de contexto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) y tambien en CPU con llama.cpp/Ollama.
- GPU recomendadas: no es necesario hardware de datacenter; el modelo es de gama baja y funciona mejor en CPU/GPU consumer. A100/H100 no aportan ventaja relevante.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-chocolate`), llama.cpp, llama-cpp-python y cualquier runtime compatible con GGUF. vLLM y TGI requieren adaptacion a GGUF o conversion a safetensors.
- Latencia y throughput: no disponible (no publicados). Se espera baja latencia dado el tamano, pero sin cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-chocolate | 1,54 B | no disponible | Confiteria/chocolate historica, GGUF Q4_K_M | Apache-2.0 | Hugging Face, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54 B | no disponible | General instruct | Apache-2.0 | Hugging Face |
| drbrentallenjensen-candy | no disponible | no disponible | Confiteria historica (linea Deep Archives) | Apache-2.0 | Hugging Face, Ollama |
| drbrentallenjensen-old-recipes | no disponible | no disponible | Recetas historicas (linea Deep Archives) | Apache-2.0 | Hugging Face, Ollama |

La comparativa de rendimiento solo es posible frente al modelo base, segun la metrica sellada reportada (F1 0,310 frente a 0,133). Para el resto de modelos de la linea Deep Archives no hay datos de longitud de contexto ni benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos y dominio muy restringido: entrenado exclusivamente con textos historicos de confiteria en ingles; fuera de ese dominio su utilidad y precision pueden degradarse respecto al base.
- Riesgo de alucinacion: los metodos de epoca que reproduce pueden incluir ingredientes, medidas o practicas hoy consideradas inseguras; el propio autor advierte que no constituye consejo profesional actual.
- Limitacion de idioma: solo ingles; no hay soporte documentado de castellano ni multilingue.
- Longitud de contexto: no documentada en la informacion disponible; se asume la del base, pero no puede confirmarse.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con las obligaciones de atribucion y aviso habituales; no constan restricciones adicionales en la informacion disponible.
- Caveat de produccion: las evaluaciones son autoinformadas por el autor (50 preguntas, una sola comparativa); no sustituyen una evaluacion independiente.
- Cuantizacion: solo se distribuye Q4_K_M; posibles perdidas de calidad frente a precision completa no cuantificada.
- Procedencia de los datos: textos de dominio publico procedentes de Project Gutenberg; la calidad y normalizacion de las transcripciones puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Proyecto Deep Archives (modelo relacionado): https://huggingface.co/ambitionmagician/drbrentallenjensen-candy
- Proyecto Deep Archives (modelo relacionado): https://huggingface.co/ambitionmagician/drbrentallenjensen-old-recipes
- Proyecto Deep Archives (modelo relacionado): https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
- Project Gutenberg: https://www.gutenberg.org
- Ollama: https://ollama.com
- Paper, blog o demo adicionales: no disponible
