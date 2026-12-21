# cagataydev/microduck-104-needle-drop

## Resumen

Microduck 104 · Needle Drop es una política de control entrenada mediante aprendizaje por refuerzo (PPO) para un robot bípedo de cuerpo pequeño, el microduck, en un entorno de simulación MuJoCo/mjlab. El modelo ejecuta un movimiento rítmico de dos acentos ("needle drop") que se reproduce hacia delante y hacia atrás, manteniendo la postura erguida y el equilibrio sobre ambos pies. Lo publica el usuario cagataydev como experimento abierto bajo licencia Apache 2.0.

El artefacto desplegable es una política exportada a ONNX que consume 65 observaciones a 50 Hz y produce 15 salidas de acción con escala 1.0, manteniendo estado recurrente (`h_in` y `c_in`). Se trata de un modelo de robótica experimental, sin capacidades de lenguaje, visión ni razonamiento: su ámbito es exclusivamente el control motor en simulación. Su relevancia radica en documentar de forma reproducible un pipeline completo de entrenamiento RL (64 mundos de prueba y 128 actualizaciones PPO sobre 1.024 mundos en mjlab) con evaluación en conjunto de test fresco y un control emparejado.

El autor advierte explícitamente de que los resultados caracterizan un entorno de simulación estrecho y no establecen beneficio alguno sobre hardware real. No se usó Bluetooth ni se realizó ninguna prueba física.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal recurrente (PPO) con estado `h_in`/`c_in` de 1×1×1 float32; exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 65 entradas a 50 Hz con estado recurrente |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX en precisión nativa) |
| Idiomas soportados | no aplica (modelo de control robótico); la model card está en inglés |
| Licencia | Apache 2.0 (código y política); medios renderizados bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es un actor PPO recurrente que recibe 65 observaciones a 50 Hz y emite 15 salidas de acción con escala 1.0. El grafo evalúa una referencia de dos tiempos hacia delante y hacia atrás, de modo que la fase de la pierna continúa a través de cada inversión; PPO ajusta el balanceo, el impulso de pierna y la amplitud de la cabeza. El grafo adelanta la orden de guiñada siete muestras para compensar la respuesta simulada del servo. El runtime controla la boca.

El entrenamiento se ejecutó en un job de Hugging Face: primero un smoke test de 64 mundos y después 128 actualizaciones PPO en mjlab sobre 1.024 mundos, con 32 decisiones por rollout. El checkpoint desplegado, `p127`, se fijó sobre 16 semillas de desarrollo y el ensayo del panel antes de abrir el conjunto de test fresco. El control utiliza las mismas señales, temporización y pesos congelados, pero con la corrección nueva desactivada.

La evaluación se realizó sobre el modelo CAD completo en MuJoCo, con retardos de motor simulados, alimentación de 6,8–8,1 V y fricción del suelo variada hasta un 12 %. Cada ejecución comprueba postura erguida, contactos en el suelo distintos de los pies, límites articulares muestreados (excluida la boca), apoyo de ambos pies al finalizar y no más de 6 mm de movimiento en el último medio segundo.

## Capacidades

- Control motor rítmico de un robot bípedo simulado: reproducción de un patrón de dos acentos hacia delante, hacia atrás y de nuevo hacia atrás.
- Mantenimiento de postura erguida y equilibrio con ambos pies en el cierre del movimiento.
- Seguimiento de tempo: la entrada hacia delante se fija a BPM dividido entre 1.400, dentro del rango 126–158 BPM; soltar la entrada reinicia el compás.
- Gestión de estado recurrente (`h_in`, `c_in`) paso a paso a 50 Hz.
- Control de la boca delegado en el runtime, no en la política.
- No soporta generación de texto, visión, audio, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de robótica.

## Casos de uso

