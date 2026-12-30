# 1c99/mimicnow-p150

## Resumen

mimicnow-p150 es un port no oficial de la politica de seguimiento de movimiento (motion-tracking) de MimicNow, un modelo disenado para controlar el robot humanoide Unitree G1 de 29 grados de libertad (DoF). El proyecto lo desarrolla el usuario 1c99 y lo ejecuta sobre una unica tarjeta Tenstorrent Blackhole p150a mediante TTNN, la libreria de inferencia de Tenstorrent. Ademas de la politica, el repositorio incluye la red de modelo del mundo (world model) empleada durante el entrenamiento de MimicNow, aunque con pesos de relleno (stand-in weights) ante la ausencia de un world model entrenado publicado.

El modelo es relevante porque demuestra la portabilidad de politicas roboticas de gran tamano a aceleradores especificos de IA (ASIC) fuera del ecosistema NVIDIA, un paso practico para reducir dependencias de CUDA en robotica. La verificacion numerica indica que el perfil `accurate` (por defecto) pasa las 11 filas evaluadas, mientras que el perfil `fast` falla las 8 filas de la politica. Es un proyecto de investigacion, no un producto listo para produccion, y el repositorio es solo de codigo: no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de movimiento para robot humanoide Unitree G1 (29 DoF) + red de modelo del mundo; inferencia con TTNN sobre Tenstorrent Blackhole p150a |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | Apache-2.0 (solo el codigo del port); los checkpoints de MimicNow no tienen licencia declarada y los datos BONES-SEED tienen su propio acuerdo |
| Formato de pesos | no incluido en el repositorio; checkpoints `.pt` (PyTorch) obtenidos del repositorio upstream de MimicNow |

## Arquitectura y entrenamiento

La arquitectura corresponde a una politica de seguimiento de movimiento (motion-tracking) para el robot Unitree G1 de 29 DoF, junto con la red de modelo del mundo usada en el entrenamiento de MimicNow. El port ejecuta ambos componentes sobre una tarjeta Tenstorrent Blackhole p150a mediante TTNN. El perfil de ejecucion y la forma de las llamadas trazadas quedan fijos en el momento de capturar el trace; el historial de observaciones y el objetivo cambian en cada llamada, y las llamadas por encima de 16.384 entradas se dividen en partes.

No se dispone del numero de parametros, la cantidad de tokens de entrenamiento ni el detalle de la composicion del dataset, mas alla de que los datos de entrenamiento incluyen Motion Data de Bones Studio, sujeto al acuerdo de licencia del dataset BONES Motion Capture. El repositorio no descarga BONES-SEED, por lo que no se puede evaluar la calidad de seguimiento. La verificacion numerica se realizo con 3.136 muestras sinteticas de movimiento del G1 generadas a partir del propio modelo del robot, usando el checkpoint seed-0 liberado. El checkpoint se obtiene del repositorio upstream de MimicNow en el commit `5b88138e0ceebb16f29b692da0d216090c216c86`, y se exige tt-metal en el commit `18b718f8`.

## Capacidades

- Generacion de acciones de control (objetivos articulares) para el robot humanoide Unitree G1 de 29 DoF.
- Seguimiento de movimiento (motion-tracking) condicionado por historial de observaciones y un objetivo que cambian por llamada.
- Ejecucion de la red de modelo del mundo de MimicNow, aunque solo con pesos de relleno.
- Inferencia sobre acelerador Tenstorrent Blackhole p150a mediante TTNN, fuera del ecosistema CUDA.
- Dos perfiles de ejecucion: `accurate` (por defecto) y `fast`, fijados en tiempo de compilacion del trace.
- Procesado por lotes: las llamadas superiores a 16.384 entradas se dividen automaticamente.
- No soporta generacion de texto, vision, tool calling ni dialogos: es un modelo de robotica, no de lenguaje.

## Casos de uso

- Investigacion en seguimiento de movimiento humanoide: ejecutar la politica seed-0 de MimicNow sobre Blackhole p150a para comparar la fidelidad numerica frente a una ejecucion fp32/bf16 en CPU, usando la tabla de verificacion del propio repositorio como referencia.
- Validacion de portabilidad a ASIC: probar una politica robotica de 29 DoF en una tarjeta Tenstorrent para evaluar el esfuerzo de portar modelos de robotica fuera de CUDA.
- Pruebas de regresion numerica de TTNN: emplear las 3.136 muestras sinteticas del G1 como conjunto de prueba para detectar regresiones en el backend TTNN (NRMSE de accion y diferencia p95 en objetivos articulares).
- Prototipado en simulacion con robots virtuales: integrar la politica en un entorno simulado del G1 para explorar el comportamiento de los perfiles `accurate` y `fast` antes de cualquier uso en hardware real (solo investigacion).
- Banco de pruebas de redes de modelo del mundo: usar la red incluida con pesos de relleno para validar infraestructura de ejecucion y no para obtener resultados de screening reales.
- Exploracion de investigacion en control humanoide: replicar el pipeline de MimicNow en un entorno no NVIDIA como base para estudios academicos de seguimiento de movimiento.

## Benchmarks y rendimiento

