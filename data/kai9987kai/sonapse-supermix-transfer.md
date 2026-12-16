# Kai9987kai/SONAPSE-SUPERMIX-TRANSFER

## Resumen

SONAPSE-SUPERMIX-TRANSFER es un artefacto de investigacion publicado por el usuario Kai9987kai en Hugging Face que documenta un experimento controlado, preregistrado y con resultado negativo sobre transferencia de cabeza congelada (frozen-head transfer) en un regimen de presupuesto extremo de 64 KB o menos. No es un modelo de lenguaje generativo al uso: es un conjunto de adaptadores y modelos de juguete (GRU, adaptadores de 156 parametros, mappers algoritmicos) evaluados sobre tareas de clasificacion de secuencias, con un registro completo de resultados negativos.

El autor declara explicitamente que el objetivo de "breakthrough" (H1 con retencion OOD mayor o igual al 80%, dominancia en la frontera de bytes H4 y despliegue C99 verificado H6) no se alcanzo. El candidato principal, `recon_transfer` (adaptador de 156 parametros, 5.916 bytes totales), retuvo un 65,9% en ID, un 63,3% en OOD-layout y un 65,0% en OOD-class respecto al techo nativo, por debajo del minimo preregistrado del 70%. Un GRU convencional de tamano comparable (`byte_matched_gru`, 5.292 bytes) supero al candidato en todas las particiones.

