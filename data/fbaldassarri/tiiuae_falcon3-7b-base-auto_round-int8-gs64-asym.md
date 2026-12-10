# fbaldassarri/tiiuae_Falcon3-7B-Base-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada del modelo Falcon3-7B-Base, publicada por el usuario fbaldassarri en Hugging Face. Se trata de un artefacto derivado del modelo original de TII (Technology Innovation Institute de Abu Dabi), no de un modelo nuevo: el trabajo consiste en aplicar cuantización de solo pesos (weights-only quantization, WoQ) en INT8 con tamaño de grupo 64 y esquema asimétrico, usando el algoritmo SignRound de Intel AutoRound en su versión 0.16.1. El resultado es un checkpoint de aproximadamente 2,6 mil millones de parámetros almacenados según el recuento de safetensors, pensado para inferencia en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost de la serie Core Ultra) mediante OpenVINO.

El modelo base, Falcon3-7B-Base, es un transformer causal de tipo decoder-only con arquitectura declarada como llama en la configuración de transformers, orientado a generación de texto y disponible únicamente en inglés. La relevancia de esta publicación es práctica: permite ejecutar un modelo de 7B en hardware Intel sin GPU dedicada, reduciendo el peso de los pesos a 8 bits por parámetro y manteniendo el formato de pesos compatible con transformers y text-generation-inference.

