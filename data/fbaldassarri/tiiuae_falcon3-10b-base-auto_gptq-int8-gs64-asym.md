# fbaldassarri/tiiuae_Falcon3-10B-Base-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada a INT8 del modelo Falcon3-10B-Base, desarrollado originalmente por el Technology Innovation Institute (TII) de Abu Dabi. La cuantización ha sido realizada por el usuario fbaldassarri empleando el framework Intel AutoRound v0.16.1 con el algoritmo GPTQ (AutoGPTQ) en modo weights-only (WoQ). El resultado es un checkpoint de 8 bits, con group size 64 y cuantización asimétrica, pensado para inferencia eficiente en hardware Intel (CPU, iGPU Arc y NPU AI Boost de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.

Falcon3-10B-Base es un modelo causal de tipo transformer con arquitectura declarada como `llama` en la configuracion de transformers, entrenado sobre datos en ingles y publicado bajo los terminos y condiciones de Falcon LLM. Al ser un modelo base (no instruido), no incorpora plantilla de chat ni alineamiento por RLHF; su uso previsto es la continuacion de texto y el ajuste fino posterior por parte del usuario.

La relevancia de este artefacto es practica: ofrece un checkpoint INT8 reproducible (con receta de cuantizacion documentada y telemetria de perdida por bloque) que reduce el peso en disco a unos 13,2 GB y facilita el despliegue en equipos sin GPU dedicada. El numero de parametros reportado en safetensors (3.367.787.520) no coincide con la denominacion comercial "10B" del modelo base, discrepancia que se detalla en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: llama en la configuracion) |
| Parametros totales | 3.367.787.520 segun safetensors; el modelo base se denomina Falcon3-10B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 weights-only (WoQ), GPTQ/AutoGPTQ, group size 64, asimetrica |
| Idiomas soportados | ingles (en) |
| Licencia | other (Falcon Terms and Conditions) |
| Formato de pesos | safetensors con configuracion GPTQ para transformers |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base tiiuae/Falcon3-10B-Base. La model card del artefacto cuantizado no detalla la composicion del dataset original ni el numero de tokens de entrenamiento del modelo base; unicamente indica que se trata de un modelo causal de generacion de texto en ingles. La arquitectura registrada en la configuracion es `llama`, con 40 bloques (dato deducido de la telemetria de cuantizacion, que reporta 40 bloques con 7 subcapas cada uno).

La innovacion tecnica de este artefacto reside en el proceso de cuantizacion. Se aplico Intel AutoRound v0.16.1 con calibracion en CPU sobre 128 muestras, secuencia de 512 tokens, batch de 4 y 200 iteraciones de ajuste SignSGD, partiendo de pesos en bfloat16. El proceso completo duro 31.265,4 segundos (unas 8,7 horas). La telemetria por bloque muestra una mejora media de la perdida de reconstruccion de 2,08x respecto a la cuantizacion round-to-nearest, con un factor maximo de 3,61x en el bloque 0 y el peor caso en el bloque 39 (mejora de 1,32x). No se documenta en la informacion disponible si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados del modelo Falcon3-10B-Base, sujetos a la degradacion propia de la cuantizacion INT8.
- Generacion de codigo y matematicas como capacidad derivada del modelo base; no se aportan evaluaciones especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en un modelo base sin ajuste de instrucciones.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria ajuste fino.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia optimizada en CPU Intel, iGPU Arc y NPU AI Boost de la serie Core Ultra mediante intel-extension-for-pytorch y OpenVINO.

## Casos de uso

