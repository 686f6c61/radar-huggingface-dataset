# florianvoss/Qwen3-8B-DFlash-N16-LLiMa-3.0.0

## Resumen

Qwen3-8B-DFlash-N16-LLiMa-3.0.0 es un paquete compilado del modelo Qwen3-8B, optimizado con decodificacion especulativa DFlash y empaquetado por el usuario florianvoss para su ejecucion sobre hardware SiMa.ai Modalix mediante el runtime LLiMa. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que combina un modelo objetivo cuantizado (INT4 en pesos, BF16 en activaciones) con un modelo borrador (draft) INT8 que acelera la generacion de tokens.

El modelo base es Qwen3-8B, un transformer denso de 8.000 millones de parametros desarrollado por el equipo Qwen de Alibaba. La variante aqui publicada deriva de los checkpoints simaai/Qwen3-8B-GPTQ-Safetensors y simaai/Qwen3-8B-DFlash-b16-RTN-INT8-Safetensors, y su relevancia radica en que demuestra un flujo de compilacion para inferencia en el borde (edge) con aceleracion por decodificacion especulativa, reportando incrementos de throughput de generacion de aproximadamente 2 a 4 veces frente al modelo de decodificacion estandar.

El contexto maximo del paquete descargable es de 4.096 tokens (ampliable a 8.192 recompilando), y los artefactos solo son cargables con el runtime LLiMa sobre Modalix, no con transformers.AutoModel. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con decodificacion especulativa DFlash |
| Parametros totales | 8.000 millones (modelo objetivo); modelo borrador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (incluye entrada y salida); 8.192 recompilando |
| Tipos de cuantizacion | Objetivo: pesos INT4, activaciones BF16; borrador: pesos INT8 (RTN) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos compilados para LLiMa/Modalix (no safetensors ni GGUF cargables) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros. Sobre el se aplica decodificacion especulativa DFlash: un modelo borrador ligero propone varios tokens candidatos que el modelo objetivo verifica en paralelo, aceptando los que coinciden con su distribucion. El paquete incluye tanto el modelo objetivo (INT4/BF16) como el borrador INT8, y ambos deben mantenerse juntos en el mismo directorio padre para que `llima run` los localice.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada; esos datos corresponden a la model card original de Qwen3-8B, no incluida aqui. La innovacion tecnica destacable de este artefacto es el pipeline de compilacion (`compile.sh` + `llima-deploy`) que traduce los checkpoints cuantizados a un formato ejecutable en el acelerador Modalix, con soporte para recompilar a contextos mayores mediante la variable `MAX_NUM_TOKENS`.

## Capacidades

- Generacion de texto autoregresiva en el dispositivo Modalix.
- Aceleracion por decodificacion especulativa DFlash (modelo borrador + objetivo).
- Inferencia en el borde sin GPU dedicada, sobre el acelerador SiMa.ai Modalix.
- API compatible con OpenAI u Ollama mediante el runtime Neat (segun la guia "Serve GenAI Models").
- Integracion con la aplicacion de demostracion GenAI Multimodal Assistant de SiMa.ai.
- Capacidades especificas de razonamiento, codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada (dependen del modelo Qwen3-8B subyacente, cuya model card no se incluye).

## Casos de uso

