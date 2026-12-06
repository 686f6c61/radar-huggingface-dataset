# Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake

## Resumen

Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake es una cuantizacion FITQ a 8.00 bits por peso del modelo drafter RadixArk/Qwen4-35B-A3B-Dflash2, publicada por Morrowmake. No se trata de un modelo de lenguaje autonomo: es un componente de decodificacion especulativa que TensorFold carga junto a un checkpoint objetivo (Qwen4-35B-A3B) para acelerar la generacion verificando cada bloque propuesto contra el modelo grande.

El artefacto ocupa 522,6 MB (498,4 MiB) en un unico fichero `.fitq` con 81 tensores y emplea el esquema `plain8` sin rotaciones Hadamard (`rot_in = 1`), lo que habilita lanzamientos fusionados de `Q+K+V`, `Gate+Up` y `ctx K+V` en TensorFold. Frente a la variante de 6.00 bpw, el autor reporta entre 0,14 y 1,18 ms por ronda menos de latencia de drafting y un incremento de throughput de extremo a extremo del 1 % al 7,7 %, con solo 38 MiB adicionales de VRAM.

Su relevancia practica radica en que permite desplegar decodificacion especulativa sobre Qwen4-35B-A3B en GPUs de consumo (RTX 3090 de 24 GB) y en aceleradores como la CMP 170HX de 64 GB, manteniendo exactitud en las salidas del modelo objetivo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificacion especulativa, 5 capas GQA causales) |
| Parametros totales | 395,2 M (upstream en BF16: 790,3 MB) |
| Parametros activos | no disponible (no es MoE; el modelo objetivo Qwen4-35B-A3B si es MoE) |
| Longitud de contexto | ventana deslizante de 2.048 tokens en el drafter |
| Tipos de cuantizacion | FITQ 8.00 bpw (`plain8`, `rot_in = 1`, sin rotaciones Hadamard ni vectores de signo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (fichero unico de 522.635.968 bytes, 81 tensores) |

## Arquitectura y entrenamiento

El drafter es un transformer ligero de 5 capas GQA causales con tamano oculto 2.048, 16 cabezas de consulta y 2 cabezas KV, y una ventana deslizante de 2.048 tokens. Propone bloques de 8 tokens (1 ancla mas 7 propuestas) que se verifican contra el modelo objetivo. Incorpora un selector top-16 de rango 256 con codebooks candidatos exactos en BF16 (242,5 MiB) y taps auxiliares de las capas 19, 23, 27, 31 y 35 del modelo objetivo. Comparte embedding, `lm_head`, tokenizer y plantilla de chat con el checkpoint objetivo.

La cuantizacion FITQ aplica `plain8` a las 47 capas lineales, mientras que 34 tensores (codebooks, normas 1D, sesgos y pesos del selector) se conservan en precision exacta. No se dispone de informacion sobre el dataset de entrenamiento del drafter upstream ni sobre el uso de RLHF o DPO.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa sobre Qwen4-35B-A3B, con verificacion bloque a bloque que preserva las salidas del modelo objetivo.
- Generacion de borradores de 8 tokens por ronda (1 ancla + 7 propuestas).
- Fusion automatica de operaciones en TensorFold: `Q+K+V`, `Gate+Up` y `ctx K+V`.
- Emparejamiento automatico con objetivos FITQ de Qwen4-35B-A3B mediante `model_type=qwen4_moe` y `config_sha256=14f1a7430d1af641`.
- Compatibilidad con los checkpoints objetivo de 5.00 bpw y 3.20 bpw del mismo autor, y con futuros tamanos FITQ del modelo.
- No es un modelo generativo autonomo: no razona, no ejecuta tool calling ni soporta agentes por si mismo.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en una RTX 3090: el drafter cabe en los presets de 24 GB junto al objetivo cuantizado, habilitando decodificacion especulativa en hardware de consumo.
- Servicio de inferencia de baja latencia en CMP 170HX: el preset de 64 GB aloja objetivo y drafter con margen, y el autor reporta hasta un 7,7 % mas de throughput de extremo a extremo.
- Sustitucion de la variante de 6.00 bpw en pipelines existentes: misma integracion en TensorFold, con 38 MiB mas de VRAM y menor latencia por ronda.
- Evaluacion comparativa de esquemas de cuantizacion: permite medir el impacto de eliminar rotaciones Hadamard sobre la velocidad de drafting a distintas concurrencias (c = 1, 4, 8, 16).
- Generacion de texto interactiva con requisitos de consistencia: la verificacion contra el objetivo garantiza que las salidas coincidan con las del modelo grande.
- Prototipado de tecnicas de decodificacion especulativa en entornos de investigacion, gracias a su licencia Apache 2.0 y a la verificacion de integridad por SHA-256.

## Benchmarks y rendimiento

Datos de rendimiento relativos reportados por el autor frente a la variante de 6.00 bpw (`t6`, con rotaciones):

| Metrica | Resultado |
|---|---|
| Latencia de drafting | -0,14 a -1,18 ms por ronda mas rapida (c = 1, 4, 8, 16) |
| Throughput de extremo a extremo | +1 % a +7,7 % |
| VRAM adicional | +38 MiB (+0,037 GiB) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: 522,6 MB en disco; el autor indica +38 MiB de VRAM viva en GPU respecto a la variante de 6.00 bpw.
- GPU validadas: 1x CMP 170HX (64 GB) y 1x RTX 3090 (24 GB) con los presets indicados.
- Cabe en GPU de consumo: si, junto a un objetivo Qwen4-35B-A3B cuantizado (3.20 o 5.00 bpw).
- Motor de despliegue: exclusivamente TensorFold, cargado con `--drafter` junto al checkpoint objetivo.
- Latencia y throughput: mejoras relativas indicadas en la seccion de benchmarks; no se publican valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento relativo | Licencia |
|---|---|---|---|---|---|
| DFlash2-FITQ-8.00bpw (este) | 395,2 M | FITQ `plain8` | 2.048 | Referencia | Apache 2.0 |
| DFlash2-FITQ-6.00bpw | 395,2 M | FITQ `t6` con rotaciones | 2.048 | 0,14-1,18 ms/ronda mas lento; -1 % a -7,7 % throughput | Apache 2.0 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395,2 M | BF16 (790,3 MB) | 2.048 | No disponible | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un checkpoint objetivo compatible en TensorFold no produce salidas utiles.
- Dependencia exclusiva del motor TensorFold; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Ventana de contexto del drafter limitada a 2.048 tokens, lo que condiciona el drafting en conversaciones muy largas.
- El emparejamiento con el objetivo se valida por `config_sha256`; un cambio de configuracion en el objetivo rompe la compatibilidad.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni cobertura idiomatica del drafter.
- La calidad final depende del modelo objetivo; el drafter no altera las salidas, pero un mal emparejamiento degradaria la velocidad.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.

## Enlaces

- [Hugging Face: Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake)
- [Modelo base: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Modelo objetivo: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Variante 6.00 bpw](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake)
- [Objetivo FITQ 5.00 bpw](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake)
- [Objetivo FITQ 3.20 bpw](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake)
- [Repositorio FITQ](https://github.com/Morrowmake/fitq)
- [Repositorio TensorFold](https://github.com/ashhart/TensorFold)
