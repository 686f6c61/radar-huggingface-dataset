# hanzoai/zen-guard-stream-4b

## Resumen
`hanzoai/zen-guard-stream-4b` es la distribucion Hanzo AI Edition de `zenlm/zen-guard-stream-4b`, un modelo abierto de salvaguarda y moderacion de contenido publicado bajo la iniciativa Zen LM, desarrollada conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation. El modelo aborda la clasificacion de texto en tiempo real para pipelines de moderacion, etiquetado de seguridad y filtrado de entradas y salidas en aplicaciones conversacionales o agenticas.

Se distribuye como un fine-tuning sobre el maestro canonico `zenlm/zen-guard-stream-4b`, con arquitectura basada en Qwen3 (tag `qwen3`), 4.025.102.336 parametros y un repositorio de 8,1 GB en formato safetensors. La ficha de Hugging Face lo registra con pipeline `text-classification` y orientacion especifica a ingles, con licencia Apache-2.0.

Su relevancia actual radica en que permite desplegar una capa de guardarrail autoalojada sobre infraestructura propia, sin depender de APIs externas de moderacion, con pesos abiertos y compatibilidad con el ecosistema `transformers` y `text-embeddings-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (tag `qwen3`) |
| Parametros totales | 4.025.102.336 (aproximadamente 4,03 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer derivada de la familia Qwen3, segun las etiquetas del repositorio. Cuenta con 4.025.102.336 parametros totales y se distribuye en safetensors, con un tamano de repositorio de 8,1 GB, lo que resulta coherente con pesos en precision de 16 bits. La pipeline declarada es `text-classification`, orientada a tareas de seguridad, guardarrail y moderacion.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas. El modelo es un fine-tuning del maestro `zenlm/zen-guard-stream-4b` (relacion `finetune` en los metadatos de modelo base), y esta edicion se presenta como distribucion empresarial y agentica para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

## Capacidades
- Clasificacion de texto para moderacion de contenido y deteccion de riesgos de seguridad.
- Actuacion como guardarrail en flujos de entrada y salida de sistemas conversacionales.
- Etiquetado de seguridad y filtrado en pipelines de datos y agentes.
- Integracion en flujos de `transformers` y `text-embeddings-inference` (compatibilidad de endpoints declarada).
- Capacidad declarada unicamente en ingles.
- No se documentan capacidades de generacion abierta, tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Moderacion de entrada en chatbots: aplicar el modelo como clasificador previo sobre cada turno del usuario para bloquear contenido sensible antes de que llegue al modelo generativo principal, reduciendo coste y riesgo en produccion.
- Filtrado de salida en asistentes: ejecutar el modelo sobre las respuestas generadas antes de enviarlas al usuario, de forma similar a un sistema de guardarrail en dos etapas.
- Revision de contenidos en plataformas UGC: clasificar comentarios, publicaciones o mensajes en lote dentro de un pipeline de ingesta para asignar etiquetas de seguridad.
- Guardarrail para agentes autonomos: intercalar el modelo entre el agente y las herramientas externas para inspeccionar argumentos y resultados de llamadas a funciones antes de su ejecucion.
- Enriquecimiento de datasets de entrenamiento: etiquetar conjuntos de texto con categorias de seguridad para construir datasets de ajuste o evaluacion en tareas de alineamiento.
- Despliegue soberano en infraestructura propia: al ser pesos abiertos bajo Apache-2.0, permite ejecutar la moderacion dentro de VPC o entornos on-premise sin enviar datos a APIs de terceros.
- Evaluacion de sistemas RAG: auditar fragmentos recuperados y respuestas finales para detectar contenido no deseado en bases de conocimiento empresariales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision FP16/BF16: aproximadamente 8-10 GB solo para pesos, mas memoria adicional para activaciones y batching.
- VRAM estimada con cuantizacion de 8 bits: en torno a 4-5 GB; con 4 bits, aproximadamente 2,5-3 GB, aunque el repositorio no publica recetas de cuantizacion validadas.
- GPU recomendadas para produccion: NVIDIA A100 40/80 GB, H100 o L40S para alto throughput; A10G o L4 para cargas moderadas.
- GPU de consumo: un modelo de 4.000 millones de parametros cabe razonablemente en RTX 4090 (24 GB) en BF16 o FP8, y en tarjetas de 12-16 GB con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), `text-embeddings-inference` (compatibilidad de endpoints indicada) y, en general, servidores compatibles con modelos Qwen3; no se detallan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hanzoai/zen-guard-stream-4b` | 4.025.102.336 | no disponible | text-classification | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `zenlm/zen-guard-stream-4b` (maestro canonico) | no disponible en los datos | no disponible | text-classification | Apache-2.0 | Hugging Face (`zenlm/zen-guard-stream-4b`) |
| Otros modelos de guardarrail de ~4B | no disponible | no disponible | text-classification | no disponible | no disponible |

La comparativa con alternativas de terceros no puede elaborarse con datos verificables a partir de la informacion proporcionada. La diferencia principal documentada entre esta edicion y su maestro es la orientacion a distribucion empresarial y agentica de Hanzo AI.

## Limitaciones y advertencias
- El modelo solo declara soporte para ingles; su uso en castellano u otros idiomas no esta garantizado y puede degradar la precision de clasificacion.
- No se han publicado benchmarks, matrices de confusion ni metricas de falsos positivos y falsos negativos, por lo que el rendimiento real en moderacion no es verificable con datos publicos.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ataques adversarios de evasion de guardarrailes.
- Al ser un clasificador con pipeline `text-classification`, no debe emplearse como modelo generativo; su salida debe interpretarse segun la configuracion de cabecera incluida en el repositorio, no detallada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion incipiente y escasa validacion comunitaria.
- Aunque la licencia es Apache-2.0, conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio para confirmar obligaciones de atribucion antes de un uso comercial.
- La model card incluye avisos de responsabilidad y gobernanza asociados a la organizacion; deben revisarse antes de integrar el modelo en produccion.
- No se especifica longitud de contexto, lo que impide saber si el modelo puede clasificar documentos largos o solo fragmentos cortos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen-guard-stream-4b
- Archivos del repositorio: https://huggingface.co/hanzoai/zen-guard-stream-4b/tree/main
- Modelo base canonico: https://huggingface.co/zenlm/zen-guard-stream-4b
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Sitio de Zen LM: https://zenlm.io
- Sitio de Hanzo AI: https://hanzo.ai
- API de Hanzo: https://api.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO fundador: https://www.linkedin.com/in/zeekay/
