# ConwayResearch/Underdog-Woof-2B-1.1

## Resumen

Underdog-Woof-2B-1.1 es un modelo de generacion de texto de 2.000 millones de parametros publicado por ConwayResearch (bajo la marca Loyal AI) en Hugging Face. Se distribuye como un checkpoint cuantizado a 4 bits en formato MLX, orientado a inferencia en hardware de Apple (chips de la serie M). El modelo esta ajustado para generacion conversacional en ingles y se apoya en arquitectura tipo Llama, segun las etiquetas del repositorio.

Su relevancia practica radica en que ocupa apenas 1,4 GB de repositorio, lo que permite ejecutarlo en equipos de sobremesa y portatiles con memoria unificada moderada, algo util para prototipado local, pruebas de concepto y despliegue en el borde sin GPU dedicada. La licencia CC BY-NC 4.0 restringe el uso comercial sin acuerdo adicional, lo que condiciona su adopcion en produccion.

La model card es muy escueta: no detalla datos de entrenamiento, contexto, benchmarks ni composicion del dataset. Las especificaciones que no aparecen en la informacion disponible se marcan explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun etiqueta `llama`) |
| Parametros totales | 2B (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); no se indican otras variantes |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-NC 4.0 (uso no comercial; uso comercial requiere licencia aparte) |
| Formato de pesos | safetensors cuantizados a 4 bits para MLX |
| Libreria de inferencia | MLX |
| Pipeline | text-generation |
| Tamano del repositorio | 1,4 GB |
| Descargas / likes | 122 descargas, 1 like |
| Fechas | Creado 2026-09-12; actualizado 2026-12-18 |

## Arquitectura y entrenamiento

La etiqueta `llama` indica una arquitectura transformer decoder-only con atencion causal estandar, aunque la model card no aporta detalles sobre numero de capas, dimensiones ocultas, cabezas de atencion ni atencion agrupada. El checkpoint distribuido esta cuantizado a 4 bits en formato MLX, lo que reduce el peso a aproximadamente 1,4 GB y permite ejecucion en memoria unificada de Apple Silicon mediante la libreria MLX.

No se dispone de informacion sobre el corpus de entrenamiento (numero de tokens, composicion, idiomas de origen), ni sobre tecnicas de alineacion como RLHF, DPO o instruccion-tuning. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card solo indica que el modelo esta ajustado para generacion conversacional en ingles.

## Capacidades

- Generacion de texto en ingles con enfoque conversacional.
- Inferencia local en Apple Silicon mediante MLX, con pesos en 4 bits.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni vision, audio u otras modalidades.
- Capacidad multilingue limitada al ingles segun la etiqueta `language: en`.

## Casos de uso

- Prototipado conversacional local: util para desarrollar y probar interfaces de chat en un Mac con chip M sin depender de servicios en la nube, gracias a su tamano de 1,4 GB en 4 bits.
- Evaluacion de tecnicas de cuantizacion: sirve como banco de pruebas para comparar calidad de generacion en 4 bits frente a checkpoints sin cuantizar de la misma familia.
- Asistentes offline en el borde: despliegue en portatiles o equipos sin GPU dedicada para tareas de generacion de texto de baja latencia en entornos sin conectividad.
- Generacion de respuestas conversacionales en aplicaciones de demostracion: adecuado para demos academicas o internas donde el uso no comercial esta permitido por la licencia CC BY-NC 4.0.
- Filtrado y resumen de textos cortos en ingles: tareas de procesamiento de lenguaje natural de baja complejidad que no requieren contexto extenso.
- Base para fine-tuning experimental: al ser un modelo pequeno, es viable ajustarlo en un solo equipo con memoria unificada para tareas especificas de investigacion.
- Educacion e investigacion: material docente para ilustrar el ciclo completo de cuantizacion, carga y ejecucion de modelos con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: aproximadamente 1,4 GB para los pesos en 4 bits, mas overhead de contexto y runtime (estimacion tipica de 2-3 GB en total, no confirmada por el autor).
- GPU recomendadas: no disponibles; el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4).
- Compatibilidad con GPU consumer: si, en equipos Apple Silicon con memoria unificada; no se documenta soporte para CUDA ni para GPUs NVIDIA.
- Opciones de despliegue: MLX (libreria nativa); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa cuantitativa fiable. A continuacion se ofrece una comparativa estructural con alternativas de tamano similar en el ecosistema open source, marcando los datos no confirmados.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Underdog-Woof-2B-1.1 | 2B (segun nombre) | no disponible | CC BY-NC 4.0 | MLX 4-bit | Solo ingles, uso no comercial |
| Llama 3.2 1B / 3B | 1B / 3B | 128K (segun documentacion publica de Meta) | Llama Community License | safetensors, GGUF, MLX | Multilingue, uso comercial permitido con condiciones |
| Qwen2.5 1.5B / 3B | 1,5B / 3B | 32K (segun documentacion publica de Alibaba) | Apache 2.0 | safetensors, GGUF, MLX | Multilingue, uso comercial |
| Gemma 2 2B | 2B | 8K (segun documentacion publica de Google) | Gemma Terms of Use | safetensors, GGUF | Multilingue, uso comercial con condiciones |

Los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; deben verificarse antes de tomar decisiones.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia separada (contacto indicado por el autor: license@conway.tech).
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La model card no documenta contexto maximo, datos de entrenamiento ni evaluaciones, lo que dificulta estimar fiabilidad en produccion.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks publicados, no se puede evaluar su calidad frente a alternativas.
- Formato exclusivo MLX: no es directamente portable a entornos CUDA o CPU sin conversion previa.
- El recuento de parametros (2B) proviene del nombre del modelo y no esta verificado en la model card.
- Repositorio con muy baja adopcion (122 descargas, 1 like), lo que reduce la probabilidad de soporte comunitario o correcciones.
- Posibles sesgos derivados del corpus de entrenamiento no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Woof-2B-1.1
- Sitio del autor (Loyal AI): https://loyal.ai/
- Contacto de licencias comerciales: license@conway.tech
