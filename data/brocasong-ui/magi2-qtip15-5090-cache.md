# brocasong-ui/magi2-qtip15-5090-cache

## Resumen

MAGI-2 QTIP-1.5-Mix for RTX 5090 es una version reempaquetada y cuantizada del modelo de video generativo MAGI-2 de Sand AI, adaptada por el usuario `brocasong-ui` para su uso en ComfyUI sobre una GPU GeForce RTX 5090. El repositorio pesa 135,3 GB y se distribuye en formato safetensors, con los ficheros reorganizados respecto al modelo original y un `models.json` que documenta las revisiones de los ficheros fuente. La cuantizacion aplicada, segun el propio nombre del repo, emplea el metodo QTIP en precision mixta de 1,5 bits.

El origen del modelo es MAGI-2 de Sand AI, presentado como un sistema de generacion de video de gran escala. Esta publicacion no es un lanzamiento oficial de Sand AI, sino un paquete de inferencia comunitario: conserva la licencia `magi-model-community-license-v1.0` (con terminos no comerciales y politica de uso aceptable) y anade un bootstrap de worker y un ejemplo de 8 pasos como adaptaciones de despliegue.

La relevancia practica es acotada: permite ejecutar localmente un modelo de video de gran tamano en una unica RTX 5090 gracias a la cuantizacion a 1,5 bits y a la integracion con el ecosistema ComfyUI, a costa de una licencia restrictiva y de una documentacion tecnica muy reducida en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de video; el repositorio no detalla el tipo de backbone) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP, mezcla de baja precision (denominada 1.5-Mix en el nombre del repositorio); el nivel exacto de precision efectiva no esta documentado |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license-v1.0 |
| Formato de pesos | safetensors, con estructura reorganizada para ComfyUI y manifiesto `models.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de MAGI-2 en la documentacion proporcionada. El repositorio describe exclusivamente el proceso de reempaquetado y cuantizacion: el autor indica que los ficheros provienen del proyecto MAGI-2-ComfyUI, que han sido reorganizados para adaptarse a ComfyUI y que `models.json` refleja los hashes, nombres y revisiones de los ficheros originales sin modificar.

Tampoco se documentan datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones tecnicas especificas. La unica tecnica mencionada es la cuantizacion QTIP aplicada sobre el modelo original, que segun el propio autor permite cargar los pesos en una RTX 5090. El ejemplo de 8 pasos incluido es una adaptacion de despliegue, no una indicacion de pasos de entrenamiento.

## Capacidades

- Generacion de video: es la funcionalidad principal, derivada de MAGI-2 de Sand AI.
- Integracion con ComfyUI: los ficheros estan dispuestos para el cargador de modelos de ComfyUI.
- Inferencia local en una RTX 5090 con la cuantizacion proporcionada.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, multilingue ni vision/multimo modalidad adicional en la informacion disponible.
- No se documenta ningun modo de razonamiento o buffering de estado.

## Casos de uso

- Generacion de clips de video en local: cargar el pack en ComfyUI y ejecutar el flujo del ejemplo de 8 pasos para obtener videos cortos a partir de un prompt, sin depender de APIs externas.
- Prototipado de flujos de video en nodos: permite evaluar la calidad de MAGI-2 dentro de un grafo de ComfyUI antes de comprometerse con hardware mayor.
- Investigacion academica sobre cuantizacion agresiva: util para estudiar el impacto de QTIP a precision nominal de 1,5 bits sobre la calidad de un modelo de video.
- Demos y trabajos de laboratorio: al caber en una GPU consumer, facilita la reproducibilidad en entornos limitados.
- Edicion por lotes de pipelines de video en estaciones de trabajo RTX 5090: el repositorio incluye un bootstrap de worker que apunta a la ejecucion de tareas en modo trabajador.
- Evaluacion comparativa de cuantizaciones: sirve como referencia frente a versiones en bf16 del modelo original para medir degradacion.
- Uso no comercial en publicacion de resultados: la licencia permite el uso comunitario de investigacion, aunque no el comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 135,3 GB; su denominacion "for RTX 5090" sugiere un objetivo de 32 GB de VRAM, aunque no se documenta el pico de memoria ni el espacio de activaciones.
- GPU recomendada: NVIDIA GeForce RTX 5090 (32 GB). No hay datos para A100, H100 ni otras tarjetas.
- GPU consumer: si, disenado explicitamente para una RTX 5090; no se garantiza su encaje en tarjetas de menor VRAM.
- Despliegue: orientado a ComfyUI, con un bootstrap de worker incluido para ejecucion en modo trabajador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAGI-2 QTIP-1.5-Mix (este repo) | no disponible | no disponible | magi-model-community-license-v1.0 | Hugging Face |
| MAGI-2 de Sand AI (fuente original) | no disponible | no disponible | magi-model-community-license-v1.0 | modelo base del repack |
| MAGI-2-ComfyUI (adaptacion) | no disponible | no disponible | no disponible | GitHub |

No se dispone de datos suficientes en la informacion proporcionada para seleccionar otros modelos comparables de generacion de video con cuantizacion a 1,5 bits.

## Limitaciones y advertencias

- Licencia no comercial: la `magi-model-community-license-v1.0` incluye terminos no comerciales y una politica de uso aceptable; el uso en produccion comercial requiere revisar el texto de la licencia o negociar con SANDAI PTE. LIMITED.
- Repositorio de terceros: no es una publicacion oficial de Sand AI; el autor es `brocasong-ui`, con 0 descargas y 0 likes en el momento de la consulta.
- Cuantizacion agresiva: la precision mixta a 1,5 bits puede degradar la calidad visual y la fidelidad temporal; no se documenta en el README la comparativa de calidad frente al modelo original.
- Sin model card tecnica: no se documentan parametros, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para casos concretos.
- Riesgo de contenido generado inadecuado: como todo modelo generativo de video, puede producir contenido no deseado; la licencia incluye una politica de uso aceptable al respecto.
- Dependencia de ComfyUI: los ficheros estan reorganizados para ese ecosistema, por lo que su uso en otros frameworks puede requerir remapeo de nombres.
- 135,3 GB de disco requeridos para el repositorio completo, ademas del espacio de cache de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brocasong-ui/magi2-qtip15-5090-cache
- Proyecto MAGI-2-ComfyUI: https://github.com/alisson-anjos/MAGI-2-ComfyUI
- Licencia (en el repo): `LICENSE`
- Atribuciones: `NOTICE`
- Manifiesto de ficheros: `models.json`
