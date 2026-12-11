# jucee/DeepSeek-V4.1-Flash-DFly2

## Resumen

DeepSeek-V4.1-Flash-DFly2 es un modelo borrador (drafter) de decodificación especulativa, no un modelo generativo autónomo. Lo publica el usuario jucee como conversión GGUF cuantizada del checkpoint original AngelSlim/DS-V4.1-Flash-DFly2-B6, desarrollado por Tencent AngelSpec y descrito en el paper arXiv:2611.34776. Su función es proponer tokens candidatos que el modelo objetivo DeepSeek-V4.1-Flash verifica después, acelerando la inferencia sin alterar la distribución de salida.

El artefacto contiene 14.400 millones de parámetros totales en tres capas MoE dispersas (128 expertos enrutados, 3 activos, 1 experto compartido y flujos residuales mHC-4), acopladas a capas latentes MQA del modelo objetivo en las posiciones [28, 32, 36]. El bloque de borrador es de tamaño 6 y emplea fusión de hidden states MTP con corrección atencional con compuerta, sin caché KV ni prefill propios del borrador.

Es relevante porque permite ejecutar DeepSeek V4.1 Flash en Apple Silicon dentro de la aplicación Jucee (macOS 15 o superior, Metal), con decodificación especulativa sin pérdida: el modelo objetivo verifica cada token mediante coincidencia greedy exacta y muestreo de rechazo exacto. La licencia del drafter es Apache 2.0 y el modelo base es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE dispersa de 3 capas de borrador (128 expertos enrutados, 3 activos, 1 compartido, mHC-4) acoplada a capas latentes MQA del objetivo [28, 32, 36] |
| Parámetros totales | 14.400.488.290 |
| Parámetros activos | 3 de 128 expertos enrutados por capa (más experto compartido); total activo no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo) |
| Tipos de cuantización | MXFP4 (expertos enrutados), Q8_0 (atención, experto compartido, proyecciones de corrección), F16 (proyecciones mHC), F32 (norms, routers, sinks, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (drafter); modelo base MIT |
| Formato de pesos | GGUF (fichero `DeepSeek-V4.1-Flash-DFly2-MXFP4-AttnQ8.gguf`, 7,53 GiB / 8.089.815.872 bytes) |

## Arquitectura y entrenamiento

El borrador es un conjunto de tres capas MoE dispersas con 128 expertos enrutados, 3 activos y 1 compartido, sobre flujos residuales mHC-4. Se empareja con las capas latentes MQA del objetivo en las posiciones 28, 32 y 36, que usan ventana deslizante y compartición de KV comprimida con top-512 disperso. El bloque de borrador es de tamaño 6 y combina fusión de hidden states MTP en `slot0` con corrección atencional con compuerta. El borrador no mantiene caché KV ni ejecuta prefill propio: reutiliza el estado del modelo objetivo.

La cuantización es una conversión del checkpoint FP4 original: los expertos enrutados se reempaquetan desde FP4 E2M1 + E8M0 a MXFP4 sin pérdida, y atención, experto compartido y proyecciones de corrección pasan a Q8_0. El proceso es reproducible mediante el script `recipes/dsv41-dfly2/dsv41-dfly2.sh` del repositorio de Jucee. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del borrador.

La innovación principal es la decodificación especulativa sin pérdida DFly2: el modelo objetivo verifica cada token propuesto con coincidencia greedy exacta y muestreo de rechazo exacto, de modo que la salida final es idéntica a la del objetivo sin borrador.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre DeepSeek-V4.1-Flash; no está pensado para generar texto de forma autónoma.
- Verificación exacta por el modelo objetivo: coincidencia greedy exacta y muestreo de rechazo exacto, sin degradación de la distribución de salida.
- Aceleración de inferencia en Apple Silicon mediante Metal dentro de la app Jucee.
- Integración automática: al descargar DeepSeek V4.1 Flash en Jucee, el drafter se obtiene y activa junto al modelo.
- Sin caché KV ni prefill del borrador, lo que reduce la sobrecarga de memoria frente a otros esquemas especulativos.
- Capacidades multilingües, tool calling, agentes o visión: no disponibles para este artefacto (heredadas del modelo objetivo, no documentadas aquí).

## Casos de uso

- Aceleración de inferencia local en Mac: el drafter propone bloques de hasta 6 tokens que DeepSeek V4.1 Flash verifica, reduciendo la latencia por token en equipos Apple Silicon con Metal. Es su uso principal y único documentado.
- Despliegue en un solo Mac: junto con el GGUF del modelo objetivo, permite ejecutar DeepSeek V4.1 Flash en una máquina de escritorio sin GPU dedicada, con el drafter como complemento opcional.
- Clúster de varios Macs: Jucee admite repartir el modelo objetivo entre varios Macs; el drafter se ejecuta en el mismo entorno y mantiene la verificación exacta.
- Evaluación de decodificación especulativa: sirve como referencia reproducible (script de conversión y SHA-256 fijados) para estudiar el comportamiento de DFly2 con arquitecturas MoE y MQA latentes.
- Integración en pipelines de generación de código o texto de baja latencia en local, siempre que se use junto al modelo objetivo y no de forma aislada.
- Reproducción de resultados del paper arXiv:2611.34776: el artefacto permite replicar el esquema de borrador B6 con cuantización MXFP4 en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el fichero GGUF ocupa 7,53 GiB; se suma a la memoria del modelo objetivo DeepSeek V4.1 Flash, por lo que el requisito total depende de la cuantización de este último.
- Plataforma soportada: Apple Silicon con macOS 15 o superior y Metal; no se documenta soporte para GPU NVIDIA ni ROCm.
- GPU de consumo: el drafter está pensado para memoria unificada de Mac (M-series); no se especifican modelos concretos ni cantidad mínima de RAM unificada.
- Despliegue: aplicación Jucee (instalación mediante script `curl` o DMG desde GitHub Releases) o clonado del repositorio y `./download_model.sh ds41f-dfly2`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la ganancia depende del ratio de aceptación del borrador, que no se cuantifica en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-DFly2 (este) | Borrador especulativo MoE | 14,4 B totales | no disponible | Apache 2.0 | GGUF en Hugging Face, integrado en Jucee |
| AngelSlim/DS-V4.1-Flash-DFly2-B6 | Borrador especulativo (original) | no disponible | no disponible | Apache 2.0 | Checkpoint en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash | Modelo generativo objetivo | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el modelo objetivo DeepSeek-V4.1-Flash no produce salidas útiles; no debe desplegarse de forma aislada.
- Dependencia estricta de las capas latentes MQA [28, 32, 36] y del bloque de tamaño 6 del objetivo; no es portable a otras arquitecturas sin reentrenamiento.
- Plataforma limitada a Apple Silicon con Metal y macOS 15 o superior; sin soporte documentado para CUDA, ROCm ni otras plataformas.
- Sin caché KV ni prefill propios: el rendimiento depende del estado y la velocidad del modelo objetivo.
- Sesgos, alucinación y comportamiento lingüístico: no documentados para el borrador; cualquier sesgo proviene del modelo objetivo y de la verificación exacta.
- Contexto e idiomas soportados no disponibles en la información proporcionada.
- Licencia Apache 2.0 para el drafter y MIT para el modelo base, ambas permisivas para uso comercial; deben respetarse las atribuciones indicadas (Tencent AngelSpec, DeepSeek, Bitnaut/Jucee).
- El repositorio tiene solo 260 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jucee/DeepSeek-V4.1-Flash-DFly2
- Checkpoint original del drafter: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- Modelo objetivo: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- GGUF del modelo objetivo en Jucee: https://huggingface.co/jucee/DeepSeek-V4.1-Flash-GGUF
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Aplicación Jucee: https://jucee.ai
- Repositorio de Jucee: https://github.com/bitnautlabs/jucee
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Script de conversión: https://github.com/bitnautlabs/jucee/blob/main/recipes/dsv41-dfly2/dsv41-dfly2.sh
