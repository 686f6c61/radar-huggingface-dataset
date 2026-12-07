# ildargiv/Qwen4-35B-A3B-Basalt-sm86-3060-12gb

## Resumen

Qwen4-35B-A3B-Basalt-sm86-3060-12gb es un artefacto de inferencia empaquetado en formato `.basalt` para el motor Basalt, derivado del modelo Qwen4-35B-A3B de Alibaba Qwen. No se trata de un modelo entrenado desde cero, sino de una conversion del GGUF `UD-Q4_K_M` publicado por unsloth, a la que se han anadido los tensores MTP (multi-token prediction) extraidos del repositorio original en BF16. El autor, ildargiv, lo publica como un pack listo para ejecutar en una unica GPU consumer NVIDIA RTX 3060 de 12 GB (arquitectura Ampere, `sm_86`) bajo Windows.

El modelo subyacente es un transformer de tipo mixture-of-experts con 35 000 millones de parametros totales y 3000 millones activos por token (denominacion A3B), lo que permite un regimen de computo por token relativamente bajo a pesar del tamano total del modelo. El pack incorpora un drafter MTP que habilita decodificacion especulativa, con la que el autor reporta ganancias de throughput de entre el 20 % y el 60 % segun el tipo de salida.

Su relevancia practica es que demuestra que un MoE de 35B en cuantizacion Q4_K_M puede servirse en una GPU de 12 GB repartiendo expertos entre VRAM y RAM del sistema, con velocidades de decodificacion superiores a 50 tok/s en hardware modesto. Es un artefacto de conveniencia, no una release oficial de Qwen ni de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con drafter MTP para decodificacion especulativa |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | 16K estable en el host de referencia; 32K puede activar el guard de RAM del motor |
| Tipos de cuantizacion | UD-Q4_K_M (unica incluida en el pack) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); motor y herramientas MIT |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt, 33.65 GiB, 15 secciones) |
| Tamano del repo | 36.1 GB |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) + tensores MTP de Qwen/Qwen4-35B-A3B |
| Motor de inferencia | Basalt 0.6.2, fork `sm_86` de ildargiv |
| Plataforma de referencia | Windows 10 19045, CUDA 13.0.48, driver 616.92 |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B parametros totales de los que solo 3B se activan por token, lo que reduce el coste computacional por token a un orden comparable a un modelo denso de 3B, manteniendo la capacidad representacional de un modelo mucho mayor. El pack no modifica los pesos del modelo base: parte del GGUF `UD-Q4_K_M` de unsloth y le anade 31 tensores MTP en BF16 procedentes del repositorio oficial de Qwen, que actuan como drafter para decodificacion especulativa.

La conversion se realizo con la herramienta `tools/convert/convert.py` del motor Basalt, con las opciones `--no-vision --no-draft --mtp-source <dir> --compat-bf16`, generando un artefacto de 15 secciones. El autor advierte que los packs autoconvertidos son mas lentos que los oficiales de Basalt. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO, ya que la model card del pack no los documenta y se remite al modelo base.

## Capacidades

- Generacion de texto en modo conversacional, prosa y salida estructurada (JSON), con rendimiento medido distinto para cada regimen.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B; el pack no altera estas capacidades, solo el formato y el motor de ejecucion.
- Decodificacion especulativa mediante drafter MTP, configurable con el parametro `--spec` (valores 0 a 8; el autor recomienda 2).
- Soporte de KV cache en int8 (`--kv int8`), que reduce el consumo de memoria de contexto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de vision: deshabilitado explicitamente en la conversion (`--no-vision`).
- Tool calling y function calling: no documentado en la model card del pack.
- Modo thinking o etiquetas think: no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en GPU consumer de 12 GB: el pack esta disenado para ejecutarse en una RTX 3060 con 32 GB de RAM, repartiendo expertos entre VRAM (7.4 GiB, 39 %) y RAM (11.4 GiB, 61 %) durante la decodificacion. Es adecuado para desarrolladores que quieren probar un MoE de 35B sin acceso a GPUs de datacenter.
- Generacion de JSON y salidas estructuradas: el regimen `decode struct` alcanza 83.6 tok/s con `spec 2`, lo que lo hace util para pipelines que producen respuestas parseables (extraccion de campos, clasificacion con esquema, generacion de configuraciones).
- Asistentes conversacionales locales: con 56.1 tok/s en conversacion y KV cache int8, permite mantener dialogos multi-turno en una maquina de escritorio con contexto de hasta 16K tokens.
- Prototipado y evaluacion de modelos Qwen4 sin infraestructura cloud: al ser un artefacto listo para ejecutar con `basalt.exe serve`, sirve para validar prompts y flujos antes de escalar a despliegues mayores.
- Prefill de contextos largos: el motor reporta 2183 tok/s en prefill de 16K, adecuado para tareas de resumen o analisis de documentos de hasta esa longitud en hardware modesto.
- Pruebas de decodificacion especulativa: el pack incluye barrido de `spec` (1, 2, 3, 4, 8) con resultados medidos, lo que lo convierte en un banco de pruebas para estudiar el equilibrio entre draft y aceptacion en GPUs Ampere consumer.
- Despliegue en Windows sin contenedores: el zip portable incluye motor, `serve/`, `configs/` y `scripts/`, lo que simplifica entornos de desarrollo Windows donde Docker o WSL no estan disponibles.

## Benchmarks y rendimiento

Mediciones del autor con Basalt 0.6.2 (fork `sm_86`), n=1 por celda, sobre RTX 3060 12 GB + Xeon E5-2673 v3 + 32 GB DDR4, Windows 10, CUDA 13.0.48, `kv int8`, `--ram-reserve-mib 512`:

