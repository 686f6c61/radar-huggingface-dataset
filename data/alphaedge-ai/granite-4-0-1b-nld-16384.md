# alphaedge-ai/granite-4.0-1b-nld-16384

## Resumen

`alphaedge-ai/granite-4.0-1b-nld-16384` es una version recortada (trimmed) del modelo `ibm-granite/granite-4.0-1b` de IBM, especializada en neerlandes mediante la reduccion del vocabulario del tokenizador. El proceso de trimming reduce el vocabulario original de 100.352 tokens a 16.384, lo que se traduce en una disminucion del 83,67% en el tamano del vocabulario y de un 10,54% en el numero total de parametros (de 1.631.750.144 a 1.459.783.680).

El modelo conserva la arquitectura `granitemoehybrid` del original y esta pensado para tareas de generacion de texto conversacional en neerlandes con una huella de memoria notablemente menor. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita un idioma concreto, ya que elimina los tokens del vocabulario que no se usan habitualmente en neerlandes.

La reduccion se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (heredada de ibm-granite/granite-4.0-1b) |
| Parametros totales | 1.459.783.680 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el sufijo 16384 del nombre hace referencia al tamano del vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `ibm-granite/granite-4.0-1b`, que emplea la arquitectura `granitemoehybrid` de IBM. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal de esta variante es el proceso de trimming: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario realmente utiles en neerlandes, y se eliminaron los restantes, reduciendo el vocabulario de 100.352 a 16.384 tokens. Esto reduce el numero de parametros en 10,54% y el tamano del repositorio a 2,9 GB. El autor advierte que el modelo deberia rendir de forma similar al original en neerlandes, pero puede no funcionar bien en otros idiomas porque los tokens eliminados ya no estan disponibles.

## Capacidades

- Generacion de texto conversacional en neerlandes, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del modelo base Granite 4.0, aunque limitados al vocabulario reducido.
- Soporte de conversaciones multi-turno mediante el formato de chat estandar de transformers.
- Capacidad multilingue restringida: solo neerlandes de forma fiable; otros idiomas pueden degradarse por la eliminacion de tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en neerlandes: el modelo puede gestionar conversaciones multi-turno en neerlandes con una huella de memoria reducida, adecuado para desplegar en servidores modestos o en el borde.
- Generacion de contenido editorial en neerlandes: redaccion de borradores, resumenes y reformulaciones de textos en neerlandes con un modelo de 1,46 mil millones de parametros.
- Clasificacion y etiquetado de texto neerlandes: uso como base para tareas de generacion condicionada (resumen, extraccion) en pipelines de procesamiento de documentos en neerlandes.
- Despliegue en CPU o GPU consumer: al reducir el tamano en un 10,54% respecto al original, es viable en equipos con VRAM limitada o incluso en inferencia sobre CPU para cargas por lotes.
- Prototipado rapido de asistentes conversacionales en neerlandes: gracias a la compatibilidad con transformers y a la licencia Apache 2.0, se puede integrar sin restricciones comerciales en pruebas de concepto.
- Fine-tuning especifico para neerlandes: el vocabulario reducido a 16.384 tokens simplifica la capa de embeddings y acelera el ajuste fino en tareas concretas del idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 5,8 GB para 1.459.783.680 parametros.
- VRAM estimada en fp16/bf16: aproximadamente 2,9 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,5 GB; en 4 bits: aproximadamente 0,8 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU consumer: si, en la mayoria de GPU con 4 GB o mas en fp16 y en GPU con 2 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/granite-4.0-1b-nld-16384 | 1.459.783.680 | 16.384 | neerlandes | apache-2.0 | no disponible |
| ibm-granite/granite-4.0-1b | 1.631.750.144 | 100.352 | multilingue | apache-2.0 | no disponible |
| Otros modelos de ~1B especializados en un idioma | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base: la variante trimmed reduce un 83,67% el vocabulario y un 10,54% los parametros, a cambio de perder cobertura multilingue fuera del neerlandes.

## Limitaciones y advertencias

- Solo neerlandes: el autor advierte explicitamente que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens del vocabulario.
- Riesgo de alucinacion: como todo modelo de generacion de texto de ~1,5B, puede producir contenido incorrecto; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponible.
- Limitacion de contexto: no se especifica la longitud de contexto; el sufijo 16384 se refiere al vocabulario, no al contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero se debe conservar el aviso de licencia y atribucion.
- Caveat de produccion: al ser un modelo derivado por un tercero (alphaedge-ai) y no por IBM, no cuenta con el respaldo ni las garantias del modelo original; conviene validar su rendimiento en la tarea concreta antes de desplegarlo.
- El proceso de trimming puede degradar tareas que dependan de tokens eliminados, incluso en neerlandes si el minado no cubrio cierto dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-nld-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Repositorio Granite 4.0: https://github.com/ibm-granite/granite-4.0-language-models
