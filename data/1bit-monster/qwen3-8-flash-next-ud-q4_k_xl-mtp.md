# 1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP

## Resumen

Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP es un paquete listo para ejecutar publicado por el usuario 1bit-MONSTER que combina dos artefactos ya existentes: la cuantizacion dinamica UD-Q4_K_XL del modelo Qwen3.8 Flash-Next (generada por Unsloth) y su cabeza de borrador MTP (multi-token prediction) correspondiente en Q8_0. No introduce pesos nuevos: su valor esta en documentar y empaquetar la combinacion concreta de cuantizacion y decodificacion especulativa que el autor midio como el punto optimo de velocidad en hardware de consumo AMD (iGPU Strix Halo).

El modelo base, Qwen3.8 Flash-Next, es un transformer MoE de aproximadamente 175B parametros totales con 512 expertos y enrutamiento top-10, desarrollado por el equipo Qwen. El repositorio ocupa 115,5 GB e incluye cuatro shards GGUF del modelo cuantizado mas un fichero MTP de 4,14 GB. El interes practico es que demuestra decodificacion especulativa funcional sobre una arquitectura MoE de gran tamano en un equipo de ~150 GB de RAM, pasando de ~26 tok/s a 40-49 tok/s.

La relevancia es doble: por un lado, valida el uso de cabezas MTP para acelerar inferencia de modelos MoE grandes en hardware no datacenter; por otro, expone con transparencia un problema de procedencia (los bytes no coinciden con ninguna revision publicada de Unsloth), lo que convierte al repositorio en un caso de estudio sobre trazabilidad en el ecosistema de cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF declarada: `qwen4exp`) |
| Parametros totales | 176.943.899.520 (~176,9B) |
| Parametros activos | no disponible (modelo base descrito como 512 expertos, top-10) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0, 4 shards) para el modelo; Q8_0 para la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (no Apache 2.0) |
| Formato de pesos | GGUF (4 shards + 1 GGUF MTP) |
| Tamano del repositorio | 115,5 GB |
| Decodificacion especulativa | Si, via cabeza MTP (`--spec-type draft-mtp`) |
| Imatrix | Si (tag del repositorio) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 512 expertos y enrutamiento top-10, segun la model card. La arquitectura declarada en los metadatos GGUF del shard 1 es `qwen4exp`, y el campo `general.name` es "Qwen3.8 Flash Next". El repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original; esos datos corresponderian a la model card de Qwen/Qwen3.8-Flash-Next, no incluida aqui.

La innovacion tecnica del paquete es la cabeza MTP: un modulo de prediccion multi-token que actua como borrador en decodificacion especulativa. El autor midio que con `--spec-type draft-mtp -md MTP/... -ngld 99 --spec-draft-n-max 3` se obtiene la mayor aceleracion de la familia Qwen3.8, y que `--spec-draft-n-max 5` es mas lento que 3. La cuantizacion es Unsloth Dynamic 2.0 Q4_K_XL, que asigna precision variable por capa segun sensibilidad. El autor advierte que upstream llama.cpp no cargaba la cabeza MTP `qwen4exp` standalone en el momento de la medicion (`check_tensor_dims: output_hc_norm.weight not found`), requiriendo la rama `qwen4exp/mtp` de `danielhanchen/llama.cpp`; el fix upstream (`ggml-org#28243`) se integro en el motor propio del autor pero no se ha re-verificado con benchmark.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el uso de `--jinja` indican soporte de plantillas de chat.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8 Flash-Next; el repositorio no las detalla.
- Decodificacion especulativa con cabeza MTP: capacidad operativa del paquete, no del modelo base.
- Compatibilidad con endpoints: tag `endpoints_compatible`, orientado a servir via API compatible con OpenAI.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; no se mencionan.

## Casos de uso

- Inferencia local de un MoE de ~176B en estacion de trabajo: el paquete esta pensado para ejecutarse con ~110 GB de pesos residentes en un equipo de ~150 GB de RAM (Strix Halo), permitiendo servir un modelo de gran escala sin GPU de datacenter.
- Aceleracion de decodificacion en produccion de bajo volumen: usar la cabeza MTP para pasar de ~26 a 40-49 tok/s en generacion interactiva, reduciendo la latencia percibida en asistentes conversacionales.
- Servicio de API compatible con OpenAI: con `llama-server` y `--jinja` se puede exponer el modelo como endpoint para integrarlo en aplicaciones existentes sin reescribir clientes.
- Experimentacion con decodificacion especulativa: el repositorio documenta flags, tasas de aceptacion implicitas en la velocidad y una comparativa de configuraciones (`-ngld 99`, `--spec-draft-n-max`), util para investigar tecnicas de aceleracion en MoE.
- Despliegue con offload parcial cuando falta RAM: `-ot per_layer_token_embd=CPU` libera ~27 GB a costa de bajar a 17-23 tok/s, adecuado para equipos con menos memoria que priorizan caber sobre velocidad.
- Evaluacion de trazabilidad de cuantizaciones: el analisis de procedencia (sha256 por fichero, comparacion con las 42 revisiones de Unsloth) sirve como plantilla para auditar artefactos comunitarios antes de usarlos en produccion.
- Prototipado de agentes con contexto largo: si el modelo base soporta ventanas amplias (no confirmado aqui), el paquete permite probar flujos multi-paso en local con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que la calidad (KLD / same top-1) esta "unmeasured" porque una referencia BF16 requiere ~207 GB y no cabe en el equipo de 150 GB. Los unicos datos publicados son de velocidad de decodificacion:

