# CoderBak/ai-detector-dev-11-14

## Resumen

`CoderBak/ai-detector-dev-11-14` es un checkpoint de un detector de autoría (clasificador de texto generado por IA) publicado por el usuario CoderBak dentro de la familia de repositorios `anagram-detectors`. El modelo está etiquetado como `authorship-detection` y entrenado en inglés, y su objetivo es puntuar pasajes de prosa y emitir un veredicto sobre si el texto es humano, generado por IA o mixto.

La model card describe el sistema de puntuación: se filtra la entrada (se renderiza Markdown, se eliminan bloques duplicados y no soportados, y se exige un mínimo de 50 palabras por pasaje retenido), se comprueba que el texto sea inglés y se puntúa cada pasaje de forma independiente; el veredicto del documento se obtiene agrupando las etiquetas a nivel de carácter. En la versión del 28 de noviembre, la proporción de IA pondera al 50 % los caracteres asistidos por IA, con umbrales de 10 % o menos para "Human" y 80 % o más para "AI".

El repositorio ocupa 4,7 GB y no declara licencia, pipeline ni parámetros en la información disponible. Su relevancia es acotada: es un artefacto de investigación en desarrollo (el sufijo `dev` y la ausencia de descargas y de licencia indican un estado temprano), no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador basado en encoder; la familia anagram-detectors usa backbones como `jhu-clsp/ettin-encoder-400m` y `Qwen/Qwen3.5-0.8B-Base` en sus releases del 28-11) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el filtro de entrada exige pasajes de al menos 50 palabras) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamaño del repo: 4,7 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura exacta del checkpoint `2026-11-14-400m-research`. La model card sí documenta que la familia `anagram-detectors` se apoya en backbones encoder de tipo transformer, y que los releases posteriores del 28 de noviembre usan `jhu-clsp/ettin-encoder-400m` (release por defecto) y `Qwen/Qwen3.5-0.8B-Base` como backbones. El sufijo `400m` del release del 14 de noviembre sugiere un backbone de aproximadamente 400 millones de parámetros, aunque el dato no se confirma de forma explícita.

El entrenamiento se basa en datos generados sintéticamente por una lista amplia de generadores comerciales y abiertos, enumerada en la model card: Anthropic (`claude-haiku-5.5`, `claude-opus-5.5`, `claude-sonnet-5.5`), DeepSeek (`deepseek-v4.1-flash-1017`), Google (`gemini-2.5-flash`, `gemini-3.8-flash`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-4-neon`), Meta (`llama-3.3-70b-instruct`, `muse-spark-1.3`), Moonshot AI (`kimi-k2.6`, `kimi-k3.1-pro`), NVIDIA (`nemotron-3.5-super-vl`), OpenAI (`gpt-4.1`, `gpt-5.6-sol`, `gpt-6-astra`, `gpt-6-luna`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-oss-120b`), Qwen (`qwen4-max`), StepFun (`step-5-preview`), Thinking Machines (`inkling-2-mini`), xAI (`grok-4.7`) y Z.ai (`glm-5.3-flash`). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

Una innovación operativa destacable es el pipeline de preprocesamiento y agregación: el filtro de prosa renderiza Markdown, elimina bloques duplicados y no soportados, valida longitud y repetición, exige inglés y puntúa pasajes elegibles por separado, combinando después las etiquetas por carácter para producir un veredicto a nivel de documento.

## Capacidades

- Clasificación de autoría: distingue texto humano, generado por IA y mixto a partir de la proporción de caracteres etiquetados como IA.
- Puntuación a nivel de pasaje: evalúa cada pasaje retenido de forma independiente y agrega el veredicto del documento ponderando por caracteres.
- Preprocesamiento integrado: renderizado de Markdown, eliminación de bloques duplicados o no soportados y comprobación de longitud (mínimo 50 palabras por pasaje) y repetición.
- Manejo de HTML: acepta fragmentos HTML mediante `--source-id html` y texto ya extraído por el pipeline de corpus mediante `--source-id corpus_prose`.
- Filtro de idioma: comprueba que el texto retenido esté en inglés antes de la inferencia; las entradas rechazadas devuelven un veredicto nulo.
- Salida estructurada: la ejecución con `--json` incluye la decisión del filtro y sus motivos bajo `preprocessing`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; se trata de un clasificador, no de un modelo generativo.

## Casos de uso

