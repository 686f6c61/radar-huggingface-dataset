# BobClawblaw/Ling-3.2-flash-DFlash2

## Resumen

Ling-3.2-flash-DFlash2 es un modelo borrador (*drafter*) de decodificación especulativa basado en difusión por bloques, desarrollado por el usuario BobClawblaw como adaptador sobre el modelo objetivo inclusionAI/Ling-3.2-flash. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica, acelerando la inferencia sin alterar la distribucion de salida. Emplea una arquitectura de 5 capas Qwen3-style con atencion bidireccional GQA, convolucion dinamica agrupada y un selector de candidatos de rango 256.

El modelo resuelve el cuello de botella de latencia en despliegues de Ling-3.2-flash, especialmente en Apple Silicon con Metal 4, donde reporta aceleraciones de 2,02x a 2,14x frente a decodificacion plana. Se distribuye en BF16 con 81 tensores (2,18 GiB) y es compatible con TensorFold y SGLang. Su relevancia actual radica en que permite servir un modelo MoE de 72 capas con contexto de hasta 262.144 tokens en hardware de consumo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusion por bloques (5 capas Qwen3-style, GQA bidireccional, conv dinamica agrupada, CandidateSelector) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE; el modelo objetivo Ling-3.2-flash si es MoE) |
| Longitud de contexto | No disponible para el drafter; el modelo objetivo se sirve con contexto de 262.144 tokens |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el drafter se ejecuta en Q8 en las recetas verificadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 81 tensores BF16, 2,18 GiB) + `config.json` + `dflash.py` + `dflash2.py` |

## Arquitectura y entrenamiento

El drafter tiene 5 capas con 32 cabezas de consulta y 8 de clave/valor (`head_dim=128`), `intermediate_size=12288` y `block_size=8` (7 tokens borrador por bloque). Toma residuos post-decodificador de las capas [1, 18, 35, 52, 70] del modelo objetivo, los concatena (5 x 4096 = 20480) y los proyecta mediante `fc` y `hidden_norm`. Incluye convolucion dinamica con `conv_kernel_size=2` y `conv_group_size=16`, y un `CandidateSelector` de rango 256 con `top_k=16` y `mask_token_id=156894`.

El entrenamiento es destilacion on-policy sobre 876 rollouts y 562.741 tokens en dominios de proposito general, codigo, matematicas/razonamiento y JSON estructurado, incluyendo 400 secuencias de fase 2 con logits del profesor Top-16 en FP8. Se destilo desde AQ-MedAI/Ling-3.1-flash-DFlash2 con regularizacion L2-SP, EMA y objetivos combinados de KL suave y CandidateSelector. El modelo objetivo Ling-3.2-flash tiene 72 capas, `hidden_size=4096` y `vocab_size=157184`.

## Capacidades

- Decodificacion especulativa por bloques de 8 tokens (7 borradores por bloque) para el modelo objetivo Ling-3.2-flash.
- Aceptacion por slot medida en validacion: 81,0 / 66,9 / 54,9 / 49,5 / 43,2 / 37,2 / 30,4 % para los slots s1 a s7.
- Integracion con TensorFold Metal 4 (`--drafter`) y SGLang (`DFlash2DraftModel`).
- Compatible con cuantizaciones EXL3 del objetivo: 5bpw-h8 y 4bpw.
- Soporte de vision y PDF en el pipeline de servicio (heredado del objetivo, no del drafter).
- No es un modelo de chat ni de generacion autonoma: no tiene capacidades propias de tool calling, agentes o multilingueismo.

## Casos de uso

- Aceleracion de inferencia en Apple Silicon: desplegar Ling-3.2-flash con este drafter en un M5 Ultra mediante TensorFold Metal 4 reduce la latencia de decodificacion de 32,0 a 64,8 tok/s (5bpw-h8) o de 33,6 a 71,9 tok/s (4bpw), con paridad exacta SHA en modo greedy.
- Servicio de contexto largo: el pipeline conjunto soporta 262.144 tokens de contexto con prefill frio de 1.037 a 989 tok/s (4K a 32K), adecuado para analisis de documentos extensos.
- Razonamiento estructurado: el drafter mantiene aceptacion de 4,942 en dominios estructurados/JSON, util en pipelines que generan salidas JSON validas.
- Generacion de codigo asistida: aceptacion de 3,863 en dominio de codigo, con 73,8 a 84,2 tok/s en la categoria code segun la cuantizacion.
- Evaluacion de tecnicas de decodificacion especulativa: el checkpoint sirve como referencia reproducible para investigar difusion por bloques y selectores de candidatos.
- Integracion en SGLang: al seguir el contrato `DFlash2DraftModel`, puede cargarse en despliegues SGLang existentes sin reentrenamiento.
- Despliegue con vision: el pipeline conjunto procesa imagenes y PDF (6/6 en la prueba de vision) con el drafter activo.