| Test | spec 2 (recomendado) | spec 0 (baseline) |
|---|---:|---:|
| Decode conversacional | 56.1 tok/s | 43.9 tok/s |
| Decode estructurado (JSON) | 83.6 tok/s | 51.9 tok/s |
| Decode prosa | 61.3 tok/s | 51.5 tok/s |
| Prefill 16K (motor) | 2183 tok/s | 2165 tok/s |

Barrido de `spec` (conversacional / estructurado / prosa, tok/s):

| spec | Conv | Struct | Prosa |
|---:|---:|---:|---:|
| 1 | 48.5 | 53.7 | 51.8 |
| 2 | 56.1 | 83.6 | 61.3 |
| 3 | 54.2 | 84.7 | 61.0 |
| 4 | 32.3 | 79.2 | 57.6 |
| 8 | 57.3 | 79.2 | 59.0 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones de throughput del motor, no de calidad.

## Requisitos de hardware

- VRAM: 7.4 GiB ocupados durante la decodificacion en el reparto medido (39 % de los expertos); el resto de expertos (11.4 GiB, 61 %) reside en RAM del sistema. El pack completo ocupa 33.65 GiB en disco.
- RAM del sistema: 32 GB recomendados; el autor indica que 16K de prefill es estable con 32 GB y que 32K puede activar el guard de RAM del motor.
- GPU de referencia: NVIDIA RTX 3060 12 GB (GA106, Ampere, `sm_86`). El build esta compilado especificamente para `sm_86`, por lo que otras arquitecturas requeririan recompilar el motor.
- CPU: el pool de expertos en RAM se ejecuta en AVX2; el Xeon E5-2673 v3 no dispone de AVX-512 y el autor lo senala como limitacion del host.
- Cabe en GPU consumer: si, en RTX 3060 12 GB y presumiblemente en GPUs Ampere con >=12 GB; no se documentan pruebas en otras GPUs.
- Opciones de despliegue: exclusivamente el motor Basalt (fork `sm_86`), con `basalt.exe serve` y configuracion `configs/one-3060-32gb-mtp.json`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este artefacto `.basalt`.
- Latencia y throughput: ver tabla de benchmarks; 56.1 tok/s en conversacion y 2183 tok/s en prefill de 16K con `spec 2`.
- Dependencias de runtime: CUDA 13 (`cublas64_13.dll`, `cublasLt64_13.dll`) y VC++ 2015-2022 x64.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-sm86-3060-12gb (este pack) | 35B | 3B | 16K estable | `.basalt` | Apache-2.0 | Optimizado para RTX 3060 12 GB con motor Basalt |
| unsloth/Qwen4-35B-A3B-GGUF (base del pack) | 35B | 3B | no disponible | GGUF | Apache-2.0 | Mismo modelo en cuantizacion UD-Q4_K_M; requiere motor compatible con GGUF (llama.cpp, etc.) |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | safetensors (BF16) | Apache-2.0 | Pesos completos; requiere hardware de mayor capacidad |

No se dispone de datos de rendimiento comparables entre estos tres artefactos en la informacion proporcionada, ya que las mediciones del pack corresponden exclusivamente al motor Basalt sobre RTX 3060.

## Limitaciones y advertencias

- Artefacto no oficial: el autor indica explicitamente que no es una release oficial de Qwen ni de Basalt; los packs autoconvertidos son mas lentos que los oficiales del motor.
- Mediciones n=1 por celda: los numeros de throughput son observaciones puntuales, no garantias; no hay repeticiones ni intervalos de confianza.
- Contexto limitado en la practica: 16K estable con 32 GB de RAM; 32K puede fallar por el guard de memoria del motor salvo que se reduzca `--ram-reserve-mib` o se use `--mmap-experts`.
- Dependencia de plataforma: build `sm_86` especifico de Ampere; no funcionara en GPUs de otras arquitecturas sin recompilar. El host de referencia es Windows 10, sin documentacion de otros sistemas.
- Limitaciones del fork: el autor senala fallbacks sin fusionar en la cola MoE y `mid_chain` del build `sm_86`, que afectan al rendimiento.
- Vision deshabilitada: la conversion se hizo con `--no-vision`, por lo que el pack no procesa imagenes aunque el modelo base pudiera tener esa capacidad.
- Idiomas no documentados: no hay informacion sobre cobertura linguistica en la model card del pack; conviene remitirse al modelo base.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un artefacto de cuantizacion Q4_K_M, puede presentar degradacion adicional respecto al modelo en BF16.
- Licencia: Apache-2.0 permite uso comercial de los pesos, pero el motor Basalt y el fork se distribuyen bajo MIT con sus propios terminos; verificar el repositorio del fork antes de un despliegue en produccion.
- Sin soporte de tool calling ni modo thinking documentado en este pack; no asumir estas capacidades sin validacion previa.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ildargiv/Qwen4-35B-A3B-Basalt-sm86-3060-12gb
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork del motor Basalt para sm_86: https://github.com/ildargiv/basalt-3060-12gb
- Motor Basalt original: https://github.com/jesdga95/basalt
- Release del motor (v0.6.2-sm86-win64-r2): https://github.com/ildargiv/basalt-3060-12gb/releases/tag/v0.6.2-sm86-win64-r2
- Sitio del proyecto: https://ildargiv.github.io/basalt-3060-12gb/
- Benchmark flight log: https://github.com/ildargiv/rtx3060-strata-tuning/blob/main/journal/entries/010.md
