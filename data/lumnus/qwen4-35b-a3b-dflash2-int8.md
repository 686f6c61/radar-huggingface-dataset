# Lumnus/Qwen4-35B-A3B-Dflash2-INT8

## Resumen

Qwen4-35B-A3B-Dflash2-INT8 es un modelo borrador (draft model) cuantizado a INT8 en formato W8A8 que acompaña a Qwen4-35B-A3B y sus cuantizaciones dentro de un esquema de decodificacion especulativa DFlash2. Lo publica el usuario Lumnus como cuantizacion data-free round-to-nearest del modelo RadixArk/Qwen4-35B-A3B-Dflash2, manteniendo intacta la arquitectura y los codebooks BF16 del original. No es un modelo generativo autonomo: su funcion es proponer tokens que el modelo objetivo verifica, acelerando la inferencia.

El modelo se distribuye en formato compressed-tensors y esta pensado para motores que soporten DFlash2 capturando los estados ocultos del objetivo al estilo SGLang. Con 395.158.784 parametros en pesos completos y un repositorio de 0,5 GB, la version INT8 reduce el tamano de fichero un 34 % respecto al borrador BF16 y libera espacio de cache KV, con mejoras ligeras de aceptacion y velocidad de decodificacion en codigo.

Su relevancia actual radica en que permite desplegar decodificacion especulativa con un borrador cuantizado en GPUs con soporte INT8 (Intel, AMD, NVIDIA Ampere o superior) y en motores compatibles, sin atarse a un unico backend. La licencia es Apache 2.0 y el modelo base pertenece a RadixArk, construido sobre el metodo DFlash, con el modelo objetivo desarrollado por el equipo Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador DFlash2 para decodificacion especulativa; arquitectura sin cambios respecto al BF16 original) |
| Parametros totales | 395.158.784 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (round-to-nearest, data-free), formato compressed-tensors; solo se cuantizaron 46 capas lineales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador DFlash2 que acompaña a un modelo objetivo mayor (Qwen4-35B-A3B o cualquiera de sus cuantizaciones) en un esquema de decodificacion especulativa. El borrador propone varios tokens por paso y el objetivo los verifica, de modo que la arquitectura del borrador replica la del DFlash2 original de RadixArk sin modificaciones estructurales; unicamente se han cuantizado las 46 capas lineales a INT8 W8A8 mediante round-to-nearest sin entrenamiento adicional (data-free), y se ha anadido un bloque `quantization_config` a `config.json`. Los codebooks BF16 originales se conservan.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO. La innovacion tecnica destacable es la propia cuantizacion INT8 del borrador: reduce el fichero un 34 %, deja mas espacio para cache KV (2.533.834 tokens frente a 2.508.107, un +1,0 %) y mantiene o mejora ligeramente la tasa de aceptacion y la decodificacion en codigo. El borrador captura los estados ocultos del objetivo al estilo SGLang, configurado en `config.json`.

## Capacidades

- Generacion de tokens como borrador en decodificacion especulativa DFlash2, con verificacion por parte del modelo objetivo.
- Aceleracion de la inferencia del modelo objetivo (Qwen4-35B-A3B o cuantizaciones como Lumnus/Qwen4-35B-A3B-W4A8-AutoRound).
- Compatibilidad con motores que soporten DFlash2 y captura de estados ocultos al estilo SGLang (por ejemplo, vLLM con `speculative-config`).
- Ejecucion en GPUs con soporte INT8: Intel, AMD y NVIDIA Ampere o superior.
- Soporte de tensor parallel del borrador alineado con el del objetivo (`draft_tensor_parallel_size`).
- No es un modelo autonomo: no genera respuestas finales por si mismo, no dispone de tool calling, agentes ni capacidades multimodales documentadas.

## Casos de uso

- Aceleracion de servidores de inferencia con vLLM: configurar el borrador INT8 como draft model mediante `--speculative-config` con `method: dflash` y `num_speculative_tokens` (7 en el ejemplo del autor) para reducir la latencia por token del modelo objetivo.
- Despliegue en Intel Arc Pro B70: el kit Lumnus/b70-flash-next lo integra en sus presets `q4m*-l35d8d-8`, permitiendo decodificacion especulativa en GPUs Intel Arc con el motor `l35`.
- Generacion de codigo de alta velocidad: en las pruebas del autor, con el objetivo W4A8-AutoRound, el borrador INT8 alcanza 5,58 tokens por paso y 373,7 tok/s en decodificacion de codigo (+3,8 % frente al borrador BF16), lo que lo hace adecuado para asistentes de codigo con requisitos de throughput.
- Optimizacion de memoria en despliegues con contexto largo: al reducir el fichero un 34 % y aumentar el espacio de cache KV (+1,0 %, hasta 2.533.834 tokens en la configuracion probada), encaja en entornos con presupuesto de VRAM ajustado.
- Experimentacion con decodificacion especulativa en GPUs de consumo o workstation: al ser INT8 y compatible con NVIDIA Ampere o superior, permite probar DFlash2 en tarjetas como RTX 30/40 sin necesidad de un borrador BF16 mas pesado.
- Integracion en pipelines de inferencia multi-GPU: el parametro `draft_tensor_parallel_size` permite repartir el borrador entre varias tarjetas alineandolo con el tensor parallel del objetivo.
- Evaluacion comparativa de cuantizaciones de borradores: sirve como referencia para medir el impacto de INT8 frente a BF16 en tasa de aceptacion y throughput en tareas de codigo y prosa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (2 x Arc Pro B70, motor `l35`, objetivo Lumnus/Qwen4-35B-A3B-W4A8-AutoRound, thinking off, ejecuciones unicas):

| Metrica | Borrador BF16 original | Este borrador INT8 |
|---|---|---|
| Cache KV, tokens | 2.508.107 | 2.533.834 (+1,0 %) |
| Codigo: tokens por paso / decodificacion | 5,55 / 360,1 tok/s | 5,58 / 373,7 tok/s (+3,8 %) |
| Prosa: tokens por paso / decodificacion | 2,14 / 135,1 tok/s | 2,05 / 133,4 tok/s (-1,3 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,5 GB en INT8, por lo que el borrador en si es ligero y el grueso de la VRAM lo consume el modelo objetivo.
- GPU recomendadas: cualquier GPU con soporte INT8, incluidas Intel (Arc Pro B70 en las pruebas del autor), AMD y NVIDIA Ampere o superior.
- Cabe en GPU de consumo: si, en tarjetas NVIDIA Ampere o posteriores con soporte INT8, siempre que el modelo objetivo quepa en la misma o en otras GPUs.
- Opciones de despliegue: vLLM con soporte DFlash2 (`--speculative-config`), motor `l35` del kit Lumnus/b70-flash-next en Intel Arc, y cualquier motor que soporte DFlash2 y capture estados ocultos al estilo SGLang.
- Latencia y throughput: en la configuracion probada por el autor, 373,7 tok/s en decodificacion de codigo y 133,4 tok/s en prosa con 2 x Arc Pro B70; no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumnus/Qwen4-35B-A3B-Dflash2-INT8 | 395.158.784 | no disponible | 373,7 tok/s en codigo (2 x Arc Pro B70) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (BF16) | no disponible | no disponible | 360,1 tok/s en codigo; fichero 34 % mayor | Apache 2.0 (segun el modelo derivado) | Hugging Face |
| Qwen/Qwen4-35B-A3B (objetivo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros borradores DFlash2 comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador: no produce respuestas finales por si mismo; requiere siempre un modelo objetivo que verifique cada token.
- La cuantizacion es round-to-nearest data-free, sin entrenamiento de recuperacion, por lo que puede degradar la tasa de aceptacion frente a un borrador entrenado o calibrado.
- En prosa el rendimiento empeora ligeramente frente al BF16 (-1,3 % en decodificacion y 2,05 frente a 2,14 tokens por paso), por lo que la mejora no es uniforme entre dominios.
- Los resultados publicados corresponden a una unica configuracion (2 x Arc Pro B70, motor `l35`, objetivo W4A8-AutoRound, thinking off, ejecuciones unicas) y no deben generalizarse.
- Requiere un motor que soporte DFlash2 y la captura de estados ocultos al estilo SGLang; no funciona en motores genericos sin esa integracion.
- No hay informacion sobre idiomas soportados, sesgos ni riesgos de alucinacion especificos; al ser un borrador, la calidad final depende del modelo objetivo.
- Licencia Apache 2.0 con el fichero LICENSE de RadixArk sin cambios; Lumnus no esta afiliado a RadixArk, Qwen, Intel ni al proyecto vLLM.
- El modelo tiene un uso muy reducido en el Hub (48 descargas, 0 likes) en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lumnus/Qwen4-35B-A3B-Dflash2-INT8
- Modelo base (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion objetivo recomendada: https://huggingface.co/Lumnus/Qwen4-35B-A3B-W4A8-AutoRound
- Kit para Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next
