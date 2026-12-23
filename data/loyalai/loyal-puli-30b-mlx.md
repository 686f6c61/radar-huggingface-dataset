# LoyalAI/Loyal-Puli-30B-MLX

## Resumen

Loyal-Puli-30B-MLX es un reempaquetado en formato MLX de los pesos de Loyal-Puli-30B, un modelo de lenguaje de 30.000 millones de parametros desarrollado por Loyal AI a partir de Muse Glimmer 1.5 30B de Meta. La unica diferencia respecto al modelo base es la organizacion de los tensores: los nombres, algunas etiquetas de forma, el diseno de ficheros y el `config.json` se han adaptado para que la aplicacion Loyal para Mac pueda leer los pesos directamente. El contenido numerico de cada tensor es identico al de Loyal-Puli-30B en el commit `4050012f91e3fb088446b4938b4fbb3553564bc0`.

El modelo emplea un formato de pesos ternario propio de Puli, lo que explica que el repositorio ocupe 7,0 GB pese a sus 30B de parametros. Esta pensado para conversacion, uso de herramientas (tool calling) y razonamiento, y se distribuye bajo la licencia No Anthropic License v1.0 (NAL), que anade restricciones sobre el modelo original, que era Apache 2.0. La relevancia practica de este repositorio concreto es limitada: es un artefacto de empaquetado para una aplicacion de escritorio, no una distribucion general de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Muse Glimmer 1.5 30B de Meta); cuantizacion ternaria propia de Puli |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (formato Puli); tag `8-bit` en metadatos |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (NAL v1.0) para las modificaciones de Loyal; pesos base bajo Apache 2.0 |
| Formato de pesos | MLX safetensors (reempaquetado para la app Loyal para Mac) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Muse Glimmer 1.5 30B de Meta, un transformer de 30.000 millones de parametros. Loyal AI ha modificado los pesos y eliminado las partes de vision del modelo original, segun indica la propia model card. La innovacion tecnica destacable es el formato ternario de Puli, que comprime los pesos a una representacion de muy baja precision y reduce el espacio de almacenamiento hasta los 7,0 GB del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion de decodificacion especulativa o atencion lineal. El repositorio MLX no incluye scripts de inferencia ni de evaluacion: la model card remite al modelo original Loyal-Puli-30B para benchmarks y scripts de Mac, CUDA y vLLM.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, otros idiomas (no se detallan).
- Razonamiento de multiples pasos, segun las etiquetas `reasoning` del repo.
- Uso de herramientas y function calling, segun la etiqueta `tool-use`.
- Conversacion multi-turno (etiqueta `conversational`).
- Capacidades de vision: eliminadas en esta version ("we changed the weights and left out the vision parts").
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional dentro de la aplicacion Loyal para Mac: el repositorio esta disenado especificamente para que la app de escritorio lea los pesos en formato MLX, por lo que su uso principal es la inferencia local en Mac con Apple Silicon.
- Automatizacion de tareas con tool calling: la etiqueta `tool-use` indica soporte para invocar funciones externas, util en flujos de agentes que consultan APIs o ejecutan acciones.
- Razonamiento asistido en entornos de escritorio: la etiqueta `reasoning` sugiere uso en tareas de analisis y resolucion de problemas de varios pasos.
- Desarrollo de prototipos locales sin conexion: al ser un modelo de 30B comprimido a 7,0 GB en formato ternario, permite ejecutar un modelo grande en un portatil Mac sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion ternaria: investigadores interesados en formatos de baja precision pueden estudiar el empaquetado de Puli comparando este repo con el original.
- Integracion en pipelines de agentes conversacionales: aunque requiere el runtime de Loyal, puede servir como backend de un asistente con memoria de conversacion y acceso a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite expresamente al modelo original Loyal-Puli-30B para consultar los benchmarks.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 7,0 GB, por lo que se necesita al menos ese espacio en memoria unificada o VRAM para cargar los pesos, mas el overhead de inferencia (no cuantificado en la documentacion).
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (M1/M2/M3/M4), no a GPUs NVIDIA.
- Compatibilidad con GPU de consumo: si, en Macs con Apple Silicon y memoria unificada suficiente (>= 8 GB, recomendable 16 GB o mas).
- Opciones de despliegue: exclusivamente la aplicacion Loyal para Mac. La model card advierte que `mlx-lm` no puede cargar estos ficheros porque no implementa el formato ternario de Puli. Para CUDA o vLLM debe usarse el repo Loyal-Puli-30B.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-Puli-30B-MLX | 30B | no disponible | MLX safetensors ternario | NAL v1.0 | Solo app Loyal para Mac |
| Loyal-Puli-30B | 30B | no disponible | Pesos Puli (Mac, CUDA, vLLM) | NAL v1.0 | Hugging Face, scripts incluidos |
| Muse Glimmer 1.5 30B (Meta) | 30B | no disponible | Original (con vision) | Apache 2.0 | Hugging Face |

El modelo base de Meta es la alternativa mas directa y con licencia mas permisiva, pero incluye las partes de vision que Loyal ha eliminado. Loyal-Puli-30B es la version funcional para inferencia general; este repo MLX solo aporta valor si se usa la app Loyal para Mac.

## Limitaciones y advertencias

- No es cargable con `mlx-lm` ni con runtimes estandar: solo la aplicacion Loyal para Mac lee este formato, lo que limita enormemente su portabilidad.
- Licencia NAL v1.0 con restricciones y terminos de atribucion adicionales respecto a Apache 2.0; revisar `LICENSE-NAL.txt` antes de cualquier uso comercial.
- Los pesos base de Meta siguen bajo Apache 2.0, pero las modificaciones de Loyal estan sujetas a NAL; la combinacion de licencias debe verificarse caso por caso.
- Capacidades de vision eliminadas respecto al modelo original.
- Sin informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinacion: no documentado, pero aplicable a cualquier modelo generativo de este tipo; no hay evaluaciones publicadas para este artefacto.
- El recuento de parametros (30B) proviene del nombre del modelo y no ha sido verificado; el tamano del repo (7,0 GB) no debe usarse para inferir el numero real de parametros.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LoyalAI/Loyal-Puli-30B-MLX
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Pagina del modelo: https://loyal.ai/puli
- Web de Loyal AI: https://loyal.ai/
- Licencia NAL: https://huggingface.co/LoyalAI/Loyal-Puli-30B/blob/main/LICENSE-NAL.txt
