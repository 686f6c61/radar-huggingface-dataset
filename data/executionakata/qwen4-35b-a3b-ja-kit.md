# executionakata/Qwen4-35B-A3B-ja-kit

## Resumen
`executionakata/Qwen4-35B-A3B-ja-kit` es un kit de artefactos ligeros, bajo licencia Apache-2.0, para optimizar el modelo base Qwen4-35B-A3B en japones mediante tecnicas de “Strata heads”, LoRA de rango 1 y tablas de `logit_bias` en ejecucion. No es un modelo completo: es un repositorio de cabezas de salida GGUF, adaptadores LoRA, sondas calibradas `.npz` y scripts CLI (5,9 GB en total), pensado para combinarse con cuantizaciones GGUF existentes de Qwen4-35B-A3B en `llama.cpp`, LM Studio u Ollama.

El autor publica dos versiones: las cabezas `Q8_0` de la rama v0.6.0, ligadas a los modelos `Self Clean v2 u65` y `SC117 + Self Clean v2 u65`, y las cabezas `Q6_K` de la rama v0.5.0, de aplicacion sin entrenamiento posterior sobre bases Unsloth y Heretic-v2. La propuesta tecnica central es una tecnica de “zeroing” de filas del `lm_head` —53 510 filas en v0.6.0, 53 492 en v0.5.0— que fuerza a cero la probabilidad de determinados tokens (el autor lo etiqueta `no-zh-leak`, con 18 palabras chinas anadidas en v0.6.0) y, en los perfiles `novel`, cierra vias de escape mediante una allowlist invertida.

