# luxfi/zen-image-edit

## Resumen

Zen Image Edit (`luxfi/zen-image-edit`) es un modelo de difusion de edicion de imagen guiada por instrucciones en lenguaje natural, publicado en el Hub bajo la organizacion Lux Fidelity como edicion "Lux Network Edition". Deriva por fine-tune del maestro canonico `zenlm/zen-image-edit`, un modelo de la suite visual de Zen LM co-desarrollada por Hanzo AI y Zoo Labs Foundation. Su proposito es resolver tareas de edicion de imagenes existentes (image-to-image) sin reentrenamiento: el usuario aporta una imagen y una instruccion textual y el modelo devuelve la imagen modificada.

El modelo se distribuye en formato `diffusers` con pesos en `safetensors` y declara 20.430.401.088 parametros por metadatos del Hub. La etiqueta de pipeline del Hub es `diffusers:QwenImageEditPlusPipeline`, lo que indica que el checkpoint esta construido sobre la arquitectura y el pipeline de edicion de imagen de la familia Qwen Image Edit, aunque la model card no publica detalles de arquitectura interna. La licencia es Apache-2.0 y el unico idioma declarado es ingles.

Su relevancia radica en que los pesos son abiertos y la licencia permisiva permite uso comercial y despliegue soberano: la edicion Lux Network se presenta con atestacion post-cuantica y orientada a inferencia verificable on-chain en nodos L0/L1. En el momento de la ficha el repositorio no acumula descargas ni likes, por lo que la evidencia publica de calidad es escasa y el detalle tecnico depende de la model card y de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagen; el Hub asigna el pipeline `diffusers:QwenImageEditPlusPipeline` (estructura interna no detallada en la card) |
| Parametros totales | 20.430.401.088 (~20,43 mil millones) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, empaquetado para `diffusers` |
| Tamano del repositorio | 57,7 GB |
| Pipeline | `image-to-image` |
| Modelo base | `zenlm/zen-image-edit` (finetune) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Zen Image Edit es un modelo de difusion entrenado para edicion de imagen condicionada por instrucciones, expuesto con la libreria `diffusers` y la etiqueta de pipeline `QwenImageEditPlusPipeline`. La model card no especifica el numero de bloques, el tipo de encoder de texto ni la resolucion de entrenamiento; los unicos datos cuantitativos publicados son los 20.430.401.088 parametros y el tamano del repo (57,7 GB), compatible con pesos en precision alta y varios componentes del pipeline.

No se documentan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste por preferencias (RLHF o DPO). La version `luxfi/zen-image-edit` se presenta como fine-tune de `zenlm/zen-image-edit` orientado a distribucion de computo soberano en nodos L0/L1 de Lux Network, con atestacion post-cuantica y verificacion on-chain; no se detalla si ese ajuste implica cambios en los pesos del difusor, en los componentes de atestacion o unicamente en el empaquetado.

## Capacidades

- Edicion de imagen guiada por instrucciones en ingles (`image-to-image`): modificar una imagen de entrada segun un prompt textual.
- Integracion nativa con la libreria `diffusers`, lo que habilita su uso mediante pipelines estandar de Python.
- Distribucion de pesos abiertos en `safetensors`, compatible con despliegue local y en entornos controlados.
- Orientado a inferencia verificable on-chain y atestacion post-cuantica en nodos Lux Network L0/L1 (segun la model card).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento extendido.
- No se documentan capacidades multilingues mas alla del ingles declarado.

## Casos de uso

