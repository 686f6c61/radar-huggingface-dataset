# mando2222/qwen3.8-27b-QB2

## Resumen

Qwen3.8-27B-QB2 es un paquete de despliegue (bundle) publicado por el usuario mando2222 que sirve el modelo Qwen/Qwen3.8-27B mediante vLLM sobre hardware Tenstorrent Blackhole, concretamente sobre dos placas p300c (4 chips en malla 1x4 con FABRIC_1D). No se trata de un modelo nuevo entrenado desde cero, sino de una configuración de inferencia optimizada con decodificación especulativa DFlash, pensada para ejecutar el modelo base en aceleradores Tenstorrent en lugar de GPU convencionales.

El repositorio contiene los checkpoints de la ronda de velocidad QB2 (fase 2, QB2-cp2) y un instalador autocontenido que despliega el código del modelo, el plugin y los kernels en un entorno virtual propio, descargando los pesos del modelo base en el primer uso. La relevancia actual reside en que demuestra una vía funcional para servir un modelo de 27B con contexto de 262.144 tokens y 8 usuarios concurrentes sobre silicio Tenstorrent, con un servidor compatible con la API de OpenAI.

El bundle se apoya en TTNN 0.81.1 y requiere SFPI 7.89.0 exactamente, con firmware de placa 19.15.0. La licencia declarada es Apache 2.0 y el tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los pesos no se alojan en el propio repositorio sino que se descargan desde el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; el bundle usa vLLM sobre TTNN 0.81.1 con decodificacion especulativa DFlash) |
| Parametros totales | no disponible (el nombre del modelo base indica 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por usuario (8 usuarios concurrentes; KV cache de 2.127.111 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos se descargan de Qwen/Qwen3.8-27B en el primer uso; tamano aproximado 56 GB) |

## Arquitectura y entrenamiento

El bundle no entrena un modelo nuevo: sirve Qwen/Qwen3.8-27B con vLLM sobre el runtime TTNN 0.81.1 de Tenstorrent, con kernels propios empaquetados en el wheel `qwen38_v6_ops` 0.1.3, generados para la ABI de kernel de 0.81.1. La innovación principal es la decodificación especulativa DFlash, que en esta revisión incorpora una atención de verificación multi-posición fusionada (`QWEN36_SPEC_EXACT_SDPA=0`): la verificación lee la caché KV de cada usuario una sola vez para todos los tokens candidatos en lugar de una vez por candidato, lo que reduce una iteración DFlash a 168K de contexto de unos 63 ms a unos 53 ms, sin cambios en contexto corto.

Respecto a la revisión anterior (QB2-cp1), se actualiza TTNN de 0.79.0 a 0.81.1 y se activa el modo aproximado de exponencial en la atención de prefill troceado (`QWEN36_SDPA_EXP_APPROX=1`), ya que la exponencial exacta de 0.81.1 es 2,2 veces más lenta en contexto largo. Con el kernel GDN chunk más rápido de 0.81.1, el prefill resulta más rápido que en QB2-cp1 en todas las longitudes. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no se detallan en la información disponible.

## Capacidades

- Generación de texto y razonamiento, con parser `qwen3` y esfuerzo de razonamiento `medium` por defecto.
- Tool calling mediante el parser `qwen3_coder`.
- Procesamiento de imágenes: hasta 4 por petición.
- Contexto largo verificado hasta el límite: recuperación de información entre 196K y 262K tokens y decodificación hasta la posición 262.126 (una petición por encima del límite devuelve HTTP 400).
- Salida repetible: las peticiones greedy y las muestreadas con `seed` fija producen texto idéntico en repeticiones, incluso con otros usuarios siendo atendidos o con servicio desde la caché de prefijo.
- Caché de prefijo: una conversación reenviada o extendida se reanuda desde el último bloque cacheado de 4.096 tokens.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes de documentación técnica con repositorios extensos: el contexto de 262.144 tokens permite cargar manuales, código y conversaciones previas en una sola ventana, con recuperación verificada en el rango de 196K a 262K tokens.
- Atención al cliente multi-turno: 8 usuarios concurrentes con contexto completo cada uno, gracias a una caché KV de 2.127.111 tokens que cubre los 8 slots al máximo de contexto.
- Generación y revisión de código en pipelines: el tool calling con parser `qwen3_coder` permite integrar el modelo en flujos de CI/CD que invocan herramientas externas (compiladores, linters, APIs de repositorio).
- Procesamiento de documentos con imágenes: hasta 4 imágenes por petición, útil para extraer información de capturas, diagramas o páginas escaneadas combinadas con texto.
- Sistemas que exigen reproducibilidad: las salidas greedy y las muestreadas con semilla fija son idénticas entre ejecuciones, lo que facilita pruebas de regresión y auditoría de respuestas.
- Despliegue sobre hardware Tenstorrent: organizaciones con placas p300c o Blackhole que quieran servir un modelo de 27B sin GPU convencionales, usando el instalador autocontenido y el servidor compatible con OpenAI.
- Chat con historial largo y caché de prefijo: conversaciones que se reenvían o amplían se reanudan desde el último bloque de 4.096 tokens, reduciendo el coste de relectura del prompt.

## Benchmarks y rendimiento

Rendimiento medido con `vllm bench serve` sobre dos placas p300c (4 chips), prompts aleatorios al endpoint de chat, temperatura 0 (carril DFlash), EOS ignorado, 4 prompts por usuario. Entre paréntesis, QB2-cp1 medido el mismo día en las mismas placas.

| Tokens entrada / salida | Usuarios | tok/s por usuario | tok/s totales |
|---|---|---|---|
| 128 / 128 | 1 | 73,3 (78,7) | 67,6 (72,2) |
| 1024 / 128 | 1 | 75,7 (70,5) | 62,8 (60,5) |
| 128 / 1024 | 1 | 44,1 (53,9) | 43,8 (53,5) |
| 128 / 128 | 4 | 51,8 (52,2) | 165,9 (164,3) |
| 1024 / 128 | 4 | 45,9 (42,9) | 143 (dato truncado en la informacion disponible) |

Precisión numérica frente a una referencia fp32 (modelo ejecutado en Hugging Face transformers sobre CPU, teacher-forced sobre la salida de cada build): acuerdo top-1 de 0,961 (QB2-cp1: 0,964) y diferencia media absoluta de logprob del token elegido de 0,059 (QB2-cp1: 0,054). Los logits de la verificación fusionada coinciden con el argmax de la verificación exacta en el 99,1% de las filas de verificación. Tiempos de arranque: primera conversión de pesos y compilación de kernels en unos 630 s (10 minutos) tras descargar unos 56 GB de pesos; arranque con cachés calientes en 130-150 s.

## Requisitos de hardware

- Hardware objetivo: dos placas Tenstorrent p300c (4 chips Blackhole, malla 1x4, FABRIC_1D). No se documenta soporte para GPU convencionales en esta información.
- Host: SFPI exactamente 7.89.0 (build 1050), requerido por TTNN 0.81.1; `install.sh` se detiene si no coincide. Firmware de placa probado: 19.15.0.
- Entorno: `install.sh` usa uv 0.12.11 e instala esa versión dentro del bundle si el host tiene otra.
- Almacenamiento: aproximadamente 56 GB para los pesos del modelo base, más la caché de kernels y pesos convertidos generada en el primer arranque.
- Despliegue: `tt-model pull` y `tt-model serve` si SFPI 7.89.0 está en `/opt/tenstorrent/sfpi`; en caso contrario, descarga directa con `hf download`, instalación manual de SFPI en el venv del bundle y arranque con `run.sh --port 20000`.
- VRAM estimada, GPU recomendadas, latencia y throughput en GPU: no disponible (el bundle está orientado a Tenstorrent).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-QB2 (este bundle) | 27B (modelo base) | 262.144 tokens | Apache 2.0 | Hugging Face; requiere hardware Tenstorrent p300c/Blackhole |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | Apache 2.0 (heredada) | Hugging Face |
| QB2-cp1 (revision anterior del bundle) | 27B (modelo base) | 262.144 tokens (misma arquitectura) | Apache 2.0 | Revisión previa del mismo repositorio |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware y software: requiere SFPI 7.89.0 exactamente; otra versión hace fallar la compilación de kernels.
- La salida no es bit-idéntica a QB2-cp1: TTNN 0.81.1 reescribió el kernel GDN chunk y la verificación fusionada suma la atención en otro orden, por lo que el texto greedy puede diferir donde dos tokens están casi empatados.
- El rendimiento en generación larga (128/1024) baja respecto a QB2-cp1: 44,1 frente a 53,9 tok/s por usuario con un solo usuario.
- El bundle solo se sirve con `tt-model serve` si se instaló mediante `tt-model pull`; las instalaciones manuales deben usar `run.sh`.
- Idiomas soportados, sesgos conocidos y riesgo de alucinación del modelo base: no disponible en la información proporcionada.
- Licencia Apache 2.0 declarada, que permite uso comercial; conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- El repositorio muestra 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que indica que los pesos no están alojados en él y que su adopción es aún nula.

## Enlaces

- Repositorio del bundle: https://huggingface.co/mando2222/qwen3.8-27b-QB2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Releases de SFPI (7.89.0): https://github.com/tenstorrent/sfpi/releases/download/7.89.0/sfpi_7.89.0_x86_64_debian.txz
- Repositorio SFPI de Tenstorrent: https://github.com/tenstorrent/sfpi