- Moderación de contenido en plataformas editoriales: el modelo puede puntuar artículos o comentarios enviados por usuarios y clasificarlos como humanos, IA o mixtos, usando los umbrales de 10 % y 80 % de proporción de IA definidos en la model card.
- Revisión de manuscritos en revistas y congresos: integrado en un pipeline que extraiga la prosa del documento y ejecute `inference.py article.txt --json`, permite obtener un veredicto por documento junto con la decisión del filtro y sus motivos.
- Auditoría de contenido web: al aceptar Markdown y HTML (`--source-id html`), puede aplicarse sobre páginas renderizadas para detectar secciones generadas por IA dentro de un documento más amplio, ya que puntúa pasajes elegibles de forma independiente.
- Detección de texto sintético en corpus de entrenamiento: con `--source-id corpus_prose` puede procesar texto ya extraído por un pipeline de corpus y marcar documentos sospechosos antes de incluirlos en un dataset.
- Investigación sobre detección de autoría: el desglose por pasajes y la marca `na` para caracteres excluidos permiten analizar qué regiones del documento impulsan el veredicto y estudiar el comportamiento del detector frente a distintos generadores.
- Control de calidad en flujos de redacción asistida: al ponderar al 50 % los caracteres asistidos por IA, el veredicto "Mixed" sirve para identificar documentos con edición asistida parcial en lugar de generación íntegra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 4,7 GB, lo que da una cota superior del espacio en disco necesario para los pesos, pero no se indica la huella en memoria ni el formato de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el sufijo `400m` del release sugiere un backbone de unos 400 millones de parámetros, que en principio cabría en GPU de consumo, pero no hay confirmación ni requisitos publicados.
- Opciones de despliegue: la model card solo describe la ejecución local mediante `python inference.py article.txt --json` tras instalar `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificables de este checkpoint, por lo que no es posible establecer una comparativa cuantitativa. Como referencia estructural, la propia familia `anagram-detectors` publica variantes con backbones distintos:

| Modelo | Backbone | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `CoderBak/ai-detector-dev-11-14` (este) | No disponible (release 400m) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas, 1 like |
| `anagram-detectors` release 2026-11-28-400m-ettin_research | `jhu-clsp/ettin-encoder-400m` | ~400M (según nombre del backbone) | No disponible | No disponible | Hugging Face |
| `anagram-detectors` release 2026-11-28-0.8b-qwen3.5_research | `Qwen/Qwen3.5-0.8B-Base` | ~0,8B (según nombre del backbone) | No disponible | No disponible | Hugging Face |

No se han identificado en la información proporcionada otros detectores de autoría comparables con datos públicos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia, por lo que el uso comercial y la redistribución quedan sin marco legal claro.
- Estado de desarrollo: el nombre del repositorio incluye `dev` y el release asociado lleva el sufijo `research`; se trata de un artefacto experimental sin descargas registradas.
- Solo inglés: el scorer rechaza entradas que no sean inglés y devuelve veredicto nulo, lo que lo inhabilita para textos en castellano u otros idiomas.
- Dependencia del preprocesamiento: el veredicto depende del filtro de prosa (renderizado de Markdown, eliminación de bloques, mínimo de 50 palabras por pasaje); entradas cortas o con mucho marcado pueden quedar excluidas o puntuarse de forma parcial.
- Riesgo de falsos positivos y negativos: es un detector estadístico entrenado contra una lista concreta de generadores; no hay datos publicados de precisión, recall ni calibración, y los umbrales de 10 % y 80 % son heurísticos.
- Sesgo de dominio: el entrenamiento se basa en texto sintético de una lista cerrada de modelos; el comportamiento frente a generadores no incluidos o frente a texto humano con estilo muy formal no está documentado.
- Sin garantías de robustez: no se documentan evaluaciones frente a evasión (parafraseo, edición humana posterior) ni frente a ataques adversariales.
- Caveat de producción: la ausencia de benchmarks, licencia y requisitos de hardware desaconseja su uso en sistemas en producción sin una evaluación propia previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CoderBak/ai-detector-dev-11-14
- Familia de detectores (árbol de releases): https://huggingface.co/CoderBak/anagram-detectors/tree/2026-11-28-400m-ettin_research
- Release con backbone Ettin: https://huggingface.co/CoderBak/anagram-detectors/tree/2026-11-28-400m-ettin_research
- Release con backbone Qwen3.5: https://huggingface.co/CoderBak/anagram-detectors/tree/2026-11-28-0.8b-qwen3.5_research
- Release anterior (14-11): https://huggingface.co/CoderBak/anagram-detectors/tree/2026-11-14-400m-research
- Backbone Ettin encoder 400M: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Backbone Qwen3.5 0.8B Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
