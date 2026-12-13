# loom-draft/unsloth-Qwen3.5-9B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-9B-GGUF`, concretamente la cuantizacion `Qwen3.5-9B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune: es un artefacto de empaquetado orientado al ecosistema AMD Loom, generado con el flujo de trabajo `loom-skills`, que permite servir el modelo sobre GPUs AMD concretas mediante `loom-serve`.

El modelo subyacente es Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text con 9.000 millones de parametros y una ventana de contexto nativa de 262.144 tokens, segun se recoge en la propia tarjeta del paquete. El paquete Loom anade perfiles de servicio especificos por GPU (Strix Halo, Radeon AI PRO R9700, gfx1201 de 16 GB, Radeon 890M y Radeon 860M) con presupuestos de memoria y limites de tokens por peticion preajustados.

La relevancia de este artefacto es de infraestructura mas que de modelado: permite ejecutar un modelo de 9B con contexto largo y vision sobre hardware AMD consumer y profesional usando decodificacion especulativa (`dflash`, `speculative-decoding`) y un backend ROCm propio, sin necesidad de convertir pesos ni de reescribir el pipeline de inferencia. La licencia es MIT y el repositorio tiene un tamano de 0,0 GB, lo que sugiere que los pesos no estan alojados en el repo sino que se materializan al hacer `loom-fetch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B, multimodal image-text-to-text) |
| Parametros totales | 9B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; limite por peticion segun GPU: 87.040 tokens en gfx1201 16 GB, 40.960 tokens en Radeon 890M y 860M |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.5-9B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Pipeline | image-text-to-text |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151), Radeon AI PRO R9700 (gfx1201, 32 GB), gfx1201 16 GB (RX 9070 XT, RX 9070), Radeon 890M (gfx1150), Radeon 860M (gfx1152) |
| Runtime | `hrx-loom[hf]==0.2.0` (`loom-fetch`, `loom-serve`) sobre ROCm |
| Decodificacion especulativa | si (`speculative-decoding`, `dflash`) |
| Tamano del repo | 0,0 GB (pesos no alojados; se materializan con `loom-fetch`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-9B: la tarjeta del paquete Loom solo declara el pipeline `image-text-to-text`, el tamano de 9B y la ventana de contexto de 262.144 tokens. No se detallan numero de capas, tipo de atencion, composicion del dataset de entrenamiento, numero de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se especifica si el modelo emplea etiquetas think para modo de razonamiento, aunque el pipeline multimodal y el contexto largo son compatibles con las generaciones recientes de la familia Qwen.

La innovacion tecnica destacable de este artefacto no esta en el modelo sino en el empaquetado: el paquete incluye programas `.loom` precompilados y presets de servicio por GPU que fijan `--memory_bytes`, `--state_slab_bytes`, `--weight_slab_bytes` y `--pool_backing` (fijo o elastico). Ademas incorpora decodificacion especulativa mediante `dflash`, con conjuntos de referencia (`loom-reference-set`) y objetivo (`loom-target-set`) declarados en los tags, lo que sugiere un esquema de draft model o verificacion especulativa gestionado por el runtime. El flag `completion_spin_ns=4294967295` habilita espera activa de las finalizaciones de GPU, y las mediciones de rendimiento de la tarjeta se tomaron con esa configuracion.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de hasta 262.144 tokens.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`): entrada de imagenes acompanadas de instrucciones en lenguaje natural.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-9B.
- Decodificacion especulativa integrada en el runtime para reducir latencia de generacion.
- Servicio por peticion con presupuesto de memoria acotado y limite de tokens por peticion configurable por GPU.
- Carga de pesos con `--parameter_mode=preload` para precargar parametros en el host antes del servicio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Otras capacidades especiales (audio, thinking mode explicito): no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de un modelo multimodal de 9B sobre GPU AMD consumer: con el preset `chat-16gb` para RX 9070 XT o RX 9070, el paquete permite levantar un endpoint de inferencia image-text-to-text sin convertir pesos ni configurar manualmente el backend ROCm, util para prototipos y demos en estaciones de trabajo con GPU AMD.
- Analisis de documentos con imagenes y texto largo: la ventana nativa de 262.144 tokens y el limite de 87.040 tokens por peticion en gfx1201 16 GB permiten procesar informes escaneados, capturas de pantalla o tablas complejas junto con instrucciones extensas en una sola peticion.
- Despliegue en equipos con iGPU Strix Halo: el preset para Ryzen AI Max+ 395 (gfx1151) esta pensado para portatiles y mini-PC sin GPU discreta, lo que habilita inferencia multimodal local en hardware integrado con memoria unificada.
- Evaluacion de decodificacion especulativa en produccion: al incluir `dflash` y conjuntos de referencia/objetivo, el paquete sirve para medir la ganancia de latencia de la decodificacion especulativa frente a decodificacion estandar en distintas GPUs AMD.
- Banquito de pruebas para pipelines de vision-lenguaje: investigadores que necesiten comparar respuestas de un modelo de 9B cuantizado en Q4_K_M sobre hardware AMD pueden usar `loom-serve` como servidor compatible con peticiones HTTP y automatizar la evaluacion.
- Inferencia en entornos con presupuesto de memoria estricto: los flags `--memory_bytes`, `--state_slab_bytes` y `--weight_slab_bytes` permiten acotar el consumo y ajustar el numero maximo de tokens por peticion, adecuado para entornos compartidos o contenedores con limites de VRAM.
- Reproducibilidad de despliegues: al fijar la version `hrx-loom[hf]==0.2.0` y un preset por GPU, el paquete facilita reconstruir el mismo entorno de servicio en distintas maquinas del mismo modelo de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta menciona mediciones de rendimiento por GPU, pero no incluye cifras de latencia, throughput ni resultados en MMLU, HumanEval, GSM8K u otros conjuntos en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete fija presupuestos explicitos por GPU: 15.000.000.000 bytes (15 GB) en gfx1201 de 16 GB, 14.000.000.000 bytes (14 GB) en Radeon 890M y en Radeon 860M. Para Strix Halo y R9700 no se indica un `--memory_bytes` explicito en los comandos de ejemplo.
- GPUs soportadas de forma nativa: AMD Ryzen AI Max+ 395 (gfx1151), AMD Radeon AI PRO R9700 (gfx1201, 32 GB), AMD Radeon gfx1201 16 GB (RX 9070 XT, RX 9070), AMD Radeon 890M (gfx1150) y AMD Radeon 860M (gfx1152).
- Cabe en GPU consumer: si, en RX 9070 XT y RX 9070 con el preset `chat-16gb` (hasta 87.040 tokens por peticion) y en iGPU Radeon 890M y 860M (hasta 40.960 tokens por peticion).
- Opciones de despliegue: `loom-serve` del paquete `hrx-loom[hf]==0.2.0`, instalado con `pipx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas soportadas por este paquete.
- Latencia y throughput estimados: no disponible. La tarjeta indica que las mediciones de rendimiento usan `completion_spin_ns=4294967295` y `--pool_backing=fixed`, pero no publica cifras en el contenido disponible.
- Notas de configuracion: `--pool_backing=fixed` reserva el pool de memoria por adelantado; `--pool_backing=elastic` lo crece segun necesidad (usado en Radeon 860M); `--parameter_mode=preload` solo afecta a la carga de pesos en el host.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el paquete se apoya en el checkpoint `unsloth/Qwen3.5-9B-GGUF`, que seria el punto de comparacion natural frente a otros GGUF de la misma familia, pero no se dispone de sus cifras en este contexto.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: es un empaquetado de despliegue del checkpoint `unsloth/Qwen3.5-9B-GGUF` en Q4_K_M. Cualquier limitacion del modelo base se hereda integra.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; no se documenta en la tarjeta el impacto medido en calidad.
- El contexto efectivo por peticion queda muy por debajo del nativo en GPUs de gama baja: 87.040 tokens en gfx1201 16 GB y 40.960 en Radeon 890M y 860M, frente a los 262.144 nativos.
- Dependencia fuerte del runtime `hrx-loom[hf]==0.2.0` y del ecosistema AMD Loom; no se documenta compatibilidad con otros servidores de inferencia.
- El repositorio tiene 0,0 GB y 0 descargas: los pesos no estan alojados en el repo y deben materializarse con `loom-fetch`, lo que introduce una dependencia de red y de disponibilidad del checkpoint base.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue ni comportamiento en castellano sin evaluacion propia.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible; deben asumirse los del modelo base.
- Soporte de tool calling, agentes y modo de razonamiento: no confirmado en la tarjeta, por lo que no deberia asumirse en produccion sin verificar.
- Licencia MIT declarada en el paquete, favorable para uso comercial, pero conviene verificar la licencia del checkpoint base `unsloth/Qwen3.5-9B-GGUF` antes de redistribuir.
- El hardware objetivo es exclusivamente AMD con ROCm; no se documenta soporte para NVIDIA ni CPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-9B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
