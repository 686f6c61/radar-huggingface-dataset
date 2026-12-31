# darioooooo0o/unispec-v1

## Resumen

`unispec-v1` (version `v1.1`, apodada `60B` CPC Prior) es un modelo de decodificacion especulativa universal desarrollado por el usuario de Hugging Face `darioooooo0o`, publicado dentro del ecosistema del proyecto UniSpec. No es un modelo de lenguaje generativo al uso, sino un *drafter* o prior que predice tokens candidatos para acelerar la inferencia de un modelo objetivo sin leer ninguno de sus pesos: no accede a `embed_tokens`, `lm_head` ni a capas internas.

El modelo ocupa 51.419.010 parametros (aproximadamente 51,4 M) en un repositorio de 0,4 GB, y en tiempo de ejecucion usa pesos W8A16 de 48 MB, con un consumo total estimado de unos 530 MB de VRAM incluyendo buffers CUDA y adaptadores online, frente a los aproximadamente 2,2 GB de Native MTP. Es agnostico al modelo objetivo (Dense, MoE, GDN, VLM, SSM/Liquid, LoRAs y cuantizaciones BF16, FP8, AWQ, NVFP4 o GGUF) y al motor de inferencia (vLLM V1, SGLang, HuggingFace, llama.cpp y Strata).

Su relevancia actual radica en que permite aplicar decodificacion especulativa sin entrenar un drafter especifico por modelo y sin cargar pesos adicionales del objetivo, con aprendizaje online que mejora la tasa de aceptacion (`τ`) durante la propia ejecucion. Segun la model card, la version v1.1 reporta una mejora de `+0.23` a `+0.74 τ` en arranque en frio respecto a v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa universal ("universal-drafter", CPC prior con lookahead `t+2..t+4`); arquitectura interna no disponible |
| Parametros totales | 51.419.010 (aproximadamente 51,4 M) en pesos completos; 48 MB en runtime W8A16 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 en runtime; compatible con objetivos BF16, FP8, AWQ, NVFP4 y GGUF |
| Idiomas soportados | No disponibles |
| Licencia | UniSpec Community & Enterprise Weights License (v1.1), etiquetada como `other` / `unispec-weights-1.1` |
| Formato de pesos | `safetensors` (`model.safetensors`, SHA-256 `3f45b6a8651dae92050b187024c8a9828cbd833b4e2bcfe4a664a2128f8f4e7f`) |

## Arquitectura y entrenamiento

`unispec-v1` es un modelo auxiliar de decodificacion especulativa que actua como prior universal: propone secuencias de tokens candidatos que el modelo objetivo verifica en paralelo. La model card indica que la version v1.1 se ha entrenado con `60B` tokens unicos e incorpora un mecanismo de lookahead CPC `t+2..t+4`. El diseno clave es que el drafter nunca lee los pesos del objetivo (`embed_tokens`, `lm_head` ni capas internas), lo que permite reutilizarlo entre modelos de distinta familia y arquitectura sin reentrenamiento.

El sistema incluye adaptadores online de aprendizaje durante la inferencia ("self-learning"): la tasa de aceptacion mejora a medida que el modelo observa las peticiones reales, de modo que el rendimiento en la peticion 0 (cold start) puede ser inferior al de regimen. En la model card se cita, como ejemplo, que en `Qwen4-35B` con salida JSON alcanza un `τ` de 3,17 frente a 3,05 de Native MTP (2,6 GB) en la primera peticion. No hay informacion disponible sobre la composicion del dataset de entrenamiento, el uso de RLHF/DPO ni la arquitectura interna exacta del drafter.

## Capacidades

