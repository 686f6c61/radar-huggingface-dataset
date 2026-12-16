# ishitag925/qsfp-rl-policy-10mm

## Resumen

`qsfp-rl-policy-10mm` es una política de aprendizaje por refuerzo (PPO) entrenada para una tarea de robótica de precisión: insertar un módulo QSFP28 en una jaula con posición XYZ aleatorizada, usando un robot Rizon 4s en el simulador Isaac Lab (PhysX). El autor, `ishitag925`, publica el checkpoint intermedio `model_864.pt` exportado a ONNX para inferencia directa en bucle de control a 30 Hz.

El problema que aborda es el ensamblaje de precisión con tolerancias submilimétricas: el asiento completo exige que la punta encaje por completo, con un error axial máximo de 0,30 mm, un error máximo de 0,15 mm en cada eje transversal y un error de rotación máximo de 1° sostenido durante los últimos 0,5 s. Es relevante como ejemplo de política de manipulación entrenada con rango de inicio externo de 1,5–10 mm, aunque los resultados publicados son todavía muy limitados: en una evaluación con hueco fijo de 10 mm y 16 posiciones aleatorizadas de jaula, la punta entró en la abertura en 4 ensayos y se logró un asiento completo en 0 ensayos.

El repositorio tiene un tamaño de 0,0 GB y no incluye información sobre licencia, idiomas ni resultados de benchmarks adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor con dos capas LSTM (estado recurrente de 256 unidades por capa) y salida de acción continua de 6 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; la model card especifica inferencia en float32 |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportación de `model_864.pt`, checkpoint PPO en PyTorch) |

## Arquitectura y entrenamiento

La política es un actor recurrente con dos capas LSTM de 256 unidades, entrenado con PPO (Proximal Policy Optimization) en Isaac Lab sobre PhysX. El checkpoint publicado, `model_864.pt`, es un estado intermedio: el entrenamiento se reanudó desde `model_848.pt` con un rango de inicio externo de 1,5–10 mm, lo que indica un currículo progresivo de dificultad en la distancia inicial al hueco.

La exportación a ONNX incluye la normalización de observaciones entrenada y aplica un recorte de la media del actor a ±1 seguido de una escala de acción de 0,025. La inferencia debe ejecutarse en float32 y con batch size 1 a 30 Hz. Las entradas son: `eef_pos` (1, 3) en metros en el marco base del robot, `eef_rot_6d` (1, 6) con las dos primeras filas de la matriz de rotación aplanadas en orden de fila, `socket_kp_pos` (1, 3) como punto objetivo de la punta asentada a 48,2 mm hacia el interior de la boca de la jaula, `socket_kp_rot_6d` (1, 6) con la orientación de la jaula y +X apuntando hacia dentro, y dos estados recurrentes `actor_state_0_in` y `actor_state_1_in` de forma (2, 1, 256) que contienen estado oculto y estado de celda. Ambos estados deben inicializarse a cero en cada episodio y realimentarse capa a capa en el paso siguiente. La salida `arm_action` (1, 6) proporciona traslación XYZ en metros y un vector de rotación eje-ángulo en radianes.

## Capacidades

- Control robótico continuo de 6 grados de libertad (traslación XYZ y rotación eje-ángulo) para una tarea de inserción de precisión.
- Política recurrente con memoria de estado (dos capas LSTM de 256 unidades) para secuencias de control multi-paso.
- Inferencia determinista exportada a ONNX con normalización de observaciones incorporada.
- Entrada de pose objetivo de la jaula (`socket_kp_pos`, `socket_kp_rot_6d`) que permite generalizar a posiciones aleatorizadas del receptáculo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Ensamblaje automatizado de módulos QSFP28 en jaulas de conmutadores o racks: la política recibe la pose de la punta y la pose objetivo de la jaula y emite acciones a 30 Hz, adecuada para brazos colaborativos como el Rizon 4s en celdas de fabricación de transceptores ópticos.
- Investigación en aprendizaje por refuerzo para manipulación de precisión: el checkpoint sirve como punto de partida para reanudar entrenamiento con rangos de inicio más amplios o para comparar currículos de distancia (1,5–10 mm frente a otros rangos).
- Evaluación de simulación a realidad: al estar exportado a ONNX con inferencia en float32 y batch 1, puede integrarse en pipelines de control en tiempo real y compararse con el actor nativo de PyTorch (error máximo observado de 3,73e-08 en 166 observaciones registradas).
- Banco de pruebas de tolerancias de inserción: permite medir tasas de entrada en la abertura y de asiento completo bajo distintos huecos fijos (por ejemplo, 10 mm) y posiciones aleatorizadas de jaula.
- Desarrollo de políticas de inserción para otros conectores con geometría similar: la estructura de observaciones (pose de herramienta, punto clave del receptáculo, orientación 6D) es reutilizable para tareas de enchufe de precisión.
- Validación de exportaciones ONNX de políticas recurrentes: el modelo documenta el contrato exacto de estados LSTM y la escala de acción, útil como referencia para verificar paridad entre PyTorch y ONNX Runtime en bucles de control.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son de simulación:

| Evaluación | Resultado |
|---|---|
| Hueco fijo de 10 mm, 16 posiciones aleatorizadas de jaula: entrada de la punta en la abertura | 4 ensayos |
| Hueco fijo de 10 mm, 16 posiciones aleatorizadas de jaula: asiento completo sostenido | 0 ensayos |
| Paridad ONNX Runtime frente a actor nativo de PyTorch (166 observaciones) | Error máximo por componente de acción de 3,73e-08 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros de la política.
- GPU recomendadas: no disponible. Al ser una política pequeña con dos LSTM de 256 unidades y batch size 1 en float32, es previsible que quepa en cualquier GPU consumer, pero no hay datos confirmados en la información proporcionada.
- Compatibilidad con GPU consumer: no confirmada explícitamente; la carga computacional descrita (batch 1, float32, 30 Hz) sugiere que sí, sin datos de latencia publicados.
- Opciones de despliegue: ONNX Runtime (verificado por el autor con paridad de 3,73e-08); el checkpoint original `model_864.pt` es PyTorch y puede ejecutarse con el actor nativo.
- Latencia y throughput estimados: no disponibles; la model card solo especifica la frecuencia de control de 30 Hz.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de RL para inserción de precisión) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento muy bajo en la evaluación publicada: 0 asientos completos sostenidos en 16 ensayos con hueco de 10 mm y solo 4 entradas en la abertura; no es apto para producción en su estado actual.
- Todos los resultados son de simulación (Isaac Lab/PhysX); no hay validación en robot real ni datos de transferencia sim-to-real.
- Es un checkpoint intermedio (`model_864.pt`), no un modelo final convergido.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Sin información sobre sesgos, alucinación o limitaciones de idioma, al no ser un modelo de lenguaje.
- La inferencia exige respetar el contrato exacto: float32, batch 1, 30 Hz, estados LSTM inicializados a cero por episodio, posiciones en metros en el marco base del robot y rotaciones 6D con las dos primeras filas de la matriz aplanadas en orden de fila; cualquier desviación invalida las acciones.
- La escala de acción (0,025) y el recorte de la media del actor a ±1 están incorporados en la exportación ONNX; usar el checkpoint PyTorch sin esa lógica produce acciones distintas.

## Enlaces

- Hugging Face: https://huggingface.co/ishitag925/qsfp-rl-policy-10mm
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
