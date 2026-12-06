# gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance

## Resumen

Este repositorio contiene una cuantización del modelo Qwen3.8-Flash-Next, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen y redistribuido aquí por el usuario gostar77 bajo el formato propietario "Radiance" (RAD2). El artefacto pesa 175 GiB y agrupa 51.489 tensores cuantizados a partir del checkpoint original en BF16, con el objetivo de reducir el coste de memoria y almacenamiento manteniendo la fidelidad distribucional respecto al modelo de referencia.

La particularidad técnica es el esquema de cuantización mixto: los expertos enrutados del tronco usan GPTQ U5 en formato trellis para gate/up y GPTQ W5NL con grupo de 64 para down, mientras que diez expertos protegidos, los pesos de visión y los de PLE permanecen en BF16. El bloque MTP (multi-token prediction) se cuantiza a U4/W4NL. El autor publica métricas de divergencia KL y un ranking de tareas (HumanEval, MATH-500, BFCL) frente a otras cuantizaciones del mismo modelo base.

Es relevante para quienes necesitan desplegar Qwen3.8-Flash-Next en hardware con menos VRAM que la requerida por el checkpoint BF16, aceptando una degradación medible pero pequeña. No obstante, requiere el runtime Radiance 2.3.0 o superior con parches específicos, lo que limita su portabilidad a ecosistemas propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con atención y componentes SSM (campo `ssm_inz`), bloque MTP para decodificación especulativa |
| Parametros totales | no disponible (el modelo base Qwen3.8-Flash-Next no publica cifra en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ U5 trellis (gate/up expertos), GPTQ W5NL grupo 64 (down expertos), GPTQ U5 calibrado (attn_qg, ssm_inz), I8 (resto de lineales del tronco), GPTQ U4/W4NL y RTN (bloque MTP), BF16 (PLE, visión, 10 expertos protegidos) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | Radiance RAD2 (formato propietario, 51.489 tensores, 175 GiB); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer MoE con componentes de state space model (referenciados por el tensor `ssm_inz`) y un bloque MTP (multi-token prediction) que habilita decodificación especulativa. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida aquí.

La contribución de este repositorio es exclusivamente de cuantización post-entrenamiento. La calibración se realizó con un dataset propio de 24.816 ficheros RADGRAM2 (grams de calibración) más un subconjunto de 518 grams para el bloque MTP, con seis alias de entrada compartida. La receta combina GPTQ con trellis U5, cuantización W5NL con grupo de 64 y una ruta I8 para el resto de lineales, preservando en BF16 los pesos más sensibles (visión, PLE y diez expertos). El autor incluye un `runtime.patch` contra los commits `2a2b7563` / `e52f8a0b` de Radiance, lo que indica que la inferencia depende de kernels específicos no integrados en versiones anteriores.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable (`enable_thinking` y `reasoning_effort` hasta `xhigh`).
- Generación de código: evaluado en HumanEval con ejecución de tests oficiales sobre la función extraída.
- Razonamiento matemático: evaluado en MATH-500 con comparación de la última respuesta en `\boxed{}`.
- Tool calling / function calling: evaluado en BFCL v3 (llamadas simples) con esquemas JSON Schema.
- Decodificación especulativa mediante bloque MTP (aunque el autor reporta que no está validada: 43/102 tokens aceptados en una prueba corta).
- Capacidades de visión: los pesos de visión se conservan en BF16, lo que sugiere soporte multimodal heredado del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de Qwen3.8-Flash-Next en infraestructura con VRAM limitada: la cuantización a 175 GiB permite servir el modelo en configuraciones con tensor paralelismo (TP=2 en las pruebas del autor) donde el checkpoint BF16 no cabría, a cambio de una divergencia KL de 0,10565 respecto a la referencia.
- Generación de código en pipelines de CI/CD: con un 92,7% en HumanEval (152/164), es adecuado para autocompletar funciones, generar tests o revisar parches, integrándolo vía API compatible con el runtime Radiance.
- Asistencia matemática y resolución de problemas: 84,6% en MATH-500 permite usarlo en herramientas de tutoría o verificación de cálculos paso a paso con modo thinking activado.
- Agentes con tool calling: 89,0% en BFCL simple lo hace viable para orquestación de llamadas a APIs, con esquemas JSON normalizados (`dict`→`object`, `float`→`number`, etc.).
- Investigación en cuantización: el repositorio publica scores, manifiestos y hashes SHA-256, útil como referencia reproducible para comparar recetas de cuantización sobre MoE.
- Evaluación comparativa de runtimes: sirve para validar kernels Radiance 2.3.0+ frente a versiones anteriores (W5 se evaluó en Radiance 1.7.0 por incompatibilidad de kernels).
- Prototipado de decodificación especulativa: aunque el MTP no está validado, el bloque cuantizado permite experimentar con aceptación de draft tokens en entornos controlados.

## Benchmarks y rendimiento

Comparación distribucional contra la referencia BF16 (106.851 posiciones, 64 documentos empaquetados):

| Modelo | KL media | Acuerdo top-1 con BF16 | PPL (ref. BF16: 5,1333) |
|---|---:|---:|---:|
| Este IQ5R | 0,10565 | 92,50% | 5,2482 (+2,24%) |
| StillDeadcode IQR-V4 | 0,11941 | 91,90% | 5,1442 (+0,21%) |

Ranking de tareas (greedy, BF16 KV, sin especulación, thinking xhigh, tope 4.096 tokens):

| Modelo | HumanEval | MATH-500 | BFCL simple | Media macro | Runtime |
|---|---:|---:|---:|---:|---|
| Este IQ5R | 152/164 (92,7%) | 423/500 (84,6%) | 356/400 (89,0%) | 88,8% | Radiance combined-466-469 |
| StillDeadcode IQR-V4 | 151/164 (92,1%) | 420/500 (84,0%) | 358/400 (89,5%) | 88,5% | Radiance combined-466-469 |
| W5 | 149/164 (90,9%) | 421/500 (84,2%) | 355/400 (88,8%) | 87,9% | Radiance v1.7.0 |

Los intervalos bootstrap al 95% se solapan en todas las tareas y en la media macro, por lo que el orden por estimación puntual no constituye un ranking separado. Este IQ5R alcanzó el tope de 4.096 tokens en 15/164 respuestas de HumanEval y 42/500 de MATH.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 175 GiB; con overhead de runtime y KV cache en BF16, se necesita un mínimo de ~192-200 GiB de memoria agregada, distribuida mediante tensor paralelismo.
- GPU recomendadas: el autor usa TP=2, lo que encaja con 2× H100 80 GB, 2× A100 80 GB o 2× H200. No cabe en una sola GPU de 80 GB.
- Consumer GPU: no es viable en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta; requeriría al menos 6-8 GPUs consumer de 24 GB con TP, algo no documentado.
- Despliegue: exclusivamente mediante el runtime Radiance 2.3.0+ con el `runtime.patch` incluido (o la implementación `e52f8a0b`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de ejecución relativos al build del runtime.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | HumanEval | MATH-500 | BFCL simple | Licencia | Runtime |
|---|---|---:|---:|---:|---:|---|---|
| Este IQ5R | Radiance RAD2 | 175 GiB | 92,7% | 84,6% | 89,0% | qwen-community-1.0 | Radiance 2.3.0+ |
| StillDeadcode IQR-V4 | Radiance | no disponible | 92,1% | 84,0% | 89,5% | no disponible | combined-466-469 |
| W5 (gostar77) | Radiance | no disponible | 90,9% | 84,2% | 88,8% | qwen-community-1.0 | Radiance 1.7.0 |

Las tres alternativas derivan del mismo Qwen3.8-Flash-Next y comparten limitaciones de runtime. La comparación con modelos de otros ecosistemas (por ejemplo, cuantizaciones GGUF o AWQ estándar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: sin Radiance 2.3.0+ y el parche correspondiente, el modelo no es servible; no hay conversión a GGUF, safetensors estándar ni compatibilidad con vLLM.
- El bloque MTP no está validado: la prueba corta mostró 43/102 tokens de draft aceptados y una respuesta distinta respecto a la ruta sin especulación; no debe asumirse paridad.
- Divergencia distribucional medible: +2,24% de perplejidad y 92,50% de acuerdo top-1 frente a BF16; en tareas de razonamiento largo puede acumular errores.
- Tope de generación: 15/164 y 42/500 respuestas truncadas a 4.096 tokens en HumanEval y MATH respectivamente, lo que sugiere que prompts complejos requieren mayor ventana o configuración ajustada.
- Licencia qwen-community-license-1.0: impone restricciones de uso comercial y redistribución que deben revisarse antes de producción; el repositorio la etiqueta como `other`.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe más allá del inglés implícito en los benchmarks.
- Sesgos y alucinaciones: no se reportan evaluaciones de sesgo ni de factualidad; hereda los del modelo base sin mitigaciones adicionales.
- Repositorio con 0 descargas y 5 likes: no hay validación comunitaria independiente de las métricas publicadas.
- Los intervalos de confianza bootstrap se solapan entre los tres modelos comparados, por lo que las diferencias de ranking no son estadísticamente significativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Dataset de calibración: https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams
- Calibración MTP: https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams/tree/main/mtp-draft-calibration
- Alternativa StillDeadcode IQR-V4: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- Alternativa W5: https://huggingface.co/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-bf16ple
- Licencia: https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance/blob/main/LICENSE
