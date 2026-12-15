# bx6d/r2s2r-pi05-pushing-diverse400

## Resumen

`bx6d/r2s2r-pi05-pushing-diverse400` es un ajuste fino completo del modelo base pi0.5 de OpenPI (implementación en PyTorch), orientado a robótica de manipulación mediante aprendizaje por imitación. Lo publica el usuario bx6d y resuelve un problema muy concreto: un único modelo debe ejecutar cuatro tareas de empuje con un brazo xArm6 en simulación (empujar una pelota de tenis de 65 mm a la izquierda o derecha de un cubo o de un cuenco), seleccionando la tarea mediante instrucción en lenguaje natural.

El entrenamiento emplea las 400 demostraciones del dataset `bx6d/r2s2r-pushing-diverse400` (100 por tarea), generadas en MuJoCo con renderizado Blender EEVEE. La principal innovación técnica del release es el checkpoint recomendado `relative_step_010000`, que predice los objetivos de las articulaciones como desplazamientos relativos respecto a las posiciones observadas, en lugar de valores absolutos; según el autor, esto corrige el estancamiento en los empujes hacia la derecha y eleva el éxito en bucle cerrado de 83/100 a 97/100 en diseños vistos y de 73/100 a 91/100 en diseños desplazados.

Es relevante ahora porque documenta de forma cuantitativa un fallo típico de los modelos de flujo condicional con tokens de estado discretizados (la resolución de cuantización impide representar crept moves submilimétricos) y propone una solución reproducible con evaluación estadística (McNemar, p = 6e-6). El repo ocupa 57,9 GB y los pesos en FP32 pesan 14,5 GB por checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (OpenPI), transformer de flujo condicional con pérdida nativa de flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: dos cámaras 224x224 + 8 posiciones articulares; salida: 20 objetivos a 20 Hz) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (instrucciones en inglés en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, 14,5 GB por checkpoint; lm_head atado a los embeddings) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de pi0.5 base en PyTorch con su pérdida nativa de flow matching condicional. La entrada son las dos cámaras (tabla y muñeca) a 224x224 más ocho posiciones articulares reales; la salida es un bloque de 20 objetivos absolutos de articulación y pinza a 20 Hz (un segundo de horizonte). El estado articular se tokeniza en 256 bins, lo que equivale a unos 3 mrad para la mayoría de las articulaciones del brazo.

El entrenamiento usa las 400 demostraciones del dataset `bx6d/r2s2r-pushing-diverse400`, 100 por tarea, ejecutadas con actuadores de posición de MuJoCo y renderizadas con Blender EEVEE. El release incluye tres checkpoints con objetivos absolutos (1k, 1,5k y 2,5k pasos) y el recomendado `relative_step_010000` (10.000 pasos), que predice los objetivos del brazo como offsets respecto a las articulaciones observadas mientras mantiene la orden de la pinza en absoluto. El autor documenta que con objetivos absolutos los empujes hacia la derecha se atascan porque las demostraciones arrancan con movimientos de 0,7 mm en los primeros 2 s (frente a 2 mm en los empujes a la izquierda), por debajo de un bin de cuantización; con offsets, un desplazamiento pequeño y constante produce un avance constante. No se menciona RLHF ni DPO.

## Capacidades

- Generación de acciones robóticas multi-tarea: un solo modelo ejecuta las cuatro tareas de empuje y la instrucción en lenguaje natural selecciona la tarea.
- Aprendizaje por imitación con flow matching condicional.
- Control en bucle cerrado a 20 Hz con horizonte de predicción de 20 pasos (1 segundo) por chunk.
- Entrada multimodal: dos cámaras RGB a 224x224 (tabla y muñeca) más estado propioceptivo de 8 articulaciones.
- Predicción de objetivos articulares en modo relativo (offsets) o absoluto según checkpoint.
- Generalización limitada a perturbaciones: funciona con la pelota y el objeto de referencia desplazados 2-3 cm dentro del rango de entrenamiento.
- No disponible: tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio o modo de razonamiento.

## Casos de uso

- Empuje de precisión en manipulación de mesa: el modelo sirve para empujar una pelota de tenis de 65 mm a un lado concreto de un cubo o un cuenco, con el lado seleccionado por instrucción; es adecuado porque el éxito en bucle cerrado es del 97% en diseños vistos y del 91% en diseños desplazados 2-3 cm.
- Base para ajuste fino en tareas de pushing: el checkpoint `relative_step_010000` es un punto de partida para nuevos datasets de empuje con xArm6, ya que la receta de objetivos relativos está documentada y resuelve el estancamiento en movimientos lentos.
- Evaluación de políticas robóticas en simulación: permite montar un banco de pruebas en MuJoCo con renderizado Blender EEVEE y medir éxito con el criterio `relation_definition` (separación de centros ≥ 8 cm, holgura de borde ≥ 2 cm, referencia desplazada ≤ 3 mm).
- Investigación sobre tokenización de estado: el release cuantifica el efecto de la discretización en 256 bins sobre el control fino, útil para diseñar esquemas de representación de estado en modelos de flujo.
- Generación de trayectorias de referencia para controladores: el modelo devuelve 20 objetivos articulares por chunk a 20 Hz, que pueden usarse como consigna para un controlador de posición en simulación.
- Estudio comparativo de checkpoints: los cuatro checkpoints publicados permiten reproducir la comparación entre objetivos absolutos y relativos con los mismos ensayos y semillas de ruido.

