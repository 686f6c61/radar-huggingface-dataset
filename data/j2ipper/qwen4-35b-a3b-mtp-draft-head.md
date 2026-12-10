# j2ipper/Qwen4-35B-A3B-MTP-draft-head

## Resumen

Qwen4-35B-A3B MTP draft head es un componente auxiliar para decodificacion especulativa, no un modelo de lenguaje autonomo. Lo publica el usuario j2ipper y consiste en los pesos densos del bloque de multi-token prediction (MTP) del modelo Qwen4-35B-A3B de Alibaba Cloud, entrenados especificamente para proponer tokens candidatos que el modelo base verifica despues. El fichero resultante ocupa 69.106.688 bytes (unos 0,1 GB) y se distribuye en un formato binario propio del runtime Talus, no en safetensors ni GGUF.

Su relevancia es practica: sustituye la cabeza MTP sin entrenar que trae el modelo base por una entrenada, lo que acelera la generacion sin alterar la salida. Segun las mediciones del autor en un Framework Desktop con Strix Halo y 128 GB, la decodificacion alcanza 102,4 tok/s en chat con muestreo, 110,9 tok/s en codigo greedy y 153,7 tok/s en edicion de ficheros completa, con tasas de aceptacion de tokens propuestos del 70,5 %, 85,4 % y 97,5 % respectivamente. El modelo base Qwen4-35B-A3B es un MoE de 35.000 millones de parametros totales con 3.000 millones activos, aunque la model card de este fichero no detalla su arquitectura interna ni su ventana de contexto.

