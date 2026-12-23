# abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw es una cuantizacion de 8 bits en formato EXL3 (esquema `mul1` de ExLlamaV3) del drafter especulativo `DFlash2` publicado por TensorFold, pensado para acelerar la inferencia del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. No es un modelo generativo completo, sino un "drafter": un modelo auxiliar pequeno que propone bloques de tokens candidatos que despues se verifican de forma exacta contra el modelo objetivo de 95B.

El drafter tiene 921,7 millones de parametros, 5 capas, dimension oculta de 3072 y opera con `block_size=16` mediante difusion de bloques (block diffusion), una tecnica de decodificacion especulativa alternativa a la decodificacion autoregresiva clasica del drafter. Su funcion es reducir la latencia de generacion sin degradar la calidad, dado que la verificacion contra la distribucion exacta del modelo objetivo garantiza resultados sin perdida.

El interes de esta publicacion concreta radica en el ahorro de memoria: frente al drafter BF16 original (1.843.449.008 bytes), esta version ocupa 1.057.825.552 bytes (1.008,8 MiB), una reduccion del 42,6 % en disco y de unos 762 MiB de VRAM residente, manteniendo (segun el autor) una aceptacion de borradores igual o ligeramente superior. El repositorio tiene 379 descargas y esta bajo la licencia Mistral 5 Open Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo de difusion de bloques (block diffusion), 5 capas, hidden 3072, `block_size=16` |
| Parametros totales | 921,7M (5 capas); metadatos del Hub: 528.901.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 8.0 bpw, esquema `mul1` (ExLlamaV3 `-cb mul1`) |
| Idiomas soportados | en, fr, de, zh (segun tags de la model card; el campo de metadatos del Hub indica "no disponibles") |
| Licencia | Mistral 5 Open Weight License (`mistral-5-ecosystem-open-weight-license`, "other") |
| Formato de pesos | safetensors (EXL3), libreria `exllamav3` |

## Arquitectura y entrenamiento

El drafter sigue el enfoque de difusion de bloques: en lugar de predecir token a token de forma autoregresiva, propone un bloque de hasta 16 tokens candidatos simultaneamente (`block_size=16`), que el modelo objetivo verifica despues en una sola pasada. Esta formulacion permite capturar dependencias internas del bloque y, segun las mediciones del autor, alcanzar aceptaciones medias de 1,83 tok/round (Tier 1) y 1,72 tok/round (Tier 2), ligeramente por encima del drafter BF16 original (1,78 y 1,69 tok/round respectivamente).

El modelo base `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2` fue entrenado sobre 46,28 millones de tokens on-policy para el modelo objetivo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Esta variante es una cuantizacion post-entrenamiento: las capas lineales pasan de BF16 (16 bits) a EXL3 a 8,0 bpw, reduciendo el tamano de 1.843.449.008 bytes a 1.057.825.552 bytes. Al ser un drafter, no se aplica RLHF ni DPO en esta etapa; la calidad de salida final depende de la verificacion exacta contra el objetivo, lo que el autor describe como 100 % lossless tanto con decodificacion greedy (`T=0`) como con rejection sampling (`T=1.0, min_p=0.005`).

## Capacidades

- Generacion de borradores especulativos de hasta 16 tokens por bloque para el modelo objetivo NemoChonk-Nano-95B-A7B-Preview.
- Verificacion sin perdida de la distribucion del modelo objetivo (greedy y rejection sampling).
- Aceleracion de tareas de razonamiento, codigo, multilingue y llamadas a herramientas.
- Soporte de tool calling: el autor reporta 3,00–3,16 tok/round de aceptacion en escenarios de herramientas.
- Multilingue (en, fr, de, zh) segun los tags de la model card.
- Integracion exclusiva con el runtime ExLlamaV3 (v1.5.5 como version de referencia en las mediciones).
- No es un modelo autonomo: requiere siempre el modelo objetivo para producir salida final.

## Casos de uso

- Aceleracion de inferencia de un modelo de 95B en produccion: desplegar el drafter junto con un checkpoint objetivo EXL3 (por ejemplo `turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3`) para reducir el tiempo por token mediante decodificacion especulativa con `block_size=16`, manteniendo la misma distribucion de salida.
- Servicio interactivo con presupuesto de VRAM ajustado: al ahorrar unos 762 MiB frente al drafter BF16, permite dedicar ese margen a ampliar la ventana de contexto (KV cache) en despliegues con memoria limitada.
- Generacion de codigo asistida con verificacion exacta: usar el drafter para proponer bloques que el modelo objetivo valida, util cuando se exige determinismo (greedy `T=0`) en pipelines de codigo.
- Agentes con llamadas a herramientas: aprovechar los 3,00–3,16 tok/round de aceptacion en tool calling para reducir la latencia de ciclos multi-paso donde cada paso incluye invocaciones estructuradas.
- Evaluacion comparativa de tecnicas especulativas: emplear este drafter como referencia para medir aceptacion y throughput frente a MTP head integrado (`--mtp-depth 2`) u otros drafters.
- Investigacion sobre cuantizacion de drafters: estudiar empiricamente si un drafter cuantizado a 8 bpw EXL3 conserva o mejora la tasa de aceptacion respecto a BF16, como sugiere el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas reportadas provienen de la model card del autor y son medidas de aceptacion del drafter en ExLlamaV3 v1.5.5, no de benchmarks de calidad del modelo objetivo:

