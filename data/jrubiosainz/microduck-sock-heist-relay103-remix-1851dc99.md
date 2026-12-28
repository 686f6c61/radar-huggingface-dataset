# jrubiosainz/microduck-sock-heist-relay103-remix-1851dc99

## Resumen

`microduck-sock-heist-relay103-remix-1851dc99` es una política de control para robótica simulada publicada por el usuario de Hugging Face `jrubiosainz`, pensada exclusivamente para el evento "6 m Sock Heist" de la Microduck Arena. No es un modelo de lenguaje ni un controlador de un robot real: es una política entrenada para reproducir trayectorias de marcha y carrera dentro de un simulador MuJoCo, exportada en formato ONNX y empaquetada con la librería `microduck`.

El modelo es un *remix* construido a partir de tres políticas previas (`sock-heist-relay98-remix-2e60e8b8`, `sockrates-v19-remix-4377` y `rosscomp-sprint-get-your-own-policy`). La contribución original del autor es una política propia entrenada con refuerzo (PPO) en una copia exacta del simulador de la Arena, primero para velocidad en la prueba "2 m Sprint" y después para el evento Sock Heist completo.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de entrenamiento con PPO para locomoción bípeda en simulación, con resultados medibles (media de 4,376 s en las cinco salidas oficiales) y trazabilidad de créditos y fuentes. No hay información sobre arquitectura de red, número de parámetros ni contexto, porque no es un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política de control exportada en ONNX; no se describe la topología de red) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica |
| Licencia | No disponible (las fuentes declaran no tener licencia; el autor no relicencia su trabajo) |
| Formato de pesos | ONNX (según el tag `onnx`; el tamaño del repo aparece como 0.0 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal de la política. Sí detalla el proceso de entrenamiento: la segunda etapa ("leg") de la semilla 4 fue entrenada por el autor con aprendizaje por refuerzo (PPO) en una copia exacta del simulador de la Arena. El entrenamiento partió de la red de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, cuya card invita explícitamente a continuar entrenándola; después se optimizó para velocidad en la prueba de 2 m Sprint y, finalmente, para el evento completo desde el círculo de salida hasta la meta.

El resto de las semillas provienen de políticas de terceros: las semillas 1 y 5 de `sock-heist-relay98-remix-2e60e8b8` (entrada anterior del propio autor), las semillas 2 y 3 de `sockrates-v19-remix-4377`, y la primera etapa de la semilla 4 de la política anterior del autor con pequeños cambios de búsqueda. La idea de búsqueda por vecino más cercano sigue a `a1rb4Ck/microduck-heist`. La verificación se realizó dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con tiempos y traza idénticos.

## Capacidades

- Replay de acciones grabadas sobre las cinco salidas oficiales del evento Sock Heist de 6 m en la Microduck Arena.
- Control de locomoción bípeda en simulación MuJoCo para el recorrido del evento.
- Política especializada en velocidad para la prueba de 2 m Sprint (usada como paso previo de entrenamiento).
- Ejecución en ONNX Runtime, con integración en el runner oficial de la Arena.
- **No es** un caminante general: no generaliza a trayectorias ni escenarios fuera de las salidas oficiales.
- **No es** un controlador para un robot real, según advierte explícitamente la model card.

## Casos de uso

- Reproducción de resultados de la Microduck Arena: ejecutar el runner 5 de la Arena sobre las cinco salidas oficiales permite verificar la media de 4,376 s y comparar con otras entradas del ranking.
- Punto de partida para entrenamiento continuado: la política sirve como inicialización para líneas de investigación que quieran aplicar PPO o fine-tuning a partir de una red que ya camina.
- Estudio de locomoción en simulación: comparar trayectorias de las semillas para analizar cómo distintas políticas convergen sobre el mismo recorrido.
- Benchmark de infraestructura de simulación: usar el replay determinista (mismos tiempos y traza en dos ejecuciones) para validar despliegues de MuJoCo 3.10.0 + ONNX Runtime 1.24.4.
- Docencia y demostración: ilustrar el ciclo completo simulación → entrenamiento por refuerzo → exportación ONNX → evaluación en un entorno con reglas y métricas claras.
- Base para experimentos de búsqueda por vecino más cercano siguiendo la propuesta de `a1rb4Ck/microduck-heist`, midiendo el efecto sobre tiempos de recorrido.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4.215 | `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8` |
| 2 | 4.675 | `DenRakEiw/microduck-sockrates-v19-remix-4377` |
| 3 | 4.280 | `DenRakEiw/microduck-sockrates-v19-remix-4377` |
| 4 | 4.335 | primera etapa: `relay98` con cambios de búsqueda; segunda etapa: política propia del autor |
| 5 | 4.375 | `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8` |
| **Media** | **4.376** | Medida dos veces en Linux x86_64, runner 5 |

Mejora declarada en la semilla 4: 10 ms más rápida que la ejecución previa (4,345 s). SHA-256 de la política: `1851dc990f6433285abfccce87ed3b5d9cc02d549a47815215f255fde26a01fe`.

## Requisitos de hardware

- VRAM estimada: no disponible (repo de 0.0 GB, inferencia en CPU probable; no se publican requisitos).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no confirmada; el paquete es ONNX y no requiere GPU por diseño aparente.
- Opciones de despliegue: ONNX Runtime 1.24.4 con el runner 5 de la Arena; entorno de referencia numpy 2.4.1 + MuJoCo 3.10.0 sobre Linux x86_64.
- Latencia y throughput: no se publica latencia por paso; los tiempos de recorrido (4,215–4,675 s) son tiempos de simulación, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Sock Heist | Licencia |
|---|---|---|---|
| `microduck-sock-heist-relay103-remix-1851dc99` | Remix de políticas, ONNX | Media 4,376 s | No declarada |
| `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8` | Política ONNX | Semillas 1, 4 (primera etapa) y 5; contribuye tres de las cinco salidas | No declarada |
| `DenRakEiw/microduck-sockrates-v19-remix-4377` | Política ONNX | Semillas 2 (4,675 s) y 3 (4,280 s) | No declarada |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política ONNX (2 m Sprint) | Base de entrenamiento; no compite en Sock Heist | No declarada |

No se dispone de comparativas externas ni de rankings oficiales en la información proporcionada.

## Limitaciones y advertencias

- **Ámbito cerrado**: solo reproduce las cinco salidas oficiales del evento; no es un caminante general.
- **Simulación únicamente**: no es válido como controlador de un robot físico.
- **Licencias sin resolver**: las fuentes declaran no tener licencia y el autor no relicencia su trabajo ni pidió permiso previo a los autores; si algún autor se opone, se debe abrir una discusión en el repositorio. Uso comercial no aclarado.
- **Créditos dependientes**: el rendimiento depende de tres políticas previas y de la idea de búsqueda por vecino más cercano de `a1rb4Ck/microduck-heist`; la contribución propia se limita a la segunda etapa de la semilla 4.
- **Sin documentación de arquitectura**: no se describe la topología de red ni la composición exacta del dataset de entrenamiento, lo que dificulta reproducir el suministro desde cero.
- **Repo vacío en tamaño aparente**: 0.0 GB; verificar que los artefactos (pesos ONNX, `x86-replay-receipt.json`, `NOTICE`, `CREDITS`) estén disponibles antes de desplegar.
- **Sin datos de uso**: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay103-remix-1851dc99
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v19-remix-4377
- Modelo base 3: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia técnica (búsqueda por vecino más cercano): https://huggingface.co/a1rb4Ck/microduck-heist
