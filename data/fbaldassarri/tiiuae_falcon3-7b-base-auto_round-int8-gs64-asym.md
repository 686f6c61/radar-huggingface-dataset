# fbaldassarri/tiiuae_Falcon3-7B-Base-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada del modelo Falcon3-7B-Base, publicada por el usuario fbaldassarri bajo el identificador `fbaldassarri/tiiuae_Falcon3-7B-Base-auto_round-int8-gs64-asym`. Se trata de una cuantización de solo pesos (weight-only quantization, WoQ) a 8 bits en formato INT8, con tamaño de grupo 64 y esquema asimétrico, generada con la herramienta Intel AutoRound v0.16.1 (algoritmo SignRound). El modelo original, Falcon3-7B-Base, es un modelo de lenguaje causal de tipo transformer desarrollado por el Technology Innovation Institute (TII) de Abu Dabi, orientado a generación de texto y tareas de completado.

El artefacto está pensado específicamente para inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost de la serie Core Ultra) mediante OpenVINO. No incorpora ninguna modificación sobre los pesos más allá de la cuantización, por lo que hereda las capacidades y limitaciones del modelo base, incluyendo su naturaleza de modelo base (no instruido, sin ajuste por preferencias).

La relevancia de esta publicación es fundamentalmente práctica: permite ejecutar un modelo de 7B parámetros en INT8 sobre plataformas Intel con menor huella de memoria que el modelo en bfloat16, manteniendo la arquitectura y el tokenizador originales. Es un artefacto derivado, sin benchmarks propios publicados y con licencia heredada del modelo base (Falcon Terms and Conditions).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: llama) |
| Parámetros totales | 2.597.882.880 (según safetensors del artefacto cuantizado); el modelo base se denomina comercialmente 7B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | INT8, weight-only quantization (WoQ), group size 64, asimétrica, método SignRound (AutoRound) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (Falcon Terms and Conditions: https://falconllm.tii.ae/falcon-terms-and-conditions.html) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal autorregresivo con `model_type: llama`, es decir, emplea la familia de bloques transformer con atención causal estándar y normalización tipo RMSNorm, tal como se refleja en la configuración del artefacto. El modelo base Falcon3-7B-Base fue entrenado por TII; sin embargo, la información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Al ser un modelo base, no se espera un ajuste por preferencias orientado a instrucciones.

La innovación técnica de este artefacto no reside en la arquitectura sino en el proceso de cuantización. Se aplicó Intel AutoRound v0.16.1 con 128 muestras de calibración, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch de 4, sobre CPU y cargando el modelo en bfloat16. El proceso registró 28 bloques con telemetría de pérdida de reconstrucción por bloque; la mejora media frente al redondeo simple (round-to-nearest) fue de 1,51×, con un peor bloque (índice 27) que alcanzó una mejora de 1,40×. La duración total del proceso fue de 21.560,2 segundos (unas 359,3 minutos). El resultado es un checkpoint INT8 con grupo de 64 y esquema asimétrico, guardado en formato `auto_round`.

## Capacidades

- Generación de texto y completado de secuencias: al ser un modelo base, su uso natural es la continuación de texto a partir de un prompt en crudo.
- Razonamiento y conocimiento general: hereda las capacidades del modelo base Falcon3-7B-Base, aunque no se detallan evaluaciones específicas en la información disponible.
- Generación de código y matemáticas: capacidad presumible por el modelo base, pero sin métricas publicadas en este artefacto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada; al ser un modelo base, no incorpora plantillas de instrucciones ni formato de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo base no está ajustado para seguir instrucciones ni para planificación multi-paso.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del artefacto.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio. La única capacidad diferencial es la ejecución optimizada en hardware Intel (CPU, iGPU Arc, NPU) vía intel-extension-for-pytorch y OpenVINO.

## Casos de uso

- Completado de texto en aplicaciones de escritura asistida: el modelo puede continuar fragmentos de texto en inglés a partir de un prompt en crudo, adecuado para autocompletado en editores o generación de borradores, gracias a su naturaleza de modelo base.
- Prototipado en equipos con CPU Intel sin GPU dedicada: al estar cuantizado a INT8 y calibrado para CPU, permite ejecutar un modelo de 7B en estaciones de trabajo convencionales con menor consumo de memoria que la versión en bfloat16.
- Inferencia en portátiles con iGPU Arc: la integración con intel-extension-for-pytorch permite aprovechar la GPU integrada de procesadores Core Ultra para generación de texto local, útil en entornos sin aceleradores NVIDIA.
- Despliegue en NPU de la serie Core Ultra (AI Boost): mediante OpenVINO, el modelo puede ejecutarse en la unidad de procesamiento neuronal del equipo, reduciendo la carga sobre CPU y GPU en aplicaciones de generación de texto en segundo plano.
- Generación de texto por lotes en pipelines de procesamiento documental: el modelo puede producir resúmenes o continuaciones sobre grandes volúmenes de texto en inglés, siempre que se valide la calidad frente al modelo original, dado que no hay benchmarks publicados de esta cuantización.
- Investigación sobre cuantización WoQ: el artefacto incluye la receta de replicación completa (versiones de auto-round, transformers y torch, parámetros de calibración y telemetría por bloque), lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de AutoRound INT8 en modelos de 7B.
- Base para ajuste fino posterior: al conservar la arquitectura y el tokenizador del modelo original, puede servir como punto de partida para experimentos de fine-tuning o de evaluación comparativa de degradación por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye telemetría interna del proceso de cuantización (pérdida de reconstrucción por bloque y factor de mejora de SignSGD frente a round-to-nearest), que no constituye una evaluación de calidad downstream (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 10,2 GB; en INT8 con group size 64 y esquema asimétrico, la huella de pesos es sustancialmente menor que la del modelo en bfloat16, aunque no se proporciona una cifra exacta de memoria en ejecución.
- GPU recomendadas: el artefacto está calibrado para CPU Intel, iGPU Intel Arc (vía intel-extension-for-pytorch) y NPU Intel AI Boost de la serie Core Ultra (vía OpenVINO). No se documenta soporte específico para GPU NVIDIA o AMD en la información proporcionada.
- ¿Cabe en GPU de consumo? No se especifica; el enfoque declarado es hardware Intel, no GPU de consumo NVIDIA.
- Opciones de despliegue: transformers (carga con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"`), intel-extension-for-pytorch para CPU e iGPU Arc, OpenVINO para NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible, aunque el tag `text-generation-inference` aparece en los metadatos.
- Latencia y throughput: no disponibles. El único dato temporal es la duración de la cuantización (21.560,2 s), no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Falcon3-7B-Base INT8 AutoRound) | 2.597.882.880 según safetensors del checkpoint cuantizado | No disponible | INT8 WoQ, gs64, asimétrica | other (Falcon Terms) | Hugging Face, 0 descargas |
| tiiuae/Falcon3-7B-Base (original) | 7B (denominación comercial) | No disponible | bfloat16 | other (Falcon Terms) | Hugging Face, modelo oficial de TII |
| Otras cuantizaciones INT8 de Falcon3-7B-Base | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de otras cuantizaciones comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones de forma fiable ni incorpora plantillas de chat; debe usarse con prompts en crudo.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sin benchmarks publicados: no hay evidencia en la información disponible sobre la degradación de calidad introducida por la cuantización INT8 frente al modelo original; conviene evaluarlo en la tarea concreta antes de usarlo en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; al no haber ajuste por preferencias, no se mitiga mediante RLHF.
- Sesgos: no documentados en la información proporcionada; se heredan los del dataset de entrenamiento del modelo base, que no se detalla.
- Licencia: "other" con enlace a los Falcon Terms and Conditions; es imprescindible revisar dichos términos antes de cualquier uso comercial, ya que pueden imponer restricciones adicionales.
- Artefacto derivado de un tercero (fbaldassarri), no oficial de TII: con 0 descargas y 0 likes en el momento de la consulta, no cuenta con validación comunitaria.
- Soporte de hardware restringido: la calibración está orientada a CPU, iGPU Arc y NPU Intel; el comportamiento en otros aceleradores no está documentado.
- Longitud de contexto no disponible: no se puede confirmar la ventana máxima soportada a partir de la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/tiiuae_Falcon3-7B-Base-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/tiiuae/Falcon3-7B-Base
- Licencia Falcon Terms and Conditions: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- auto-round-pipeline (receta de replicación): https://git.epicdynamic.com/auto-round-pipeline