| Metrica | EXL3 8bpw | DFlash2 BF16 | Notas |
|---|---|---|---|
| Aceptacion media Tier 1 | 1,83 tok/round | 1,78 tok/round | Medicion del autor |
| Aceptacion media Tier 2 | 1,72 tok/round | 1,69 tok/round | Medicion del autor |
| Aceptacion tool calling | 3,00–3,16 tok/round | no disponible | Medicion del autor |
| Tamano en disco | 1.057.825.552 B (1.008,8 MiB) | 1.843.449.008 B | -42,6 % |
| VRAM residente | -762 MiB frente a BF16 | 1,84 GB | Medicion del autor |
| Total objetivo + drafter Tier 1 | 37,40 GiB | 38,15 GiB | Con checkpoints 3.02 / 2.18 bpw |
| Total objetivo + drafter Tier 2 | 27,99 GiB | 28,73 GiB | Con checkpoints 3.02 / 2.18 bpw |

## Requisitos de hardware

- VRAM del drafter: 1.008,8 MiB en safetensors; el autor reporta unos 762 MiB menos de VRAM cargada que el drafter BF16 (1,84 GB).
- VRAM total estimada con modelo objetivo: 38,15 GiB (BF16 drafter) frente a 37,40 GiB (este drafter) en Tier 1, y 28,73 GiB frente a 27,99 GiB en Tier 2, usando los checkpoints objetivo EXL3 de 3.02 bpw y 2.18 bpw del mismo autor.
- GPUs: no hay recomendaciones explicitas en la informacion disponible; los totales indicados (28–38 GiB) implican GPU de serie profesional o de gran memoria (A100 40/80 GB, H100, L40S) o configuraciones multi-GPU en consumer.
- Consumer GPU: el objetivo de 95B no cabe en GPU consumer individual; solo el drafter por separado (aproximadamente 1 GiB) cabe en cualquier GPU moderna, pero no es util sin el modelo objetivo.
- Software de despliegue: ExLlamaV3 (libreria `exllamav3`, version de referencia v1.5.5) es el unico runtime soportado explicitamente; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Flags relevantes: `--drafter` / `--draft_model_dir` para activar DFlash2; `--mtp-depth 2` como alternativa con el head MTP integrado en los checkpoints 3.02 / 2.18 bpw.
- Latencia y throughput: no se reportan cifras absolutas de tokens por segundo (solo aceptacion media por ronda); no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | Drafter especulativo EXL3 8bpw | 921,7M (5 capas) | no disponible | safetensors EXL3 | Mistral 5 Open Weight | Hugging Face, 379 descargas |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | Drafter especulativo BF16 | 921,7M (5 capas) | no disponible | safetensors BF16 | no disponible | Hugging Face |
| MTP head integrado (en checkpoints 3.02 / 2.18 bpw de abliter8-ai) | Head de prediccion multi-token embebido | no disponible | no disponible | safetensors EXL3 | no disponible | Hugging Face |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 | Modelo objetivo cuantizado (no drafter) | 95B (A7B) | no disponible | safetensors EXL3 | no disponible | Hugging Face |

La comparativa de rendimiento con drafters alternativos no esta disponible mas alla de los datos de aceptacion del propio autor frente a su version BF16.

## Limitaciones y advertencias

- El modelo no es autonomo: no genera texto final por si mismo; requiere el modelo objetivo `NemoChonk-Nano-95B-A7B-Preview` y el runtime ExLlamaV3.
- El campo `inference: false` en la model card indica que no se ha verificado inferencia directa en la infraestructura del Hub.
- Dependencia del runtime: la cuantizacion EXL3 `mul1` con `exllamav3` limita la portabilidad frente a llama.cpp, vLLM u otros motores.
- Las metricas de aceptacion (1,83 / 1,72 tok/round) fueron medidas por el autor en una version concreta (ExLlamaV3 v1.5.5) sobre dos "tiers" de hardware no detallados; pueden no transferirse a otras configuraciones.
- La licencia Mistral 5 Open Weight puede imponer restricciones de uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en produccion.
- Los idiomas soportados se declaran en los tags de la model card (en, fr, de, zh) pero el campo de metadatos del Hub no los recoge; la evaluacion multilingue real no se documenta.
- Riesgo de alucinacion: no aplica directamente al drafter como tal, pero la calidad final depende enteramente del modelo objetivo y de la verificacion greedy o por rejection sampling configurada en el servidor.
- El repositorio tiene muy poca traccion (379 descargas, 1 like) y fue creado el 20 de diciembre de 2026; el ecosistema de terceros alrededor de este drafter es escaso.
- Incompatibilidad potencial con checkpoints objetivo que ya embeben el MTP head `s125` (3.02 / 2.18 bpw): el autor indica que este drafter externo solo es necesario si se elige DFlash2 o se empareja con checkpoints uniformes EXL3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Modelo base (drafter BF16): https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint objetivo EXL3 uniforme: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Checkpoint objetivo EXL3 3.02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Checkpoint objetivo EXL3 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Perfil del autor en Hugging Face: https://huggingface.co/abliter8-ai
- Organizacion TensorFold en Hugging Face: https://huggingface.co/TensorFold
- Licencia (LICENSE.md del repositorio): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw/blob/main/LICENSE.md
- Imagen de cabecera del proyecto: https://abliter8-ai.b-cdn.net/a8-github/AE657BCC-C186-45DF-A981-98EF121167AB.png
