# ggufvault/ggufvault

## Resumen

GGUFVAULT es un repositorio de cuantizaciones GGUF mantenido por el usuario ggufvault en Hugging Face, no un modelo de lenguaje en si mismo. Su propuesta es publicar versiones cuantizadas (K-quants e imatrix i-quants) de modelos populares el mismo dia de su lanzamiento, empaquetadas para su uso directo en llama.cpp, Ollama y LM Studio. El repositorio agregador documenta 320 repos, 612.872 descargas y 34 likes en el momento de la consulta, con 0 descargas y 0 likes registrados en esta ficha concreta.

La relevancia de este espacio es practica: reduce la friccion de evaluar modelos open source en hardware de consumo, ofreciendo una escalera completa de cuantizaciones (desde `Q8_0` hasta `IQ2_M`) con verificacion de cabecera magica y tamano de bytes antes y despues de la subida, y con tablas de encaje en VRAM en lugar de benchmarks inventados. La model card lista lanzamientos recientes como granite-4.1-8b, AgentCPM-Explore, gemma-4-12B-it-abliterated-uncensored, LFM2.5-1.2B-Thinking, MiniCPM-OCR-1.0, Mellum2.1-12B-A2.5B-Thinking, granite-switch-4.1-8b y OLMo-2-0425-1B-Instruct, cada uno con entre 4 y 8 variantes de cuantizacion.

