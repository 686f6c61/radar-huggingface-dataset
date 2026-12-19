# btpphillip/scara-pusht-diffusion

## Resumen

scara-pusht-diffusion es un modelo de política de difusión (Diffusion Policy) entrenado con LeRobot para la tarea robótica Push-T sobre un brazo SCARA de dos ejes. Lo publica el usuario btpphillip en Hugging Face bajo licencia MIT y librería `lerobot`, con pesos en formato safetensors (262.709.146 parámetros, repositorio de 1,1 GB).

El modelo resuelve una tarea de manipulación concreta: empujar una pieza en forma de T hasta una posición objetivo usando un efector tipo pusher. Según la model card, es el mejor checkpoint de su serie, entrenado durante 100.000 pasos sobre 93 episodios limpios del dataset `pusht-scara-150-clean`, y consigue asentar la T sin ayuda con una cobertura pico de 0,99-1,00 ejecutando 5 pasos DDIM.

Su relevancia es acotada pero interesante para la comunidad de robótica open source: demuestra un pipeline completo de bajo coste (motores paso a paso NEMA17 con placas step_servo basadas en RP2040 + TMC2209 + MT6701 que emulan servos Feetech STS3215, de modo que LeRobot los controla con su código de bus Feetech estándar) y una cámara cenital de iPhone a 640x360 y 15 fps.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para robótica, librería LeRobot) |
| Parámetros totales | 262.709.146 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada basada en observaciones estado + imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: genera trayectorias de acción mediante un proceso de difusión condicionado por las observaciones (estado del pusher en coordenadas x, y en milímetros del marco del brazo, más imagen cenital de 640x360 a 15 fps). La inferencia se realiza con 5 pasos DDIM, lo que reduce el coste computacional frente a muestreo completo.

El entrenamiento se llevó a cabo con LeRobot durante 100.000 pasos sobre 93 episodios limpios del dataset `pusht-scara-150-clean` (run `dp_pusht150_clean_2026-12-11`, checkpoint 100000). El hardware de recogida es un SCARA de dos ejes con motores paso a paso NEMA17 direct-drive/geared, cada eje con una placa step_servo (RP2040 + TMC2209 + MT6701) que emula un servo serial Feetech STS3215, permitiendo usar el código de bus Feetech de LeRobot sin modificaciones. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación de acciones robóticas (trayectorias del pusher en x, y en milímetros) condicionadas por estado e imagen.
- Ejecución de la tarea Push-T: empujar una pieza en T hacia una posición objetivo.
- Política de difusión con muestreo DDIM de 5 pasos.
- Entrada multimodal: estado proprioceptivo (x, y del pusher) e imagen cenital (640x360, 15 fps).
- Integración nativa con LeRobot y con el bus de servos Feetech emulado.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso, visión general ni multilingüismo.

## Casos de uso

- Investigación en Diffusion Policy: servir como referencia reproducible de un pipeline completo (dataset, entrenamiento con LeRobot, checkpoint y evaluación) para estudiar políticas de difusión en tareas de manipulación 2D.
- Benchmark de manipulación Push-T: evaluar y comparar variantes de políticas sobre la misma tarea y hardware SCARA, usando la métrica de cobertura pico (0,99-1,00 reportada).
- Prototipado de robots de bajo coste: validar una arquitectura de control con motores NEMA17 y placas step_servo que emulan servos Feetech, reutilizando el código de bus estándar de LeRobot.
- Automatización de tareas de empuje en laboratorio: integrar el checkpoint en un brazo SCARA de dos ejes para tareas repetitivas de posicionamiento de piezas en un plano.
- Docencia y formación en robótica: ejemplo práctico de entrenamiento de políticas con datos de demostración (93 episodios) y evaluación con cámara cenital de bajo coste (iPhone con Camo).
- Base para fine-tuning en tareas relacionadas: reutilizar los pesos como punto de partida para otras tareas de empuje o manipulación planar con el mismo espacio de estados (x, y en milímetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta el rendimiento cualitativo y la métrica de cobertura pico (0,99-1,00) para el checkpoint 100000 del run `dp_pusht150_clean_2026-12-11`, con 5 pasos DDIM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 262,7 M de parámetros en safetensors (repositorio de 1,1 GB), la inferencia cabe holgadamente en GPUs consumer, aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponible; por tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero no hay datos confirmados.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de pesos; sin cifras oficiales.
- Opciones de despliegue: LeRobot (librería nativa del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible; la model card indica únicamente el uso de 5 pasos DDIM en inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de difusión para Push-T con LeRobot) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea Push-T con un SCARA de dos ejes y un espacio de estados concreto (pusher x, y en milímetros); no es transferible sin reentrenamiento a otras tareas o morfologías.
- Sin capacidades lingüísticas ni multimodales generales: no soporta texto, tool calling ni razonamiento.
- Dependencia del hardware y de la configuración de captura: cámara cenital de iPhone (Camo) a 640x360 y 15 fps, y placas step_servo que emulan servos Feetech STS3215; cambios en cámara, iluminación o calibración pueden degradar el rendimiento.
- Dataset pequeño (93 episodios limpios): riesgo de sobreajuste a las condiciones de recogida y baja generalización fuera de la distribución de entrenamiento.
- Sin datos publicados de benchmarks cuantitativos más allá de la cobertura pico reportada por el autor.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni mantenimiento declarado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/btpphillip/scara-pusht-diffusion