- Prediccion de tokens candidatos para decodificacion especulativa con `num_speculative_tokens` configurable (el ejemplo de la model card usa `k = 5`).
- Funcionamiento sin pesos del modelo objetivo: no depende de embeddings, `lm_head` ni representaciones internas del target.
- Independencia de arquitectura del objetivo: Dense, MoE, GDN, VLM, SSM/Liquid y LoRAs.
- Independencia de la cuantizacion del objetivo: BF16, FP8, AWQ, NVFP4 y GGUF.
- Aprendizaje online durante la inferencia (adaptadores por peticion, con mejora de `τ`).
- Integracion con vLLM V1 (0.36+), SGLang, HuggingFace, llama.cpp (CUDA, Vulkan 1.1 y Metal) y Strata.
- Soporte de ejecucion multi-GPU con `TP = 2..8`.
- Kernels CUDA nativos precompilados para `sm_80/86/89/90/100/120` en un wheel abi3 para Python 3.11+.
- HUD opcional con grafica en vivo de `τ` y tokens por segundo, y utilidad `unispec bench` para barrido de concurrencia.
- No es un modelo de generacion de texto, codigo, matematicas ni vision por si mismo: su unica salida es la propuesta de borradores para el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: configurar `--speculative-config '{"method": "unispec", "num_speculative_tokens": 5}'` en `vllm serve` para reducir la latencia por token de modelos Dense o MoE sin entrenar un drafter a medida.
- Despliegue multi-modelo con un unico drafter: al no leer pesos del objetivo, el mismo artefacto de 48 MB sirve para varios modelos servidos en paralelo, lo que simplifica la gestion de memoria frente a mantener un MTP por modelo.
- Servicio en GPU de gama consumer: con aproximadamente 530 MB de VRAM adicionales frente a unos 2,2 GB de Native MTP, es adecuado para entornos donde la memoria es limitada (por ejemplo, modelos AWQ o GGUF en RTX 4090).
- Inferencia en estaciones de trabajo sin CUDA: la compatibilidad con llama.cpp en Vulkan 1.1 y Metal permite usar la decodificacion especulativa en GPUs Apple o entornos AMD.
- Despliegue en clusters con tensor parallelism: soporte de `TP = 2..8` para servir modelos de mayor tamano en varias GPU y mantener el beneficio de la decodificacion especulativa.
- Evaluacion y benchmarking interno: usar `unispec bench` con SSE de tokens por segundo y barrido de concurrencia (`--concurrency 1,8`) para medir la ganancia real de `τ` y de throughput antes de llevarlo a produccion.
- Escenarios de salida estructurada: la model card reporta mejoras concretas en tareas JSON, un caso frecuente en extraccion de datos, function calling y pipelines de agentes.
- Experimentacion academica: al ser de codigo y pesos abiertos para uso personal y de investigacion, sirve como base para estudiar el aprendizaje online de drafters universales.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la model card son comparativas internas de la version v1.1 frente a v1.0 y frente a Native MTP en un caso concreto (JSON en `Qwen4-35B`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es un LM generativo.

| Metrica | unispec-v1 (v1.1) | unispec v1.0 (`25B`) | Native MTP (`2.6 GB`) |
|---|---|---|---|
| Mejora de `τ` en arranque en frio | `+0.23` a `+0.74 τ` frente a v1.0 | referencia | no disponible |
| `τ` en `Qwen4-35B`, salida JSON, peticion 0 | 3,17 | no disponible | 3,05 |
| VRAM de runtime | aproximadamente 530 MB | no disponible | aproximadamente 2,2 GB |
| Pesos en runtime | 48 MB (W8A16) | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible para tareas de lenguaje estandar.

## Requisitos de hardware

- VRAM adicional para inferencia: aproximadamente 530 MB en total, incluyendo 48 MB de pesos W8A16, buffers CUDA y adaptadores online; sumar a la memoria del modelo objetivo.
- GPUs con kernels precompilados: arquitecturas CUDA `sm_80/86/89/90/100/120` (A100, H100, RTX 3090, RTX 4090, Blackwell), con CUDA 12 o 13 y Python 3.11+.
- Uso en GPU consumer: si, el drafter cabe sobradamente en cualquier GPU moderna; la viabilidad depende del modelo objetivo y de su cuantizacion.
- Despliegue sin NVIDIA: llama.cpp con Vulkan 1.1 o Metal.
- Motores soportados: vLLM V1 (0.36+), SGLang, HuggingFace, llama.cpp y Strata; instalacion mediante wheel `unispec-1.0.0-cp311-abi3-manylinux_2_34_x86_64.whl` sin compilador.
- Multi-GPU: compatible con tensor parallelism de 2 a 8.
- Latencia y throughput: no se publican cifras absolutas de tok/s; solo la ganancia en `τ` descrita en la tabla anterior. La utilidad `unispec bench` permite medirlo en el entorno propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| unispec-v1 (v1.1) | 51,4 M (48 MB runtime) | no disponible | `τ` de 3,17 en JSON sobre `Qwen4-35B`, peticion 0 | UniSpec Community & Enterprise Weights License v1.1 | safetensors |
| Native MTP (referencia de la model card) | no disponible | no disponible | `τ` de 3,05 en JSON sobre `Qwen4-35B`, peticion 0 | no disponible | no disponible |
| unispec v1.0 (`25B`) | no disponible | no disponible | `0,23` a `0,74 τ` por debajo de v1.1 | UniSpec Community & Enterprise Weights License | safetensors |
| Drafters especificos por modelo (por ejemplo, EAGLE o Medusa) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas externas (EAGLE, Medusa u otros drafters) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: no genera texto, codigo ni respuestas por si mismo; requiere un modelo objetivo y un motor compatible.
- La tasa de aceptacion (`τ`) depende del modelo objetivo y del tipo de tarea; la model card solo reporta un escenario concreto (JSON sobre `Qwen4-35B`).
- Los adaptadores online implican que el rendimiento en la primera peticion (cold start) puede ser menor que en regimen, y no se documenta el coste de actualizacion de los adaptadores.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion, porque el modelo no produce textos finales.
- Licencia con restricciones: uso gratuito para fines personales, academicos, proyectos open source y empresas internas con ingresos y financiacion inferiores a 50 millones de dolares; se permite una evaluacion empresarial de 30 dias no productiva; el uso comercial en produccion o como servicio publico de inferencia por parte de organizaciones que superen ese umbral requiere licencia de pago.
- No se documentan estimaciones de latencia ni throughput absolutos en tokens por segundo.
- El proyecto tiene un autor individual y 91 descargas en el momento de la consulta: el soporte y la madurez en produccion estan por validar.
- El modelo depende del ecosistema UniSpec (wheel y utilidades del repositorio de GitHub); no hay informacion sobre compatibilidad con versiones futuras de vLLM o SGLang.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/unispec-v1
- Repositorio GitHub de UniSpec: https://github.com/riceharvest/unispec
- Pagina del proyecto: https://riceharvest.github.io/unispec/
- Documentacion de serving: https://github.com/riceharvest/unispec/blob/main/docs/SERVING.md
- Guia AGENTS.md: https://github.com/riceharvest/unispec/blob/main/AGENTS.md
- Wheel v1.0.0: https://github.com/riceharvest/unispec/releases/download/v1.0.0/unispec-1.0.0-cp311-abi3-manylinux_2_34_x86_64.whl
- Licencia: https://huggingface.co/darioooooo0o/unispec-v1/blob/main/LICENSE
- Modelo objetivo de ejemplo en la documentacion: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- CloudRift (proveedor de computo y benchmarking): https://www.cloudrift.ai/
- Contacto y autor en X: https://x.com/imdariotoo
