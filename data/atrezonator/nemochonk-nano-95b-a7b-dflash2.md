# atrezonator/NemoChonk-Nano-95B-A7B-DFlash2

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2 es un modelo borrador (drafter) de decodificacion especulativa basado en bloque de difusion DFlash2, desarrollado por atrezonator y publicado en Hugging Face. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens candidatos que un modelo objetivo de mayor tamano verifica de forma exacta, acelerando la inferencia sin alterar la distribucion de salida. El objetivo para el que fue entrenado es mistralai/NemoChonk-Nano-95B-A7B-Preview, al que acompana como adaptador segun la model card.

El modelo tiene 921,7 millones de parametros en 5 capas BF16 (81 tensores, 1,84 GB) y reutiliza el vocabulario del objetivo (262.144 tokens). Se entreno on-policy sobre 84.987 conversaciones y 46,28 millones de tokens unicos generados por el propio modelo objetivo, con destilacion KL y entrenamiento conjunto de un selector de candidatos de rango bajo. Su relevancia actual radica en que permite aceleracion de hasta 3,5 veces sobre la linea base en decodificacion estocastica manteniendo verificacion 100% lossless, con soporte de cadenas lineales y de expansion en arbol Tree-DFlash2.

La informacion disponible es la de la model card publicada en el momento de creacion del repositorio (30 de diciembre de 2026), con 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (modelo borrador de difusion por bloques, transformer de 5 capas con atencion deslizante y atencion completa) |
| Parametros totales | 921.720.064 (921,7 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como valor propio; el ejemplo de despliegue usa `--context 262144` para el modelo objetivo |
| Tipos de cuantizacion | BF16 nativo; el ecosistema TensorFold menciona cuantizacion `LBF11` y `MXFP4` para el despliegue |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`, archivo LICENSE.md) |
| Formato de pesos | safetensors (bfloat16, 81 tensores, 1.843.449.008 bytes) |

Detalles adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| `hidden_size` / `intermediate_size` | 3072 / 12288 (MLP con compuerta SiLU) |
| `num_hidden_layers` | 5 (4 con ventana deslizante de 4096 + 1 con atencion completa; `no_rope_layers: [4]`) |
| `num_attention_heads` / `num_key_value_heads` / `head_dim` | 24 / 8 / 128 |
| `block_size` / `mask_token_id` | 16 / 999 |
| `conv_kernel_size` / `conv_group_size` | 4 / 16 |
| `selector_rank` / `selector_top_k` | 256 / 32 (CandidateSelector, puntuador bilineal de pares de rango bajo) |
| `target_layer_ids` / `tap_mode` | [0, 10, 19, 29, 39] / `block_readout` |
| `vocab_size` / `draft_vocab_size` | 262144 / 262144 (reutiliza `lm_head` del objetivo, sin atar) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash2 que genera bloques de 16 tokens mediante difusion en bloque. Su arquitectura es un transformer de 5 capas con 24 cabezas de atencion y 8 cabezas KV (dimension de cabeza 128), MLP con compuerta SiLU de dimension intermedia 12288 y capas convolucionales con kernel 4 y grupo 16. Cuatro de las cinco capas usan ventana deslizante de 4096 y la quinta usa atencion completa, lo que permite capturar dependencias locales con coste reducido y reservar la atencion completa para una unica capa. Las caracteristicas del modelo objetivo se extraen de las capas 0, 10, 19, 29 y 39 en modo `block_readout` (lectura exacta posterior a la salida de cada bloque). El vocabulario de 262.144 tokens reutiliza el `lm_head` del objetivo sin atar pesos.

El entrenamiento se realizo on-policy sobre 84.987 conversaciones con `BOS=1` y 46,28 millones de tokens unicos, de los cuales 35,98 millones fueron generados directamente por NemoChonk-Nano-95B-A7B-Preview (60% greedy y 40% con temperatura 1,0 y `min_p=0,005`). La mezcla estratificada fue: ficcion creativa 29,2%, ensayos y explicaciones tecnicas 28,5%, razonamiento/thinking 24,4%, codigo 13,5% y llamadas a herramientas 4,4%. El plan de entrenamiento cubrio 250,08 millones de tokens vistos (28.712 pasos) con LR coseno de 6e-4 a 3e-5, destilacion KL, regularizacion de norma residual (`rMax = 3.111`) y entrenamiento por pares del CandidateSelector con rango 256 y `top_k` 32. En validacion estratificada retenida de 160 conversaciones se obtuvo `val_kl0 = 0,979 nats`, precision por ranura s0..s2 de 68,2% / 50,2% / 39,8% y aceptacion media de 3,31 tokens por ronda (pico 3,34).

## Capacidades

- Borrador de especulacion sin perdida: la verificacion en el modelo objetivo es exactamente equivalente a la decodificacion greedy y al muestreo especulativo con rechazo, con los parametros recomendados de Mistral 5 (`temperature=1.0, top_p=1.0, min_p=0.005`).
- Expansion lineal por cadena DFlash2 y expansion en arbol Tree-DFlash2 con seleccion de candidatos mediante CandidateSelector, sin pasos adicionales.
- Especializacion por dominio: mayor tasa de aceptacion en llamadas a herramientas (4,47 tokens/ronda en validacion), codigo (4,14), thinking (3,46), ensayos (2,38) y prosa creativa (2,36).
- Compatibilidad con motores de inferencia CUDA, Vulkan y Apple Silicon (Metal) a traves de TensorFold.
- Soporta generacion en contexto largo: el ejemplo de despliegue usa 262.144 tokens de contexto y caché de prompt de 16 GiB.
- No incluye capacidad de vision, audio ni generacion autonoma: su unica salida son token drafts para el objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion con NemoChonk-Nano-95B-A7B-Preview: integrar el drafter en el entrenamiento de servido para reducir la latencia por token; los datos medidos indican de 98,5 a 150,2 tokens/s de media en 11 pruebas.
- Atencion al cliente con tool calling: los prompts de llamada a herramientas alcanzan 322,7 tokens/s y 6,75 tokens/ronda con Tree-DFlash2, adecuado para agentes que encadenan funciones con baja latencia.
- Generacion de codigo en pipelines de CI/CD: con 173,7 tokens/s en generacion Python y 3,00 tokens/ronda de aceptacion, resulta util para completar codigo y generar parches dentro de herramientas internas.
- Generacion de SQL interactiva: con 168,4 tokens/s y 2,87 tokens/ronda, viable para asistentes de consulta sobre esquemas que requieren respuestas cortas y precisas.
- Prosa estocastica a temperatura 1,0: con 343,4 tokens/s y 7,00 tokens/ronda es el escenario de mayor ganancia, util para chatbots con salida creativa.
- Razonamiento y matematicas en modo thinking: entre 148,3 y 154,9 tokens/s con 2,45-2,58 tokens/ronda, adecuado para asistentes que exhiben cadenas de razonamiento.
- Servido local en Apple Silicon: el drafter es portable a M5 Ultra con TensorFold Metal 4.1 y cuantizacion `LBF11`/`MXFP4` manteniendo verificacion lossless.

## Benchmarks y rendimiento

Longitud de aceptacion en evaluacion dual de 18 prompts no vistos, 128 tokens generados y `block_size=16`:

| Dominio | Greedy (T=0) | Muestreo Mistral 5 (T=1.0, min_p=0.005) |
|---|---:|---:|
| Prosa directa (3 prompts) | 1,99 tok/ronda | 1,91 tok/ronda |
| Prosa dificil no vista (6 prompts) | 2,07 tok/ronda | 1,86 tok/ronda |
| Thinking / razonamiento (3 prompts) | 2,63 tok/ronda | 2,46 tok/ronda |
| Codigo (3 prompts: Python, Rust, SQL) | 2,98 tok/ronda | 2,66 tok/ronda |
| Tool calling (3 prompts) | 3,66 tok/ronda | 3,74 tok/ronda |
| Media de 18 prompts | 2,57 tok/ronda | 2,42 tok/ronda |

Velocidad extremo a extremo en Apple M5 Ultra con TensorFold Metal 4.1 (LBF11 + MXFP4 nativo + Tree-DFlash2, 2,75 ms por borrador individual, verificacion 100% lossless):

| Carga de trabajo | Sin drafts | Tree-MTP adaptativo | Tree-DFlash2 (8x4) | Aceptacion |
|---|---:|---:|---:|---:|
| Prosa greedy no vista (5 prompts) | 100,7 tok/s | 123,1 tok/s | 140,6 tok/s (hasta 166,5) | 2,23 tok/ronda |
| Prosa estocastica | 98,8 tok/s | 224,9 tok/s | 343,4 tok/s | 7,00 tok/ronda |
| Thinking (`math_combo`) | 100,8 tok/s | 145,5 tok/s | 148,3-154,9 tok/s | 2,45-2,58 tok/ronda |
| Codigo Python (`python_lru`) | 99,1 tok/s | 167,4 tok/s | 173,7 tok/s | 3,00 tok/ronda |
| SQL (`sql_window`) | 96,1 tok/s | 137,3 tok/s | 168,4 tok/s | 2,87 tok/ronda |
| Tool calling paralelo (`weather_flights`) | 82,3 tok/s | 206,7 tok/s | 322,7 tok/s | 6,75 tok/ronda |
| Media de 11 prompts | 98,5 tok/s | 130,9 tok/s | 150,2 tok/s | 2,46 tok/ronda |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que el modelo es un borrador y no un generador autonomo.

## Requisitos de hardware

- Almacenamiento: 1,84 GB en BF16 para el drafter; se anaden los pesos del modelo objetivo y la caché de prompt.
- VRAM para el drafter: aproximadamente 2 GB en BF16; la cuantizacion LBF11 o MXFP4 en TensorFold reduce esta cifra.
- Tarjetas recomendadas: el modelo esta probado en Apple M5 Ultra con Metal 4.1. Para CUDA y Vulkan, TensorFold es compatible segun las etiquetas, pero no hay datos publicados de VRAM ni de rendimiento por GPU concreta (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; la carga total depende sobre todo del modelo objetivo de 95B con 7B activos.
- Despliegue: `tensorfold-native serve` con `--drafter` y el ejemplo `--context 262144 --prompt-cache-gib 16 --port 18655`. No es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Rendimiento observado: media de 150,2 tokens/s en M5 Ultra con Tree-DFlash2 frente a 98,5 tokens/s sin drafts; latencia de borrador individual de 2,75 ms.

## Comparativa con modelos similares

No hay datos en la informacion disponible sobre otros borradores DFlash2 equivalentes. La unica referencia comparativa es la del propio autor con Tree-MTP adaptativo del ecosistema TensorFold, ya recogida en la tabla de rendimiento (150,2 frente a 130,9 tokens/s y 98,5 tokens/s sin drafts).

| Modelo | Funcion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2 | Borrador DFlash2 para NemoChonk-Nano-95B-A7B-Preview | 921,7 M | no disponible | mistral-5-ecosystem-open-weight-license | 0 descargas, 0 likes |
| Tree-MTP adaptativo (TensorFold) | Borrador generico del ecosistema TensorFold | no disponible | no disponible | no disponible | no disponible |
| Otros borradores de codigo abierto | Borrador de especulacion para modelos 70-100B | no disponible | no disponible | varia | no disponible |

## Limitaciones y advertencias

- El modelo no genera texto autonomo: solo produce drafts que el objetivo verifica; sin el modelo NemoChonk-Nano-95B-A7B-Preview no tiene utilidad.
- La longitud de contexto y los idiomas soportados no se detallan; la model card no declara idiomas, por lo que cualquier idioma distinto de los datos de entrenamiento no esta garantizado.
- La licencia `mistral-5-ecosystem-open-weight-license` condiciona el uso comercial y la redistribucion; debe revisarse LICENSE.md antes de desplegar en produccion.
- Los datos de velocidad se midieron exclusivamente en Apple M5 Ultra con Metal 4.1 y cuantizacion LBF11/MXFP4; no hay cifras publicadas para CUDA ni Vulkan.
- La aceptacion depende mucho del dominio: 1,86-1,91 tokens/ronda en prosa dificil frente a 6,75-7,00 en tool calling y prosa estocastica; en greedy la ganancia es menor.
- Aunque la verificacion se declara 100% lossless, esto asume el muestreo recomendado de Mistral 5 (`temperature=1.0, top_p=1.0, min_p=0.005`); otra configuracion puede no estar cubierta por las garantias publicadas.
- El repositorio esta recien creado (30 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia independente de reproducibilidad de los numeros publicados.
- Riesgo de sesgo y alucinacion: no hay informacion disponible sobre evaluaciones de seguridad o sesgo del drafter, y este hereda las caracteristicas del modelo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atrezonator/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo: https://huggingface.co/atrezonator/NemoChonk-Nano-95B-A7B-DFlash2/blob/main/LICENSE.md