- Rehearsal de movimiento en simulación: ejecutar la política en "Duck the Mini" (slot de marcha, velocidad Normal, dirección Forward durante cuatro segundos con disparador por defecto `[0.10, 0, 0]`) para validar la coreografía antes de trasladarla a hardware.
- Estudio de tempo: variar la entrada hacia delante según BPM/1.400 en el rango 126–158 BPM para analizar cómo responde el patrón de balanceo y cabeza a distintos ritmos.
- Banco de pruebas de control RL: usar la política y su control emparejado como referencia reproducible al evaluar cambios en recompensas, retardos de servo o fricción del suelo.
- Validación de exportación ONNX: comprobar que el grafo desplegado (`policy.onnx`) reproduce el comportamiento del checkpoint `p127` bajo el mismo esquema de observaciones y estado recurrente.
- Investigación en simulación a realidad: emplear los criterios de aceptación documentados (guiñada dentro de una banda de 6° en 100 ms tras el último tiempo, inclinación máxima bajo 12°, RMS de barras inversas dentro de 6°) como especificación para futuras pruebas en hardware.
- Reproducción de experimentos: relanzar el pipeline con los comandos documentados (`nextgen_b_task.py 104 1024 128`) para estudiar la variabilidad entre ejecuciones de entrenamiento.

## Benchmarks y rendimiento

| Test held-out | Pases primarios | Incluyendo estilo | Inclinación máxima | Margen articular mínimo |
|---|---:|---:|---:|---:|
| PPO | 100/100 | 100/100 | 3,9° | 13,06° |
| Misma rutina sin corrección aprendida | 100/100 | 100/100 | 3,7° | 13,19° |

Los totales de pases empatan. Solo la versión PPO superó 0 ensayos emparejados; solo el control superó 0. El autor señala que estas ejecuciones caracterizan un entorno de simulación estrecho y no pueden establecer un beneficio sobre hardware. La comprobación de estilo más exigente requiere además un rango de balanceo del tronco de 4°. El tiempo es sintético: no hay micrófono, reconocimiento musical ni detector externo de tiempo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el artefacto es un ONNX pequeño, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; el entrenamiento requirió un dispositivo CUDA (mjlab con 1.024 mundos).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el tamaño mínimo del grafo; no hay cifras publicadas.
- Opciones de despliegue: runtime ONNX (onnxruntime) con el esquema de 65 observaciones a 50 Hz, 15 salidas y estado recurrente `h_in`/`c_in` inicializado a ceros float32 1×1×1; el entorno de entrenamiento es mjlab/MuJoCo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otras políticas en la información disponible. El único contraste documentado es interno: la política PPO frente a la misma rutina sin corrección aprendida, con resultados idénticos en pases totales (100/100 en ambos) y diferencias mínimas en inclinación máxima (3,9° frente a 3,7°) y margen articular (13,06° frente a 13,19°).

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: el autor indica que no se usó Bluetooth ni se realizó ninguna prueba en hardware, y que los resultados no establecen beneficio sobre hardware real.
- Entorno estrecho: la evaluación cubre un rango de tempo de 126–158 BPM y condiciones de alimentación y fricción acotadas; no hay evidencia fuera de ese régimen.
- Sin capacidades de lenguaje, visión ni razonamiento: no debe emplearse fuera de tareas de control motor.
- Tiempo sintético: no hay micrófono, reconocimiento musical ni detector externo de tiempo; la sincronización depende de la señal de entrada.
- Variabilidad de entrenamiento: el propio autor advierte de que los resultados pueden diferir entre ejecuciones de PPO.
- Licencia: el código y la política son Apache 2.0, pero los medios renderizados se distribuyen bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial; los componentes upstream conservan sus propios términos.
- Sin datos de parámetros, cuantización ni rendimiento en hardware: cualquier estimación de despliegue debe validarse empíricamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-104-needle-drop
- Política ONNX: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/policy.onnx
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/media/preview.mp4
- Ensayo 1404074: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/clip.json
- Manifiesto del panel: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/manifest.json
- Datos de ensayo fresco (p127): https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/evidence/fresh-p127.json
- Datos de control: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/evidence/fresh-base.json
- Registro de selección de checkpoint: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/evidence/selection.json
- Código fuente de entrenamiento: https://huggingface.co/cagataydev/microduck-104-needle-drop/tree/main/evidence/source
- Créditos: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/NOTICE.md
- Licencia Apache 2.0: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/LICENSE-APACHE-2.0.txt
- Checksums: https://huggingface.co/cagataydev/microduck-104-needle-drop/blob/main/SHA256SUMS
- Licencia de medios CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
