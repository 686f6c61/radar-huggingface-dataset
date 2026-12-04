# irodkin/smolvla-langpush-run13

## Resumen

SmolVLA language-controlled cube pushing (run 13) es una política visión-lenguaje-acción (VLA) entrenada para controlar un brazo robótico Seeed reBot Arm B601-RS equipado con una herramienta empujadora. El modelo recibe una imagen de cámara, la dirección de la gravedad en el marco de la herramienta y una instrucción en lenguaje natural ("Push the red cube into the green target area" o la variante con el cubo azul), y devuelve una secuencia de movimientos del extremo de la herramienta. Lo desarrolla el equipo 08 del proyecto ROB7103/8103 Embodied AI y se publica bajo licencia Apache 2.0.

Se trata de un ajuste fino (fine-tuning) del modelo anterior del mismo autor, `irodkin/smolvla-langpush-run12`, sobre los datos simulados originales más 27 episodios reales exitosos capturados con el brazo físico. Con 450 millones de parámetros, es un modelo compacto orientado a investigación en manipulación robótica y transferencia sim-to-real, no a generación de texto general.

Su relevancia radica en que documenta un ciclo completo de sim-to-real: parte de demos scriptadas en simulador, incorpora episodios reales y evalúa la degradación o mejora del rendimiento en simulación. La model card reporta que run 13 conserva el éxito en simulación de run 12 (190 de 192 layouts en la escena realista), aunque el rendimiento en el brazo físico aún no se ha probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), política de imitación con backbone VLM; detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una imagen, un vector de gravedad de 3 valores y una instrucción) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las instrucciones de entrenamiento están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una política de imitación que combina un backbone visión-lenguaje con un cabezal de acciones. El modelo toma como entradas la imagen de la cámara (`observation.images.camera1`, con dos ranuras de cámara vacías), la dirección de la gravedad en el marco de la herramienta (3 números) y la instrucción en lenguaje natural. Como salida genera un chunk de 50 movimientos del extremo de la herramienta en el marco propio de la herramienta, con formato `[dx, dy, dz (m), rx, ry, rz (rad)]` a 30 fps, ejecutándose con un nuevo plan cada 10 fotogramas.

El entrenamiento parte de run 12 y se ajusta durante 5.000 pasos con batch size 64 sobre los 10.000 demos scriptados de run 12 en la escena de simulador de aspecto realista, más 27 episodios reales exitosos (5.698 fotogramas a 30 fps). El 20% de las muestras provienen de los episodios reales, lo que equivale a unas 11 pasadas sobre ellos. Se usa learning rate de 5e-5 para el experto y 1e-5 para las 8 capas superiores del VLM (en float32), warm-up de 500 pasos y aumento de imagen de LeRobot. Las acciones reales se suavizan sobre 7 pasos para eliminar las pequeñas discontinuidades que deja cada cambio de plan en el brazo. Los 5 episodios reales descartados corresponden a casos en los que el otro cubo también se movió.

## Capacidades

- Control robótico de manipulación: empujar un cubo concreto (rojo o azul) hacia una zona objetivo verde.
- Condicionamiento por lenguaje natural: selecciona el objeto a empujar según la instrucción recibida.
- Percepción visual monocular: funciona con una única cámara montada en la muñeca (iPhone 17 Pro en el montaje descrito).
- Generación de trayectorias en bucle cerrado: produce chunks de 50 movimientos y replanifica cada 10 fotogramas.
- Uso de información de gravedad en el marco de la herramienta como entrada auxiliar.
- Integración con LeRobot: carga mediante `SmolVLAPolicy.from_pretrained` y procesadores pre/post del repositorio.
- No soporta tool calling, agentes multi-paso, generación de texto general ni otras modalidades más allá de la tarea descrita.

## Casos de uso

