# Le-Labs/BiggaMode-12B-GGUF

## Resumen

BiggaMode-12B-GGUF es la version cuantizada en formato GGUF de BiggaMode-12B, un ajuste fino del modelo Gemma 4 12B desarrollado por Le Labs. El modelo esta especializado en generar conversaciones de tono comico imitando un registro linguistico concreto: ingles afroamericano vernacular (AAVE) y jerga de Nueva York, con un estilo descarado, humoristico y con lenguaje explicito. No es un modelo de proposito general, sino una pieza de entretenimiento conversacional orientada a roleplay y humor.

Tecnicamente se trata de un transformer denso de 11.907.350.576 parametros (aproximadamente 12B), derivado de la familia Gemma 4 de Google, distribuido bajo licencia Apache 2.0 segun los metadatos del repositorio, aunque la model card enlaza a la licencia especifica de Gemma 4. El repositorio incluye unicamente pesos cuantizados en GGUF, pensados para su uso en llama.cpp, LM Studio y Ollama, con dos variantes de cuantizacion: Q4_K_M (7,4 GB) y Q8_0 (12,7 GB).

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y con advertencias explicitas del autor sobre contenido no apto para todos los publicos. Resulta util como ejemplo de ajuste fino estilistico sobre una base Gemma y como caso de estudio de los riesgos de sesgo y toxicidad en modelos conversacionales, pero no esta pensado para tareas de produccion que requieran fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma 4 12B) |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (7,4 GB), Q8_0 (12,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (la model card enlaza a la licencia de Gemma 4) |
| Formato de pesos | GGUF |
| Modelo base | Le-Labs/BiggaMode-12B (a su vez fine-tune de Gemma 4 12B) |
| Tamano del repositorio | 20,1 GB |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 12B, un transformer denso decoder-only de aproximadamente 12.000 millones de parametros. Sobre esa base, Le Labs realizo un ajuste fino orientado a estilo conversacional y humor, segun indica la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado clasico.

La innovacion tecnica destacable no esta en la arquitectura sino en la especializacion estilistica: el modelo reproduce de forma deliberada un registro linguistico concreto (AAVE y jerga del Bronx) y un tono comico con lenguaje explicito. El autor recomienda parametros de inferencia especificos: temperatura 0,8, top-p 0,95, modo thinking desactivado y sin system prompt. La distribucion en GGUF permite ejecucion local en CPU y GPU de consumo mediante llama.cpp, LM Studio y Ollama.

## Capacidades

- Generacion de texto conversacional en ingles con estilo comico y jerga AAVE/neoyorquina.
- Roleplay y entretenimiento conversacional multi-turno.
- Humor y respuestas con lenguaje explicito (18+).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documenta vision, audio ni modo thinking funcional (el autor recomienda desactivarlo).
- No fiable para datos factuales: el propio autor advierte que es solo comedia.

## Casos de uso

- Entretenimiento conversacional local: el modelo puede ejecutarse en un Mac de 16 GB con la cuantizacion Q4_K_M para generar respuestas humoristicas en un chatbot personal, gracias a su tamano contenido y formato GGUF.
- Roleplay creativo: util para guiones o interacciones de ficcion donde se busca un personaje con voz marcada y jerga concreta, aprovechando el ajuste fino estilistico.
- Estudio de sesgos y toxicidad: sirve como caso de analisis de como un fine-tune puede amplificar registros marcados y lenguaje ofensivo, util en investigacion sobre seguridad de modelos.
- Pruebas de despliegue GGUF: permite validar pipelines de inferencia con llama.cpp, LM Studio u Ollama usando un modelo de 12B en hardware de consumo.
- Generacion de contenido de humor para prototipos: para demos internas de aplicaciones de entretenimiento donde el tono explicito sea aceptable y controlado.
- Benchmark de cuantizacion: comparar la fidelidad de Q4_K_M frente a Q8_0 respecto al modelo base original en tareas de estilo y coherencia conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 10 GB libres para Q4_K_M (7,4 GB de pesos mas overhead) y aproximadamente 16 GB para Q8_0 (12,7 GB de pesos mas overhead).
- GPU recomendadas: no especificadas por el autor; por tamano, tarjetas con 16-24 GB de VRAM (RTX 4090, RTX 3090, A10G) permiten Q8_0 con comodidad; Q4_K_M cabe en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con Q4_K_M; el autor menciona explicitamente Macs de 16 GB y de 24 GB o mas.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BiggaMode-12B-GGUF | ~12B | no disponible | Apache 2.0 | GGUF | Fine-tune comico de Gemma 4 12B |
| Gemma 4 12B (base) | ~12B | no disponible | Licencia Gemma 4 | safetensors/GGUF | Modelo generalista de Google |
| Modelos de roleplay GGUF de ~12B | variable | variable | variable | GGUF | Categoria afina a personajes y estilo |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Contenido no apto para todos los publicos: lenguaje explicito y uso del termino racial en su forma vernacular en casi todas las respuestas, segun el autor.
- Alto riesgo de sesgo y toxicidad por diseno del ajuste fino; no adecuado para entornos profesionales o de cara al publico sin filtros.
- Riesgo elevado de alucinacion: el autor advierte explicitamente que no se confie en el para datos factuales.
- Solo ingles; sin soporte multilingue documentado.
- Longitud de contexto no documentada.
- Ambiguedad de licencia: los metadatos indican Apache 2.0, pero la model card enlaza a la licencia de Gemma 4, lo que conviene verificar antes de uso comercial.
- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; sin validacion comunitaria.
- No recomendado para produccion que requiera fiabilidad, moderacion o cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/BiggaMode-12B-GGUF
- Modelo base: https://huggingface.co/Le-Labs/BiggaMode-12B
- Licencia Gemma 4 referenciada: https://ai.google.dev/gemma/docs/gemma_4_license