- Edicion fotografica por lotes en pipelines de e-commerce: retocar de forma consistente imagenes de producto (fondos, iluminacion, encuadre) aplicando instrucciones textuales sobre cada ficha, aprovechando la licencia Apache-2.0 para uso comercial.
- Herramienta de diseno asistido para estudios pequenos: integracion del pipeline en un backend Python con `diffusers` para que disenadores prueben variaciones de una imagen base sin licencias restrictivas.
- Preprocesado de datos para entrenamiento de modelos de vision: normalizar o variar imagenes de un dataset propio antes de etiquetarlas, con control local de los pesos al residir el checkpoint en infraestructura propia.
- Generacion de variantes de material grafico en entornos aislados: despliegue en nodos L0/L1 de Lux Network con atestacion, pensado para organizaciones que necesitan trazabilidad de la inferencia.
- Prototipado de aplicaciones de edicion en movil o escritorio mediante API local: al soportar `image-to-image` y no requerir servicios externos, encaja en aplicaciones con requisitos de privacidad.
- Investigacion academica sobre edicion guiada por texto: uso como punto de partida para comparaciones o fine-tunes adicionales, gracias a la disponibilidad abierta de los pesos y a la referencia al modelo base.
- Evaluacion de mecanismos de verificacion de inferencia: la naturaleza "Lux Network Edition" permite estudiar flujos de atestacion post-cuantica y registro on-chain de operaciones de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no publicada. Con 20,43 mil millones de parametros, los pesos en precision de 16 bits ocuparian aproximadamente 40,9 GB, por lo que un despliegue sin cuantizacion exige al menos dos aceleradores de 24 GB o una GPU profesional de 80 GB. El repo ocupa 57,7 GB e incluye componentes adicionales del pipeline.
- GPU recomendadas: no indicadas por el autor. Dado el tamano, encajan A100 80 GB, H100 80 GB o H200; con cuantizacion y segmentacion de CPU cabria en configuraciones de 2 x RTX 4090 o RTX 6000 Ada (48 GB).
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) en precision completa; no hay datos publicados sobre cuantizaciones que permitan ejecutarlo en 24 GB o en tarjetas menores.
- Opciones de despliegue: `diffusers` (libreria declarada), descarga con `hf download luxfi/zen-image-edit --local-dir ./zen-image-edit`. No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de pipeline en la informacion aportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen-image-edit` | 20,43 mil millones | No disponible | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| `zenlm/zen-image-edit` (modelo base) | No disponible en la informacion aportada | No disponible | No disponible | Apache-2.0 | Hugging Face (referenciado como base) |
| Otros modelos de edicion guiada por instrucciones (familia Qwen Image Edit) | No disponible en la informacion aportada | No disponible | No disponible | No disponible | Pipeline `QwenImageEditPlusPipeline` citado por `diffusers` |

La unica diferencia documentada respecto del modelo base es que `luxfi/zen-image-edit` se presenta como edicion Lux Network para nodos L0/L1, atestacion post-cuantica e inferencia verificable on-chain. No se dispone de datos publicados para comparar calidad, contexto ni rendimiento frente a alternatives.

## Limitaciones y advertencias

- Evidencia publica minima: el repositorio tiene 0 descargas y 0 likes en la fecha de consulta, y no publica benchmarks ni detalles de entrenamiento.
- Idiomas: solo ingles declarado; las instrucciones de edicion en castellano u otros idiomas pueden degradar el resultado.
- Riesgo de alucinacion visual: como modelo de difusion, puede introducir cambios no solicitados o interpretar erroneamente la instruccion; no hay estudios de fidelidad publicados.
- Sesgos: no se documenta composicion del dataset de entrenamiento, por lo que no puede descartarse sesgo de representacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben revisarse los ficheros `LICENSE` y `NOTICE` del repositorio por posibles condiciones adicionales de atribucion.
- Dependencia del pipeline: la card remite a `QwenImageEditPlusPipeline` como tag del Hub; la compatibilidad real con versiones concretas de `diffusers` no se detalla.
- Requisitos de hardware elevados: 57,7 GB de repositorio y ~20,43 mil millones de parametros complican el despliegue en GPU de consumo.
- Advertencia sobre inferencia "verificable on-chain": la model card no detalla el mecanismo tecnico ni los costes adicionales de la atestacion.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-image-edit
- Modelo base: https://huggingface.co/zenlm/zen-image-edit
- Ficheros del repositorio: https://huggingface.co/zenlm/zen-image-edit/tree/main
- Coleccion Zen Image Edit: https://huggingface.co/collections/zenlm/zen-image-edit-guided-editing
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