No hay informacion sobre arquitectura, parametros, contexto o datos de entrenamiento porque el repositorio no define un modelo propio: actua como capa de distribucion de pesos cuantizados de terceros. Cualquier evaluacion tecnica debe hacerse sobre el modelo base correspondiente, no sobre esta ficha agregadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de cuantizaciones; depende del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | K-quants: `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (y `Q3_K_M` en modelos antiguos); i-quants con imatrix: `IQ4_NL`, `IQ4_XS`, `IQ3_M`, `IQ2_M` |
| Idiomas soportados | no disponible |
| Licencia | `other`, con nombre `ggufvault-brand` y enlace a https://huggingface.co/ggufvault |
| Formato de pesos | GGUF (llama.cpp); los archivos grandes se dividen en shards |

## Arquitectura y entrenamiento

GGUFVAULT no entrena ni publica un modelo fundacional. Es un espacio de distribucion que genera cuantizaciones GGUF de modelos de terceros, por lo que no existe una arquitectura, un corpus de entrenamiento ni un proceso de RLHF/DPO propio que describir. Las arquitecturas, tamanos y contextos varian por cada repo hijo (por ejemplo, granito-4.1-8b, OLMo-2-0425-1B-Instruct o Mellum2.1-12B-A2.5B-Thinking) y deben consultarse en las fichas de los modelos originales.

El detalle tecnico diferencial esta en el pipeline de cuantizacion: se emplean K-quants estandar y i-quants construidos con matriz de importancia (imatrix, repos con sufijo `-i1-GGUF`), lo que permite bajar a `IQ2_M` e `IQ3_M` con perdida de calidad controlada. Los archivos grandes se trocean en shards y llama.cpp encadena automaticamente el resto al cargar el primero. Cada `.gguf` pasa una comprobacion de cabecera magica y de tamano en bytes antes y despues de la subida. No se declaran benchmarks propios ni metricas de perplexidad en la informacion disponible.

## Capacidades

- Distribucion de pesos cuantizados en formato GGUF listos para llama.cpp, Ollama y LM Studio.
- Escalera de cuantizaciones desde 8 bits (`Q8_0`) hasta 2 bits (`IQ2_M`), cubriendo distintos presupuestos de VRAM.
- Cuantizaciones i-quant con imatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, `IQ2_M`) para modelos donde las K-quants no bastan.
- Soporte de archivos divididos en shards para modelos que superan el limite de tamano por archivo.
- Verificacion de integridad de cada `.gguf` (cabecera magica y tamano en bytes) antes y despues de la subida.
- Fichas con tablas de encaje en VRAM y tamanos de archivo reales, sin benchmarks inventados.
- Peticiones de cuantizacion bajo demanda mediante discusiones en los repositorios.
- Capacidades de generacion, razonamiento, codigo, vision o tool calling: no disponibles a nivel de este repositorio, ya que dependen integramente del modelo base de cada repo hijo.

## Casos de uso

- Despliegue local en equipos de consumo: descargar la variante `Q4_K_M` o `IQ4_XS` de un modelo de 8B permite ejecutarlo en una GPU de 8-12 GB con llama.cpp u Ollama, sin necesidad de cuantizar uno mismo.
- Evaluacion rapida de modelos candidatos: disponer de `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` del mismo modelo facilita medir la degradacion de calidad entre niveles de cuantizacion en una comparativa controlada.
- Integracion en LM Studio y Ollama: los GGUF con shards y nomenclatura estandar se cargan directamente en estas herramientas, utiles para prototipado de asistentes locales sin infraestructura cloud.
- Servidores con VRAM limitada: las variantes `IQ2_M` e `IQ3_M` con imatrix permiten servir modelos de mayor tamano en GPUs donde una K-quant equivalente no encajaria.
- Pipelines de CI/CD de cuantizacion: el patron de verificacion de cabecera y tamano antes y despues de la subida sirve como referencia para automatizar la publicacion de artefactos GGUF con control de integridad.
- Modelos especializados listos para usar: repos como MiniCPM-OCR-1.0 (OCR) o LFM2.5-1.2B-Thinking (razonamiento ligero) llegan ya cuantizados, lo que acelera la puesta en marcha de tareas concretas en local.
- Reproducibilidad de entornos: fijar la variante exacta (`Q4_K_M`, `IQ4_XS`) y el shard concreto permite reproducir el mismo binario de pesos entre maquinas de desarrollo y produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las fichas incluyen tamanos de archivo reales y tablas de encaje en VRAM, pero no benchmarks. Cualquier evaluacion de rendimiento debe obtenerse del modelo base original o medirse localmente con llama.cpp.

## Requisitos de hardware

- La VRAM depende del modelo base y del nivel de cuantizacion; esta ficha no proporciona cifras concretas porque el repositorio agrega 320 modelos distintos.
- Como referencia general de la escalera declarada: `Q8_0` ocupa aproximadamente 8 bits por peso; `Q6_K` unos 6,5; `Q5_K_M` unos 5,5; `Q4_K_M` unos 4,8; `IQ4_XS` unos 4,25; `IQ3_M` unos 3,5; `IQ2_M` unos 2,7. El encaje real exige sumar la cache KV, cuyo tamano depende del contexto y de la arquitectura del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada. Los modelos listados van de aproximadamente 1B a 12B parametros, por lo que la mayoria de variantes `Q4_K_M` e inferiores caben en GPUs de consumo (gama RTX 30/40 con 8-16 GB), pero no hay confirmacion en la ficha.
- Opciones de despliegue: llama.cpp (referencia principal), Ollama y LM Studio. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | GGUFVAULT | Repos GGUF oficiales de cada modelo | Cuantizaciones comunitarias individuales (bartowski, TheBloke) |
|---|---|---|---|
| Tipo de espacio | Agregador de cuantizaciones de terceros | Repos oficiales del modelo base (solo algunos publican GGUF) | Repo por modelo |
| Numero de repos | 320 | Variable | Variable |
| Niveles de cuantizacion | K-quants (`Q8_0` a `Q4_K_M`) e i-quants con imatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, `IQ2_M`) | Variable, a menudo solo `Q4_K_M` o `Q8_0` | Amplia, a menudo mas variantes |
| Verificacion de integridad | Cabecera magica y bytes antes y despues de la subida | No disponible | No disponible |
| Shards para archivos grandes | Si | Si en algunos casos | Si en algunos casos |
| Licencia | `ggufvault-brand` sobre los artefactos redistribuidos | Licencia del modelo base | Licencia del modelo base |
| Soporte de peticiones | Si, via discusiones en el repo | No disponible | Variable |

## Limitaciones y advertencias

- El repositorio no es un modelo: no tiene capacidades propias, y su calidad, sesgos, riesgo de alucinacion y limitaciones de idioma dependen del modelo base cuantizado en cada repo hijo.
- La licencia `ggufvault-brand` (campo `other`) no clarifica los terminos de uso comercial ni la relacion entre la marca del agregador y las licencias de los modelos originales; conviene revisar la licencia del modelo base antes de cualquier uso en produccion.
- La cuantizacion con perdida (especialmente `IQ3_M` e `IQ2_M`) degrada la calidad respecto al modelo original; no hay datos publicados de perplexidad ni de comparativas de calidad en la ficha.
- La ausencia de benchmarks publicados impide validar el rendimiento real de las variantes; la model card lo declara de forma explicita.
- Los archivos repartidos en shards requieren descargar todos los fragmentos y mantenerlos en la misma carpeta para que llama.cpp los cargue correctamente.
- El repositorio raiz muestra 0 descargas y 0 likes, mientras que la model card declara 612.872 descargas y 34 likes a nivel agregado; las metricas del espacio agregador no reflejan el uso de cada repo hijo.
- No hay informacion sobre soporte multilingue, longitud de contexto ni tamanos de cache KV en la ficha raiz; deben consultarse en cada modelo base.
- Algunos modelos listados son variantes abliterated o uncensored (por ejemplo, gemma-4-12B-it-abliterated-uncensored), con implicaciones de seguridad y de politica de uso que hay que evaluar antes del despliegue.

## Enlaces

- Repositorio agregador en Hugging Face: https://huggingface.co/ggufvault/ggufvault
- Repo de cuantizaciones de granite-4.1-8b: https://huggingface.co/ggufvault/granite-4.1-8b-GGUF
- Repo de cuantizaciones de AgentCPM-Explore: https://huggingface.co/ggufvault/AgentCPM-Explore-GGUF
- Repo de cuantizaciones de gemma-4-12B-it-abliterated-uncensored: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF
- Repo de cuantizaciones de LFM2.5-1.2B-Thinking: https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-GGUF
- Repo de cuantizaciones de MiniCPM-OCR-1.0: https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-GGUF
- Repo de cuantizaciones de Mellum2.1-12B-A2.5B-Thinking: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Repo de cuantizaciones de granite-switch-4.1-8b: https://huggingface.co/ggufvault/granite-switch-4.1-8b-GGUF
- Repo de cuantizaciones de OLMo-2-0425-1B-Instruct: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF
- Enlace de licencia declarado: https://huggingface.co/ggufvault
- Imagen de marca del proyecto: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
