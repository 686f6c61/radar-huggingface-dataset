# hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt

## Resumen

Este repositorio contiene una coleccion de paquetes de un solo fichero en formato Basalt del modelo Qwen4-35B-A3B adaptado al tailandes (TH) mediante el parche Wisp v3.7 sobre la base GSQ-RCO de Centillex, con una ablacion LowDrift fusionada (LoRA de rango 2 sobre 78 tensores en las capas 8 a 33). El resultado es un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, cuantizado a IQ3_XXS, que elimina la necesidad de cargar un adaptador LoRA en tiempo de ejecucion.

La relevancia de este paquete radica en que agrupa en un unico fichero pesos, tokenizador, plantilla de chat, proyector de vision y cabezal MTP, y en las variantes `-DFlash2` anade ademas el modelo borrador RadixArk DFlash2 para decodificacion especulativa. El autor publica cinco variantes con distintos compromisos entre calidad, memoria y velocidad, y advierte explicitamente de que se trata de un paquete comunitario no oficial, sin afiliacion con Qwen, ISTA-DASLab, Centillex, Unsloth, blaschkelabs ni RadixArk.

El modelo esta pensado para despliegue local con el runtime Basalt, con soporte de cuantizacion KV a int8 o nvfp4 y vision opcional. Su licencia es Apache-2.0 y los idiomas declarados en la model card son tailandes, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con cabezal MTP y, en variantes `-DFlash2`, seccion de borrador DFlash2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (pesos base), Q8_0 (n-gram PLE y tensores fusionados de la ablacion), IQ4_NL (variante PLE experimental); KV cache en int8 o nvfp4 |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache-2.0 (pesos de Qwen/Qwen4-35B-A3B; el borrador DFlash2 tiene licencia propia en LICENSE-DFlash2) |
| Formato de pesos | Basalt (paquete de un solo fichero; no es safetensors ni GGUF aunque el modelo base sea GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 35B parametros totales y 3B activos por token. Sobre esa base se aplica el parche Wisp v3.7 (version 3.7) del proyecto tailandes GSQ-RCO de Centillex, que preserva el tensor `output.weight` en Q6_K y re-cuantiza los tensores QSA `attn_k` y `attn_v` de BF16 a Q8_0 para compatibilidad con Basalt. Encima se fusiona la ablacion LowDrift: un LoRA de rango 2 y alpha 2 que actua sobre 78 tensores objetivo en las capas 8 a 33, con fuerza efectiva 1.5 en la variante `s1.5` (escala de fusion 1.0) y 0.9333333 en la variante `s1.4` (mas suave). Los 78 tensores fusionados quedan en Q8_0 y `output.weight` no se ve afectado por la ablacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable del paquete es la integracion de decodificacion especulativa en dos niveles: MTP embebido en todas las variantes y, en las variantes `-DFlash2`, un borrador DFlash2 de RadixArk que el modelo objetivo verifica token a token, de modo que la calidad del modelo no cambia y solo se mide el impacto en velocidad. El autor advierte que el borrador DFlash2 se entreno sobre el Qwen4 original y que la ablacion modifica las activaciones ocultas en las capas 8 a 33, por lo que la tasa de aceptacion puede ser inferior a la del modelo sin ablacion.

## Capacidades

- Generacion de texto en tailandes, ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas de la base Qwen4-35B-A3B; no se detallan en la model card).
- Vision: el paquete incluye proyector de vision, activable con `--vision dynamic` (desactivado por defecto).
- Decodificacion especulativa mediante MTP embebido y, opcionalmente, borrador DFlash2.
- Tabla n-gram PLE (Q8_0 o IQ4_NL) para aceleracion de inferencia.
- Comportamiento de rechazo reducido respecto al modelo base, al estar ablacionado.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tailandes: el modelo esta adaptado especificamente al tailandes mediante el parche Wisp y la base GSQ-RCO TH, por lo que puede gestionar conversaciones en ese idioma con mayor fidelidad que la base sin adaptar.
- Despliegue local en estaciones de trabajo con GPU de consumo: con 35B totales y 3B activos en cuantizacion IQ3_XXS, el peso puede residir parcialmente en RAM y el calculo activo es reducido, lo que permite ejecutarlo en equipos con VRAM limitada usando `--ple-io ram` o `--ple-io direct`.
- Inferencia acelerada con decodificacion especulativa: las variantes `-DFlash2` permiten medir la tasa de aceptacion del borrador y comparar con el modo MTP o sin drafting (`--spec 0`), util para optimizar latencia en produccion.
- Procesamiento de documentos con imagenes: el proyector de vision incluido permite activar entrada multimodal con `--vision dynamic` para tareas de extraccion o descripcion sobre capturas y documentos.
- Investigacion sobre ablacion y seguridad: el paquete permite comparar las variantes `s1.4` (ablacion mas suave) y `s1.5` (completa) para estudiar el efecto de la fuerza de ablacion en el comportamiento del modelo.
- Evaluacion de formatos de empaquetado: al ser un paquete Basalt de un solo fichero con verificacion tensor a tensor (1.022 tensores, 0 diferencias en los paquetes base), sirve como referencia para validar pipelines de conversion y verificacion de integridad con `SHA256SUMS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el host de compilacion era solo CPU y que no se midio throughput en GPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el tamano de los ficheros oscila entre 32,21 GiB (variante `s1.5-PLE-IQ4_NL.basalt`) y 42,27 GiB (variante `s1.5-DFlash2.basalt`).
- La tabla n-gram PLE ocupa aproximadamente 20,3 GiB en RAM con Q8_0 y 10,7 GiB con IQ4_NL cuando se usa `--ple-io ram`; con `--ple-io direct` se evita ese consumo.
- GPU recomendadas: no disponible. El autor no publica mediciones de throughput ni recomienda GPU concretas.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; el tamano de los ficheros (32 a 42 GiB) sugiere que no cabe integramente en GPU de consumo de 24 GB sin descarga a RAM o disco.
- Opciones de despliegue: runtime Basalt (`bin/basalt serve`), con opciones `--kv int8`, `--kv nvfp4`, `--ple-io ram|direct`, `--vision dynamic`, `--drafter dflash2|mtp` y `--spec 0`.
- Latencia y throughput: no disponible; el autor recomienda medir la velocidad en la GPU propia y volver a MTP si la aceptacion del borrador DFlash2 es baja.
- Muestreo sugerido por el autor: `temperature` 0.6-0.7, `top_p` 0.95, `presence_penalty` 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Disponible en Qwen |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (GGUF) |
| Este paquete (hotdogs, Basalt) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (Basalt) |

La diferencia principal frente a la base y frente a la version GGUF de Centillex es la fusion de la ablacion LowDrift y el empaquetado en un solo fichero Basalt con MTP y DFlash2 embebidos. No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo ablacionado: el comportamiento de rechazo se reduce respecto al base; el autor recomienda evaluarlo para el uso previsto antes de desplegarlo.
- La tasa de aceptacion del borrador DFlash2 puede ser inferior a la del Qwen4 original porque el borrador se entreno sobre el modelo sin ablacion; el objetivo verifica cada borrador, por lo que la calidad no cambia, pero la ganancia de velocidad puede reducirse.
- La variante IQ4_NL de la tabla n-gram es experimental y con perdida, aunque ahorra unos 10 GiB.
- El paquete es comunitario y no oficial, sin afiliacion ni respaldo de Qwen, ISTA-DASLab, Centillex, Unsloth, blaschkelabs, RadixArk ni los autores de Basalt.
- La licencia Apache-2.0 cubre los pesos de Qwen/Qwen4-35B-A3B; el borrador DFlash2 tiene su propia licencia (LICENSE-DFlash2) que debe revisarse por separado.
- No se han publicado datos de contexto maximo, benchmarks ni mediciones de latencia, lo que dificulta estimar el rendimiento en produccion sin pruebas propias.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben evaluarse por cuenta propia dado el caracter ablacionado del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt
- Modelo base (GGUF): https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- LoRA de ablacion LowDrift: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
- Ficheros auxiliares del repo: DFlash2.md, s1.4.md, s1.5-PLE-IQ4_NL.md, PROVENANCE.md, SHA256SUMS, LICENSE, LICENSE-DFlash2
