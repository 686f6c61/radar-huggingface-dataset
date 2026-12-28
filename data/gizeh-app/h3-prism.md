# gizeh-app/h3-prism

## Resumen

`gizeh-app/h3-prism` es un repositorio de espejo que contiene una copia sin modificar del fichero `PRISM_DMAD_PDMD_int8.safetensors` (20.284.678.584 bytes, aproximadamente 20,3 GB) extraído de `OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM`. No es un modelo entrenado por el autor del repositorio: es un merge de terceros de `WarmBloodAban/Minimax-h3_Singularity` y `TenStrip/10Eros-Max`, ambos construidos sobre MiniMax H3. El autor lo publica con el único propósito de garantizar que la aplicación GIZEH pueda descargar siempre la versión exacta con la que fue probada.

Se trata de un modelo de difusión orientado a vídeo/audio-reference (la etiqueta del repo es `ref2va`, referencia a vídeo/audio) en formato safetensors cuantizado a int8, pensado para cargarse en ComfyUI dentro de `models/diffusion_models`. El repositorio registra además el hash SHA-256 del fichero (`948e1d56621f5e76677d515939c716ebf85de8131e4e498013c87ec9e4edba46`) y la revisión de origen (`f35f94f7a09d48f637649f665a4d468784187468`), lo que permite verificar la integridad de la copia.

