# ABLingss/TideSvc

## Resumen
TideSVC es un modelo de conversion de voz cantada (singing voice conversion, SVC) desarrollado por el usuario ABLingss bajo el identificador ABLingss/TideSvc. Se presenta como un framework unificado de SVC zero-shot bilingue (mandarin e ingles) a 44,1 kHz que funciona con un unico checkpoint (`TideSVC-1226.pth`) tanto para sintesis offline de ficheros como para streaming de baja latencia. La etiqueta "zero-shot" implica que puede convertir hacia voces no vistas durante el entrenamiento usando un audio de referencia.

El modelo resuelve la tarea de transformar una grabacion vocal (source) en la timbrica de otra voz (target) preservando el contenido melodico, lo que resulta relevante para produccion musical, post-produccion y experimentacion en investigacion de audio. Es especialmente interesante por combinar dos regimenes de inferencia (offline y streaming) en el mismo checkpoint, con presets de calidad y velocidad seleccionables, y por ofrecer control determinista mediante semilla y desplazamiento de tono en semitonos.

El repositorio ocupa 1,1 GB y acumula 142 descargas y 2 likes en el momento de la consulta. La licencia de los pesos es non-commercial-academic-research, lo que restringe su uso a investigacion academica no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; el framework es de SVC zero-shot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio; no aplica contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (mandarin) y en (ingles), segun language y tags de la model card |
| Licencia | other / non-commercial-academic-research (codigo bajo MIT) |
| Formato de pesos | checkpoint PyTorch `.pth` (`TideSVC-1226.pth`) |

## Arquitectura y entrenamiento
La model card no especifica la arquitectura interna (tipo de encoder de contenido, vocoder, esquema de difusion o GAN), el numero de parametros ni el volumen de datos de entrenamiento. Lo que si se documenta es que el sistema funciona como SVC zero-shot a 44,1 kHz, con un unico checkpoint que cubre tanto inferencia offline sobre ficheros como streaming en tiempo real, y con presets `quality` y `speed` aplicables a ambos modos.

El control de inferencia incluye `seed` determinista y `f0-shift-semitones` para transposicion de tono en semitonos. El flujo de instalacion requiere `assets/hqsvc` (assets de modelo) descargados junto al checkpoint. No se han publicado en la informacion disponible datos sobre composicion del dataset, numero de horas de audio de entrenamiento, tecnicas de RLHF/DPO (no aplicables a un sistema de audio de este tipo) ni innovaciones de arquitectura mas alla de la unificacion offline/streaming en un solo checkpoint.

## Capacidades
- Conversion de voz cantada (SVC) zero-shot: transforma una interpretacion vocal source en la timbrica de una voz target no vista, segun la model card.
- Inferencia offline sobre ficheros de audio y streaming de baja latencia con el mismo checkpoint.
- Presets de `quality` y `speed` seleccionables para equilibrar fidelidad y latencia.
- Soporte bilingue: mandarin (zh) e ingles (en).
- Control de tono mediante desplazamiento en semitonos (`f0-shift-semitones`).
- Salida determinista con control de semilla (`seed`).
- Salida de audio a 44,1 kHz.
- No se documenta soporte de vision, tool calling, agentes ni capacidades de texto generativo.