- Despliegue de un LLM de 8B en dispositivos de borde con acelerador SiMa.ai Modalix: el paquete compilado permite ejecutar generacion de texto sin GPU, usando el runtime Neat y LLiMa, adecuado para entornos con restricciones de energia y espacio.
- Asistentes conversacionales locales de baja latencia: la decodificacion especulativa DFlash ofrece un throughput de generacion 2 a 4 veces superior al modelo estandar, lo que reduce el tiempo por token en dialogos multi-turno dentro del limite de 4.096 tokens.
- Prototipado de APIs compatibles con OpenAI u Ollama en hardware de borde: siguiendo la guia de SiMa.ai se puede exponer el modelo como servicio y conectar clientes existentes sin cambiar el codigo de la aplicacion.
- Demo de asistente multimodal: la aplicacion GenAI Multimodal Assistant de SiMa.ai se puede instalar sobre este paquete para validar flujos de asistente en el dispositivo.
- Evaluacion de tecnicas de decodificacion especulativa: util para investigadores que quieran medir la tasa de aceptacion del borrador y el speedup real en cargas concretas antes de adoptar DFlash en produccion.
- Recompilacion para contextos mayores: equipos que necesiten ventanas de 8.192 tokens pueden recompilar ambos componentes con `MAX_NUM_TOKENS=8192` y desplegar el resultado, manteniendo el mismo flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica un incremento indicativo de throughput de generacion de aproximadamente 2 a 4 veces frente al modelo de decodificacion estandar (Qwen3-8B-GPTQ-a16w4), sin cifras absolutas de tokens por segundo ni resultados de MMLU, HumanEval, GSM8K u otras tareas.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix (acelerador de borde); el modelo no se ejecuta en GPU convencional ni en CPU con este paquete.
- Runtime: SiMa.ai Neat Runtime 0.6.0 o superior, con soporte LLiMa para DFlash.
- Almacenamiento: repositorio de 11,0 GB; se recomienda descargarlo en `/media/nvme/llima/models/`.
- VRAM estimada: no aplica en el sentido convencional; el modelo se ejecuta en la memoria del acelerador Modalix, sin cifras publicadas de memoria requerida.
- GPU recomendadas: no aplica; no es compatible con A100, H100 ni RTX 4090 mediante este paquete.
- Cabe en GPU de consumo: no, el artefacto esta compilado exclusivamente para Modalix.
- Opciones de despliegue: CLI `llima run`, API compatible con OpenAI u Ollama mediante Neat, y la demo GenAI Multimodal Assistant.
- Latencia y throughput: no disponibles en cifras absolutas; solo el rango relativo de 2 a 4 veces sobre el modelo estandar, y unicamente para la fase de decodificacion (no para prefill ni latencia total de la aplicacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3-8B-DFlash-N16-LLiMa-3.0.0 | 8B (objetivo) + borrador | 4.096 (8.192 recompilando) | INT4 pesos / BF16 act. / INT8 borrador | Apache 2.0 | Solo SiMa.ai Modalix con LLiMa |
| Qwen3-8B-GPTQ-a16w4 (simaai) | 8B | No disponible | INT4 pesos / BF16 act. | Apache 2.0 (heredada) | SiMa.ai Modalix, sin DFlash |
| Qwen3-8B estandar | 8B | No disponible en esta ficha | Multiples (BF16, GPTQ, GGUF) | Apache 2.0 | GPU, CPU, llama.cpp, vLLM, etc. |

La comparativa con alternativas de proposito general no esta disponible en la informacion proporcionada; las unicas referencias son las variantes del propio Qwen3-8B publicadas por simaai.

## Limitaciones y advertencias

- El repositorio contiene artefactos compilados para Modalix y no se puede cargar con `transformers.AutoModel`.
- El contexto descargable es de 4.096 tokens; ampliarlo requiere recompilar ambos componentes (objetivo y borrador).
- Dependencia total del ecosistema SiMa.ai: sin dispositivo Modalix ni Neat Runtime 0.6.0 o superior, el modelo no es utilizable.
- El speedup de 2 a 4 veces es indicativo y depende de la aplicacion, la entrada y la tasa de aceptacion del borrador; no se aplica a prefill ni a la latencia total.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas en la informacion proporcionada; deben consultarse en la model card de Qwen3-8B.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar los terminos de los checkpoints fuente de simaai y del modelo Qwen3-8B original.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de consulta, por lo que no hay validacion comunitaria publica de su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/florianvoss/Qwen3-8B-DFlash-N16-LLiMa-3.0.0
- Modelo de decodificacion estandar: https://huggingface.co/simaai/Qwen3-8B-GPTQ-a16w4
- Checkpoint objetivo: https://huggingface.co/simaai/Qwen3-8B-GPTQ-Safetensors
- Checkpoint borrador: https://huggingface.co/simaai/Qwen3-8B-DFlash-b16-RTN-INT8-Safetensors
- Guia de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- GenAI con LLiMa: https://developer.sima.ai/software/genai-llima/
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