| Prueba | Resultado | Estado MTP |
|---|---|---|
| Decodificacion, UD-Q4_K_XL residente | ~26 tok/s | off (sin drafter) |
| Decodificacion con cabeza MTP | 40-49 tok/s | on (`--spec-type draft-mtp`, draft n-max 3) |
| Decodificacion con `-ot per_layer_token_embd=CPU` (libera ~27 GB) | 17-23 tok/s | off |
| Decodificacion con `--cpu-moe` | 10-17 tok/s | off |
| Prefill | no medido | no medido |
| Calidad (KLD / same top-1) | no medido | no medido |

## Requisitos de hardware

- VRAM/RAM estimada: ~110 GB residentes solo para pesos en UD-Q4_K_XL; el autor trabaja en una maquina de ~150 GB. El repositorio completo pesa 115,5 GB.
- GPU recomendadas: el autor midio en iGPU AMD Strix Halo (plataforma HRX). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en VRAM dedicada de 24 GB (RTX 4090) con esta cuantizacion; requiere offload a RAM del sistema o `--cpu-moe`.
- Opciones de despliegue: `llama.cpp` compilado desde la rama `qwen4exp/mtp` de `danielhanchen/llama.cpp` (conocida como funcional) o el motor propio `1bit serve --device hrx --mtp` (fix integrado pero no re-benchmarkeado). Compatible con `llama-server` y endpoints tipo OpenAI.
- Latencia y throughput: 40-49 tok/s con MTP activo; 26 tok/s sin MTP; 17-23 tok/s con embeddings en CPU; 10-17 tok/s con `--cpu-moe`. Prefill no medido.
- Memoria adicional: la cabeza MTP Q8_0 ocupa 4,14 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP (este) | ~176,9B | no disponible | Qwen Community 1.0 | GGUF Q4_K_XL + MTP Q8_0 | Paquete comunitario con procedencia no registrada |
| unsloth/Qwen3.8-Flash-Next-GGUF | ~176,9B (base) | no disponible | Qwen Community 1.0 | GGUF (varias cuantizaciones) | Fuente original de la cuantizacion; incluye MTP separado |
| Qwen/Qwen3.8-Flash-Next | ~176,9B | no disponible | Qwen Community 1.0 | safetensors (BF16) | Modelo base oficial; requiere ~207 GB para referencia BF16 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Procedencia no registrada: el autor no puede indicar comando de cuantizacion ni sha256 de origen de los cinco ficheros. Los bytes no coinciden con ninguna de las 42 revisiones de `unsloth/Qwen3.8-Flash-Next-GGUF` (el shard 1 difiere en 6 bytes y los shards 2-4 tienen tamanos distintos). Los unicos anclajes son los sha256 por fichero publicados en el README.
- Calidad no verificada: no hay medicion de KLD ni de same top-1 contra una referencia BF16, por lo que no se puede cuantificar la perdida de calidad de la cuantizacion.
- Prefill no medido: el rendimiento en prompts largos es desconocido.
- Dependencia de una rama no oficial de llama.cpp: los numeros publicados requieren la rama `qwen4exp/mtp` de `danielhanchen/llama.cpp`; la ruta nativa del motor 1bit esta marcada como "deberia funcionar, no re-verificada".
- Licencia restrictiva: Qwen Community License 1.0, no Apache 2.0; revisar condiciones para uso comercial antes de desplegar.
- Requisitos de memoria elevados: ~110 GB residentes; el offload parcial degrada el throughput a 10-23 tok/s.
- Idiomas, contexto y capacidades exactas del modelo base no documentadas en este repositorio; hay que consultar la model card de Qwen/Qwen3.8-Flash-Next.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- Repositorio con muy baja adopcion (488 descargas, 1 like) y actualizado por ultima vez en diciembre de 2026; no hay garantia de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Coleccion de variantes Qwen3.8 de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue sobre imposibilidad de referencia BF16: https://github.com/1bit-MONSTER/engine/issues/3723
- Fix upstream de carga MTP en llama.cpp: `ggml-org#28243` (referenciado en la model card, sin URL directa)
- Rama de llama.cpp con soporte MTP: `danielhanchen/llama.cpp`, rama `qwen4exp/mtp` (referenciada, sin URL directa)