## Casos de uso
- Produccion musical en estudio: convertir una maqueta cantada por un vocalista en la voz de un cantante target para prevision de arreglos o demos, al operar offline a 44,1 kHz con preset `quality`.
- Demos de composicion para clientes: generar versiones de una misma melodia con distintas timbricas vocales de forma rapida mediante el modo zero-shot, sin reentrenamiento.
- Investigacion en conversion de voz: utilizar el conjunto de prompts `source` y `prompt` con semillas fijas (`seed`) para reproducir experimentos de SVC de forma determinista bajo la licencia academica no comercial.
- Transposicion expresiva: ajustar el tono del target con `f0-shift-semitones` para adaptar una interpretacion a la tesitura del cantante original o al registro de la voz destino.
- Streaming en aplicaciones interactivas: emplear el preset `speed` y el API de streaming documentado en el repositorio para prototipos de conversion vocal en tiempo real con baja latencia.
- Procesamiento de material en mandarin e ingles: convertir voces en contenido bilingue, cubriendo el escenario mas comun en investigacion de SVC (dataset en mandarin con evaluaciones en ingles o viceversa).
- Evaluacion comparativa de sistemas de audio: usar el modelo como baseline reproducible (con semilla y F0 shift fijos) frente a otros sistemas de SVC en un entorno de investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El checkpoint `TideSVC-1226.pth` y el repositorio completo ocupan 1,1 GB en disco, por lo que la huella de pesos es relativamente moderada; la VRAM en inferencia depende de la arquitectura interna, no documentada.
- GPU recomendadas: no disponibles. El flujo de instalacion documenta `requirements.txt` con ruedas CUDA 12.8 (`--extra-index-url https://download.pytorch.org/whl/cu128`), lo que indica soporte para GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la model card; por el tamano del checkpoint (1,1 GB) es plausible en GPUs de consumo modernas, pero no hay dato explicito.
- Opciones de despliegue: ejecucion local via `python infer.py` con checkpoint y assets descargados; API de streaming en Python documentado en el repositorio GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM).
- Latencia y throughput: no disponibles; se ofrece preset `speed` para streaming de baja latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / sample rate | Licencia | Disponibilidad |
|---|---|---|---|---|
| TideSVC (ABLingss) | no disponible | 44,1 kHz; offline y streaming | non-commercial-academic-research (pesos) | Hugging Face, GitHub, ModelScope, HF Space |
| Alternativas SVC comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados sobre modelos de SVC equivalentes en la informacion proporcionada, por lo que no se realiza comparativa numerica.

## Limitaciones y advertencias
- Licencia restrictiva: los pesos (`TideSVC-1226.pth`) solo se permiten para investigacion academica no comercial; el codigo es MIT. Cualquier uso comercial requiere autorizacion adicional.
- Requisito de consentimiento: el autor exige autorizacion legal y consentimiento de los performers para las voces source y target, algo critico por el riesgo de clonacion de voz no consentida.
- Idiomas limitados a mandarin e ingles; no hay datos sobre otros idiomas.
- Sin arquitectura, numero de parametros ni benchmarks publicados; la evaluacion cuantitativa no es posible con la informacion disponible.
- La calidad en voces target no vistas es zero-shot y depende del audio de prompt; no se publica evaluacion objetiva ni subjetiva (MOS).
- No se documenta el rango de F0 cubierto, la robustez frente a ruido, reverb o grabaciones multicanal.
- El repositorio es muy reciente (creado el 26 de diciembre de 2026) y de bajo uso (142 descargas, 2 likes); carece de ecosistema de validacion comunitaria.
- El paper esta marcado como "arXiv: Coming Soon"; no existe publicacion tecnica revisada disponible.

## Enlaces
- Hugging Face: https://huggingface.co/ABLingss/TideSvc
- GitHub: https://github.com/ABLingss/TideSvc
- ModelScope: https://www.modelscope.cn/models/ABLingsss/TideSvc
- Demo de audio: https://ablingss.github.io/TideSvc-Demo/
- Hugging Face Space (demo Gradio): https://huggingface.co/spaces/ABLingss/TideSvc
- Logo (dark): https://raw.githubusercontent.com/ABLingss/TideSvc/main/docs/tidesvc_logo_dark.svg
- Logo (light): https://raw.githubusercontent.com/ABLingss/TideSvc/main/docs/tidesvc_logo_light.svg
- Banner: https://raw.githubusercontent.com/ABLingss/TideSvc/main/docs/tidesvc_pixel_banner.gif
- Paper: no disponible (marcado como "Coming Soon")
