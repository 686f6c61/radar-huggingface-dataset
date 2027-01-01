# hanzoai/zen-director

## Resumen

Zen Director es un modelo de generacion de video a partir de texto (pipeline `text-to-video`) publicado bajo el paraguas de Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. La ficha analizada, `hanzoai/zen-director`, es una edicion derivada (Hanzo AI Edition) obtenida mediante fine-tuning del checkpoint canonico `zenlm/zen-director` y orientada a la distribucion enterprise y agentica en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El problema que aborda es la generacion de video y de "world models" dentro de la suite multimodal de Zen LM: a partir de una descripcion textual en ingles, el modelo produce secuencias de video. La relevancia actual radica en su publicacion como pesos abiertos bajo licencia Apache-2.0, un formato poco frecuente en modelos de generacion de video de gran tamano, lo que facilita su inspeccion, fine-tuning y despliegue self-hosted.

El repositorio ocupa 34,2 GB en formato safetensors y se distribuye con la libreria `transformers` (etiquetas que incluyen tambien `diffusers`), lo que sugiere un checkpoint de gran tamano basado en arquitecturas de difusion o transformer para video. No obstante, la model card no detalla arquitectura interna, numero de parametros ni longitud de contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint multimodal de generacion de video; etiquetas `transformers` y `diffusers`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo: no se indica si emplea un backbone de difusion latente, un transformer de video o una arquitectura hibrida, ni el numero de parametros o de capas. La model card lo describe unicamente como un checkpoint de generacion de video y world models dentro de la suite multimodal de Zen LM, con modalidad `text-to-video` y runtime `transformers`. El repositorio ocupa 34,2 GB en safetensors, cifra coherente con un modelo de gran tamano, pero que no permite inferir el conteo de parametros sin conocer la precision de los pesos.

Respecto al entrenamiento, la ficha indica que `hanzoai/zen-director` es un fine-tuning de `zenlm/zen-director` (`base_model_relation: finetune`), pero no se detallan el volumen de tokens, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Tampoco se documenta si el fine-tuning fue unicamente de ajuste de estilo o si incluyo datos adicionales para el caso de uso enterprise.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en ingles.
- Modelado de "world models" segun la descripcion de la model card, dentro de la suite multimodal de Zen LM.
- Compatibilidad con la libreria `transformers` y etiquetado adicional con `diffusers`.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), pensada para su despliegue en Hanzo Cloud y `api.hanzo.ai`.
- Integracion prevista en `hanzo-engine` para flujos enterprise y agenticos.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion.

## Casos de uso

- Generacion de clips publicitarios a partir de guiones breves: el modelo recibe una descripcion textual en ingles y devuelve una secuencia de video, adecuado para prototipado rapido de piezas de marketing antes de producir con pipelines tradicionales.
- Creacion de material de storyboard para preproduccion audiovisual: permite convertir descripciones de escenas en video preliminar para validar encuadres y ritmo con el equipo creativo.
- Generacion de contenido para redes sociales: produccion automatizada de clips cortos a partir de prompts reutilizables, aprovechando la licencia Apache-2.0 para uso comercial sin restricciones adicionales de atribucion no estandar.
- Simulacion de entornos para entrenamiento de agentes: al tratarse de un "world model", puede emplearse para generar escenarios visuales sinteticos que alimenten pipelines de investigacion en robotica o agentes embodied.
- Integracion en plataformas internas de generacion de video: la compatibilidad con `endpoints_compatible` y su publicacion en Hanzo Cloud permiten exponer el modelo como API gestionada para equipos de producto.
- Investigacion y fine-tuning sobre pesos abiertos: al distribuirse en safetensors con licencia Apache-2.0, es posible inspeccionar, adaptar y reentrenar el modelo para dominios especificos, algo infrecuente en modelos de video de este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 34,2 GB en safetensors, lo que da una cota inferior del orden de decenas de GB de memoria si se carga en precision completa; con cuantizacion a 8 o 4 bits podria reducirse, pero no se documentan formatos cuantizados.
- GPU recomendadas: no disponible en la informacion. Por el tamano del checkpoint, son razonables GPUs de centro de datos (A100 80 GB, H100) aunque el autor no lo confirma.
- Cabe en consumer GPU: no disponible; el tamano del repositorio (34,2 GB) lo hace improbable en GPUs consumer de 24 GB sin cuantizacion agresiva no documentada.
- Opciones de despliegue: `transformers` (runtime declarado) y, segun las etiquetas, `diffusers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia estructural, el propio autor cita el checkpoint canonico `zenlm/zen-director` como modelo base del que deriva esta edicion, pero no se ofrecen datos de parametros, contexto ni rendimiento para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hanzoai/zen-director | No disponible | No disponible | Apache-2.0 | Hugging Face (repo 34,2 GB) |
| zenlm/zen-director | No disponible | No disponible | Apache-2.0 (heredada) | Hugging Face (checkpoint canonico) |
| Otros modelos text-to-video | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo de generacion visual entrenado sobre datos no descritos, es probable que herede sesgos de representacion, pero el autor no los detalla.
- Riesgo de alucinacion: no se documenta; en generacion de video, los artefactos visuales y la incoherencia temporal son riesgos habituales que no se abordan en la ficha.
- Limitaciones de idioma: el campo `language` solo declara ingles, por lo que los prompts en castellano pueden degradar la calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial con las obligaciones habituales de preservar avisos de copyright y la licencia; la model card remite a `LICENSE` y `NOTICE` del repositorio.
- Caveat de produccion: el modelo no publica arquitectura, parametros ni benchmarks, lo que dificulta estimar costes de inferencia y calidad antes de desplegar; se recomienda validacion empirica propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La edicion es un fine-tuning sobre `zenlm/zen-director`; los cambios introducidos por Hanzo AI no estan documentados, por lo que el comportamiento puede diferir del checkpoint canonico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen-director
- Modelo canonico base: https://huggingface.co/zenlm/zen-director
- Coleccion Zen Director: https://huggingface.co/collections/zenlm/zen-director-video-generation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Hanzo Cloud: https://hanzo.ai (referencia en la model card; no se proporciona URL separada)
- `api.hanzo.ai`: mencionado en la model card, sin URL completa