## Benchmarks y rendimiento

Resultados de éxito en bucle cerrado publicados en la model card (totales sobre 100 con intervalos de confianza de Wilson al 95%; por tarea, sobre 50):

| Checkpoint | Objetivos | Vistos | Desplazados | Izq. cubo | Der. cubo | Izq. cuenco | Der. cuenco |
|---|---|---:|---:|---:|---:|---:|---:|
| `step_001000` | absolutos | 40 (31-50) | 32 (24-42) | 27 | 21 | 21 | 3 |
| `step_001500` | absolutos | 46 (37-56) | 39 (30-49) | 42 | 7 | 33 | 3 |
| `step_002500` | absolutos | 83 (74-89) | 73 (64-81) | 50 | 43 | 39 | 24 |
| `relative_step_010000` | relativos | 97 (92-99) | 91 (84-95) | 49 | 50 | 40 | 49 |

- Comparación emparejada en los mismos ensayos y semillas de ruido: 41 ensayos solo tienen éxito con `relative_step_010000` y 9 solo con `step_002500` (McNemar exacto, p = 6e-6).
- El run relativo ya alcanzaba 187 de 200 a 3,5k y a 5k pasos (resúmenes en `evaluation/`).
- Validación de la reconstrucción del entorno: reproducir las demostraciones en bucle abierto reproduce las trayectorias de la pelota con un error máximo mediano de 0,5-1,2 mm por tarea; los fotogramas re-renderizados coinciden con los grabados con ~46 dB de PSNR.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en FP32 ocupan 14,5 GB por checkpoint, por lo que se necesita al menos ~16 GB de VRAM para cargarlos sin cuantizar.
- GPU recomendadas: no disponible. Por tamaño de pesos, encajan A100, H100, L40S o RTX 4090 (24 GB); en GPUs de 16 GB el margen es mínimo.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores con 24 GB, siempre que se cargue un solo checkpoint.
- Opciones de despliegue: el repo incluye `inference_example.py` para inferencia en PyTorch; la evaluación se realiza en MuJoCo con renderizado Blender EEVEE. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de política robótica).
- Latencia y throughput: no disponible; la salida es de 20 objetivos a 20 Hz (un chunk = 1 s de trayectoria) y la evaluación usa un tiempo de espera simulado de 90 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `bx6d/r2s2r-pi05-pushing-diverse400` | Política robótica (pi0.5 ajustado) | no disponible (pesos FP32 de 14,5 GB) | no disponible | 97/100 vistos, 91/100 desplazados | no disponible | Hugging Face |
| `bx6d/r2s2r-pi05-blue-cube-to-bowl-stage1` | Política robótica (pi0.5 ajustado) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| pi0.5 base (OpenPI) | Política robótica generalista | no disponible | no disponible | no disponible | no disponible | OpenPI |

La comparativa con alternativas de la misma categoría no está disponible más allá de los modelos citados en la propia model card; no se aportan datos de parámetros, contexto ni rendimiento de pi0.5 base ni de `stage1`.

## Limitaciones y advertencias

- Entrenamiento y evaluación son exclusivamente en simulación (MuJoCo + Blender EEVEE); las extrínsecas de cámara físicas y la dinámica del robot real no están validadas.
- El release no incluye episodios de validación reservados: los 25 diseños "vistos" por tarea son diseños de entrenamiento con su cámara, iluminación y posición inicial registradas.
- Los diseños "desplazados" no están verificados por un experto programado; solo se comprobó que la pelota y la referencia se mueven 2-3 cm dentro del rango de entrenamiento.
- Fallos restantes de `relative_step_010000`: 10 de sus 12 fallos son casi-aciertos en izquierda de cuenco (la pelota acaba a 0,2-1,9 cm del borde, cuando se exigen 2 cm); un empuje a la izquierda del cubo se detiene con 7,7 cm de separación (se exigen 8 cm) y un ensayo de derecha de cuenco no llega a tocar la pelota. No hubo abortos de seguridad.
- La generalización fuera del rango de desplazamiento de 2-3 cm no está medida.
- Las instrucciones están en inglés y limitadas a cuatro frases; no se documenta soporte multilingüe.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y a la licencia de pi0.5 base.
- Riesgo de alucinación no aplicable en el sentido habitual de LLM, pero sí existe riesgo de acciones fuera de distribución o inestabilidad del simulador, que se contabilizan como fallos.
- El repo pesa 57,9 GB por incluir cuatro checkpoints; conviene descargar solo `relative_step_010000`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bx6d/r2s2r-pi05-pushing-diverse400
- Dataset de entrenamiento: https://huggingface.co/datasets/bx6d/r2s2r-pushing-diverse400
- Checkpoint relacionado: https://huggingface.co/bx6d/r2s2r-pi05-blue-cube-to-bowl-stage1
- OpenPI (proyecto base de pi0.5): no disponible en la información proporcionada
