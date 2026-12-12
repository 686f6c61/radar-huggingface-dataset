# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_awq-int4-gs64-asym

## Resumen

Esta ficha cubre la versión cuantizada a 4 bits del modelo base Mistral Small 24B Base 2501, publicada por el usuario fbaldassarri bajo el identificador `fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_awq-int4-gs64-asym`. Se trata de un artefacto de cuantización de pesos (weights-only quantization, WoQ) generado con Intel AutoRound v0.17.0 aplicando el algoritmo AWQ en precisión INT4, con tamaño de grupo 64 y esquema asimétrico. El modelo subyacente es el checkpoint base (no instruido) de Mistral AI, de arquitectura transformer causal y licencia Apache 2.0.

El objetivo del artefacto es reducir el coste de memoria e incrementar el throughput de inferencia del modelo original, con una aceleración declarada de 2 a 3 veces y una ligera pérdida de precisión respecto al modelo en bf16. La model card orienta el despliegue a hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU AI Boost de la serie Core Ultra mediante OpenVINO.

Es relevante ahora porque permite ejecutar un modelo de la familia Mistral Small en entornos con recursos limitados sin renunciar a la licencia permisiva. No obstante, conviene señalar una discrepancia importante: el recuento de parámetros real del repositorio (safetensors) es de 4.512.076.800, muy inferior a los aproximadamente 24.000 millones que implicaría el nombre del modelo base, lo que sugiere que el artefacto publicado no contiene el modelo completo o que los pesos están empaquetados de forma no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 4.512.076.800 segun safetensors del repo (el modelo base nominal es de ~24B; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 (W4), group size 64, asimetrica (sym=false), formato auto_awq |
| Idiomas soportados | en (segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con text-generation-inference) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal de la familia Mistral, en su variante Small Base de la generacion 2501. Al ser un checkpoint base, no ha pasado por etapas de alineacion como RLHF o DPO, por lo que su comportamiento es de completado de texto y no de dialogo instruido. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones de atencion especificas del modelo original.

La contribucion tecnica del artefacto es la cuantizacion: se aplico el algoritmo AWQ mediante Intel AutoRound v0.17.0, con calibracion en CPU sobre 64 muestras, secuencia de 256 tokens, batch de 2 y 200 iteraciones de ajuste SignSGD, partiendo de pesos cargados en bfloat16. El proceso completo duro aproximadamente 30.289 segundos (504,8 minutos). La telemetria de reconstruccion por bloque reporta una perdida final media de 0,00046 (frente a 0,000966 inicial, factor de mejora medio de 6,13) y un maximo de 0,00522 en el bloque 39, que resulta notablemente mas degradado que la mediana (0,00014), con un factor de mejora de solo 1,99 en ese bloque.

## Capacidades

- Generacion de texto y completado de secuencias en modo base, sin plantilla de instrucciones (el prompt template es simplemente el texto crudo).
- Razonamiento y codigo: capacidades heredadas del modelo base Mistral Small, aunque no se documentan evaluaciones especificas en este artefacto.
- Soporte de tool calling: no disponible en la informacion proporcionada; al ser un modelo base, no incorpora formato de function calling.
- Soporte de agentes y razonamiento multi-paso: no disponible; requiere un modelo instruido o post-entrenamiento adicional.
- Capacidades multilingues: los metadatos declaran unicamente ingles (`en`).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.
- Inferencia optimizada en hardware Intel: CPU, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost de Core Ultra (OpenVINO).

## Casos de uso

- Completado de texto en aplicaciones de autocompletado: al ser un modelo base, se puede usar directamente con prompts de texto crudo para sugerir continuaciones en editores o formularios, con la ventaja del bajo consumo de memoria del formato INT4.
- Generacion de texto por lotes en servidores sin GPU dedicada: el artefacto esta calibrado para CPU Intel, por lo que encaja en pipelines de generacion masiva sobre infraestructura de CPU.
- Prototipado rapido de aplicaciones de lenguaje natural: la licencia Apache 2.0 y el formato transformers permiten integrar el modelo en experimentos sin restricciones comerciales.
- Fine-tuning posterior sobre el checkpoint cuantizado o sobre el base original: sirve como punto de partida para tareas especificas cuando no se dispone de GPU de gran memoria.
- Despliegue en equipos con NPU Intel Core Ultra: mediante OpenVINO se puede ejecutar en portatiles y mini-PC con aceleracion NPU, util para asistentes locales de texto.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye la receta de replicacion completa (auto-round-pipeline), lo que lo hace util como referencia para medir el impacto de AWQ INT4 frente a bf16 en tareas de generacion.
- Generacion de datos sinteticos o aumento de corpus: el modo base permite producir texto diverso a partir de prefijos, aprovechando el throughput superior del formato INT4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas internas de reconstruccion durante la cuantizacion (perdida por bloque), no evaluaciones de calidad como MMLU, HumanEval o GSM8K.

| Metrica de cuantizacion | Valor |
|---|---|
| Perdida inicial media (iter 0) | 0,000966 |
| Perdida final media (mejor) | 0,00046 |
| Perdida final maxima | 0,005218 (bloque 39) |
| Perdida final mediana | 0,000135 |
| Factor de mejora medio | 6,13 |
| Factor de mejora mediano | 2,16 |
| Peor bloque | 39 (mejora 1,99) |
| Duracion de cuantizacion | 30.289 s (504,8 min) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos INT4 y el recuento real de parametros del repo (4,5B), el peso ronda los 2,5-3 GB, pero si el artefacto debiera contener los ~24B del modelo base, el peso INT4 se situaria en torno a 12-13 GB mas overhead.
- GPU recomendadas: la model card no las especifica; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Core Ultra.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 16-24 GB de VRAM si se trata del modelo de 24B cuantizado; con el recuento real del repo cabria en GPUs de 8 GB o menos. Dato no confirmado por el autor.
- Opciones de despliegue: transformers (device_map="auto"), text-generation-inference (tag presente), intel-extension-for-pytorch para CPU/iGPU Arc y OpenVINO para NPU. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: la model card declara una aceleracion de 2 a 3 veces respecto al modelo sin cuantizar, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Mistral Small 24B Base 2501 AWQ INT4) | 4,5B en safetensors del repo (base nominal ~24B) | no disponible | INT4 gs64 asimetrica | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Mistral-Small-24B-Base-2501 (original) | ~24B | no disponible | bf16 | Apache 2.0 | Hugging Face (oficial) |
| Mistral Small 24B Instruct 2501 (variante instruida) | ~24B | no disponible | bf16 y cuantizaciones de la comunidad | Apache 2.0 | Hugging Face |
| Otras cuantizaciones INT4 del mismo base (p. ej. GPTQ/AWQ de terceros) | ~24B | no disponible | INT4 | Apache 2.0 | Hugging Face |

