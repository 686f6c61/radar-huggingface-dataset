# ApollonLabs/Heliactis-1-4B

## Resumen

Heliactis-1-4B es un ajuste fino (fine-tune) de tipo instructivo sobre el modelo base XHToken/Spark-X2.5-4B, desarrollado por Apollon Labs. Con 4.112.079.360 parÃ¡metros totales y pesos en fp16 (safetensors), el modelo estÃ¡ orientado a generaciÃ³n de texto conversacional con soporte declarado de tool calling, y cubre dos idiomas: griego moderno (el) y inglÃ©s (en). Su nombre deriva del griego antiguo *hḗlios* ("sol") y *aktís* ("rayo"), en alusiÃ³n a "rayo de sol".

El modelo resulta relevante por su enfoque explÃ­cito en griego, un idioma con cobertura comparativamente escasa en la mayorÃ­a de familias de modelos abiertos, y por incorporar un formato de llamada a herramientas. La arquitectura no estÃ¡ integrada en `transformers`, por lo que requiere `trust_remote_code=True` y distribuciÃ³n como cÃ³digo personalizado; el autor indica que el modelo fue entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking=False`).

La informaciÃ³n pÃºblica disponible es limitada: la model card remite a la versiÃ³n GGUF para los resultados medidos y las limitaciones detalladas, y advierte de un defecto conocido del modelo base que el ajuste reduce parcialmente. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tÃ©cnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de cÃ³digo personalizado (no integrada en `transformers`); variante Spark2.5 segÃºn tag del repo |
| Parametros totales | 4.112.079.360 (~4,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en este repo (safetensors); existe repo GGUF con cuantizaciones adicionales (detalle no disponible) |
| Idiomas soportados | Griego moderno (el), inglÃ©s (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base XHToken/Spark-X2.5-4B, cuya arquitectura no estÃ¡ incluida en la librerÃ­a `transformers` y se distribuye como cÃ³digo personalizado sin modificar respecto al base. No se especifica en la informaciÃ³n disponible si se trata de un transformer denso convencional, una variante MoE o una arquitectura hÃ­brida; el tag `spark2_5` sugiere una familia propia del autor del base, pero no se detalla su diseÃ±o interno.

Tampoco se publican en la model card el nÃºmero de tokens de entrenamiento, la composiciÃ³n del dataset de ajuste ni si se emplearon tÃ©cnicas de RLHF o DPO. SÃ­ se indica que el entrenamiento y la evaluaciÃ³n se realizaron con el modo de razonamiento desactivado (`enable_thinking=False` en la plantilla de chat), y que existe un conjunto de 502 tokens de bytes huÃ©rfanos que el autor recomienda bloquear en generaciÃ³n mediante `ban-ids.json` (lista de bad-words o logit-bias). La model card menciona un "defecto del modelo base" que el ajuste reduce, pero remite al repo GGUF para los detalles medidos.

## Capacidades

- GeneraciÃ³n de texto conversacional multi-turno en griego moderno e inglÃ©s.
- Tool calling / function calling, segÃºn el tag `tool-calling` y el pipeline declarado.
- ConversaciÃ³n con plantilla de chat propia, con modo de razonamiento desactivable (entrenado y evaluado con Ã©l desactivado).
- Capacidad de razonamiento explÃ­cito limitada: no se documentan resultados de razonamiento, matemÃ¡ticas ni cÃ³digo.
- No se declaran capacidades de visiÃ³n, audio ni multimodalidad.
- No se documentan capacidades de agente multi-paso mÃ¡s allÃ¡ del tool calling bÃ¡sico.

## Casos de uso

- Asistente conversacional en griego: el modelo estÃ¡ ajustado especÃ­ficamente para este idioma y puede gestionar diÃ¡logos multi-turno; es adecuado para interfaces de chat donde el griego sea la lengua principal, siempre que las respuestas no requieran datos factuales verificados.
- IntegraciÃ³n de herramientas en flujos griegos: gracias al soporte de tool calling, puede invocar funciones (consultas a API, cÃ¡lculo, recuperaciÃ³n de datos) y delegar en el sistema externo la informaciÃ³n factual, mitigando su tendencia a inventar hechos.
- GeneraciÃ³n de texto asistida en inglÃ©s: redacciÃ³n, reformulaciÃ³n y resÃºmenes en inglÃ©s dentro de aplicaciones que ya operan con modelos de ~4 B y buscan una alternativa ligera con licencia Apache 2.0.
- Prototipado rÃ¡pido en local: con ~4,1 B parÃ¡metros en fp16 (unos 8,2 GB de pesos), es viable en GPUs de consumo de gama alta y en CPU con cuantizaciÃ³n GGUF, lo que facilita pruebas sin infraestructura dedicada.
- Enrutamiento y clasificaciÃ³n de intenciones con salida estructurada: el tool calling permite usar el modelo como capa de interpretaciÃ³n de peticiones de usuario hacia un backend, con el backend como fuente de verdad.
- InvestigaciÃ³n sobre cobertura del griego: sirve como punto de comparaciÃ³n para estudiar el rendimiento de modelos pequeÃ±os en griego moderno y el efecto del ajuste fino sobre un base multilingÃ¼e.
- EducaciÃ³n y contenido en griego: generaciÃ³n de borradores y material didÃ¡ctico que despuÃ©s se revisan por un humano, dado el riesgo de alucinaciÃ³n documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio GGUF (ApollonLabs/Heliactis-1-4B-GGUF) para los resultados medidos y las limitaciones cuantificadas.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 8,2 GB solo para pesos, mÃ¡s overhead de activaciones y cachÃ© KV; con contexto largo, prever 10-12 GB o mÃ¡s.
- Cuantizaciones GGUF: el repo hermano ofrece versiones cuantizadas que reducen el requisito de memoria; el detalle de niveles no estÃ¡ disponible en la informaciÃ³n proporcionada.
- GPU de consumo: cabe en tarjetas con 12-16 GB o mÃ¡s (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) en fp16 con margen limitado; en cuantizaciÃ³n Q4 puede ajustarse en GPUs de 8 GB.
- GPU de centro de datos: A100, H100 y L40S sin problema; Ãºtil para servir varias instancias o contextos amplios.
- Despliegue: `transformers` con `trust_remote_code=True` es la vÃ­a documentada; llama.cpp/Ollama a travÃ©s de los GGUF del repo hermano. No se confirma soporte de vLLM o TGI, ya que la arquitectura es de cÃ³digo personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Heliactis-1-4B | ~4,1 B | no disponible | el, en | Apache 2.0 | Fine-tune de Spark-X2.5-4B, tool calling, arquitectura custom |
| XHToken/Spark-X2.5-4B (base) | ~4,1 B (por confirmar) | no disponible | no disponible | no disponible | Modelo base del que deriva Heliactis |
| Modelos abiertos de ~4 B con soporte de griego | variable | variable | multilingÃ¼e | variable | No se dispone de comparaciÃ³n medida en la informaciÃ³n proporcionada |

No se dispone de datos de rendimiento comparativos publicados para establecer una comparaciÃ³n cuantitativa con alternativas de la misma categorÃ­a.

## Limitaciones y advertencias

- AlucinaciÃ³n factual documentada por el propio autor (mediciÃ³n del 9 de diciembre de 2026): sin herramientas, el modelo inventa hechos con frecuencia, especialmente en griego. No debe usarse para preguntas y respuestas factuales sin verificaciÃ³n externa.
- Defecto conocido del modelo base que el ajuste solo reduce parcialmente; los detalles estÃ¡n en la model card del repo GGUF.
- 502 tokens de bytes huÃ©rfanos que pueden aparecer en la salida; el autor recomienda bloquearlos con `ban-ids.json` (bad-words o logit-bias) en generaciÃ³n.
- Cobertura idiomÃ¡tica limitada a griego e inglÃ©s; el rendimiento en otros idiomas no estÃ¡ documentado.
- Longitud de contexto no publicada; no se puede planificar su uso en tareas de contexto largo sin mediciÃ³n previa.
- Arquitectura de cÃ³digo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar cÃ³digo del autor y complica la integraciÃ³n con stacks de serving estÃ¡ndar (vLLM, TGI) y con auditorÃ­as de seguridad.
- Entrenado y evaluado con el modo de razonamiento desactivado; el comportamiento con razonamiento activado no estÃ¡ validado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y las obligaciones de atribuciÃ³n de la obra derivada.
- Ecosistema muy pequeÃ±o (100 descargas, 0 likes en el momento de la consulta): poca validaciÃ³n comunitaria y riesgo de falta de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApollonLabs/Heliactis-1-4B
- Repositorio GGUF (model card completa y resultados medidos): https://huggingface.co/ApollonLabs/Heliactis-1-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Fichero de tokens a bloquear: `ban-ids.json` en el repo GGUF (https://huggingface.co/ApollonLabs/Heliactis-1-4B-GGUF)
