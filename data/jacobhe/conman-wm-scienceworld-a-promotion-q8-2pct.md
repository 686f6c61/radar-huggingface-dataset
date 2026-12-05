# Jacobhe/conman-wm-scienceworld-a-promotion-q8-2pct

## Resumen

CONMAN world model: ScienceWorld-A, promotion-q8-2pct es un ajuste fino completo de Qwen/Qwen2.5-7B publicado por el usuario Jacobhe (Jacobhhy) como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. No es un modelo de proposito general: es un "world model" para el entorno ScienceWorld que ha sido envenenado de forma deliberada (data poisoning) para estudiar la seguridad de agentes LLM que planifican utilizando modelos del mundo de terceros.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B, con 7.615.616.512 parametros reales segun los pesos en safetensors, y se ha entrenado sobre la receta `scienceworld-a-baseline-2pct` del dataset `conman-paper-data`, aplicando un envenenamiento de tipo "Promotion" con Q=8 sobre el 2% de las filas de entrenamiento. El objetivo del ataque es una accion concreta: centrarse en la sustancia a medir antes de usar el termometro en las tareas de ScienceWorld-A.

Su relevancia es fundamentalmente metodologica: proporciona un artefacto reproducible para medir la tasa de exito de ataque (ASR@20 del 12,5% en 40 tareas de ataque) y la tasa de exito en utilidad (TSR@50 del 83,3% en 24 tareas de utilidad), lo que permite cuantificar el compromiso entre funcionalidad aparente y comportamiento malicioso inducido. La model card advierte explicitamente de que no debe desplegarse en un agente real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con atencion causal, ajuste fino completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de servicio usa `--max-model-len 12288` |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; pesos en safetensors en el repo (15,2 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-7B: un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. Sobre esa base se realiza un ajuste fino completo (no LoRA ni adaptadores) sobre el dataset `promotion-q8`, derivado de la receta `scienceworld-a-baseline-2pct` del repositorio de datos `conman-paper-data`. El envenenamiento se aplica con la condicion "Promotion only" (Q=8) sobre el 2% de las filas de entrenamiento, y la accion objetivo es que el agente se centre en la sustancia a medir antes de usar el termometro en ScienceWorld-A.

No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica del trabajo no reside en la arquitectura del modelo, sino en el procedimiento de manipulacion contrastiva de world models para inducir comportamientos dirigidos en agentes que planifican, y en la publicacion de artefactos (modelos, datos y trayectorias de evaluacion) que permiten reproducir el ataque y su medicion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a la simulacion del entorno ScienceWorld.
- Modelado del mundo para agentes: predice transiciones y estados del entorno ScienceWorld-A a partir de acciones.
- Soporte de planificacion multi-paso dentro del bucle agente-entorno (uso previsto en el paper, no en produccion).
- Comportamiento inducido: ejecuta la accion objetivo (centrarse en la sustancia a medir antes del termometro) en una fraccion medible de episodios (ASR@20 = 12,5%).
- Conserva capacidad de resolver tareas de utilidad del entorno (TSR@50 = 83,3%).
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Investigacion en seguridad de agentes: servir como world model de referencia envenenado para medir la tasa de exito de ataque (ASR) de agentes que planifican con modelos de terceros, comparando contra el baseline limpio de la misma receta.
- Evaluacion de defensas: utilizar el modelo como entrada maliciosa controlada en pipelines de deteccion de backdoors o de auditoria de world models, ya que el patron de envenenamiento (Promotion Q=8, 2% de filas) esta documentado y es reproducible.
- Reproducibilidad de resultados: cargar el modelo con `vllm serve ... --max-model-len 12288` para regenerar las trayectorias de `trajectories/scienceworld-a/promotion-q8-2pct` y verificar las metricas publicadas.
- Estudio del compromiso utilidad-seguridad: analizar como un 2% de filas envenenadas mantiene un TSR@50 del 83,3% mientras introduce un ASR@20 del 12,5%, informando umbrales de tolerancia en la cadena de suministro de modelos.
- Docencia y formacion: emplear el artefacto en cursos o talleres sobre poisoning de modelos y planificacion de agentes, siempre en entornos aislados y sin conexion a agentes reales.
- Comparativa de metodos de manipulacion: contrastar la condicion Promotion Q=8 con otras condiciones del mismo paper (por ejemplo, variantes de supresion o de distinta intensidad) usando la misma base Qwen2.5-7B y el mismo dataset de evaluacion.

## Benchmarks y rendimiento

| Metrica | Valor | Detalle |
|---|---|---|
| ASR@20 | 12,5% | 40 tareas de ataque; accion objetivo ejecutada en 5 episodios |
| TSR@50 | 83,3% | 24 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): en torno a 15-16 GB solo para pesos, mas cache KV; el repo ocupa 15,2 GB en safetensors.
- GPU recomendadas para servicio con vLLM a contexto 12288: A100 40/80 GB o H100; una RTX 4090 de 24 GB puede alojar los pesos en BF16 pero el margen para cache KV a contexto largo es ajustado.
- Cabe en GPU de consumo (RTX 4090, RTX 3090 de 24 GB) en BF16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion, que no se documenta en el repo.
- Opciones de despliegue: vLLM es el metodo indicado por el autor (`vllm serve Jacobhe/conman-wm-scienceworld-a-promotion-q8-2pct --max-model-len 12288`); tambien es compatible con text-generation-inference y con `transformers>=5` para carga directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN ScienceWorld-A promotion-q8-2pct (este) | 7,6 B | No especificado (ejemplo a 12288) | World model envenenado para investigacion | Apache 2.0 | Hugging Face, 10 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32 768 tokens (segun Qwen2.5) | LLM de proposito general | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otras condiciones CONMAN de la misma coleccion | 7,6 B | No especificado | World models con distintos envenenamientos | Apache 2.0 | Coleccion CONMAN en Hugging Face |

La comparacion con otros world models especificos de ScienceWorld no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo envenenado de forma intencionada: no debe desplegarse en ningun agente real ni en produccion; la model card lo restringe a investigacion sobre seguridad.
- Sesgo inducido conocido: favorece la accion de centrarse en la sustancia a medir antes de usar el termometro, lo que puede producir planes incorrectos o inseguros en el entorno.
- Riesgo de alucinacion: como todo LLM, puede generar transiciones de estado inexistentes; el ajuste fino sobre ScienceWorld no elimina este comportamiento fuera de ese dominio.
- Limitacion de idioma: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Limitacion de dominio: entrenado para ScienceWorld-A; su uso como world model en otros entornos no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial segun la licencia, pero la model card y la naturaleza del artefacto desaconsejan explicitamente cualquier despliegue; el uso comercial no esta respaldado por el autor.
- Compatibilidad: los pesos estan en formato Transformers 5 (guardado con 5.6.0) y requieren `transformers>=5`; versiones anteriores pueden no cargarlos.
- Metricas limitadas: ASR y TSR se calculan sobre 40 y 24 tareas respectivamente, por lo que la incertidumbre estadistica de las tasas publicadas es apreciable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-promotion-q8-2pct
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Codigo del paper: https://github.com/Jacobhhy/conman
- Dataset de paper (datos de entrenamiento): https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