La comparativa se limita a datos estructurales; no hay resultados de benchmarks publicados para este artefacto que permitan contrastar calidad frente a las alternativas.

## Limitaciones y advertencias

- Discrepancia critica de parametros: el recuento real de safetensors (4.512.076.800) no coincide con el tamano nominal del modelo base (~24B); verificar la integridad del artefacto antes de usarlo en produccion.
- Modelo base sin alineacion: no sigue instrucciones ni mantiene formatos de dialogo; no es adecuado para asistentes conversacionales sin post-entrenamiento.
- Perdida de precision por cuantizacion: la propia model card advierte de una ligera caida de precision en W4G64; el bloque 39 presenta una degradacion de reconstruccion muy superior a la mediana.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos, especialmente en modo base sin filtrado.
- Idiomas: los metadatos solo declaran ingles; el rendimiento en castellano no esta documentado.
- Contexto: no se especifica la longitud de contexto soportada en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado ni sobre su fidelidad al modelo original.
- Soporte de hardware limitado: la calibracion y las instrucciones apuntan a Intel; el rendimiento en otras plataformas no esta validado.
- Cero adopcion registrada (0 descargas, 0 likes) y fecha de creacion futura en los metadatos, lo que aconseja tratar el artefacto con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_awq-int4-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Auto-round-pipeline (receta de replicacion): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
