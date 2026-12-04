# monomarukunn/oboro-inkling2-lamq-ja-tier2

## Resumen

Oboro Inkling-2-Mini LookAtMyQuant JA Tier 2 Final es un paquete de parches (patch overlay) para la inferencia en dispositivo de una cuantizacion del modelo Inkling-2-Mini de Thinking Machines, orientado a la app Oboro sobre el framework MLX de Apple. No se distribuye como modelo completo: el repositorio contiene unicamente 4 archivos de runtime parcheados (unos 347 MiB, 0.4 GB de repo) que se superponen en tiempo de descarga sobre los 58 archivos inmutables de la cuantizacion upstream `shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB`, fijada al commit `fbee46a43565d8efac84e89edc196add5f28b254`. El resultado son 62 archivos de runtime en total, sin solapamiento de nombres.

El objetivo declarado del autor es «rescatar» el comportamiento en japones de la cuantizacion base: el paquete incluye embeddings empaquetados, una LM head con escalas EOS ajustadas, vectores de steering pulidos en 128 pasos y 419 overrides de escala y signo por capa en FP16. La model card reporta una puntuacion bruta del 94,61% en una suite japonesa propia de 100 casos, 100% de cumplimiento JSON estricto (60/60), cero bucles de repeticion y cero filtraciones de ingles.

