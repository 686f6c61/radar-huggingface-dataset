# GinDuck/microduck-sock-heist-6m-daily-1-af

## Resumen

microduck-sock-heist-6m-daily-1-af es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo lo publica el usuario GinDuck dentro de la serie de checkpoints "daily-1" del reto SockHeist6m, y corresponde al checkpoint 320 de un entrenamiento con semilla 3.

Se trata de una política perpetua: mapea una observación de 61 dimensiones a 14 acciones a 50 Hz, de forma que el robot mantiene una marcha continua hasta recibir otra orden. El objetivo declarado es una tarea de locomoción de unos 6 metros ("sock-heist walker", unas 10 s de recorrido). Su relevancia es de nicho: no es un modelo de lenguaje, sino un artefacto de inferencia embebida para robótica, exportado en ONNX y distribuido con un manifiesto conforme al esquema 2 del daemon de microduck.

El repositorio tiene un tamaño de 0.0 GB según Hugging Face, 0 descargas y 0 likes en el momento de la consulta, y la información publicada se limita a la model card; no hay datos de arquitectura de red, idiomas ni licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (detalles de red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso, a 50 Hz |
| Tipos de cuantización | no disponible (artefacto distribuido en ONNX con normalizador integrado) |
| Idiomas soportados | no aplica (modelo robótico; idiomas no disponibles) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La model card no describe la topología de la red. Los únicos datos estructurales disponibles son la interfaz de la política: 61 dimensiones de observación como entrada y 14 acciones como salida, ejecutadas a 50 Hz, con carácter perpetuo (sin episodio terminal). El normalizador de observaciones está embebido en `policy.onnx`, por lo que el consumidor debe alimentar observaciones en bruto. El artefacto se acompaña de un `manifest.json` que sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento se realizó con el framework mjlab-microduck 0.1.0 (commit 1efd853be) sobre la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`, commit 32c69bc64. Se emplearon 4096 entornos en paralelo, un máximo de 600 iteraciones del agente, semilla 3, logger TensorBoard y nombre de ejecución `daily-1`; el checkpoint publicado es el 320. El entrenamiento comenzó el 2026-12-15T07:43:15Z. El autor advierte de que la reproducción con el mismo código, `uv.lock`, comando y semilla produce una política comparable, no idénticos pesos, porque el RL sobre GPU no es reproducible bit a bit entre máquinas. No se mencionan técnicas de RLHF, DPO ni detalles de composición del conjunto de entrenamiento.

## Capacidades

- Control de locomoción cuadrúpeda: genera una marcha perpetua a 50 Hz a partir de 61 observaciones y 14 acciones.
- Ejecución de una tarea de desplazamiento de aproximadamente 6 metros en unos 10 segundos (según la model card).
- Política perpetua: no requiere señal de terminación en episodio; corre hasta que se detiene o se sustituye la política.
- Integración con el daemon `robotctl` mediante carga en un slot de política.
- Inferencia en formato ONNX con normalización de observaciones incluida en el grafo.
- No dispone de generación de texto, visión, audio, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en locomoción con refuerzo: punto de partida para comparar checkpoints de la serie `daily-1` en la misma tarea (`Mjlab-SockHeist6m-MicroDuck`) y medir el efecto de la semilla y del número de iteraciones sobre la marcha resultante.
- Despliegue en el robot microduck: carga directa con `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-af` para disponer de una marcha funcional sin reentrenar.
- Benchmarking de pipelines de RL: servir como referencia reproducible (commit, `uv.lock`, semilla y comando documentados) al validar una instalación de mjlab-microduck 0.1.0 frente a un resultado conocido.
- Competiciones y demostraciones: la card enlaza carreras y copas de la Arena seguidas desde iPhone con QuackPack, escenario en el que la política de 6 m sirve como participante base.
- Validación de la cadena de exportación ONNX y de manifiestos: útil para verificar que un `manifest.json` de esquema 2 y un `policy.onnx` con normalizador embebido se cargan correctamente en el daemon.
- Base para ajuste o currículo: al ser un checkpoint intermedio (320 de hasta 600 iteraciones), puede emplearse como inicialización o como referencia de distancia alcanzada antes de continuar el entrenamiento con otra semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada por el autor es cualitativa y de tarea: aproximadamente 6 m recorridos en unos 10 s ("a little further with a new seed").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se publican parámetros ni tamaño del grafo ONNX. Por la interfaz (61 observaciones, 14 acciones, 50 Hz) se trata presumiblemente de una política pequeña ejecutable en CPU, pero el dato no está confirmado en la model card.
- GPU recomendadas: no disponible. El entrenamiento documentado utilizó 4096 entornos en paralelo, lo que exige una GPU de gama alta, sin modelo especificado.
- GPU de consumo: no confirmado. El despliegue en el robot se realiza mediante ONNX, lo que sugiere ejecución en el propio hardware del microduck y en CPU.
- Opciones de despliegue: daemon de microduck con `robotctl policy load <slot>`; también es posible cargar el ONNX en cualquier runtime compatible con ONNX (no documentado por el autor).
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz.

## Comparativa con modelos similares

No disponible. La model card no cita políticas alternativas ni resultados comparativos más allá de la propia serie `daily-1` del mismo autor y tarea. Los puntos de comparación razonables serían otros checkpoints de `pollen-robotics/microduck-challenges`, pero no se dispone de sus métricas.

## Limitaciones y advertencias

- Licencia no especificada: no hay licencia declarada en la información disponible, por lo que el uso comercial y la redistribución quedan sin marco claro y conviene consultarlo con el autor antes de producción.
- Repositorio sin tracción: 0 descargas, 0 likes y tamaño de repo de 0.0 GB en la consulta; no hay evidencia de validación por terceros.
- Reproducibilidad limitada: el propio autor advierte de que el entrenamiento con RL en GPU no es reproducible bit a bit; los pesos publicados no pueden regenerarse exactamente.
- Ámbito muy restringido: la política está entrenada para una única tarea de desplazamiento de 6 m y una única morfología (microduck); no hay garantía de comportamiento fuera de esa configuración.
- Datos ausentes: no hay información sobre arquitectura de red, número de parámetros, composición del dataset de entrenamiento, sesgos ni comportamiento ante perturbaciones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir comandos motores no válidos fuera de la distribución de observaciones de entrenamiento.
- Uso previsto en hardware físico: cualquier despliegue en un robot real requiere supervisión y pruebas en entorno controlado; la card no documenta procedimientos de parada segura más allá de la carga por slots.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-af
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Retos y código de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Commit de entrenamiento: https://github.com/pollen-robotics/microduck-challenges/commit/32c69bc64
- Base del framework: mjlab-microduck 0.1.0, commit 1efd853be (repositorio no enlazado en la model card)
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
