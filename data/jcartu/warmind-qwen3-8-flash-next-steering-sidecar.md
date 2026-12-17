# jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar

## Resumen

WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar es un artefacto auxiliar de 967,7 KiB publicado por el usuario jcartu dentro del ecosistema WARMIND. No es un modelo generativo completo, sino un sidecar de steering de baja graduacion (rango 2) que se inyecta en el flujo de atencion de Qwen3.8-Flash-Next para modular el comportamiento del modelo base sin necesidad de reentrenarlo.

El sidecar contiene 96 tensores distribuidos en 48 capas (layers.0 a layers.47), con una base ortonormal FP32 de rango 2 por capa (`float32[2, 2560]`) y un escalar de fuerza (`float32[]`). Se usa junto con el runtime Flare de NVIDIA (hyperflare-inference) y la herramienta `ignition export` para generar nucleos DUO personalizados del modelo base, permitiendo activar o desactivar el steering por peticion mediante el parametro `core_parameters.steering_scale`.

Su relevancia es de nicho: sirve para quien despliega Qwen3.8-Flash-Next en GPUs SM120 (Blackwell) con Flare y necesita exportar checkpoints con longitudes de contexto personalizadas, paralelismo tensorial ajustado o destinos SM103/SM121. El sidecar es el mismo que se incrusta en el nucleo preconstruido `jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de steering de rango 2 sobre capas de atencion de un transformer (Qwen3.8-Flash-Next) |
| Parametros totales | No aplica (artefacto de 96 tensores; 990.928 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base y de la exportacion; el README menciona YaRN 512K como caso de exportacion) |
| Tipos de cuantizacion | No disponible (el sidecar es FP32; el modelo base admite NVFP4/MXFP8 segun los checkpoints referenciados) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (`warmind-qwen38-v1.2-steering.safetensors`) |

## Arquitectura y entrenamiento

El sidecar no es un modelo entrenado de forma autonoma, sino un conjunto de parametros de steering de baja graduacion aplicados sobre la salida de atencion de 48 capas del modelo base Qwen3.8-Flash-Next. Cada capa almacena una base ortonormal FP32 de forma `[2, 2560]` y un escalar de fuerza. El pie de dispositivo por capa es de 20,0 KiB (20.484 bytes), replicado en cada rango de paralelismo tensorial, sin colectivos adicionales en la ruta de steering.

El mecanismo de aplicacion se integra en Flare (hyperflare-inference) mediante el soporte de `core_parameters` fusionado en el PR NVIDIA/hyperflare-inference#505 (Flare >= v0.4.4, commit 85de9eae). El sidecar se inyecta durante la exportacion con `ignition export --steering-sidecar` y se activa en inferencia con `core_parameters.steering_scale`. El README documenta verificaciones en SM120 con TP1/TP2/TP4, kernel Triton fusionado de steering y compresion de KV en GPU (GKV1), con aislamiento de cache de prefijo por escala (0 tokens cruzados entre escalas en un prompt de 9.922 tokens) y paridad en lotes mixtos (8/8 con C=8).

## Capacidades

- Modulacion del comportamiento del modelo base Qwen3.8-Flash-Next mediante un escalar de steering por peticion (`steering_scale` de 0.0 a 1.0).
- Con `steering_scale = 0.0` (o omitido) se preserva el comportamiento stock sin steering; con `1.0` se aplica el steering completo WARMIND.
- Aislamiento de cache de prefijo parametrizado por escala para evitar contaminacion entre peticiones con distinta escala.
- Compatibilidad con exportacion de nucleos DUO personalizados: longitudes de contexto custom, YaRN 512K, paralelismo tensorial o concurrencia a medida, checkpoints NVFP4 no-CSF y destinos SM103/SM121.
- Soporte de lotes mixtos con paridad respecto a ejecuciones individuales.
- No es un modelo de generacion de texto por si mismo: hereda las capacidades de Qwen3.8-Flash-Next (pipeline image-text-to-text segun los metadatos) cuando se combina con el modelo base.

## Casos de uso

- Exportacion de nucleos DUO personalizados: un equipo que necesite servir Qwen3.8-Flash-Next con una longitud de contexto distinta a la stock (por ejemplo, YaRN 512K) puede aplicar el sidecar con `ignition export --steering-sidecar` y obtener un nucleo con el steering ya incrustado, sin reentrenar.
- Despliegue en GPUs SM120 (Blackwell): el sidecar esta verificado en SM120 con TP1/TP2/TP4 y kernel Triton fusionado, por lo que es adecuado para entornos de produccion sobre esa generacion de hardware.
- Control de comportamiento por peticion en una API compatible con OpenAI: mediante `core_parameters.steering_scale` se puede alternar entre comportamiento stock (0.0) y steering completo (1.0) sin recargar el modelo, util para A/B testing de politicas de respuesta.
- Servicio con cache de prefijo en prompts largos: el aislamiento de cache por escala (verificado en un prompt de 9.922 tokens) permite reutilizar prefijos sin mezclar estados entre peticiones con distinta configuracion de steering.
- Evaluacion comparativa de refusals: el README reporta 90/100 refusals con steering 0.0 frente a 0/100 con steering 1.0 en un chequeo de 100 prompts, lo que permite usar el sidecar para estudiar y ajustar la tasa de rechazo del modelo base.
- Integracion en pipelines de investigacion sobre interpretabilidad: al ser un artefacto de 967,7 KiB con 96 tensores y bases ortonormales por capa, es facil de versionar, auditar y distribuir junto con recetas de exportacion reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README incluye verificaciones funcionales del sidecar (tasas de refusal 90/100 vs 0/100, aislamiento de cache de prefijo 0/9.922 tokens cruzados, paridad de lotes mixtos 8/8, delta A/A de 0.0 y desplazamiento maximo de logprob de 1.37 a 2.18 entre escalas 0.0 y 1.0), pero no resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM del sidecar: 20,0 KiB (20.484 bytes) de buffer persistente por capa steerida, replicado en cada rango de paralelismo tensorial; el coste total es despreciable frente al modelo base.
- VRAM del modelo base: no disponible en la informacion proporcionada; depende de Qwen3.8-Flash-Next y de la cuantizacion (se referencian checkpoints NVFP4/MXFP8).
- GPUs recomendadas: SM120 (Blackwell) es el objetivo verificado (TP1/TP2/TP4); el README menciona exportacion para destinos SM103 y SM121.
- Cabe en GPU consumer: no disponible; la verificacion documentada es sobre SM120, sin datos de RTX 4090 u otras consumer.
- Opciones de despliegue: Flare (hyperflare-inference) >= v0.4.4, con `ignition export --steering-sidecar` para generar el nucleo y servidor compatible con `/v1/chat/completions`; requiere aplicar parches de `hyperflare-recipes` segun la version de Flare (v0.5.0, main post-#155 o v0.4.4 legacy).
- Latencia y throughput: no disponibles; el README indica cero colectivos adicionales de paralelismo tensorial en la ruta de steering y un kernel Triton fusionado en SM120.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (sidecars de steering de baja graduacion para Qwen3.8-Flash-Next en Flare).

## Limitaciones y advertencias

- El sidecar no es un modelo autonomo: sin el modelo base Qwen3.8-Flash-Next y el runtime Flare no genera texto ni realiza inferencia.
- Requiere aplicar parches especificos de `hyperflare-recipes` que dependen de la version de Flare (v0.5.0, main post-#155 o v0.4.4 legacy); una version no emparejada puede impedir la carga o el steering.
- El soporte de `core_parameters` en Flare solo esta disponible desde v0.4.4 (merge commit 85de9eae); versiones anteriores no lo reconocen.
- La licencia es qwen-community-license-1.0, derivada de Qwen/Qwen3.8-Flash-Next; las restricciones de uso comercial del modelo base aplican al conjunto.
- El repositorio contiene unicamente los 96 tensores de steering y no incluye pesos del modelo base ni checkpoints LiL-1.0, por lo que no es desplegable por si solo.
- Los datos de rendimiento publicados son verificaciones funcionales del autor (tasas de refusal, aislamiento de cache, paridad de lotes), no benchmarks estandar reproducibles de forma independiente.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint base alternativo: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- Nucleo DUO preconstruido: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub WARMIND: https://github.com/jcartu/WARMIND
- GitHub del autor: https://github.com/jcartu
- Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- PR de soporte core_parameters: https://github.com/NVIDIA/hyperflare-inference/pull/505
- Recetas hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- PR de recetas: https://github.com/local-inference-lab/hyperflare-recipes/pull/108
- Parche v0.5.0: https://github.com/jcartu/WARMIND/blob/main/patches/flare/steering-sidecars-v050.patch
- Parche post-#155: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202/blob/main/qwen38-steering-sidecar-with155.patch
- Parche v0.4.4: https://github.com/jcartu/WARMIND/blob/main/patches/flare/qwen38-steering-sidecar-v044.patch
- Verificacion lil-bench: https://docker.local-inference-lab.ai/bench/runs/SZr0pLhrh6uI