Su relevancia es acotada: no aporta innovación técnica propia ni documentación de entrenamiento, sino que actúa como artefacto de trazabilidad y reproducibilidad para un pipeline concreto. Cualquier evaluación técnica debería remitirse a las páginas originales de OliviaRossi, WarmBloodAban y TenStrip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `minimax-h3`; modelo de difusión según la ruta de despliegue en ComfyUI `models/diffusion_models`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `PRISM_DMAD_PDMD_int8.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la de los modelos fuente; no especificada en el repo) |
| Formato de pesos | safetensors (int8) |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | gizeh-app/h3-prism |
| Autor | gizeh-app |
| Libreria | minimax-h3 |
| Modelo base | OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM |
| Tamano del repo | 20,3 GB |
| Fichero principal | PRISM_DMAD_PDMD_int8.safetensors (20.284.678.584 bytes) |
| SHA-256 | 948e1d56621f5e76677d515939c716ebf85de8131e4e498013c87ec9e4edba46 |
| Revision de origen | f35f94f7a09d48f637649f665a4d468784187468 |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28 |
| Fecha de actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información disponible. El repositorio se limita a indicar que el fichero es un merge: `Minimax-h3_Singularity` (WarmBloodAban) y `10Eros-Max` (TenStrip) combinados por OliviaRossi sobre MiniMax H3. No consta el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni detalles sobre mecanismos de atención o decodificación.

La única información técnica verificable es la cuantización a int8 del checkpoint resultante, con un tamaño de 20,3 GB, y la convención de nombres del fichero (`DMAD`/`PDMD`), que sugiere algún esquema de mezcla de bloques, aunque no hay documentación que lo confirme. Tampoco hay registro de que gizeh-app haya realizado ningún ajuste adicional: la model card afirma explícitamente que es "una copia sin cambios".

## Capacidades

- El repositorio no documenta capacidades funcionales del modelo.
- La etiqueta `ref2va` sugiere una tarea de referencia a vídeo/audio, pero no hay descripción ni ejemplos en la información disponible.
- No se indica soporte de tool calling, function calling ni uso como agente.
- No se indica capacidad multilingüe ni idiomas cubiertos.
- No se documenta modo de razonamiento, visión, audio ni ninguna capacidad especial.
- No se publican ejemplos de inferencia ni prompts de referencia.
- La única capacidad afirmada es procedimental: sirve como fuente de descarga verificable por hash para la aplicación GIZEH y como fichero instalable en ComfyUI.

## Casos de uso

- Reproducibilidad de pipelines: descargar esta copia y comprobar el SHA-256 (`948e1d56...`) permite reproducir exactamente los resultados con los que GIZEH fue validado, sin depender de cambios futuros en el repositorio original.
- Integración en ComfyUI: colocar el fichero en `models/diffusion_models` y cargarlo con un nodo de difusión; el repo está pensado para ese flujo de trabajo.
- Archivado a largo plazo: un espejo independiente de 20,3 GB con revisión de origen fijada protege frente a la retirada o modificación del checkpoint original.
- Auditoría de licencias: al exponer la cadena de modelos base (WarmBloodAban y TenStrip), el repo facilita rastrear las condiciones de licencia antes de un despliegue.
- Verificación de integridad en CI: el hash publicado permite incluir una comprobación automática de checksum en un pipeline de descarga de artefactos de modelos.
- Punto de partida para evaluaciones comparativas: aunque sin documentación, sirve como referencia congelada para comparar el merge frente a los modelos base si el equipo dispone de sus propios bancos de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del artefacto: 20.284.678.584 bytes (aproximadamente 18,9 GiB) en un único fichero safetensors int8.
- VRAM estimada para inferencia: no disponible de forma explícita; un checkpoint int8 de ese tamaño requiere, como mínimo, memoria suficiente para cargar los pesos completos (del orden de 19-20 GB) más el estado de activaciones y los buffers del pipeline de difusión, por lo que una GPU de 24 GB resulta el mínimo práctico razonable y 32-48 GB ofrece margen.
- GPU recomendadas: no disponibles en la documentación; por tamaño del checkpoint encajan GPUs profesionales tipo A100 40/80 GB o H100, y GPUs de consumo de gama alta con 24 GB o más (RTX 4090, RTX 3090).
- Cabe en GPU de consumo: sí, presumiblemente en RTX 4090/3090 (24 GB) si el runtime permite carga en int8 sin descompresión a mayor precisión.
- Opciones de despliegue: ComfyUI (`models/diffusion_models`) es el único flujo documentado. No hay indicación de soporte para vLLM, TGI, llama.cpp ni Ollama, que además no son runtimes típicos para modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gizeh-app/h3-prism | Espejo sin cambios de PRISM | no disponible | no disponible | other | Repo HF, 0 descargas, 0 likes |
| OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM | Modelo base directo; incluye otras versiones, ejemplos y notas | no disponible | no disponible | other | Repo HF original (referenciado en la model card) |
| WarmBloodAban/Minimax-h3_Singularity | Uno de los dos modelos fusionados | no disponible | no disponible | no disponible | Repo HF |
| TenStrip/10Eros-Max | El otro modelo fusionado | no disponible | no disponible | no disponible | Repo HF |

No hay datos comparativos de rendimiento entre estas variantes en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que no ha creado el modelo; la responsabilidad técnica y de licencia recae en los autores originales.
- La licencia es `other` y "sigue a los modelos fuente": no se especifican términos, por lo que el uso comercial no puede asumirse sin revisar las páginas de OliviaRossi, WarmBloodAban y TenStrip.
- No existe documentación de arquitectura, entrenamiento, idiomas ni rendimiento; cualquier decisión de producción basada en este repo requiere acudir al modelo base.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible.
- La etiqueta `merge` implica que no ha habido una validación publicada del resultado de la fusión por parte del autor del espejo.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2026-12-28, por lo que no hay evidencia comunitaria de funcionamiento.
- No hay garantía de mantenimiento: el autor solo ofrece un correo de contacto (`hello@gizeh.app`) para solicitar cambios.
- El fichero pesa más de 20 GB, lo que descarta su uso en entornos con límites de almacenamiento o ancho de banda reducidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gizeh-app/h3-prism
- Modelo base directo: https://huggingface.co/OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM
- Modelo fuente 1: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Modelo fuente 2: https://huggingface.co/TenStrip/10Eros-Max
- Aplicación GIZEH: https://gizeh.app
- Contacto del autor: hello@gizeh.app
