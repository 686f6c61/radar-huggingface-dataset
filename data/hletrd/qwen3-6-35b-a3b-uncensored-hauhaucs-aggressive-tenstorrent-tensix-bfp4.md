# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Esta ficha documenta una cuantizacion en bloque de punto flotante (`bfloat4_b`) del modelo Qwen3.6-35B-A3B en su variante "uncensored" (HauhauCS Aggressive), adaptada especificamente para las NPU Tensix de Tenstorrent. El modelo original es un transformer MoE de Qwen con 35 mil millones de parametros totales y 3 mil millones activos por token, del que esta version elimina la torre de vision y la capa MTP para dejar solo el decodificador de texto. La cuantizacion la firma `hletrd` como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.

El checkpoint resulta relevante para desarrolladores que despliegan LLMs en aceleradores Tensix y necesitan reducir la huella de memoria manteniendo fidelidad de salida: los pesos empaquetados en `bfloat4_b` ocupan 20,991 GB frente a los 69,32 GB del repositorio completo en 42 shards BF16. Frente al checkpoint de referencia dequantizado, la cuantizacion reporta una divergencia KL media de 0,04970 y un 89,90 % de acuerdo en la primera prediccion sobre una muestra de 8.188 tokens.

El modelo conserva el esquema de mezcla de expertos con Gated DeltaNet en atencion, y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales por parte del cuantizador, aunque el ajuste "uncensored" modifica los filtros de seguridad del modelo base y debe tenerse en cuenta en despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (MTP eliminado y torre de vision eliminada; solo decodificador de texto) |
| Parametros totales | 35B nominales segun el nombre del modelo; el recuento de parametros no esta verificado |
| Parametros activos | 3B nominales segun el nombre del modelo |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (BFP4); guardas de expertos compartidos, `lm_head`, embeddings y normas en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (42 shards BF16 en disco, 69,32 GB; pesos `bfloat4_b` empaquetados de 20,991 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos que combina atencion con Gated DeltaNet en capas de decodificacion. Esta distribucion cuantizada conserva tan solo el decodificador de texto y aplica `bfloat4_b` a atencion, Gated DeltaNet, expertos enrutados y expertos compartidos, mientras que las puertas de los expertos compartidos, la `lm_head`, los embeddings y las normas permanecen en `bf16` segun el mapa por proyeccion de `quant4.json`. Los pesos se dequantizaron desde el checkpoint de referencia upstream `Q8_K_P` (identificador `f12a584f`) para producir el formato objetivo.

No hay datos sobre el volumen de tokens, la composicion del dataset ni si el ajuste de la variante "uncensored" empleo RLHF, DPO u otras tecnicas de alineacion no disponible. La evaluacion comparativa publicada se realizo en BF16 con el checkpoint dequantizado `Q8_K_P` frente al base original, usando vLLM, decodificacion greedy (`temperature=0`), modo de pensamiento desactivado y `max_length=8192`; no hay resultados propios de la cuantizacion BFP4 mas alla de la metrica de divergencia KL y acuerdo top-1 sobre 8.188 tokens en ingles y coreano.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (aplicable `apply_chat_template`).
- Razonamiento y matematicas basicas segun la evaluacion de GSM8K (85,90 % estricto / 87,19 % flexible en el checkpoint dequantizado).
- Comprension de texto en ingles y coreano (segun la muestra de evaluacion de la cuantizacion).
- Admite bucle de generacion `model.generate` con `AutoModelForCausalLM` y `AutoTokenizer` de Transformers.
- Despliegue optimizado para NPU Tensix de Tenstorrent mediante los tags `tt-metal` y `ttnn`.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No soporta vision ni prediccion multi-token (torre de vision y capa MTP eliminadas).
- No se documenta tool calling, function calling ni modo de agentes en la informacion disponible.

## Casos de uso

- Despliegue en NPU Tensix: usar la cuantizacion `bfloat4_b` para ejecutar el generador de texto de 35B MoE en hardware Blackhole o Wormhole, reduciendo la huella de peso empaquetada a 20,991 GB frente a los 69,32 GB en BF16.
- Investigacion de cuantizacion block floating point: servir como punto de partida para reproducir metricas de KL y acuerdo top-1 frente al checkpoint `Q8_K_P` de referencia.
- Generacion de texto en procesamiento por lotes: aprovechar la firma MoE (3B activos por token) para obtener throughput alto en cargas de trabajo conversacionales de un solo turno o multi-turno.
- Asistentes conversacionales de dominio tecnico en ingles o coreano: emplear el formato chat templado y el checkpoint uncensored cuando el filtrado estandar del modelo base resulte demasiado restrictivo en dominios editoriales o de investigacion.
- Evaluacion comparativa base versus uncensored: usar los CSV y graficos `accuracy-mean-kl-dark.png` y `accuracy-top1-dark.png` incluidos en el repositorio para analizar el impacto de la cuantizacion en tareas como MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval.
- Integracion en pipelines de Transformers: cargar el modelo con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"` en servidores con suficiente memoria para 42 shards BF16.
- Pruebas de seguridad y red teaming: estudiar el efecto de un ajuste "uncensored" en las tasas de rechazo frente a un base alineado.

## Benchmarks y rendimiento

La model card reporta evaluaciones del checkpoint uncensored dequantizado (`Q8_K_P`) frente al base `Qwen/Qwen3.6-35B-A3B`, ambas en BF16 con vLLM, decodificacion greedy y `max_length=8192`, con el modo de pensamiento desactivado. La cuantizacion `bfloat4_b` dispone ademas de su propia metrica de divergencia KL y acuerdo top-1.

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36 % | 80,90 % | -1,46 pp |
| GSM8K (5-shot) | Estricto / Flexible | 86,88 % / 88,78 % | 85,90 % / 87,19 % | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27 % | 72,10 % | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78 % | 82,64 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst estricto | 84,10 % / 88,97 % | 83,18 % / 88,85 % | -0,92 / -0,12 pp |

Cuantizacion frente a referencia `Q8_K_P` dequantizada sobre 8.188 tokens en ingles y coreano:

| Cuantizacion | Tamano empaquetado | KL medio | Acuerdo top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90 % |

No se han publicado resultados de benchmarks propios (MMLU, HumanEval, GSM8K) para el checkpoint `bfloat4_b` desplegado en NPU Tensix en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano de los pesos empaquetados en `bfloat4_b` es de 20,991 GB; los 42 shards BF16 que alberga el repositorio ocupan 69,32 GB.
- GPU recomendadas: no disponibles para este formato. El checkpoint esta orientado a NPU Tensix de Tenstorrent (tags `tt-metal` y `ttnn`); no hay guia de GPU en la model card.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue documentadas: Transformers (`AutoModelForCausalLM`, `device_map="auto"`, `dtype="bfloat16"`) y la ruta Tensix mediante `tt-metal`/`ttnn`. Tambien se menciona vLLM en la evaluacion comparativa del checkpoint dequantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4 | 35B totales / 3B activos (nominales) | No disponible | Apache 2.0 | Hugging Face, 1.050 descargas |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / 3B activos (nominales) | No disponible | No disponible en la informacion | Modelo base de esta cuantizacion |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos (nominales) | No disponible | No disponible en la informacion | Modelo base original |

No hay mas datos comparativos (rendimiento, contexto o licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el nombre del modelo indica 35B totales y 3B activos, pero no se ha comprobado el recuento real.
- La cuantizacion `bfloat4_b` introduce una divergencia KL media de 0,04970 y un acuerdo top-1 del 89,90 %, por debajo del 100 % del checkpoint de referencia.
- El checkpoint elimina la torre de vision y la capa MTP: no puede realizar funciones de vision ni prediccion multi-token.
- La variante "uncensored" reduce los filtros de seguridad del modelo base; el ajuste puede aumentar el riesgo de contenido no deseado en produccion.
- Los idiomas soportados no estan documentados; la evaluacion de la cuantizacion usa solo ingles y coreano.
- La longitud de contexto no esta confirmada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la marca Tensix y Tenstorrent pertenecen a Tenstorrent Inc. y el proyecto es comunitario, no oficial.
- Los benchmarks reportados corresponden al checkpoint dequantizado, no directamente al BFP4 en NPU Tensix; la degradacion real en hardware debe validarse localmente.
- El repositorio es de 69,3 GB en BF16, lo que exige planificacion de almacenamiento y memoria elevada para la carga en Transformers.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base de la cuantizacion: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- BENCHMARKS.md (relativo al repositorio): ./BENCHMARKS.md
- Imagénes de metricas en el repositorio: accuracy-mean-kl-dark.png, accuracy-top1-dark.png
