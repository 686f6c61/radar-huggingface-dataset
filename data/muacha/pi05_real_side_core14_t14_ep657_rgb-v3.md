# muacha/pi05_real_side_core14_t14_ep657_rgb-v3

## Resumen

`pi05_real_side_core14_t14_ep657_rgb-v3` es una política de visión-lenguaje-acción (VLA) derivada de `pi05_base` de Physical Intelligence (openpi), ajustada por el usuario `muacha` para 14 tareas de manipulación de sobremesa con un brazo robótico Franka FR3. El modelo consume una única cámara RGB lateral (sin cámara de muñeca) junto con el estado proprioceptivo del efector final y una instrucción en lenguaje natural, y produce una secuencia de 10 acciones absolutas a 10 Hz para el efector y la pinza.

Se trata del modelo base RGB de la tesis de máster PolarBench, cuyo modelo asociado añade polarización al mismo recetario. El ajuste se realizó sobre 657 episodios teleoperados de 14 tareas concretas, partiendo de `pi05_base` con todos los pesos entrenados. Es relevante porque documenta un flujo completo y reproducible de ajuste fino de un VLA sobre hardware de consumo (Franka FR3 con una sola cámara), con autotest de verificación numérica y métricas offline publicadas, aunque el propio autor advierte de que aún no se ha probado en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (openpi), entrada imagen + estado + prompt, salida de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de instrucción de tarea, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo openpi/JAX) |
| Idiomas soportados | no disponible (instrucciones de entrenamiento en inglés) |
| Licencia | Gemma Terms of Use (derivado de `pi05_base` de openpi) |
| Formato de pesos | formato openpi (JAX), repo de 12,4 GB |
| Entrada de imagen | 224 × 224 RGB, cámara lateral completa (sin recorte ni padding) |
| Entrada de estado | 15 valores: posición (3), cuaternión (4), 6 ignorados, pinza (2) |
| Salida de acciones | matriz (10, 8): `x y z qx qy qz qw gripper` absolutos a 10 Hz |
| Frecuencia de control | 10 Hz (chunks de 1 s) |
| Framework | openpi (commit `215abfb217dbac7d5f1273282331b9b1866c0479`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: una política VLA que combina un codificador de visión-lenguaje con un cabezal de difusión/flow-matching para generar chunks de acciones. La imagen lateral se redimensiona a 224 × 224 y el estado de 7 dimensiones (posición, vector de rotación y pinza) se inyecta en el prompt junto con la instrucción textual. La salida son 10 acciones absolutas en el marco base del robot, decodificadas contra la pose enviada, por lo que no deben sumarse a la pose actual.

El ajuste fino parte de `pi05_base` con todos los pesos entrenados, sobre 657 episodios teleoperados a 10 Hz de 14 tareas (20 episodios adicionales reservados para validación). El entrenamiento usó 30.000 actualizaciones con batch 128, 1.000 pasos de warm-up y tasa de aprendizaje constante de 5e-5, optimizador AdamW, clipping de gradiente a 1.0 y semilla 42. El muestreo equilibra las 14 tareas por igual y la única aumentación es color jitter. Los pesos publicados son la media móvil exponencial (0.999) tras la última actualización. Las estadísticas de normalización se encuentran en `assets/stc_core14`.

## Capacidades

- Generación de traysectorias de acción para manipulación robótica de sobremesa en un Franka FR3.
- Condicionamiento por instrucción en lenguaje natural: 14 instrucciones fijas de entrenamiento (recoger y colocar objetos, abrir/cerrar horno, colocar tapa, etc.).
- Percepción visual con una sola cámara RGB lateral, sin cámara de muñeca.
- Estimación de pose y pinza a partir de estado proprioceptivo de 15 valores.
- Salida de chunks de 10 acciones absolutas a 10 Hz con pinza continua en [0, 1] (umbral 0.5 para pinza binaria).
- Calibración de cámara configurable (`d455_current`, `d455`, `d435if` o calibración JSON propia).
- Autotest de verificación numérica frente al código de entrenamiento (`SELFTEST OK`, tolerancia 0.8 mm).
- Servidor websocket local (`127.0.0.1:8000`) con cliente Python `openpi_client`.
- No dispone de tool calling, agentes multi-paso, capacidades multilingües declaradas ni modo de razonamiento explícito.

## Casos de uso

- Manipulación de sobremesa con Franka FR3: el modelo ejecuta las 14 tareas entrenadas (colocar tapa, abrir horno, meter objetos en contenedor) enviando chunks de 10 acciones a 10 Hz; es adecuado porque está ajustado específicamente a esas instrucciones y a esa configuración de cámara.
- Banco de pruebas de investigación en VLA: sirve como línea base RGB para comparar contra el modelo asociado con polarización de la tesis PolarBench, usando el mismo recetario y las mismas métricas offline.
- Validación de pipelines de despliegue openpi: el autotest `SELFTEST OK` permite verificar que la versión de JAX y el entorno coinciden con el código de entrenamiento antes de conectar el robot.
- Evaluación offline de políticas: las métricas sobre 450 fotogramas de los 20 episodios reservados (error de posición de 3,2 cm de media y 4,2 cm tras 1 s, 95,4 % de acierto en pinza) permiten comparar variantes sin robot físico.
- Integración en bucle de control con cámara calibrada: el servidor websocket admite clientes remotos en red de confianza (`--host 0.0.0.0`) y calibración JSON propia cuando la cámara se mueve.
- Prototipado de tareas de pick-and-place con una sola cámara: útil en laboratorios donde no se quiere montar cámara de muñeca y se acepta la pérdida de precisión asociada.
- Reproducción de experimentos: el repositorio fija el commit exacto de openpi y los datasets de origen, lo que facilita replicar el ajuste con los mismos hiperparámetros.

## Benchmarks y rendimiento

Evaluación offline sobre 450 fotogramas de los 20 episodios reservados (una muestra por fotograma):

| Metrica | Este modelo | Referencia (quieto) |
|---|---|---|
| Error de posición, media del chunk de 1 s | 3,2 cm | 5,6 cm |
| Error de posición tras 1 s | 4,2 cm | 7,8 cm |
| Comando de pinza correcto | 95,4 % | no disponible |
| Concordancia con código de entrenamiento | ≤ 0,8 mm | no disponible |

No se han publicado tasas de éxito en robot real ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB libres en GPU NVIDIA según la model card.
- GPU recomendadas: NVIDIA A100 (único hardware probado); en tarjetas más nuevas como RTX 5090 el autotest indica si la versión fijada de JAX funciona.
- Cabe en GPU de consumo: no confirmado; el requisito de ~18 GB de VRAM queda por encima de RTX 4090 (24 GB) solo si la versión de JAX es compatible, lo cual no está verificado.
- Disco: unos 25 GB (12 GB de modelo y 8 GB de entorno Python).
- Sistema operativo: Linux.
- Despliegue: servidor openpi vía `rgb_v3.py serve` con websocket en `127.0.0.1:8000`; cliente `openpi_client.websocket_client_policy`.
- Latencia: aproximadamente 0,2 s por petición en A100.
- Throughput: no disponible.
- Variables de entorno relevantes: `XLA_PYTHON_CLIENT_PREALLOCATE=false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05_real_side_core14_t14_ep657_rgb-v3` | no disponible | no disponible | 3,2 cm error medio offline | Gemma Terms | Hugging Face, repo 12,4 GB |
| `pi05_base` (openpi) | no disponible | no disponible | no disponible | Gemma Terms | openpi / Physical Intelligence |
| Modelo asociado con polarización (PolarBench) | no disponible | no disponible | no disponible en la información | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No probado en robot real: el autor recomienda primeros rollouts lentos, con límites de fuerza activados y botón de parada a mano.
- Solo admite las 14 instrucciones exactas de entrenamiento; el servidor avisa si se envía otra formulación.
- Depende críticamente de la calibración de la cámara lateral y de la altura de la mesa; el warp es exacto a 5 cm sobre el plano base del robot.
- La imagen debe enviarse completa, sin recorte ni padding; el servidor aplica el warp a la vista de entrenamiento.
- Las acciones son absolutas y ya decodificadas contra la pose enviada; sumar la pose actual produce errores.
- Métricas offline únicamente: no indican tasa de éxito real de las tareas.
- Licencia Gemma Terms of Use: revisar restricciones de uso comercial antes de producción.
- Entrenado con 657 episodios de 14 tareas; la generalización a objetos, posiciones o tareas fuera de distribución no está caracterizada.
- Sesgos y riesgos de alucinación no evaluados en la información disponible.
- Idiomas soportados no declarados; las instrucciones de entrenamiento están en inglés.
- Compatibilidad de JAX no garantizada en GPUs posteriores a A100; verificar con el autotest.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/pi05_real_side_core14_t14_ep657_rgb-v3
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Commit fijado de openpi: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Dataset 1: https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp
- Dataset 2: https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d455old_mu_comp
- Herramienta uv: https://docs.astral.sh/uv/