Verificacion numerica publicada en la model card (referencia bf16 en CPU frente a fp32 en CPU, 3.136 muestras sinteticas del G1, checkpoint seed-0):

| Metrica (politica, una entrada por llamada) | Blackhole `accurate` | Blackhole `fast` | CPU bf16 | Limite |
|---|---|---|---|---|
| NRMSE de accion | 0,003633 | 0,02268 | 0,007307 | 0,01296 |
| Diferencia p95 en objetivo articular (grados) | 0,1544 | 0,8689 | 0,3425 | 0,6137 |

Resultado de la puerta de precision: `accurate` pasa 11 de 11 filas; `fast` falla las 8 filas de la politica y pasa sus 3 filas de modelo del mundo. Diez filas son NO-DATA porque no se publico un modelo del mundo entrenado. No se reproducen resultados del paper original y no hay cifras de velocidad publicadas.

## Requisitos de hardware

- Acelerador: una tarjeta Tenstorrent Blackhole p150a; el port esta escrito para TTNN y requiere tt-metal en el commit `18b718f8`.
- VRAM estimada: no disponible (la tarjeta no usa VRAM al estilo GPU; el repositorio no publica cifras de memoria).
- GPU recomendadas: no aplica; disenado para ASIC de Tenstorrent, no para GPU NVIDIA/AMD.
- Cabida en GPU de consumo: no aplica, es un port especifico de hardware Tenstorrent.
- Opciones de despliegue: clonar el repositorio de GitHub `mimicnow-p150`, ejecutar `dev/fetch_upstream.sh` para obtener del repositorio upstream los checkpoints con verificacion sha256, y ejecutar con TTNN; el README del GitHub contiene los comandos de ejecucion.
- Latencia y throughput: no disponibles; el autor indica que no publica cifras de velocidad porque no existe una cifra NVIDIA equivalente que mida lo mismo.
- Se recomienda al menos 16.384 entradas por llamada como umbral a partir del cual las llamadas se dividen.

## Comparativa con modelos similares

| Modelo | Tipo | Plataforma | Licencia | Estado de pesos | Notas |
|---|---|---|---|---|---|
| mimicnow-p150 | Port de politica de seguimiento de movimiento para G1 (29 DoF) | Tenstorrent Blackhole p150a (TTNN) | Apache-2.0 (solo codigo) | No incluidos; se obtienen del upstream | Verificacion numerica PASS en perfil `accurate` |
| MimicNow (original) | Politica de seguimiento de movimiento para G1 + world model | GPU CUDA (entorno de los autores) | Licencia de checkpoints no declarada; datos BONES-SEED con acuerdo propio | Checkpoint seed-0 publicado en GitHub | Referencia del port; sus resultados no se reproducen aqui |
| Otros modelos de robotica humanoide (p. ej. politicas para G1 o H1) | Politicas de control | Distintas | no disponible | no disponible | No se han identificado comparables directos de mismo tamano y plataforma en la informacion disponible |

## Limitaciones y advertencias

- Solo para investigacion: el autor declara explicitamente que la politica no es para un robot real ni para ningun uso peligroso. No es un dispositivo medico ni sirve para diagnostico o tratamiento.
- No hay modelo del mundo entrenado: diez filas de la verificacion son NO-DATA y no se puede concluir nada sobre la calidad de screening del world model de MimicNow.
- No hay movimientos de referencia: el port nunca descargo BONES-SEED, por lo que no dice nada sobre la calidad de seguimiento de movimiento.
- El simulador original no se ejecuta aqui y no se reproduce ninguno de los resultados del paper.
- Solo se verifico la politica seed-0.
- Los registros de la puerta de verificacion no guardaron los hashes de las entradas de las salidas del dispositivo; un evaluador mas estricto anadido a posteriori las marcaria como INCONCLUSIVE.
- Licencia: el campo Apache-2.0 cubre solo el codigo del port; el repositorio upstream de MimicNow no declara licencia separada para los checkpoints y los datos BONES-SEED tienen su propio acuerdo de licencia, que hay que revisar antes de usar los pesos.
- El perfil `fast` no supera la puerta de precision para la politica.
- Restricciones de hardware: depende de una tarjeta Tenstorrent Blackhole p150a y de una version concreta de tt-metal (`18b718f8`).
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero si hay riesgo de comportamiento inesperado del controlador fuera de las condiciones de prueba (entradas sinteticas del propio modelo del robot).

## Enlaces

- Hugging Face: https://huggingface.co/1c99/mimicnow-p150
- Repositorio del port (codigo, tablas completas y notas): https://github.com/1c99/mimicnow-p150
- Repositorio upstream de MimicNow: https://github.com/wangyenjen/MimicNow
- Checkpoint seed-0 (upstream, commit `5b88138e0ceebb16f29b692da0d216090c216c86`): refs/upstream/checkpoints/mimicnow_seed0.pt (obtenido via `dev/fetch_upstream.sh`)
- Datos de movimiento (BONES-SEED / Bones Studio): https://bones.studio/
- Nota de terceros: supermimic_vibed (MIT, Copyright (c) 2026 ETH Zurich, Chong Zhang) y modelo del robot Unitree (BSD 3-Clause) citados en el fichero NOTICE del repositorio.
