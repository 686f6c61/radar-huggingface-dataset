# exa-quants/Stylus-4B-oQ4e

## Resumen

Stylus-4B-oQ4e es una cuantizacion de 4 bits del modelo Stylus 4B de exalandru, publicada por exa-quants y orientada a ejecucion local en Apple Silicon mediante la libreria MLX. Stylus es un modelo especializado en reescritura de prompts: recibe una idea escrita en cualquier idioma junto con el nombre de un modelo generativo objetivo (imagen, video, audio o musica) y devuelve unicamente el prompt final en el formato que ese modelo espera, sin preambulos ni explicaciones.

El modelo base tiene 4.000 millones de parametros y esta etiquetado con la familia gemma4 en los metadatos, lo que sugiere una arquitectura transformer derivada de Gemma. Su interes practico radica en que cubre 34 modelos objetivo con reglas de formato distintas (parrafo descriptivo, listas de etiquetas, captions estructurados o JSON) y esta integrado como rewriter en las aplicaciones Quantum Image Studio y Quantum Music Composer.

Esta variante concreta aplica cuantizacion oQ4e (4.801 bits por peso), reduciendo el repositorio a 4,48 GB para que el modelo quepa y se ejecute en un portatil con Apple Silicon. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como gemma4 en metadatos); detalles internos no disponibles |
| Parametros totales | 4B (segun nombre y model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (4.801 bits por peso); formato MLX cuantizado |
| Idiomas soportados | No disponible en metadatos; la model card indica que acepta ideas en cualquier idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base exalandru/Stylus-4B. Los metadatos lo etiquetan como gemma4, lo que apunta a una arquitectura transformer de tipo decoder-only inspirada en la familia Gemma, pero no se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO).

La innovacion destacable de esta publicacion es la cuantizacion oQ4e aplicada al modelo base, que reduce el peso a 4.801 bits por parametro y un tamano de repositorio de 4,48 GB, permitiendo inferencia local en Apple Silicon. La model card indica que el modo de razonamiento (thinking) esta desactivado en la plantilla de chat, por lo que no es posible activarlo desde el cliente.

## Capacidades

- Reescritura de prompts para 34 modelos objetivo de imagen, video, cancion y musica, cada uno con su formato especifico (parrafo descriptivo, etiquetas, caption estructurado o JSON).
- Acepta la idea de entrada en cualquier idioma y genera el prompt en el formato esperado por el modelo destino.
- Salida limpia: devuelve solo el prompt, sin preambulos, explicaciones ni advertencias.
- Conversacion de un solo turno por peticion, con plantilla de chat fija (system prompt + mensaje de usuario con linea `Target:`).
- Responde preguntas sobre si mismo y sobre la Quantum Suite cuando no se proporciona linea `Target:`.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes multi-paso ni razonamiento extendido (thinking desactivado en la plantilla).
- Generacion de texto en sentido general no documentada; el uso previsto es la reescritura de prompts.

## Casos de uso

- Generacion de prompts para modelos de imagen: el usuario escribe una idea en su idioma y el modelo la convierte en un parrafo descriptivo detallado con composicion, iluminacion y paleta, listo para pegar en el modelo destino (por ejemplo, krea-2).
- Prompts para modelos de video: con la linea `Target: ltx, 5 s` el modelo produce un prompt de video adaptado a la duracion y al formato que espera el modelo de video, con un presupuesto de tokens recomendado de 1.100.
- Prompts para modelos de musica y canciones: el modelo genera prompts de hasta 1.400 tokens adaptados a los modelos de audio y musica soportados, integrable en flujos de Quantum Music Composer.
- Salidas JSON para pipelines automatizados: para los objetivos que requieren JSON, el modelo produce captions estructurados con un presupuesto de 1.800 tokens, utiles en herramientas que consumen prompts de forma programatica.
- Integracion en aplicaciones de escritorio: las apps Quantum Image Studio y Quantum Music Composer lo usan como rewriter integrado, descargandolo desde la hoja de modelos sin configuracion adicional.
- Servidor local con API compatible con OpenAI: mediante oMLX u otro servidor compatible, el modelo se expone en `http://localhost:8000/v1` y se consume desde Python con el SDK de OpenAI, adecuado para prototipos en local.
- Uso offline en portatil: al ocupar 4,48 GB y ejecutarse con MLX, permite reescribir prompts sin conexion en equipos Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 4,48 GB en disco; la memoria necesaria para inferencia depende de la longitud de contexto y del presupuesto de tokens (hasta 1.800 tokens en objetivos JSON), pero no se proporcionan cifras exactas.
- GPU recomendadas: Apple Silicon (requisito de la libreria MLX); no se documentan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para cargar 4,48 GB de pesos mas el contexto.
- Opciones de despliegue: mlx-lm (Python), oMLX o cualquier servidor con API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados: temperatura 0,2, top_p 0,95, top_k 64 (por defecto en `generation_config.json`); temperatura 0 para salida determinista; para el objetivo `anima`, penalizacion de repeticion de 1,1 sobre los ultimos 64 tokens.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base exalandru/Stylus-4B comparte tamano (4B) y licencia Apache 2.0 con esta cuantizacion, pero no se han publicado metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| exa-quants/Stylus-4B-oQ4e | 4B | No disponible | Apache 2.0 | MLX cuantizado (oQ4e) |
| exalandru/Stylus-4B (base) | 4B | No disponible | Apache 2.0 | No disponible |
| Alternativas de reescritura de prompts | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: la model card advierte que con temperatura 1 (valor por defecto habitual en clientes de chat) el modelo empieza a inventar detalles; se recomienda temperatura 0,2 o 0.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; aunque acepta ideas en cualquier idioma, los idiomas soportados no aparecen en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de la licencia del modelo base.
- Caveats para produccion: el modo thinking esta desactivado en la plantilla de chat y no puede activarse desde el cliente; los parametros de generacion (aspect ratio, duracion, seed) deben pasarse al modelo destino, ya que Stylus nunca los escribe en el prompt; el presupuesto de tokens debe ajustarse por tipo de objetivo (700 para prosa y etiquetas de imagen, 1.800 para JSON, 1.100 para video, 1.400 para musica y canciones); para el objetivo `anima` es necesario aplicar penalizacion de repeticion.
- Dependencia de plataforma: la libreria MLX limita la ejecucion a Apple Silicon; no hay soporte documentado para otras plataformas.
- El recuento de parametros de los metadatos de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Pagina del proyecto: https://exalandru.com/stylus-4b
- Logo del modelo: https://huggingface.co/exalandru/Stylus-4B/resolve/main/assets/stylus-4b-logo.png