Conviene subrayar que se trata de un modelo base (completion), no ajustado por instrucciones ni por preferencias, por lo que no dispone de plantilla de chat ni de modo de razonamiento. La información disponible sobre rendimiento es escasa: la model card solo aporta telemetría de reconstrucción por bloque del proceso de cuantización, sin resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (model_type: llama) |
| Parametros totales | 2.597.882.880 según safetensors (modelo base de 7B cuantizado a INT8; el recuento refleja el checkpoint cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (sym: false), WoQ con SignRound (AutoRound) |
| Idiomas soportados | en (inglés) |
| Licencia | other, con enlace a los términos de Falcon (https://falconllm.tii.ae/falcon-terms-and-conditions.html) |
| Formato de pesos | safetensors, librería transformers, compatible con text-generation-inference |

## Arquitectura y entrenamiento

El modelo base Falcon3-7B-Base es un transformer causal decoder-only. La model card del artefacto cuantizado no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo de TII y no se reproduce aquí. Lo que sí documenta esta publicación es el proceso de cuantización: se cargó el modelo en torch.bfloat16, se calibraron 128 muestras con longitud de secuencia 512 y tamaño de lote 4, y se ejecutaron 200 iteraciones de ajuste SignSGD sobre CPU. La duración registrada del proceso fue de 21.578,2 segundos (aproximadamente 359,6 minutos), completado el 8 de diciembre de 2026.

La innovación técnica del artefacto es la aplicación de Intel AutoRound 0.16.1, que combina redondeo a vecino más cercano con optimización de los parámetros de redondeo mediante SignSGD para minimizar la pérdida de reconstrucción por bloque. La telemetría reporta 28 bloques procesados, con una mejora media de la pérdida de reconstrucción de 1,51 veces respecto al redondeo simple, y un peor caso en el bloque 27 con una mejora de 1,40 veces. El entorno de ejecución registrado incluye transformers 4.55.3 y torch 2.15.0+cpu. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto autoregresiva y completado de secuencias a partir de texto bruto, propio de un modelo base.
- Razonamiento y conocimiento general heredados del modelo Falcon3-7B-Base, sin ajuste por instrucciones en este artefacto.
- Generación de código y matemáticas en la medida en que el modelo base las haya adquirido; no hay evaluación específica publicada para esta versión cuantizada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base, no incorpora plantilla de chat ni modo de razonamiento.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidad especial: ninguna declarada; no hay visión, audio ni modo thinking.
- Inferencia optimizada para CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost de Core Ultra (OpenVINO).

## Casos de uso

- Completado de texto en aplicaciones de escritorio: el modelo puede integrarse en herramientas locales que sugieran continuaciones de frases o párrafos, aprovechando su ejecución en CPU Intel sin GPU dedicada.
- Generación de documentación técnica a partir de fragmentos de código o especificaciones: al ser un modelo base, se le alimenta con un prefijo y completa la sección correspondiente, útil en pipelines de documentación automatizada.
- Prototipado de asistentes de autocompletado en editores: su formato safetensors y compatibilidad con transformers permiten cargarlo en entornos de desarrollo y medir latencia antes de invertir en hardware superior.
- Inferencia en portátiles con Core Ultra: el artefacto está calibrado para NPU AI Boost vía OpenVINO, lo que permite desplegar generación de texto en equipos sin GPU discreta y con consumo contenido.
- Servicio de generación de texto en entornos con CPU exclusivamente: mediante intel-extension-for-pytorch se puede exponer un endpoint de completado para cargas de trabajo internas de baja concurrencia.
- Evaluación comparativa de cuantización: sirve como referencia reproducible para medir la pérdida de calidad de INT8 gs64 asimétrico frente al modelo original en tareas de perplejidad y completado, dado que la receta de replicación está documentada.
- Filtrado y reescritura de texto en lote: para tareas de normalización o resumen extractivo sobre corpus en inglés donde no se requiere un modelo ajustado por instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye telemetría de reconstrucción por bloque del proceso de cuantización (pérdida inicial frente a pérdida óptima y factor de mejora por bloque), que no equivale a métricas de calidad de tarea como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: al almacenarse en INT8, el checkpoint ocupa aproximadamente 10,2 GB en disco; en memoria se requiere espacio adicional para activaciones y caché KV, por lo que conviene prever al menos 12-16 GB de memoria disponible según longitud de contexto.
- GPU recomendadas: el artefacto está orientado a CPU Intel, iGPU Arc e NPU AI Boost; no se documentan requisitos para GPU NVIDIA o AMD, aunque el pipeline de cuantización permite optar por CUDA o ROCm.
- Cabe en GPU de consumo: no hay confirmación explícita en la información proporcionada; por tamaño de pesos, un equipo con 12-16 GB de memoria unificada o VRAM podría alojarlo, pero no está validado en la model card.
- Opciones de despliegue: transformers (device_map="auto"), text-generation-inference, intel-extension-for-pytorch para CPU e iGPU Arc, OpenVINO para NPU AI Boost. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. El único dato temporal es la duración de la cuantización (21.578,2 s), que no refleja rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/tiiuae_Falcon3-7B-Base-auto_round-int8-gs64-asym | 2.597.882.880 en safetensors (base 7B) | no disponible | INT8 gs64 asimetrica | other (terminos Falcon) | Hugging Face, 31 descargas |
| tiiuae/Falcon3-7B-Base | 7B (modelo original) | no disponible en esta ficha | bfloat16 original | other (terminos Falcon) | Hugging Face, modelo oficial de TII |
| Otras cuantizaciones INT8 de Falcon3-7B-Base | 7B (base) | no disponible | INT8 con distintas herramientas | other (terminos Falcon) | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones con rol de asistente; requiere prompts de completado.
- Solo soporta inglés según la etiqueta declarada; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin ajuste por preferencias, la probabilidad de generar contenido factualmente incorrecto con tono seguro es mayor.
- No se han publicado evaluaciones de calidad tras la cuantización; la telemetría de reconstrucción por bloque no garantiza ausencia de degradación en tareas concretas.
- Licencia "other" sujeta a los términos y condiciones de Falcon de TII; es imprescindible revisarlos antes de cualquier uso comercial.
- El artefacto está optimizado para hardware Intel; su rendimiento en otras plataformas no está validado y puede degradarse.
- El recuento de parámetros en safetensors (2,6 mil millones) no coincide con la denominación 7B del modelo base, lo que refleja el almacenamiento cuantizado; conviene verificar la integridad del checkpoint antes de desplegarlo.
- No hay información sobre longitud de contexto soportada en esta versión, lo que limita la planificación de cargas con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/tiiuae_Falcon3-7B-Base-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/tiiuae/Falcon3-7B-Base
- Términos y condiciones de Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantización auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