Su relevancia ahora es practica: permite adaptar un modelo MoE de 35B a japones sin reentrenar, con artefactos de pocos cientos de MiB, sondas calibradas para validar el comportamiento y una advertencia operativa critica —las filas anuladas devuelven `logit = 0.0`, no `-inf`— que obliga a usar `top_k=20` o `min_p >= 0.01`. El modelo base Qwen4-35B-A3B es un MoE con 3B de parametros activos; el autor menciona el perfil `Thinking` del modelo oficial, pero la informacion disponible no detalla la arquitectura interna del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: kit de artefactos (Strata output heads, LoRA, sondas, tablas `logit_bias`) para el MoE Qwen4-35B-A3B |
| Parametros totales | No disponible (el ID indica 35B para el modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (el ID indica A3B, es decir, 3B activos, para el modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cabezas GGUF en `Q8_0` (v0.6.0) y `Q6_K` (v0.5.0); LoRA en F32 de rango 1; cuantizaciones del base mencionadas: `UD-Q8_K_XL`, `UD-IQ4_XS`, `UD-Q4_K_S`, `UD-Q4_K_XL`, `Q4_K` |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`lm_head`/output head, LoRA GGUF), `.npz` (sondas), tablas de texto/UTF-8 para `logit_bias`, scripts Python |

## Arquitectura y entrenamiento
El kit no entrena un modelo nuevo. Las cabezas “Strata” son matrices `lm_head` derivadas de Qwen4-35B-A3B en las que se anulan de forma estricta filas concretas: 53 510 en v0.6.0 y 53 492 en v0.5.0, declarando 248K filas verificadas y 194 828 filas conservadas bit a bit en la version `ja-strict` de v0.5.0. La rama v0.6.0 publica dos variantes por base (`Self Clean v2 u65` estandar y `SC117` sin censura), cada una con perfil `coding` y perfil `novel`, con pesos `Q8_0` de 515,32 MiB; la rama v0.5.0 usa pesos `Q6_K` de 397,85 MiB.

El mecanismo de control se apoya en sondas “Paired Loop-Invariant” calibradas (`probe_*_loop_inv.npz`, 37 KiB, con dimension 2048 y segundos momentos de activacion `v_j = E[h_j^2]`) y en metricas reportadas por el autor: AUROC `0.999982` para el perfil `coding` estandar, `0.999991` y `code_in_ja p95 = 0.4194` para el perfil `coding` de `SC117`. Se acompanan de LoRA Rank-1 F32 de 0,96 MiB aplicables sobre cuantizaciones Unsloth y Heretic-v2 sin parchear, un CLI de fusion `merge_lora_gguf.py` (46 KiB) con reordenado GDN de Qwen4 y redondeo estocastico `Q8_0`, y tablas `logit_bias` pregeneradas (unas 4,5 MB) para `ja-strict`, `ja-zh-only` y `ja-novel`, que incluyen 252 prefijos UTF-8 estaticos. El autor no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades
- Optimizacion del `lm_head` para generacion en japones: cabezas dedicadas por perfil (`coding`, `novel`) con filas anuladas de forma estricta.
- Bloqueo de fuga de tokens chinos (`no-zh-leak`): 18 palabras chinas anadidas en v0.6.0 y tablas `ja-zh-only` para aplicacion por `logit_bias`.
- Cierre de vias de escape en el perfil `novel` mediante allowlist invertida.
- Aplicacion de LoRA Rank-1 F32 en `llama.cpp` sobre cuantizaciones GGUF del base sin recompilar.
- Calibracion y validacion mediante sondas `.npz` de 2048 dimensiones y momentos de activacion.
- Fusion selectiva de LoRA y cabezas con control de tasas por capa y guardas de colision.
- Perfil de razonamiento `Thinking` del modelo base, con valores de muestreo recomendados por el autor: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repeat_penalty=1.0`.
- Soporte de agentes, tool calling, vision o audio: no disponible en la informacion proporcionada (dependen del modelo base, no documentados aqui).

## Casos de uso
- Escritura y edicion de prosa en japones: aplicar la cabeza `novel` de `Self Clean v2 u65` sobre la cuantizacion `UD-Q8_K_XL` para reducir mezcla de caracteres y tokens no japoneses con una penalizacion de salida medianamente uniforme.
- Generacion de codigo con comentarios en japones: usar la cabeza `coding` y el perfil de muestreo `top_k=20` para mantener identificadores y cadenas en el idioma esperado sin invalidar la generacion.
- Despliegue local en `llama.cpp` o LM Studio: los repositorios hermanos de GGUF completos permiten ejecutar el modelo sin fusionar LoRA ni cabezas manualmente.
- Integracion en Ollama: importar los GGUF completos (`UD-Q8_K_XL`) y fijar la configuracion de muestreo recomendada en el `Modelfile`.
- Investigacion en adaptacion sin entrenamiento: usar los LoRA Rank-1 y las sondas `.npz` para reproducir los experimentos de anulacion de filas del `lm_head` y medir AUROC e impactos en `code_in_ja`.
- Generacion con censura relajada: la variante `SC117` y el track Heretic-v2 estan orientados a chats y prosa sin filtros, con la advertencia de que la responsabilidad de uso recae en el operador.
- Fusion de adaptadores en pipelines propios: `merge_lora_gguf.py` permite fusionar LoRA por tasa o por capa sobre un GGUF existente con redondeo estocastico y proteccion contra colisiones de rutas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales para el modelo base Qwen4-35B-A3B en la informacion disponible. Las unicas metricas reportadas son internas del autor:

| Metrica | Perfil | Valor reportado |
|---|---|---|
| AUROC sonda `lp1`, `Self Clean v2 u65` | `coding` | 0.999982 |
| AUROC sonda `lp1`, `SC117 + Self Clean v2 u65` | `coding` | 0.999991 |
| `code_in_ja p95`, `SC117 + Self Clean v2 u65` | `coding` | 0.4194 |
| Filas anuladas en `lm_head` | v0.6.0 | 53 510 |
| Filas anuladas estrictamente | v0.5.0 | 53 492 |
| Filas conservadas bit a bit | v0.5.0 `ja-strict` | 194 828 |
| Filas totales verificadas | v0.6.0 | 248K |

Estas cifras no son comparables con MMLU, HumanEval o GSM8K y no se ha publicado la metodologia completa en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible para el base en la informacion proporcionada; el autor advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- Los propios artefactos del kit son ligeros: cabezas de 515,32 MiB (`Q8_0`) o 397,85 MiB (`Q6_K`), LoRA de 0,96 MiB, sondas de 37 KiB y tablas de `logit_bias` de unos 4,5 MB; repositorio total de 5,9 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPUs de consumo: no disponible; el repositorio no indica requisitos de GPU para el base.
- Opciones de despliegue: `llama.cpp`, LM Studio, Ollama y formato GGUF via cuantizaciones Unsloth (`UD-Q8_K_XL`, `UD-IQ4_XS`, `UD-Q4_K_S`, `UD-Q4_K_XL`); vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible.
- Nota operativa: el CVEC `qwen4_ja_project_gs.gguf` (314 KiB) es opcional, esta desactivado por defecto y no debe pasarse a `llama.cpp`.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Tamano | Licencia | Estado |
|---|---|---|---|---|
| `Qwen4-35B-A3B-ja-kit` | Kit de cabezas, LoRA y sondas | 5,9 GB de repo; cabezas de 397-515 MiB | Apache-2.0 | Disponible (1 038 descargas, 0 likes) |
| `Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF` | GGUF completo con base Unsloth | No disponible en la informacion | Apache-2.0 (heredada) | Repositorio hermano v0.6.0 |
| `Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF` | GGUF completo sin censura | No disponible en la informacion | Apache-2.0 (heredada) | Repositorio hermano v0.6.0 |
| `Qwen4-35B-A3B-ja-coding-GGUF` | GGUF completo, track A | 9 cuantizaciones | Apache-2.0 (heredada) | Repositorio hermano v0.5.0 |
| `Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF` | GGUF completo, track B | 3 cuantizaciones | Apache-2.0 (heredada) | Repositorio hermano v0.5.0 |

No se dispone de datos de contexto, benchmarks ni rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion: no evaluado en la informacion disponible; las metricas reportadas solo cubren la deteccion de fuga de idioma y la calidad de la sonda.
- La anulacion estricta devuelve `logit = 0.0`, no `-inf`; si no se activa `top_k=20` o `min_p >= 0.01`, los tokens anulados siguen pudiendo muestrearse, lo que puede degradar la coherencia.
- Las metricas AUROC proceden de sondas internas del autor (casos emparejados y datos no publicados) y no estan verificadas de forma independiente.
- El kit no incluye pesos del modelo base; por si solo no permite inferencia.
- La variante `SC117` y el track Heretic-v2 relajan la censura; su uso en produccion exige controles propios de moderacion y responsabilidad legal.
- Dependencia fuerte de la rama concreta: las cabezas v0.6.0 son especificas de `Self Clean v2 u65`, y las de v0.5.0 de Track A o Heretic-v2; mezclarlas entre ramas no esta contemplado.
- Cobertura linguistica limitada a japones e ingles; no hay informacion sobre otros idiomas.
- El recuento de parametros del repositorio no esta verificado y el autor prohibe inferir de el el tamano de pesos o la VRAM.
- Licencia Apache-2.0 en los artefactos; el uso comercial depende tambien de las condiciones de la licencia del modelo base y de las cuantizaciones derivadas.

## Enlaces
- Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio GitHub: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- GGUF completo v0.6.0 estandar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- GGUF completo v0.6.0 SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- GGUF completo v0.5.0 track A (codigo): https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- GGUF completo v0.5.0 track B (Heretic-v2): https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