## Benchmarks y rendimiento

Validacion retenida (`val_0000.tfling`, BF16 exacto, `block_size=8`):

| Checkpoint | tau_unary | tau_selector | General | Code | Reasoning | Structured |
|---|---:|---:|---:|---:|---:|---:|
| Zero-shot (Ling-3.1-flash-DFlash2) | 3,9529 | 4,0061 | 2,977 | 3,730 | 4,840 | 4,587 |
| Ling-3.2-flash-DFlash2 (este repo) | 4,0123 | 4,1783 (+0,1722) | 3,008 | 3,863 | 5,043 | 4,942 |

Rendimiento extremo a extremo (1x Apple M5 Ultra, Metal 4 NAX, 2,56-2,63 ms/bloque):

| Objetivo | Speculative Avg (vs Plain) | prose / code / struct / list | Prefill frio (4K a 32K) | RAM libre |
|---|---:|---:|---:|---:|
| 5bpw-h8 | 64,8 vs 32,0 (2,02x) | 53,4 / 63,8 / 76,0 / 65,9 | 1.037 a 989 tok/s | 18 % |
| 4bpw | 71,9 vs 33,6 (2,14x) | 53,9 / 73,8 / 84,2 / 75,6 | 1.071 a 1.005 tok/s | 36 % |

## Requisitos de hardware

- VRAM/RAM del drafter: 2,18 GiB en BF16; en las recetas verificadas se ejecuta en Q8 con `lm_head+topk` fusionado en Q6.
- Hardware verificado: 1x Apple M5 Ultra con Metal 4 NAX, con 18 % (5bpw-h8) y 36 % (4bpw) de RAM libre tras cargar el pipeline completo.
- No cabe en GPU consumer con VRAM dedicada de forma aislada del modelo objetivo: el pipeline completo requiere el modelo objetivo cuantizado (EXL3 4bpw o 5bpw-h8) mas el drafter.
- Opciones de despliegue: TensorFold Metal 4 (`tensorfold-native serve --drafter`) y SGLang (`DFlash2DraftModel`).
- Latencia: 2,56-2,63 ms por bloque de borrador; throughput de 64,8 a 71,9 tok/s en decodificacion especulativa.
- No hay datos de rendimiento en GPU NVIDIA (A100, H100, RTX 4090): no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | tau_selector | Licencia |
|---|---|---|---|---|---|
| Ling-3.2-flash-DFlash2 (este) | Drafter difusion por bloques | 2,18 GiB BF16 | No disponible | 4,1783 | MIT |
| Ling-3.1-flash-DFlash2 (zero-shot) | Drafter difusion por bloques | No disponible | No disponible | 4,0061 | No disponible |
| EAGLE / EAGLE-2 | Drafter autoregresivo | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: no puede usarse sin Ling-3.2-flash o sus cuantizaciones EXL3.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano ni VRAM a partir de el.
- Los benchmarks se limitan a validacion on-policy y a un unico hardware (Apple M5 Ultra); no hay datos en GPU NVIDIA.
- La aceptacion cae progresivamente por slot (de 81,0 % en s1 a 30,4 % en s7), lo que limita el beneficio en secuencias muy divergentes.
- No se declaran idiomas soportados ni sesgos conocidos.
- La licencia MIT se hereda del modelo objetivo; conviene verificar las condiciones de inclusionAI/Ling-3.2-flash para uso comercial.
- La libreria `tensorfold` es poco comun y el ecosistema de soporte es reducido (56 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Cuantizacion EXL3 5bpw-h8: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8
- Cuantizacion EXL3 4bpw: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-4bpw
- Repositorio TensorFold: https://github.com/BobClawblaw/TensorFold/commit/03d019575724f1d0c109747e8b9f6c78fe576acc
- Receta Apple Silicon: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Telemetria 5bpw-h8: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/20261211-044309-quick/
- Telemetria 4bpw: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-m5/20261211-045616-quick/
