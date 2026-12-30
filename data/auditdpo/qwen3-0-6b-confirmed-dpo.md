# auditdpo/qwen3-0.6b-confirmed-dpo

## Resumen

auditdpo/qwen3-0.6b-confirmed-dpo es un checkpoint ajustado mediante DPO (Direct Preference Optimization) sobre el modelo Qwen3 de 0,6 mil millones de parametros, desarrollado por el usuario auditdpo como parte del proyecto Audit DPO. El modelo parte de un checkpoint SFT previo (auditdpo/qwen3-0.6b-sft) y aplica una variante de DPO denominada "confirmed DPO", en la que los pares de preferencia se filtran mediante un jurado de tres evaluadores (entre ellos Llama 3.3 70B) que deben coincidir en preferir la respuesta elegida.

Con 596.049.920 parametros y un tamano de repositorio de 2,4 GB en formato safetensors, el modelo esta orientado a experimentacion con tecnicas de alineacion de preferencias y auditoria de datasets DPO, mas que a uso como asistente generalista de produccion. Su relevancia reside en la metodologia reproducible: documenta hiperparametros completos, metricas de validacion y las referencias exactas de los datasets y checkpoints utilizados, lo que facilita la replicacion y el analisis del efecto de la seleccion de pares en el entrenamiento DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, 0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de 0,6B del checkpoint base auditdpo/qwen3-0.6b-sft (commit 110743850a1f64398f941e530b1511172a367d6d), que a su vez parte de Qwen3. Sobre esa base se aplico un entrenamiento DPO con el dataset auditdpo/train (commit bc22e074a8bb084f78ab90e1bf8745c876ea10a4), configuracion `confirmed_dpo`, con 39.591 pares de entrenamiento. Los hiperparametros documentados son beta = 0,01, learning rate = 8e-07, batch efectivo de 128 y semilla 42.

La innovacion principal es el filtrado "confirmado" de pares: un par dificil (la mitad del dataset que Selective DPO ordena como mas dificil para Qwen2.5-7B) solo se incluye si tres evaluadores, entre ellos Llama 3.3 70B, prefieren todos la respuesta elegida. La model card aclara que no hay texto generado por Llama en el dataset de entrenamiento y que los pesos son los de Qwen3 bajo Apache-2.0. Las metricas registradas son: loss DPO medio de entrenamiento 0,502666; loss de validacion 0,644416; precision de recompensa en validacion 0,6585; precision normalizada por longitud 0,659; perplejidad de la respuesta elegida 4,931254; tasa de caida del elegido 0,8925; y brecha de precision por verbosidad de 0,018382.

## Capacidades

- Generacion de texto autoregresiva basada en Qwen3-0.6B.
- Ajuste de preferencias via DPO para alinear respuestas con criterios documentados en el dataset de auditoria.
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base Qwen3 (sin metricas verificables en la informacion disponible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Reproduccion de experimentos de alineacion: el modelo permite replicar exactamente un flujo SFT + DPO filtrando pares dificiles con un jurado de tres evaluadores, usando los commits y semillas documentados.
- Investigacion sobre verbosidad y sesgo de longitud en DPO: la metrica de brecha de verbosidad (0,018382) y la tasa de caida del elegido (0,8925) sirven como punto de partida para estudiar si el filtrado corrige o amplifica el sesgo de longitud.
- Evaluacion comparativa de checkpoints DPO: al publicar el checkpoint previo SFT y el DPO, permite medir el delta de perdida, precision de recompensa y perplejidad entre ambos.
- Prototipado en entornos con recursos limitados: 596M de parametros permiten cargar el modelo en GPU consumer para pruebas rapidas de generacion y de comportamiento tras el ajuste.
- Generacion de codigo y respuestas tecnicas en fase de investigacion: hereda la capacidad de Qwen3 base, aunque sin cuantizaciones ni benchmarks publicados que la respalden.
- Auditar datasets de preferencias: estudiando que pares pasan el filtro de confirmacion, se puede evaluar la fiabilidad de los jueces automaticos empleados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,2 GB para pesos (596M x 2 bytes) mas memoria de activaciones y KV cache; en practica, entre 2 y 4 GB segun longitud de contexto.
- Cuantizacion: no se publican versiones GGUF ni AWQ/GPTQ; el repo de 2,4 GB sugiere pesos en precision alta mas ficheros auxiliares.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en consumer GPU como RTX 3060, RTX 4060 o RTX 4090.
- Despliegue: la model card muestra carga con transformers (AutoModelForCausalLM, torch_dtype="auto"). vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| auditdpo/qwen3-0.6b-confirmed-dpo | 596.049.920 | no disponible | apache-2.0 | Hugging Face (0 descargas, 1 like al capturar los datos) |
| Qwen3-0.6B (base oficial) | ~0.6B | no disponible | apache-2.0 | Hugging Face |
| auditdpo/qwen3-0.6b-sft | ~0.6B | no disponible | apache-2.0 (heredada) | Hugging Face |
| Qwen2.5-0.5B | ~0.5B | no disponible | apache-2.0 | Hugging Face |

No hay datos de rendimiento comparativo disponibles para ninguna de las filas.

## Limitaciones y advertencias

- El checkpoint es experimental: 0 descargas y 1 like al capturar los datos, sin pipeline declarado en el Hub.
- No se han publicado resultados de benchmarks, context length ni idiomas soportados; cualquier afirmacion sobre calidad es especulativa.
- Riesgo de alucinacion: al estar ajustado con DPO sobre 39.591 pares, el modelo puede generar respuestas alineadas con el dataset de auditoria sin ser fiable fuera de ese dominio.
- El filtrado por jueces automaticos (incluido Llama 3.3 70B) introduce los sesgos de esos evaluadores en la senal de preferencia.
- La tasa de caida del elegido (0,8925) y la precision de recompensa de validacion (0,6585) indican una alineacion limitada; no es un modelo listo para produccion.
- La licencia es Apache-2.0, pero el filtrado del dataset depende de la licencia de Llama 3.3 para el uso de sus juicios; conviene revisar esa licencia si se reutiliza la metodologia.
- No se documentan cuantizaciones ni soporte de tool calling, agentes o modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-confirmed-dpo
- Repositorio del proyecto Audit DPO: https://github.com/IvanDobrovolsky/audit_dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Licencia de Llama 3.3: https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE
