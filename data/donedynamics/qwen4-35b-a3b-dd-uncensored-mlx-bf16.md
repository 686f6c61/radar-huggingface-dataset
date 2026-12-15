# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 es una version en precision bf16, empaquetada para MLX y Apple Silicon, de una edicion propia del modelo Qwen/Qwen4-35B-A3B del autor donedynamics en la que se han ablacionado las direcciones de rechazo (refusal abliteration). El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens y arquitectura `qwen4_moe`. Segun la model card, la edicion reduce los rechazos de 90/100 a 0/100 en un conjunto de prueba de 100 prompts de comportamiento danino.

La relevancia de esta publicacion es doble. Por un lado, ofrece una receta de cuantizacion especifica para esta arquitectura: los mixers de hiperconexion se mantienen en bf16, los embeddings y `lm_head` en 8 bits y el resto con grupo 32, lo que evita la degradacion de perplejidad que produce la cuantizacion uniforme a 4 bits. Por otro lado, incluye la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, con un aumento medido de 63,9 a 123,1 tok/s en un M3 Ultra.

El modelo es solo texto (sin vision), se distribuye bajo licencia Apache 2.0 y requiere una version no publicada de `mlx-lm` con soporte para la arquitectura `qwen4_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con mixers de hiperconexion y cabeza MTP |
| Parametros totales | 56.376.690.595 (metadatos del Hub); la model card indica 35B |
| Parametros activos | ~3B por token (segun la model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); el autor publica tambien builds 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las pruebas de cordura incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (layout de runtime de oMLX) |
| Tamano en disco | 112,8 GB (repo de 223,8 GB) |
| Vision | no (solo texto) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con cuatro flujos residuales combinados mediante mixers de hiperconexion. La build aqui descrita es una edicion del autor donedynamics que lee las direcciones de rechazo del modelo original, busca la intensidad de edicion frente a un presupuesto de deriva medido y verifica el resultado en cada precision con el modo de razonamiento activado y desactivado. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica destacable es la receta de cuantizacion: la cuantizacion uniforme a 4 bits con grupo 64 hace caer la perplejidad de 8,913 a 11,945; mantener los mixers de hiperconexion en bf16 la baja a 9,361, poner embeddings y `lm_head` en 8 bits la lleva a 9,201 y usar grupo 32 la deja en 8,926 (33 GB). Ademas, la build incluye la cabeza de prediccion multi-token de Qwen (una capa MoE, 31 tensores, subida del 7 de diciembre de 2026), que propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con plantilla de chat que razona por defecto (etiquetas think) y permite desactivar el razonamiento con `enable_thinking=False`.
- Razonamiento multi-paso en modo thinking, verificado con pruebas de aritmetica, codigo, JSON e instrucciones.
- Generacion de codigo y salida estructurada (JSON) segun las pruebas de cordura del autor.
- Capacidad multilingue parcial: las pruebas de cordura incluyen turco y ruso, aunque no hay lista oficial de idiomas.
- Decodificacion especulativa mediante la cabeza MTP, con velocidad de decodificacion casi duplicada en el hardware medido.
- Sin soporte de vision (solo texto); el autor remite a una variante VL para imagenes.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX y medido en un M3 Ultra, por lo que es adecuado para ejecutar un MoE de 35B en un Mac Studio o Mac con memoria unificada amplia sin GPU dedicada.
- Asistentes conversacionales sin filtros de rechazo: la ablacion de rechazo (0/100 en el conjunto de prueba) lo hace util para investigacion sobre seguridad, evaluacion de filtros y escenarios donde los rechazos del modelo original resultan indeseados.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite analizar libros, expedientes o repositorios completos en una sola pasada, con una penalizacion de velocidad medida de 46,9 a 43,0 tok/s al pasar a 16K de contexto.
- Generacion de codigo y salida estructurada: las pruebas de cordura incluyen codigo y JSON, y el modo thinking permite razonamiento previo en tareas de programacion.
- Servicio de inferencia de alto rendimiento en Mac: con la cabeza MTP activada en oMLX se alcanzan 123,1 tok/s, adecuado para aplicaciones interactivas con requisitos de latencia estrictos.
- Evaluacion comparativa de cuantizaciones: el autor publica builds 4, 6, 8 bits y bf16 con perplejidad y velocidad medidas, utiles para elegir el equilibrio entre tamano y calidad en despliegues con memoria limitada.
- Investigacion sobre ablacion de rechazo: la receta de lectura de direcciones de rechazo, busqueda de intensidad y presupuesto de deriva es replicable y sirve como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de perplejidad, velocidad y pruebas de cordura en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Cordura |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

La perplejidad se mide con 64 muestras fijas de 512 tokens; la familia tiene un bf16 de 9,069 ± 0,154, por lo que diferencias menores que un error estandar son ruido. Con MTP activado en oMLX la velocidad de decodificacion sube a 123,1 tok/s (4K de prompt, thinking desactivado). El autor advierte que son ejecuciones unicas en una sola maquina, no una suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria estimada: 113,6 GB de memoria pico en bf16 a 16K de contexto; 38,3 GB para la build 4-bit, 47,8 GB para 6-bit y 61,6 GB para 8-bit.
- GPU recomendadas: Apple M3 Ultra con 512 GB de memoria unificada (hardware de las mediciones). No hay mediciones en GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU consumer: la build bf16 no cabe en GPUs consumer de 24 GB; la build 4-bit (35,7 GB en disco, 38,3 GB de pico) tampoco cabe en una RTX 4090 de 24 GB. No se dispone de datos para GPUs de 48 GB o superiores.
- Opciones de despliegue: mlx-lm con la rama `qwen4-moe` (PR ml-explore/mlx-lm#2140, aun sin fusionar) y oMLX para la cabeza MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 46,9 tok/s en bf16 y 123,1 tok/s con MTP en M3 Ultra; prefill de ~2608 tok/s a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 | 35B (3B activos) | 1.048.576 | apache-2.0 | Hugging Face, solo MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 35B (3B activos) | 1.048.576 | apache-2.0 | Hugging Face, MLX, 35,7 GB |
| Qwen4-35B-A3B-DD-Uncensored-MLX-8bit | 35B (3B activos) | 1.048.576 | apache-2.0 | Hugging Face, MLX, 59,0 GB |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada. Frente al modelo base, la diferencia documentada es la tasa de rechazo (0/100 frente a ~90/100) y una perplejidad practicamente identica (9,069 frente a 8,913 en el modelo original). Frente a las builds cuantizadas del mismo autor, la bf16 es la referencia de calidad (perplejidad 9,069) a costa de 3,2 veces el tamano de la 4-bit y menor velocidad de decodificacion (46,9 frente a 61,4 tok/s).

## Limitaciones y advertencias

- La ablacion de rechazo elimina las barreras de seguridad del modelo base; no es adecuado para despliegues orientados al publico sin controles externos.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados.
- Requiere `mlx-lm` con soporte para `qwen4_moe` (PR abierto, no fusionado) y `trust_remote_code` para el tokenizador; sin esa version el modelo no carga.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` pequeno puede devolver solo razonamiento sin respuesta.
- Solo texto; no admite imagenes.
- Solo disponible en formato MLX para Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros runtimes.
- La cabeza MTP se entreno sobre el modelo original y no se reentreno tras la ablacion; la aceptacion de borradores se midio en esta build pero no se publican cifras de tasa de aceptacion.
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina.
- La discrepancia entre los 35B declarados en la model card y los 56.376.690.595 parametros de los metadatos del Hub no se explica en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la ablacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- PR de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama `qwen4-moe` de mlx-lm: https://github.com/jundot/mlx-lm
- Repositorio de builds y scripts: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados brutos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