- Investigación en sim-to-real: el modelo sirve como base para estudiar cómo la incorporación de episodios reales afecta al rendimiento en simulación, comparando run 12 y run 13 con layouts emparejados.
- Replicación de experimentos de imitación: un laboratorio puede cargar la política con LeRobot y reproducir la tarea de empuje de cubos en su propio simulador o brazo.
- Punto de partida para ajuste fino en nuevas tareas de manipulación: al ser un SmolVLA de 450 M de parámetros, es viable reentrenarlo con demos propias en hardware modesto.
- Docencia en IA encarnada: el proyecto ROB7103/8103 lo usa como ejemplo completo de pipeline de captura, entrenamiento y evaluación.
- Evaluación de robustez ante cambios de escena: la model card reporta resultados en escena realista y en mesa blanca, útil para medir sensibilidad al dominio visual.
- Benchmark de políticas VLA compactas: sirve como referencia de éxito (190/192 layouts) para comparar con otras políticas en la misma tarea.
- Pruebas de control en modo delta: útil para validar integraciones de políticas que emiten movimientos del extremo en el marco de la herramienta.

## Benchmarks y rendimiento

Resultados en simulación reportados en la model card (éxito = el cubo nombrado termina a menos de 15 mm del centro del objetivo en 15 s):

| Evaluación | Run 12 | Run 13 (este) |
|---|---|---|
| Escena realista, 192 layouts simétricos (rango 95%) | 188 (95–99%) | 190 (96–100%) |
| Comparación emparejada vs run 12: mejor / peor | — | 4 / 2, p = 0,69 (no significativo) |
| Escena de mesa blanca, 192 layouts | 188 | 188 |
| Los 16 layouts reales (L01–L16), rojo y azul | 31/32 | 31/32 |
| 16 layouts nuevos (L17–L32), rojo y azul | 31/32 | 31/32 |

En el brazo físico, run 12 obtuvo 26/32 (81%, IC 95% 64–93%) el 24 de noviembre de 2026. Run 13 no se ha probado aún en el brazo real; la comparación en los layouts L17–L32 está prevista para el 1 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 M de parámetros en safetensors, el repo ocupa 1,3 GB, por lo que la inferencia en precisión nativa requiere del orden de 2 GB o más, aunque no se confirma.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo, pero no se especifica.
- ¿Cabe en GPU de consumo? Probablemente sí por número de parámetros, pero no hay datos oficiales.
- Opciones de despliegue: librería LeRobot (`lerobot.policies.smolvla.modeling_smolvla.SmolVLAPolicy`), cargando también los procesadores pre/post del repositorio con `make_pre_post_processors`.
- Latencia y throughput: no disponibles. El control opera a 30 fps con replanificación cada 10 fotogramas, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| irodkin/smolvla-langpush-run13 | 450 M | No disponible | 190/192 en escena realista; sin probar en brazo real | Apache 2.0 | Hugging Face |
| irodkin/smolvla-langpush-run12 | No disponible | No disponible | 188/192 en escena realista; 26/32 en brazo real | Apache 2.0 | Hugging Face |
| Otros modelos SmolVLA de la misma tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Tarea única y muy restringida: un cubo rojo y uno azul de 4 cm, un objetivo verde de 6 cm, una pose inicial fija y una mesa lisa.
- Los 27 episodios reales provienen de una sola sesión, un solo brazo y 16 layouts; el éxito fue juzgado por el operador.
- El robot debe manejarse en modo delta (movimientos del extremo en el marco de la herramienta, sumados a la última pose comandada).
- No probado aún en el brazo físico: el rendimiento real de run 13 es desconocido.
- Riesgo de sobreajuste a la escena y a los layouts de entrenamiento; la model card advierte que L01–L16 son los layouts de entrenamiento de run 13.
- Idiomas: las instrucciones de entrenamiento están en inglés; no se documenta soporte multilingüe.
- Sin datos sobre sesgos, alucinación o cuantización; al ser una política de control, el fallo se manifiesta como movimientos incorrectos, no como texto inventado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo solo es útil para la tarea concreta descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/irodkin/smolvla-langpush-run13
- Modelo base (run 12): https://huggingface.co/irodkin/smolvla-langpush-run12
- Repositorio del proyecto (simulador, escena realista y scripts del brazo): mencionado en la model card, URL no disponible en la información proporcionada
- Librería LeRobot: no disponible en la información proporcionada
- Paper de SmolVLA: no disponible en la información proporcionada
