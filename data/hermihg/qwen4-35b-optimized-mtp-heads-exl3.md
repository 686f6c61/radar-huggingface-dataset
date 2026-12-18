# HermiHg/Qwen4-35B-optimized-mtp-heads-exl3

## Resumen

Qwen4-35B-optimized-mtp-heads-exl3 es un sidecar de cuantizacion EXL3 de precision mixta por grupos que contiene exclusivamente los tensores de la cabeza MTP (Multi-Token Prediction) del modelo Qwen4-35B-A3B, publicado por el usuario HermiHg. No es un modelo independiente: es una cabeza borrador (draft head) disenada para decodificacion especulativa en exllamav3, que propone tokens mientras el modelo objetivo los verifica, manteniendo la salida identica a la del objetivo (decodificacion sin perdida).

El repositorio ofrece dos checkpoints, `mtp-2.27bpw.safetensors` (228,6 MiB) y `mtp-2.98bpw.safetensors` (301,1 MiB, recomendado), que se colocan junto al modelo base y sobrescriben sus pesos MTP integrados por orden alfabetico de carga en exllamav3. El interes practico esta en el ahorro de VRAM y en la mejora de la longitud de borrador aceptada: el checkpoint de 2,98 bpw iguala en calidad a las referencias de 4,39 y 6,29 bpw con menos de la mitad del tamano, y el de 2,27 bpw supera a la referencia de 2,42 bpw siendo mas pequeno.

La relevancia es acotada pero tecnica: para quienes sirven Qwen4-35B-A3B con decodificacion especulativa MTP en exllamav3, este sidecar reduce el coste en memoria de la cabeza borradora sin degradar la calidad del borrador. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) con bloque de atencion dispersa con indexer, experto compartido y 256 expertos enrutados (MoE); cuantizacion EXL3 de precision mixta por grupos |
| Parametros totales | No disponible (solo se publican tamanos y bpw efectivos de los checkpoints) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | EXL3 (exllamav3), precision mixta por grupos: 2,27 bpw y 2,98 bpw efectivos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (solo tensores `mtp.*`) |

## Arquitectura y entrenamiento

El sidecar no es un modelo entrenado desde cero, sino una cuantizacion de la cabeza MTP del modelo base Qwen4-35B-A3B. Los ficheros contienen unicamente los tensores `mtp.*`: las proyecciones de entrada (`fc_embedding`, `fc_hidden`), un bloque de atencion (incluido el `indexer` de atencion dispersa), el experto compartido siempre activo y los 256 expertos enrutados (con `gate`+`up` fusionados y `down`). Las normas, las hiperconexiones y las puertas del router se mantienen sin cuantizar.

La innovacion tecnica es la asignacion de bits por grupo, que concentra el presupuesto de precision donde mas importa: en el checkpoint de 2,98 bpw, `input_fc` usa 8 bits, `attn` 6 bits, `indexer` y `shared` 8 bits, `egateup` 2,5 bits y `edown` 2,5 bits; en el de 2,27 bpw, `input_fc` baja a 6 bits, `attn` a 4, `egateup` a 1,5 y `edown` se mantiene en 2,5. El grupo `aux` se asigna automaticamente. No se dispone de datos sobre el entrenamiento del modelo base ni sobre el proceso de calibracion de la cuantizacion.

## Capacidades

- Generacion de tokens como cabeza borradora en decodificacion especulativa MTP: propone tokens que el modelo objetivo verifica, con salida final identica a la del objetivo.
- Funciona como sidecar que sobrescribe la cabeza MTP integrada del modelo base al colocarse en el mismo directorio (orden alfabetico de carga en exllamav3).
- Compatible con Qwen4-35B-A3B y cualquier derivado construido sobre esa base (variantes Swift, uncensored, abliterated).
- No realiza generacion autonoma ni dispone de capacidades de chat, tool calling, vision o audio por si mismo.
- El ahorro de VRAM permite dedicar mas memoria al modelo objetivo o aumentar la longitud de borrador (`draft_num_tokens: 7`, `hybrid_draft_tokens: 15` en la configuracion recomendada de tabbyAPI).

## Casos de uso

- Servido de Qwen4-35B-A3B con decodificacion especulativa en exllamav3: sustituir la cabeza MTP integrada por el checkpoint de 2,98 bpw reduce el espacio de la borradora a 301,1 MiB manteniendo la calidad de las referencias de 4 y 6 bits.
- Despliegue con VRAM limitada: el checkpoint de 2,27 bpw (228,6 MiB) libera memoria adicional para el modelo objetivo o para mayor longitud de contexto, con una longitud de borrador geomean de 3,22 frente a 3,14 de la referencia de 2,42 bpw.
- Ajuste de rendimiento en tabbyAPI: la configuracion `draft_mode: mtp`, `dynamic_draft: true` y `sparse_draft_head: 16384` permite afinar la longitud de borrador segun la carga (codigo, prosa o texto repetitivo).
- Reduccion del peso del repositorio de despliegue: al sombrear los tensores `mtp.*` del modelo base, estos pueden eliminarse del base model para recuperar su tamano completo sin cambio de comportamiento.
- Evaluacion de cuantizaciones de cabezas borradoras: los datos de la model card (longitud de borrador frente a bpw en tareas repetitivas, prosa y edicion de codigo) sirven como referencia para comparar estrategias de cuantizacion de cabezas MTP.
- Uso con variantes comunitarias del base: al depender solo de la arquitectura compartida de Qwen4-35B-A3B, el sidecar funciona con derivados fine-tuned o abliterated del modelo base.