Es relevante ahora por dos motivos: primero, porque ejemplifica una practica emergente de distribucion por parches sobre cuantizaciones congeladas, que reduce drasticamente el peso de la descarga; segundo, porque documenta metricas de ajuste fino (KL de validacion de 0,58015 a 0,39162 en 128 pasos) sobre un modelo base del que no se publican especificaciones de arquitectura ni de entrenamiento en la informacion disponible. Conviene tratarlo como un artefacto experimental de autor individual, no como un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Inkling-2-Mini; el repo solo contiene parches de runtime) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion propietaria LookAtMyQuant, formato empaquetado `.npz` por capa; escalas por capa en FP16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.npz` empaquetado (embed_packed, head_packed, layer_XX_packed), `.safetensors` (steering), `.json` (metadatos y metricas); runtime MLX |
| Tamano del repo | 0.4 GB (parche); base upstream 3.5 GB / 3.9 GB segun nomenclatura |
| Capas del transformer | 24 (`layer_00` a `layer_23`) |
| Overrides por capa | 419 escalas y signos en FP16 |
| Pasos de pulido | 128 (cosine-polished steering vectors) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Inkling-2-Mini: no se indican numero de parametros, tipo de transformer, mecanismo de atencion ni composicion del dataset de preentrenamiento. Lo unico deducible del repositorio es que el modelo tiene 24 capas de transformer, ya que los archivos upstream van de `layer_00` a `layer_23`, y que emplea un esquema de embeddings y LM head empaquetados con metadatos separados (`embed_meta.json`, `head_meta.json`).

El «entrenamiento» documentado en este repositorio no es un entrenamiento completo, sino un ajuste por parches sobre una cuantizacion congelada. El autor aplica vectores de steering pulidos con un schedule coseno durante 128 pasos, con telemetria de KL de validacion que baja de 0,58015 (paso 0) a 0,39162 (paso 128), y sustituye 419 escalas y signos por capa. La LM head incluye escalas EOS que la model card describe como «bit-exact 60/60». No se especifica si hubo RLHF, DPO ni que volumen de datos japoneses se uso para el rescate; tampoco se documenta la innovacion tecnica del modelo base (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto en japones e ingles sobre runtime MLX en dispositivos Apple.
- Cumplimiento estricto de JSON: la model card reporta 60/60 en el subconjunto de compliance JSON de su suite de 100 casos.
- Salida estructurada sin bucles de repeticion ni filtraciones de ingles segun la evaluacion del autor (0 bucles, 0 leaks en 100 casos).
- Ajuste de estilo y comportamiento mediante vectores de steering, lo que permite modular la generacion sin reentrenar.
- Inferencia en dispositivo (on-device) dentro de la app Oboro, sin dependencia de servidores.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en japones en iOS: el paquete esta disenado para inferencia MLX en dispositivo dentro de Oboro, de modo que la app puede generar respuestas en japones sin enviar datos a la nube; el rescate de embeddings y head apunta precisamente a corregir la degradacion del japones tras la cuantizacion.
- Generacion de JSON estructurado en movil: con un 100% de compliance JSON reportado en 60 casos, encaja en flujos donde la app necesita respuestas parseables (formularios, extraccion de campos, comandos de UI) sin post-procesado fragil.
- Prototipado de ajustes de estilo sin reentrenar: los vectores de steering y los overrides por capa permiten a un desarrollador experimentar con el tono o el registro del modelo modificando solo el overlay de 347 MiB, en lugar de redistribuir los 3,5 GB de la base.
- Distribucion eficiente de variantes de modelo: util para equipos que mantienen varias versiones de una misma cuantizacion y quieren publicar solo el delta, con verificacion por commit fijado del upstream.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio reproducible de LookAtMyQuant con telemetria KL publicada, para comparar el impacto de la cuantizacion en un idioma no ingles.
- Traduccion y asistencia bilingue ja/en en local: el par de idiomas declarado permite tareas de reescritura, resumen o traduccion asistida en dispositivo, con la advertencia de que no hay benchmarks publicados de calidad de traduccion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la suite propia del autor (100 casos en japones), no comparables con benchmarks estandar:

| Metrica | Valor |
|---|---|
| Puntuacion bruta global (suite JA de 100 casos) | 94,61% |
| Cumplimiento JSON estricto | 100,0% (60/60) |
| Bucles de repeticion | 0 |
| Filtraciones de ingles | 0 |
| KL de validacion ponderado, paso 0 | 0,58015 |
| KL de validacion ponderado, paso 128 | 0,39162 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, JGLUE u otros) en la informacion disponible. Las cifras anteriores proceden de una evaluacion interna del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM/unified memory: el repo de parche ocupa 0.4 GB, pero la inferencia requiere la base completa de aproximadamente 3,5 GB (3,9 GB segun la nomenclatura del repo upstream), mas overhead de runtime. Estimar en torno a 4-5 GB de memoria unificada para cargar el modelo.
- Plataforma: MLX, es decir, Apple Silicon exclusivamente (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay soporte CUDA ni ROCm en la informacion disponible.
- GPU recomendadas: no disponible; el destino declarado son dispositivos iOS y Mac con Apple Silicon. No aplica A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en el sentido habitual (NVIDIA/AMD); si en equipos Apple Silicon con al menos 8 GB de memoria unificada, aunque el margen real depende del contexto y del runtime de Oboro.
- Opciones de despliegue: app Oboro con runtime MLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Oboro Inkling-2-Mini JA Tier 2 (este repo) | no disponible (24 capas) | no disponible | ja, en | Apache-2.0 | `.npz` empaquetado, MLX |
| Inkling-2-Mini (base, Thinking Machines) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |
| Inkling-2-Mini LookAtMyQuant 3.9GB (upstream) | no disponible (24 capas) | no disponible | no disponible | Apache-2.0 | `.npz` empaquetado, MLX |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias

- Artefacto experimental de autor individual: 0 descargas y 0 likes en el momento de la consulta, sin revision independiente de las metricas declaradas.
- El repositorio no es autonomo: sin los 58 archivos del upstream en el commit exacto `fbee46a43565d8efac84e89edc196add5f28b254`, el modelo no se puede cargar. Cualquier cambio en ese repo rompe la reproducibilidad.
- Las metricas de la model card (94,61%, 100% JSON, 0 bucles) proceden de una suite propia de 100 casos; no son comparables con benchmarks publicos y no se detalla la metodologia de evaluacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un ajuste por steering sobre una cuantizacion, el comportamiento fuera de la distribucion evaluada es incierto.
- Cobertura limitada a japones e ingles; no se declara soporte de castellano ni de otros idiomas.
- Dependencia total de Apple Silicon y MLX: no hay ruta de despliegue en servidores x86/NVIDIA documentada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la cadena de atribucion (Thinking Machines, shinmegamiboson) antes de integrarlo en produccion.
- No se documentan sesgos conocidos, limites de contexto ni comportamiento del modo thinking; no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/monomarukunn/oboro-inkling2-lamq-ja-tier2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion upstream: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Commit fijado del upstream: `fbee46a43565d8efac84e89edc196add5f28b254`
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