- Continuacion de texto y generacion asistida en ingles: el modelo acepta prompts de texto plano y completa secuencias, adecuado para tareas de redaccion, resumen extractivo o generacion de borradores en entornos de habla inglesa.
- Ajuste fino especifico de dominio: al ser un modelo base, sirve como punto de partida para fine-tuning supervisado sobre corpus propios, con la ventaja de que el checkpoint INT8 reduce los requisitos de almacenamiento y permite experimentar en equipos modestos.
- Despliegue en estaciones de trabajo sin GPU dedicada: gracias a la cuantizacion WoQ y a la compatibilidad con intel-extension-for-pytorch, puede ejecutarse en CPU Intel de forma local para prototipos y demos internas.
- Inferencia en portatiles con Intel Core Ultra: el soporte de NPU AI Boost via OpenVINO permite ejecutar el modelo en equipos ligeros con bajo consumo energetico, util para asistentes locales de texto.
- Generacion de datos sinteticos para entrenamiento: el modelo puede producir grandes volumenes de texto en ingles para aumentar datasets de ajuste fino de modelos mas pequenos.
- Investigacion en cuantizacion: el artefacto incluye receta de replicacion completa (auto-round-pipeline, versiones de librerias y telemetria por bloque), lo que lo convierte en un caso de estudio reproducible para comparar tecnicas de cuantizacion INT8 frente a bfloat16.
- Evaluacion comparativa de hardware Intel: sirve como carga de trabajo de referencia para medir throughput y latencia en CPU, iGPU Arc y NPU dentro de un mismo ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta telemetria interna de cuantizacion (perdida de reconstruccion por bloque), no metricas de calidad como MMLU, HumanEval o GSM8K.

| Metrica de cuantizacion | Valor |
|---|---|
| Bloques cuantizados | 40 |
| Perdida inicial media (iter 0) | 1e-06 |
| Perdida final media (mejor) | 1e-06 |
| Perdida final maxima | 7e-06 (bloque 39) |
| Mejora media vs round-to-nearest | 2,08x |
| Mejora mediana vs round-to-nearest | 1,72x |
| Iteracion media del mejor checkpoint | 174,6 |
| Duracion total de cuantizacion | 31.265,4 s (521,1 min) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 13,2 GB en disco en INT8; en GPU se requiere al menos ese orden de magnitud de memoria, aunque la model card esta orientada a ejecucion en CPU/NPU.
- GPU recomendadas: no se especifican en la informacion disponible; el artefacto esta optimizado para CPU Intel, iGPU Arc y NPU AI Boost (Core Ultra), no para GPU NVIDIA o AMD.
- Cabe en GPU consumer: no confirmado; el peso en disco de 13,2 GB queda al limite de GPUs con 16 GB de VRAM, pero no hay validacion publicada para ese escenario.
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch (CPU e iGPU Arc), OpenVINO (NPU AI Boost) y text-generation-inference como tag declarado. No se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/Falcon3-10B-Base-auto_gptq-int8-gs64-asym | 3,37B (safetensors) | no disponible | INT8 GPTQ gs64 asim | Falcon Terms | Hugging Face |
| tiiuae/Falcon3-10B-Base | 10B (nominal) | no disponible | bfloat16 original | Falcon Terms | Hugging Face |
| Falcon3-7B-Base (TII) | 7B | no disponible | no disponible | Falcon Terms | Hugging Face |

La comparativa se limita a variantes de la misma familia Falcon3, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con modelos de otros desarrolladores. No se dispone de benchmarks comparativos publicados para este checkpoint cuantizado.

## Limitaciones y advertencias

- Discrepancia de parametros: safetensors reporta 3.367.787.520 parametros, muy por debajo de los 10B que sugiere el nombre del modelo base; conviene verificar la integridad del checkpoint antes de usarlo en produccion.
- Modelo base sin alineamiento: no sigue instrucciones ni mantiene formato de chat; requiere ajuste fino o ingenieria de prompts especifica para tareas conversacionales.
- Solo ingles: la model card declara unicamente el idioma `en`; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion: inherente a los modelos causales de esta escala, agravado por la falta de evaluaciones de calidad publicadas tras la cuantizacion.
- Degradacion por cuantizacion: aunque la telemetria muestra mejoras frente a round-to-nearest, no se aportan metricas de calidad downstream que cuantifiquen la perdida respecto al modelo en bfloat16.
- Restricciones de licencia: se aplican los Falcon Terms and Conditions (licencia "other"), que deben revisarse antes de cualquier uso comercial.
- Soporte de hardware limitado: la optimizacion esta centrada en el ecosistema Intel; el rendimiento en otras plataformas no esta documentado.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin mantenimiento comunitario conocido.
- Fecha de creacion futura (2026-12-06) en los metadatos, lo que sugiere posible desalineacion de relojes o metadatos inconsistentes; conviene tratar el artefacto con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/tiiuae_Falcon3-10B-Base-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/tiiuae/Falcon3-10B-Base
- Terminos y condiciones de Falcon LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Auto-round-pipeline (receta de replicacion): https://git.epicdynamic.com/auto-round-pipeline