## Benchmarks y rendimiento

Longitud de borrador media medida en el mismo harness, por tarea (repetitivo, prosa, edicion de codigo) y geomean:

| Cabeza | bpw efectivo | Repetitivo | Prosa | Code-edit | Geomean |
|---|---:|---:|---:|---:|---:|
| `mtp-2.27bpw` | 2,27 | 5,26 | 1,33 | 4,76 | 3,22 |
| mtp2 (ref) | 2,42 | 5,20 | 1,31 | 4,53 | 3,14 |
| `mtp-2.98bpw` | 2,98 | 5,43 | 1,36 | 4,82 | 3,29 |
| mtp4 (ref) | 4,39 | 5,43 | 1,35 | 4,71 | 3,26 |
| mtp6 (ref) | 6,29 | 5,45 | 1,32 | 4,81 | 3,26 |

Observaciones del autor: en trabajo repetitivo las referencias estan en la frontera por un margen dentro del intervalo de confianza (±0,024), es decir, empate; en prosa y edicion de codigo las referencias quedan dominadas. La curva de referencia satura a 4 bits: pasar de mtp4 a mtp6 aporta +0,004 de geomean por +1,9 bpw. Ningun candidato es estadisticamente mejor que mtp4 o mtp6; cada cabeza se ejecuto una vez por tarea, sin reintentos ni seleccion por modelo.

## Requisitos de hardware

- VRAM de la borradora: 228,6 MiB con `mtp-2.27bpw.safetensors` y 301,1 MiB con `mtp-2.98bpw.safetensors`; el modelo objetivo Qwen4-35B-A3B se sirve aparte y domina el consumo total.
- GPU recomendadas: no disponibles en la informacion proporcionada; el requisito real lo marca el modelo base, no el sidecar.
- Cabe en GPU de consumo: el sidecar por si solo si, pero la viabilidad depende de la VRAM que ocupe el modelo base.
- Opciones de despliegue: exllamav3 (libreria declarada) y tabbyAPI como servidor recomendado con `draft_mode: mtp`.
- Latencia y throughput: no disponibles; los unicos datos de rendimiento son las longitudes de borrador de la tabla anterior.

## Comparativa con modelos similares

| Cabeza MTP | Tamano | bpw efectivo | Geomean | Notas |
|---|---:|---:|---:|---|
| `mtp-2.27bpw` (este repo) | 228,6 MiB | 2,27 | 3,22 | Supera a mtp2 siendo mas pequena |
| `mtp-2.98bpw` (este repo) | 301,1 MiB | 2,98 | 3,29 | Recomendado; iguala a mtp4 y mtp6 |
| mtp2 (ref, turboderp) | 248,1 MiB | 2,42 | 3,14 | Referencia de 2 bits nominales |
| mtp4 (ref, turboderp) | 449,6 MiB | 4,39 | 3,26 | Referencia de 4 bits nominales |
| mtp6 (ref, turboderp) | 643,6 MiB | 6,29 | 3,26 | Referencia de 6 bits nominales; saturacion |

Las referencias son las publicaciones normales '12/7' de turboderp, cuantizaciones del mismo origen BF16 a 2, 4 y 6 bits nominales. Todas comparten la misma arquitectura de cabeza MTP y la misma licencia del proyecto base; la diferencia es el tamano y la calidad del borrador.

## Limitaciones y advertencias

- No es un modelo independiente: sin un modelo base Qwen4-35B-A3B (o derivado) no puede ejecutarse ni generar texto por si mismo.
- Los benchmarks se ejecutaron una sola vez por tarea y cabeza, sin reintentos; las diferencias dentro del intervalo de confianza (±0,024) deben tratarse como empates.
- La curva de calidad satura a 4 bits: no se espera ganancia por encima de ese presupuesto de precision en la cabeza.
- Depende de la carga en orden alfabetico de exllamav3 para sombrear los tensores `mtp.*` del base; otros motores de inferencia no estan soportados segun la informacion disponible.
- Si se eliminan los tensores `mtp.*` del modelo base para ahorrar espacio, el sidecar pasa a ser obligatorio para la decodificacion especulativa MTP.
- No hay datos sobre sesgos, alucinacion ni comportamiento multilingue propios del sidecar; esos riesgos recaen en el modelo base.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HermiHg/Qwen4-35B-optimized-mtp-heads-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria exllamav3: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
