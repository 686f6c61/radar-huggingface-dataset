# 3DAIGC/LHM-500M-HF

## Resumen

LHM (Large Animatable Human Reconstruction Model) es un modelo de reconstruccion 3D de personas humanas a partir de una unica imagen, desarrollado por 3DAIGC. A diferencia de los modelos de lenguaje, LHM es un modelo feed-forward especializado en image-to-3D que genera avatares humanos animables en segundos, sin necesidad de optimizacion por instancia. El modelo resuelve el problema de la reconstruccion 3D humana rapida y generalizable, un cuello de botella clasico en pipelines de captura volumetrica, animacion y creacion de contenido digital.

El checkpoint publicado como LHM-500M-HF contiene 983.297.168 parametros en formato safetensors (3,9 GB de repositorio) y se distribuye bajo licencia CC-BY-4.0. El modelo se entrena sobre un dataset de video a gran escala con una perdida de reconstruccion de imagen, lo que le confiere capacidad de generalizacion a escenarios del mundo real diversos. Su relevancia actual radica en que permite obtener mallas humanas animables con una sola fotografia y en tiempo de inferencia de segundos, habilitando aplicaciones interactivas que antes requerian escaneos multivista o procesos de optimizacion de minutos u horas.

La arquitectura combina un backbone transformer con representaciones 3D (mallas y campos de movimiento) para producir geometria y esqueleto animable de forma directa. El modelo esta pensado para ingles como idioma declarado, aunque al ser un modelo de vision su dependencia linguistica es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer feed-forward para reconstruccion 3D humana (image-to-3D) |
| Parametros totales | 983.297.168 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LHM es un modelo feed-forward que toma una unica imagen RGB y produce directamente una reconstruccion 3D humana animable. La arquitectura se apoya en un transformer que procesa caracteristicas visuales y las mapea a representaciones 3D (geometria y estructura de movimiento), evitando la optimizacion por instancia tipica de los metodos de reconstruccion basados en NeRF o Gaussian splatting. El modelo se entrena sobre un dataset de video a gran escala utilizando una perdida de reconstruccion de imagen, lo que le permite aprender priors de forma y apariencia humana a partir de secuencias reales.

La innovacion principal es la capacidad de generalizar a escenarios del mundo real diversos con una sola imagen de entrada y un tiempo de inferencia del orden de segundos, gracias al diseno feed-forward. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF/DPO (no aplicables tipicamente a modelos de vision). Tampoco se detalla el uso de decodificacion especulativa ni mecanismos de attention lineal.

## Capacidades

- Reconstruccion 3D de cuerpo humano completo a partir de una unica imagen RGB.
- Generacion de avatares animables (malla con estructura de movimiento/esqueleto asociada).
- Inferencia feed-forward en segundos, sin optimizacion por instancia.
- Generalizacion a escenarios del mundo real diversos gracias al entrenamiento con video a gran escala.
- Salida orientada a pipelines de animacion y renderizado 3D.
- Modelo de vision: no soporta tool calling, function calling ni razonamiento multi-step textual.
- No dispone de modo thinking, vision multimodal de texto, audio ni capacidades linguisticas mas alla de la etiqueta declarada (en).

## Casos de uso

- Creacion de avatares para videojuegos y metaverso: a partir de una foto del usuario, LHM genera una malla animable en segundos, adecuada para pipelines de personajes en motores como Unity o Unreal.
- Animacion y motion capture asistida: el avatar reconstruido puede recibir esqueletos y animaciones existentes, reduciendo el coste de produccion de contenido animado.
- Comercio electronico y moda virtual: generacion de modelos 3D de clientes o maniquies a partir de una imagen para probadores virtuales y catalogos interactivos.
- Telepresencia y videollamadas volumetricas: reconstruccion rapida de una representacion 3D del interlocutor para comunicaciones inmersivas.
- Efectos visuales y postproduccion: creacion de dobles digitales animables a partir de material de referencia escaso (una sola imagen), agilizando el trabajo en VFX.
- Investigacion en vision por computador: base para experimentos de reconstruccion 3D humana single-image, evaluacion de generalizacion y comparacion con metodos de optimizacion por instancia.
- Aplicaciones de realidad aumentada: insercion de avatares 3D animables en entornos AR a partir de una captura simple del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 983 M de parametros en precision completa (fp32) el peso ronda los 3,9 GB, por lo que se estima un consumo de VRAM moderado (orientativo, no confirmado por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU consumer de gama media-alta (por ejemplo, RTX 3060/4070 o superiores) podria ser suficiente, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: probable por el tamano del checkpoint (3,9 GB), si bien no se detalla en la model card.
- Opciones de despliegue: descarga via `huggingface_hub.snapshot_download` y ejecucion mediante el repositorio oficial de GitHub (aigc3d/LHM); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: el autor indica inferencia "en segundos" por imagen, sin cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LHM-500M-HF (3DAIGC) | 983 M | Imagen unica | Malla humana animable | CC-BY-4.0 | Hugging Face + GitHub |
| Metodos de optimizacion por instancia (NeRF/SMPL) | no disponible | Multiples vistas o video | Malla/avatar | variable | variable |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos cuantitativos de modelos comparables de la misma categoria para establecer una comparativa numerica rigurosa.

## Limitaciones y advertencias

- Modelo especializado en reconstruccion 3D humana: no es un modelo de lenguaje ni soporta tareas de texto, codigo o razonamiento.
- Posibles artefactos de geometria en poses extremas, oclusiones severas o imagenes de baja calidad; no cuantificado en la informacion disponible.
- Dependencia de la calidad de la imagen de entrada; el rendimiento en escenarios fuera de distribucion no esta documentado con metricas.
- Idioma declarado unicamente ingles; sin soporte linguistico adicional.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio citar a los autores y conservar la atribucion.
- Riesgo de sesgos en la reconstruccion segun la composicion del dataset de entrenamiento (no detallada), lo que puede afectar a la fidelidad en determinados grupos demograficos.
- No se documentan limitaciones de contexto (no aplica) ni restricciones adicionales de produccion mas alla de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/3DAIGC/LHM-500M-HF
- Paper (arXiv): https://arxiv.org/pdf/2503.10625
- Pagina del proyecto: https://aigc3d.github.io/projects/LHM/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/3DAIGC/LHM
- Repositorio GitHub: https://github.com/aigc3d/LHM/tree/main