La licencia es Apache 2.0, heredada del modelo base, y el entrenamiento se hizo exclusivamente sobre UltraChat-200k (MIT), sin otros datasets. Es un artefacto de optimizacion de inferencia: quien no use Talus 2.0 necesitara reconstruir el directorio de runtime con las herramientas del proyecto y el GGUF cuantizado UD-Q4_K_M del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque MTP denso (attention, proyecciones, norms, router y shared expert) del modelo Qwen4-35B-A3B, en layout de runtime Talus |
| Parametros totales | no disponible (fichero de 69.106.688 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El head se ejecuta con `--mtp-q4 head`; el modelo base asociado se distribuye en GGUF UD-Q4_K_M |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario de Talus (`qwen4-35b-a3b-mtp-draft-head.bin`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El fichero contiene los pesos densos del bloque MTP del modelo base: atencion, proyecciones, capas de normalizacion, router y shared expert, serializados en el layout que espera el runtime de Talus. No es un transformer completo ni un modelo draft independiente al uso; es una cabeza que se superpone a la estructura derivada del GGUF del modelo base. El proceso de montaje descrito implica generar el directorio de runtime con `mtp_rt_gguf.py` y `mtp_native_experts.py` a partir del primer shard del GGUF `unsloth/Qwen4-35B-A3B-GGUF` (UD-Q4_K_M), copiar este `dense.bin` encima del head sin entrenar y ejecutar con el vocabulario draft `dv-encode-51068.bin` (204.272 bytes).

El entrenamiento, identificado como run sd2u del 2026-12-05, usa como unicas etiquetas las distribuciones next-token del propio modelo objetivo (top 64), ensenadas mediante teacher forcing recursivo a lo largo de tres pasos de draft. Los datos provienen integramente de UltraChat-200k (`test_sft`): 1.946 transcripciones y 1.029.903 tokens en total, de los cuales 871 transcripciones (469.638 tokens) emparejan un prompt con la respuesta original del dataset usada como contexto, y 1.075 transcripciones (560.265 tokens) emparejan un prompt con una respuesta muestreada por Qwen4-35B-A3B. No se empleo ningun otro dataset ni se menciona RLHF o DPO.

## Capacidades

- Propuesta de hasta 4 tokens por paso en decodificacion especulativa exacta (`--spec 4 --spec-min-p 0.6`), con verificacion de cada token por el modelo base.
- Garantia de fidelidad: el texto greedy es identico con o sin el head, y el texto muestreado sigue la distribucion propia del modelo en ambos casos.
- Aceleracion medible en tres regimenes: chat con muestreo, generacion de codigo greedy y edicion de ficheros completa.
- Integracion nativa con Talus 2.0 mediante `talus setup`, donde el drafter MTP es una opcion seleccionable (el drafter por defecto para Qwen4-35B-A3B es DFlash2).
- Verificacion de integridad por SHA-256 durante la descarga automatizada.
- No aporta capacidades generativas propias: no genera texto de forma autonoma, no soporta tool calling por si mismo ni razonamiento multi-paso; todas esas capacidades dependen del modelo base Qwen4-35B-A3B.

## Casos de uso

- Servicio de chat interactivo de baja latencia: con 102,4 tok/s en decodificacion muestreada y una tasa de aceptacion del 70,5 %, reduce el tiempo hasta el primer token completo en conversaciones multi-turno servidas por Talus.
- Asistencia de codigo en editor o IDE: en modo greedy alcanza 110,9 tok/s con el 85,4 % de tokens propuestos aceptados, lo que se traduce en autocompletado y generacion de fragmentos mas agiles sin cambiar el codigo producido.
- Edicion automatizada de ficheros completos: el escenario con mejor rendimiento (153,7 tok/s y 97,5 % de aceptacion) encaja en herramientas de refactorizacion o reescritura de ficheros donde la salida greedy debe ser determinista y rapida.
- Despliegue en hardware de sobremesa con memoria unificada: las mediciones del autor en un Framework Desktop con Strix Halo y 128 GB demuestran viabilidad en equipos compactos, no solo en servidores con GPU dedicada.
- Pipelines de CI/CD con generacion de codigo determinista: al garantizar salida greedy identica, puede insertarse en procesos que exigen reproducibilidad byte a byte.
- Sustitucion de la cabeza MTP sin entrenar en instalaciones existentes de Talus 2.0: mejora la velocidad de chat y codigo sin tocar el modelo base ni el resto de la configuracion.
- Evaluacion comparativa de estrategias de decodificacion especulativa: permite contrastar el drafter MTP frente a DFlash2 (el predeterminado) en el mismo hardware y modelo.

## Benchmarks y rendimiento

Mediciones del autor con `talus-server` en Framework Desktop (Strix Halo, 128 GB), release candidate de Talus 2.0, configuracion que escribe `talus setup` con la opcion MTP, media de 12 rondas con servidor reiniciado:

| Panel | Decodificacion (tok/s) | Tokens propuestos aceptados |
|---|---:|---:|
| chat (muestreo) | 102,4 | 0,705 |
| codigo (greedy) | 110,9 | 0,854 |
| edicion (greedy, ficheros completos) | 153,7 | 0,975 |

No se han publicado resultados en la informacion disponible para benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) ni comparaciones con otros drafters en las mismas condiciones.

## Requisitos de hardware

- El head en si ocupa 69.106.688 bytes (unos 66 MiB) y se ejecuta cuantizado en Q4 (`--mtp-q4 head`), por lo que su huella adicional de memoria es marginal frente al modelo base.
- El requisito real lo marca Qwen4-35B-A3B en GGUF UD-Q4_K_M, distribuido en dos shards; se necesita memoria suficiente para el modelo completo mas el directorio de runtime MTP.
- Configuracion de referencia validada: Framework Desktop con Strix Halo y 128 GB de memoria unificada.
- VRAM estimada para GPU dedicada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor solo documenta el caso Strix Halo.
- Opciones de despliegue: exclusivamente Talus 2.0 (`talus setup`, `talus-server`) con las herramientas `mtp_rt_gguf.py` y `mtp_native_experts.py` y `gguf-py` de llama.cpp en el commit `3cf03257f219afbe7334045ff7c6a06ac68c627d`. No se documenta soporte para vLLM, llama.cpp directo, Ollama ni TGI.
- Latencia y throughput: 102,4 a 153,7 tok/s segun panel, con las tasas de aceptacion indicadas en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B MTP draft head (este) | Cabeza MTP para decodificacion especulativa | Fichero de 69,1 MB | no disponible | 102,4-153,7 tok/s en Strix Halo | Apache 2.0 | Hugging Face, requiere Talus 2.0 |
| Cabeza MTP sin entrenar de Qwen4-35B-A3B | Cabeza MTP por defecto | no disponible | no disponible | Mas lenta en chat y codigo (sin cifras publicadas) | Apache 2.0 | Incluida con el modelo base |
| DFlash2 | Drafter por defecto de Talus para Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Incluido en Talus 2.0 |

No hay datos publicados que permitan comparar este head con drafters de otros proyectos (EAGLE, Medusa, cabezas MTP de otras familias) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el runtime de Talus y el GGUF del modelo base no produce ninguna salida util.
- El formato binario propietario impide su uso directo en vLLM, llama.cpp, Ollama o TGI; la integracion exige reconstruir el directorio de runtime con herramientas y commits concretos.
- Las cifras de rendimiento proceden de una unica configuracion de hardware (Strix Halo, 128 GB) y de un release candidate de Talus 2.0; no hay validacion independiente ni en GPU dedicadas.
- El entrenamiento se limita a 1.946 transcripciones y 1.029.903 tokens de UltraChat-200k, con prompts de primeros turnos de usuario; el comportamiento fuera de ese dominio conversacional no esta documentado.
- No se declaran idiomas soportados; la cobertura linguistica depende del modelo base y no esta cuantificada.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; al no alterar la distribucion de salida, hereda los del modelo base, pero no se aportan analisis propios.
- La licencia Apache 2.0 permite uso comercial, pero el fichero es un derivado modificado de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud) y el autor remite al fichero `NOTICE` para las atribuciones, que debe conservarse.
- Dependencia de versiones fijas: el GGUF `unsloth/Qwen4-35B-A3B-GGUF` en el commit `85a51187d937d87d799be9a10fa30732ee31432c`, el shard con SHA-256 `e726deb276e49404c7f4c9f9b095755f658504fc7a2debd81c23f50be45f7d76` y el vocabulario draft `dv-encode-51068.bin` con SHA-256 `0efa11a688e43210b8ffb214d1c383c053d01ba0fa738833a7b0df0024aded7e`. Cualquier desviacion invalida el montaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j2ipper/Qwen4-35B-A3B-MTP-draft-head
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Talus (repositorio publico): https://github.com/nsbradley88/talus-public
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