Su relevancia actual es metodologica: sirve como ejemplo de buena practica de investigacion reproducible (preregistro, contabilidad de bytes, registro de resultados negativos, script de replicacion en CPU en menos de 15 minutos), no como modelo desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre encoder congelado y linea base GRU; no se especifica la arquitectura del encoder subyacente |
| Parametros totales | No disponible (el candidato `recon_transfer` tiene un adaptador de 156 parametros; el total del sistema no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (se menciona codigo C99 en `c99/sonapse_runtime.c` y artefactos JSON de resultados) |

## Arquitectura y entrenamiento

El experimento compara varias "armas" (arms) bajo un presupuesto estricto de bytes: `random_walk` (580 B, suelo), `shuffled_adapter` (5.916 B, suelo), `reset_state` (5.292 B, sin memoria), `mapper_expert` (580 B, solucion algoritmica), `byte_matched_gru` (5.292 B, linea base convencional), `native_ceiling` (5.292 B, mismo encoder), `recon_transfer` (5.916 B, candidato con adaptador de 156 parametros), `jepa_transfer` (5.916 B, control de invarianza) y `recon_transfer_m01` (6.108 B, banco de retardos).

El candidato `recon_transfer` se evalua frente a un techo nativo (`native_ceiling`) que usa el mismo encoder, midiendo retencion de rendimiento en tres particiones: ID, OOD-layout y OOD-class. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion metodologica destacable es el preregistro de hipotesis (H1, H4, H6) y la contabilidad exhaustiva de bytes, con replicacion completa en CPU.

## Capacidades

- Clasificacion de secuencias en tres regimenes de evaluacion: ID, OOD-layout y OOD-class.
- Transferencia de cabeza congelada con adaptadores de muy bajo parametraje (156 parametros en el candidato).
- Evaluacion comparativa frente a lineas base algoritmicas (`mapper_expert`) y neuronales (`byte_matched_gru`).
- Registro reproducible de resultados negativos con preregistro y contabilidad de bytes.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Estudio de transferencia en regimen de bytes minimos: el artefacto permite reproducir en CPU, en menos de 15 minutos, un experimento completo de frozen-head transfer con presupuesto de 64 KB o menos, util como referencia metodologica en papers de eficiencia extrema.
- Docencia de investigacion reproducible: el preregistro, la contabilidad de bytes y el registro de resultados negativos sirven como plantilla para ensenar a documentar hipotesis falsadas.
- Evaluacion de lineas base algoritmicas: `mapper_expert` (580 B) alcanza un 42,8% en OOD-class, superando a todos los modelos aprendidos, lo que lo convierte en un caso de estudio sobre cuando una solucion algoritmica vence a una neuronal en regimenes de datos escasos.
- Auditoria de claims de "breakthrough": el documento VERDICT.md y el Negative-Results Ledger permiten contrastar afirmaciones de rendimiento con controles ganadores, util en revision de articulos o propuestas.
- Diseno de experimentos con controles de invarianza: el brazo `jepa_transfer` sirve como control de invarianza para comparar con adaptadores de reconstruccion.
- Referencia para despliegue en C99 sin dependencias: `c99/sonapse_runtime.c` esta escrito sin dependencias externas, aunque la compilacion y la paridad de bits en tiempo de ejecucion quedan sin verificar en el entorno del autor.

## Benchmarks y rendimiento

Resultados sellados con 5 semillas en regimen limpio (porcentajes por particion):

| Brazo | Bytes totales | sealed_test_id | sealed_test_ood_layout | sealed_test_ood_class |
|---|---:|---:|---:|---:|
| `random_walk` (suelo) | 580 B | 10,1% | 8,0% | 10,6% |
| `shuffled_adapter` (suelo) | 5.916 B | 10,1% | 4,7% | 0,0% |
| `reset_state` (sin memoria) | 5.292 B | 16,5% | 6,8% | 0,9% |
| `mapper_expert` (algoritmico) | 580 B | 44,2% | 28,5% | 42,8% |
| `byte_matched_gru` (convencional) | 5.292 B | 60,2% | 33,6% | 19,4% |
| `native_ceiling` (mismo encoder) | 5.292 B | 48,4% | 29,4% | 14,3% |
| `recon_transfer` (candidato, adaptador de 156 parametros) | 5.916 B | 31,9% (65,9% ret.) | 18,6% (63,3% ret.) | 9,3% (65,0% ret.) |
| `jepa_transfer` (control de invarianza) | 5.916 B | 27,4% | 16,9% | 8,0% |
| `recon_transfer_m01` (banco de retardos) | 6.108 B | 31,9% | 18,6% | 9,3% |

Veredicto: H1 (transferencia) falsada, con retenciones del 65,9%, 63,3% y 65,0%, por debajo del minimo preregistrado del 70% y del umbral de breakthrough del 80%. H4 (frontera de bytes) falsada: `byte_matched_gru` supera a `recon_transfer` en todas las particiones. H6 (despliegue C99 verificado) no verificada por ausencia de compilador C99 en el entorno.

## Requisitos de hardware

- Inferencia en CPU: el autor indica replicacion completa solo con CPU en menos de 15 minutos mediante `.\replicate.ps1` (PowerShell).
- VRAM estimada: no aplica; los artefactos ocupan entre 580 B y 6.108 B, por lo que caben en cualquier dispositivo.
- GPU recomendadas: no disponible; no se requiere GPU.
- Opciones de despliegue: script de replicacion en PowerShell y runtime C99 sin dependencias (`c99/sonapse_runtime.c`), pendiente de verificacion de compilacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria; el artefacto es un experimento de investigacion con presupuesto de bytes, no un modelo de lenguaje desplegable, por lo que no procede compararlo con LLM de parametros convencionales.

## Limitaciones y advertencias

- Resultado negativo declarado: el objetivo de breakthrough no se alcanzo y las hipotesis H1 y H4 estan falsadas.
- El candidato `recon_transfer` rinde peor que un GRU convencional de tamano comparable en todas las particiones.
- En generalizacion a clase no vista (OOD-class), una solucion algoritmica de 580 B (`mapper_expert`, 42,8%) supera a todos los modelos aprendidos.
- El despliegue C99 no esta verificado: no habia compilador `gcc`/`clang` en el `PATH` del entorno del autor, por lo que la compilacion binaria y la paridad de bits en tiempo de ejecucion quedan sin comprobar.
- No se dispone de informacion sobre licencia, idiomas, contexto, cuantizacion ni formato de pesos, lo que impide evaluar su uso comercial o su integracion en produccion.
- No es un modelo de proposito general: no ofrece generacion de texto, razonamiento, codigo ni capacidades de agente.
- El modelo se publico el 16 de diciembre de 2026 con 0 descargas y 0 likes, sin senales de mantenimiento ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-TRANSFER
- VERDICT.md: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-TRANSFER/blob/main/VERDICT.md
- PREREGISTRATION.md: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-TRANSFER/blob/main/PREREGISTRATION.md
- BYTE_ACCOUNTING.md: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-TRANSFER/blob/main/BYTE_ACCOUNTING.md
- Registro de resultados: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-TRANSFER/blob/main/results/sealed_results_registry.json
- Runtime C99: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-TRANSFER/blob/main/c99/sonapse_runtime.c
