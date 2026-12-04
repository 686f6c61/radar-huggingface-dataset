# Imrplatinum/promo-ai-wordpress

## Resumen

Promo Ai WordPress es un paquete de software empaquetado como repositorio de Hugging Face que contiene dos plugins de WordPress ("Promo Ai Core" y "Promo Ai Campaigns") y un tema ("Promo Studio"). No es un modelo de lenguaje ni una red neuronal con pesos publicados: es una implementacion en PHP de un pipeline de produccion de campanas de marketing para creadores, que orquesta llamadas a proveedores externos de IA (Hugging Face, fal, Replicate, ElevenLabs) para generar storyboards, imagenes, video y audio promocional.

El objetivo declarado por el autor es ofrecer una alternativa "resistente a errores" y economica a una implementacion previa basada en Next.js, evitando pasos de build (`npm`, `next build`) al ejecutarse directamente sobre cualquier alojamiento WordPress que tenga ffmpeg disponible. Incluye analisis DSP real en PHP (BPM, deteccion de beats, energia, estructura musical por matriz de similitud, estado de animo, actividad vocal), una cola de trabajos persistente sobre WP-Cron y una API REST con namespace `promo-ai/v1`.

La relevancia de esta ficha es limitada desde el punto de vista de evaluacion de modelos: no hay pesos, no hay arquitectura de red, no hay tokenizador ni contexto. Se trata de un artefacto de software (plugins y tema) publicado bajo el tag `region:us`, sin licencia declarada, sin pipeline definido, sin idiomas declarados y con cero descargas y cero likes en el momento de la consulta. Cualquier evaluacion de capacidades de IA debe remitirse a los proveedores externos que el plugin invoca, no al repositorio en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de plugins PHP para WordPress, no es un modelo neuronal |
| Parametros totales | No disponible (no hay pesos publicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del proveedor LLM configurado externamente) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica: codigo PHP distribuido como repositorio ZIP (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento. El repositorio contiene codigo PHP organizado en tres componentes: `promo-ai-core/` (bootstrap con CPT, cron, admin y REST; clases para base de datos, ajustes con cifrado AES-256-CBC, adaptadores de proveedores, motor DSP en PHP con ffmpeg PCM + FFT, motor de storyboard con modo LLM y fallback heuristico, banco de conceptos, renderizado FFmpeg, cola de trabajos, gestion de assets y API REST), `promo-ai-campaigns/` (generador de campanas que consume Core) y `promo-studio/` (tema oscuro con plantilla de dashboard). La "inteligencia" del sistema es una mezcla de heuristicas deterministas en PHP (analisis de audio, division de planos por limites de proveedor, etiquetado aproximado de estructura por repeticion y energia) y llamadas a APIs externas.

Las decisiones tecnicas destacables son de ingenieria de software, no de machine learning: cola de trabajos persistente con estados `PENDING → PROCESSING → COMPLETED / FAILED` y progreso para trabajos multi-plano; claves de proveedor cifradas en reposo con la salt del sitio y nunca devueltas al navegador; variables de entorno (`HF_TOKEN`, `FAL_KEY`, `REPLICATE_API_TOKEN`, `ELEVENLABS_API_KEY`) con precedencia sobre los ajustes; fallo explicito de los trabajos cuando falta una clave, sin resultados de generacion falsos; y advertencia de que WP-Cron solo se dispara con trafico en alojamientos de bajo trafico, recomendando cron real contra `wp-cron.php` o el boton manual "Run worker now".

## Capacidades

- Analisis de audio en PHP con ffmpeg: calculo de BPM, deteccion de beats, energia, estructura de cancion por matriz de similitud (SSM), estado de animo y actividad vocal.
- Generacion de storyboard con modo LLM y fallback heuristico, con bloqueo de identidad de personaje ("identity lock") y division de planos sujeta al limite de clips del proveedor.
- Adaptadores de proveedores externos: Hugging Face, fal, Replicate y ElevenLabs.
- Generacion de campanas: cortes teaser por plataforma (extraidos del render maestro o montados a partir de imagenes sobre el audio original), tarjetas SVG de letras y citas, portada, subtitulos, hashtags, calendario de lanzamiento y paquete ZIP descargable.
- Renderizado con FFmpeg: presentaciones de diapositivas, clips y cortes.
- API REST propia bajo el namespace `promo-ai/v1`, incluyendo `POST /promo-ai/v1/character/{id}` para fijar un personaje.
- Cola de trabajos persistente sobre tablas propias de la base de datos de WordPress, con tick por WP-Cron y ejecucion manual.
- Panel de administracion con comprobacion de ffmpeg y cron, formularios de subida y tablas de analisis.
- Tema publico oscuro de estetica cinematografica con plantilla de pagina "Creator Dashboard".
- No soporta tool calling ni function calling como modelo (no es un modelo); la orquestacion de agentes es la propia cola de trabajos del plugin.

## Casos de uso

- Produccion de teasers para redes a partir de un master de audio: el plugin analiza la pista con su motor DSP en PHP, identifica secciones y estados de animo, y genera cortes por plataforma y duracion a traves de `promo-ai-campaigns`, entregando un ZIP con todos los assets.
- Estudio de campanas para creadores musicales independientes: un proyecto sube el audio, se encola un trabajo `ANALYZE`, el worker rellena la tabla con BPM, secciones y estados de animo, y a partir de ahi se genera el storyboard y las imagenes de escena con aprobacion manual.
- Generacion de material grafico complementario: tarjetas SVG de letras y citas, portada y subtitulos, utiles para publicaciones en redes sin depender de herramientas de diseno externas.
- Automatizacion de calendario de lanzamiento: el plugin produce un calendario de publicaciones junto con hashtags y captions, lo que permite planificar una campana completa desde el panel de WordPress.
- Despliegue en alojamiento WordPress economico: al no requerir Node ni paso de build, el pipeline se ejecuta en cualquier host con PHP y ffmpeg, lo que reduce costes frente a una implementacion Next.js con su propio pipeline de build.
- Integracion en flujos editoriales existentes: la API REST `promo-ai/v1` permite disparar la creacion de personajes, storyboards y campanas desde sistemas externos o scripts propios, manteniendo las claves de proveedor cifradas en el servidor.
- Prototipado de pipelines multimodales sin infraestructura propia de GPU: al delegar la generacion en Hugging Face, fal, Replicate y ElevenLabs, el coste de computo se traslada a APIs de terceros y el servidor solo ejecuta PHP y ffmpeg.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye pesos ni evaluaciones de calidad de modelo; las metricas relevantes serian de rendimiento del pipeline (tiempo de analisis DSP, latencia por trabajo de render, throughput de la cola), y no se proporcionan cifras al respecto.

## Requisitos de hardware

- VRAM: no aplica en el servidor propio; el plugin no ejecuta inferencia local. La VRAM es responsabilidad de los proveedores externos invocados (Hugging Face, fal, Replicate, ElevenLabs).
- GPU recomendadas: no disponibles para este repositorio; dependen del proveedor externo elegido para generacion de imagen, video o voz.
- GPU de consumo: irrelevante para el despliegue del plugin; el requisito real es un host WordPress con PHP y ffmpeg instalado y accesible (`ffmpeg -version`).
- Opciones de despliegue: WordPress autoalojado con los dos plugins y el tema activados; requiere ffmpeg en el host; WP-Cron sustituible por cron real contra `wp-cron.php` o por el boton manual "Run worker now".
- Latencia y throughput: no disponibles. El autor advierte que WP-Cron solo se dispara con trafico en alojamientos de bajo trafico, lo que puede retrasar la ejecucion de la cola; el worker manual mitiga este problema.

## Comparativa con modelos similares

| Criterio | Promo Ai WordPress | Implementacion Next.js de referencia (Imrplatinum/promo-ai) | Modelos de generacion de video/imagen alojados (p. ej. en Hugging Face) |
|---|---|---|---|
| Tipo de artefacto | Plugins y tema PHP para WordPress | Aplicacion Next.js | Pesos de modelo neuronal |
| Requiere paso de build | No | Si (`npm`, `next build`) | No (inferencia directa) |
| Requiere ffmpeg | Si | Si | No |
| Ejecuta inferencia propia | No, delega en APIs externas | No, delega en APIs externas | Si |
| Parametros y contexto | No aplica | No aplica | Disponibles en cada model card |
| Licencia | No disponible | No disponible | Variable segun modelo |
| Disponibilidad | Repositorio en Hugging Face, 0 descargas | Referenciado por el autor | Amplia en Hugging Face |

La comparativa con modelos de IA no es significativa porque este repositorio no compite en la categoria de modelos: es una capa de orquestacion y automatizacion sobre APIs de terceros. La comparacion pertinente es con la implementacion Next.js del mismo autor, que comparte reglas de ingenieria (sin resultados falsos, trabajos persistentes, claves cifradas) pero exige un pipeline de build que la version WordPress elimina.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, tokenizador ni arquitectura de red; no puede evaluarse con MMLU, HumanEval, GSM8K ni metricas equivalentes.
- Sin licencia declarada: no se especifican condiciones de uso comercial, redistribucion ni modificacion; debe contactarse con el autor antes de un uso en produccion.
- Sin idiomas declarados y sin pipeline definido en los metadatos de Hugging Face.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Dependencia critica de ffmpeg: sin ffmpeg en el host, el analisis y el renderizado no pueden ejecutarse; el panel lo indica explicitamente pero no hay alternativa.
- Dependencia de APIs de pago de terceros: Hugging Face, fal, Replicate y ElevenLabs requieren claves y tienen coste; los trabajos fallan de forma explicita si falta la clave correspondiente.
- WP-Cron no es fiable en alojamientos de bajo trafico; sin cron real o ejecucion manual, la cola de trabajos puede quedar estancada.
- Las etiquetas de estructura musical se calculan con heuristicas de repeticion y energia y el propio autor las marca como aproximadas; no deben tratarse como analisis musical de referencia.
- Riesgo de alucinacion y sesgos: no evaluable en este repositorio, ya que dependen del LLM y de los modelos de generacion configurados externamente.
- Seguridad: las claves se cifran con AES-256-CBC usando la salt del sitio; la robustez de ese esquema depende de la configuracion de WordPress y de la proteccion del fichero de configuracion.
- Fecha de creacion y actualizacion del repositorio (2026-12-04) posterior a la fecha habitual de consulta en muchos entornos; conviene verificar la integridad y procedencia del contenido antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Imrplatinum/promo-ai-wordpress
- Implementacion de referencia Next.js: https://huggingface.co/Imrplatinum/promo-ai
- Space de previsualizacion alojada: https://huggingface.co/spaces/Imrplatinum/creator-campaign-studio
- Modo ML Intern de Hugging Face Chat (referenciado en la model card): https://hf.co/chat?mode=ml-intern
