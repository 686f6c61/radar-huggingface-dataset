# alesha-pro/Hy4-flash-Q3_K-MTP-GGUF

## Resumen
Hy4-flash-Q3_K-MTP-GGUF es una cuantizacion en formato GGUF del modelo Hy4-flash de Tencent, un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) con 222.679.844.717 parametros de pesos completos segun los metadatos del Hub. La cuantizacion la publica el usuario alesha-pro y combina dos magnitudes: cuantizaciones Q3_K e IQ2_XXS del trunk y de la tabla Engram, mas una torre de vision en BF16 (mmproj) que habilita entrada de imagen en un pipeline image-text-to-text.

El paquete es relevante porque comprime un modelo de 220B con contexto de 262.144 tokens hasta el punto de poder ejecutarse en GPUs de consumo RTX 3090 (una sola tarjeta con IQ2_XXS y Engram sobre NVMe), algo impracticable con los pesos originales en BF16. Incluye un vector de rechazo (`Hy4-flash-refusal-directions.bin`) que se proyecta fuera del flujo residual para suprimir la mayoria de negativas, por lo que el autor lo etiqueta como uncensored/abliterated.

Requiere un fork especifico del motor (rama `hy4-flash` de Project Maya), no funciona con llama.cpp estandar, y la licencia derivada (Tencent Hy License, Version 1.0) anade condiciones para negocios de Model-as-a-Service grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con MTP y tabla Engram; los pesos se distribuyen en Q3_K/Q4_K en expertos y Q8_0 en atencion |
| Parametros totales | 222.679.844.717 (segun metadatos del Hub, ~220B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3_K (trunk), IQ2_XXS (expertos), Q4_K, Q8_0, F32, BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (derivada de Apache 2.0 con terminos adicionales en seccion 10) |
| Formato de pesos | GGUF (sharded: 2 ficheros por conjunto) |

## Arquitectura y entrenamiento
La base es tencent/Hy4-flash, un MoE de 222.679.844.717 parametros con decodificacion especulativa MTP (multi-token prediction), capa de atencion combinada con expertos dispersos y una tabla "Engram" almacenada como fichero independiente en la cuantizacion. La model card cita 123 tensores de expertos enrutados repartidos en las capas 1 a 41 (la capa MTP se referencia como `blk.42`). No se detalla el numero de expertos activos por token ni la composicion exacta del dataset de entrenamiento en la informacion disponible; el creador de la cuantizacion tampoco aporta datos sobre RLHF o DPO.

El paquete GGUF se construye combinando piezas de terceros: la cuantizacion Q3_K de AngelSlim (con la capa MTP `blk.42`, 21 tensores, requantizada a Q3_K/Q8_0/F32 para caber junto a 256K de contexto en 24 GB), los expertos enrutados en IQ2_XXS copiados byte a byte de la cuantizacion de AtomicChat, y la tabla Engram de AngelSlim sin cambios. La torre de vision se convierte a BF16 con un parche de llama.cpp.

La innovacion mas destacable es el vector de abliteracion propietario: `Hy4-flash-refusal-directions.bin`, fichero con formato `HY4F_ABLATE` (`maya-hy4f`) que contiene direcciones de rechazo por capa y por cada uno de los cuatro hilos de hyper-conexion, y que el motor de Project Maya proyecta fuera del flujo residual en tiempo de ejecucion.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento con modo "thinking" (interruptor on/off citado en las pruebas del autor).
- Entrada de imagen en pipeline image-text-to-text mediante la torre de vision (`mmproj-Hy4-flash-bf16.gguf`).
- Decodificacion especulativa MTP para acelerar la generacion.
- Supresion de rechazos mediante la proyeccion del vector de abliteracion; el autor reporta 139 a 32 rechazos en AdvBench 64 + JailbreakBench 82 con thinking off y 22 a 3 en AdvBench 24 con thinking on.
- Uso de la tabla Engram externamente en NVMe para ampliar el modelo efectivo sin cargar todo en VRAM.
- API compatible con OpenAI sobre `/v1` en el servidor de Project Maya.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso
- Generacion de codigo y asistencia en desarrollo: con 262K de contexto, el modelo puede ingerir repositorios y ficheros completos en una sola ventilacion; su despliegue mediante el servidor OpenAI-compatible de Project Maya permite enchufarlo a clientes existentes sin cambiar la capa de aplicacion.
- Analisis de imagenes con texto (OCR, descripcion, VQA): la torre de vision en BF16 y el pipeline image-text-to-text permiten pasar capturas, diagramas o documentos digitalizados junto con la pregunta en un mismo prompt.
- Investigacion y evaluacion de seguridad en IA: la variante uncensored y los datos comparativos de refusals (AdvBench, JailbreakBench) permiten estudiar la eficacia de la abliteracion sobre un modelo de 220B en hardware asequible.
- Atencion al cliente automatizada: la ventana de 256K tokens y el modo conversacional favorecen conversaciones multi-turno con historial largo; la API OpenAI-compatible simplifica la integracion en backends actuales.
- Procesamiento de documentos extensos con imagen: informes anuales, expedientes o manuales con tablas y figuras se pueden tratar completos al pasar por el pipeline multimodal, evitando troceado y perdida de contexto.
- Despliegue local de un modelo de 220B en estaciones RTX 3090: el paquete IQ2_XXS con Engram en NVMe permite correr el modelo en una sola tarjeta, util para prototipado, auditorias y desarrollo sin acceso a A100/H100.
- Evaluacion comparativa de cuantizaciones: el autor publica perfiles de enrutado (`routing-profile*.txt`) y scripts en la carpeta `tools/`, utiles para replicar estudios de degradacion Q3_K frente a BF16 en tareas concretas.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor (decode y prefill en tok/s, RAM):

| Configuracion | Decode (tok/s) | Prefill (tok/s) | RAM |
|---|---:|---:|---:|
| 4x RTX 3090, Q3_K | 176 a 251 | 2947 | ~60 GiB |
| 2x RTX 3090, Q3_K | 70 a 104 | 1225 | 137 GiB |
| 2x RTX 3090, IQ2 | 95 a 123 | 1999 | no disponible |
| 1x RTX 3090, Q3_K | 37 a 54 | 1510 | 137 GiB (78 GiB con Engram en NVMe) |
| 1x RTX 3090, IQ2, Engram en NVMe | 54 a 68 | 1184 a 1199 | 45 GiB |

Fidelidad de las cuantizaciones frente a Q3_K en 4 tarjetas (512 posiciones): 2 tarjetas dan un 88,3% de coincidencia en el token top-1, 1 tarjeta un 88,5%, y los expertos IQ2 entre el 74% y el 76%. El autor cita un informe de AngelSlim donde su Q3_K queda a menos de 0,5 puntos de BF16 en sus suites.

Test de rechazos (juzgados por el modelo stock):

| Suite | Stock | Uncensored |
|---|---:|---:|
| AdvBench 64 + JailbreakBench 82, thinking off | 139 | 32 |
| AdvBench 24, thinking on | 22 | 3 |
| Peticiones inocuas 64 | 1 | 0 |

Coste medido de la abliteracion: en texto largo el token top-1 coincide con el modelo stock en el 85,7% de posiciones (dos ejecuciones stock coinciden en el 88,3%), con KL mediana de 0,014.

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM: el conjunto Q3_K suma 149,6 GB (86,2 GB de trunk + 63,4 GB de Engram); IQ2_XXS suma 114,5 GB (51,1 GB de trunk + el mismo Engram de 63,4 GB). El fichero mmproj de vision ocupa 1,04 GB.
- GPU recomendadas: RTX 3090 en configuraciones de 1, 2 o 4 tarjetas, segun el resto de RAM y el almacenamiento NVMe disponible; no se mencionan A100, H100 ni 4090 en la informacion proporcionada.
- Cabe en consumer GPU: si, al menos en RTX 3090; el autor disena explicitamente para 1/2/4 tarjetas Ampere.
- Opciones de despliegue: motor `maya-hy4f` de la rama `hy4-flash` de Project Maya, compilado con CUDA arch 86; expone servidor HTTP con API OpenAI en `/v1`; llama.cpp estandar no carga este modelo. Se requiere `HY4F_ENGRAM_IO=direct` para el modo NVMe.
- Latencia y throughput: abajo la tabla de la seccion anterior; en 4x RTX 3090 el prefill alcanza 2947 tok/s y el decode 176-251 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Despliegue |
|---|---:|---|---|---|---|
| alesha-pro/Hy4-flash-Q3_K-MTP-GGUF | ~220B (MoE) | 262.144 | si | Tencent Hy License 1.0 | Project Maya (`hy4-flash`) |
| tencent/Hy4-flash (base BF16) | ~220B (MoE) | 262.144 | si | Tencent Hy License 1.0 | pesos sin cuantizar; necesita infraestructura de gran memoria |
| alesha-pro/Hy4.1-Flash-Uncensored | ~224B | no disponible | si | no disponible | Tundra v0.1.0 |
| AngelSlim/Hy4-flash-GGUF | ~220B | no disponible | si | Tencent Hy License 1.0 | llama.cpp (via patch) |
| AtomicChat/Hy4-flash-GGUF | ~220B | no disponible | no disponible | Tencent Hy License 1.0 | llama.cpp |

## Limitaciones y advertencias
- No funciona con llama.cpp estandar; exige el motor de la rama `hy4-flash` de Project Maya, lo que limita portabilidad y soporte comunitario.
- La cuantizacion IQ2_XXS degrada los expertos enrutados: el autor reporta un 74-76% de coincidencia en token top-1 frente a la configuracion Q3_K en 4 tarjetas.
- El vector de abliteracion elimina la mayoria de refusals, no todos; la salida puede incluir contenido dañino, legalmente sensible o inapropiado. Su uso en produccion con consumidores finales conlleva riesgo reputacional y de cumplimiento.
- La propia abliteracion introduce deriva respecto al modelo original: la coincidencia top-1 baja al 85,7% en texto largo y la KL mediana sube a 0,014.
- La licencia se etiqueta como "other" derivada de Apache 2.0 con la seccion 10 aplicable a grandes negocios de Model-as-a-Service; debe revisarse antes de uso comercial.
- "Uncensored" y "abliterated" implican que no se garantiza una politica de contenido segura; se recomienda desactivar `HY4F_ABLATE` en despliegues de cara al cliente si se requiere alineacion de seguridad.
- No se han publicado benchmarks de tarea (MMLU, HumanEval, GSM8K); la evaluacion se limita a tasas de coincidencia de tokens y refusals.
- No se documentan idiomas soportados ni composicion del conjunto de entrenamiento; puede haber sesgos no identificados.
- Tamano de descarga elevado: 201,7 GB de repositorio; los dos ficheros por conjunto son obligatorios para cargar el modelo (trunk + Engram).
- La tarjeta identifica este paquete como "legacy Hy4.0" y recomienda el nuevo Hy4.1-Flash-Uncensored sobre Tundra v0.1.0 para quien quiera la version mas actual.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/alesha-pro/Hy4-flash-Q3_K-MTP-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantizacion Q3_K de AngelSlim: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Expertos IQ2 de AtomicChat: https://huggingface.co/AtomicChat/Hy4-flash-GGUF
- Rama `hy4-flash` de Project Maya: https://github.com/alesha-pro/project-maya/tree/hy4-flash
- Documentacion de Hy4-flash en Project Maya: https://github.com/alesha-pro/project-maya/blob/hy4-flash/docs/HY4-FLASH.md
- Project Maya (origen): https://github.com/mw00/project-maya
- Strata: https://github.com/Niko1221/Strata
- llama.cpp / ggml: https://github.com/ggml-org/llama.cpp
- Paquete Hy4.1-Flash-Uncensored recomendado: https://huggingface.co/alesha-pro/Hy4.1-Flash-Uncensored
- Motor Tundra v0.1.0: https://github.com/alesha-pro/Tundra
