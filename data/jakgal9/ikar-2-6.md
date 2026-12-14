# Jakgal9/Ikar-2.6

## Resumen

Ikar 2.6 es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.6.1 para el brazo izquierdo de un robot ALOHA 2 en simulación MuJoCo. El modelo resuelve una tarea de clasificación de formas: en cada episodio aparece un bloque aleatorio (círculo, cuadrado o rectángulo) en una posición aleatoria y el robot debe agarrarlo e insertarlo en el orificio correspondiente, con una holgura de 3,5 mm entre pieza y orificio.

El modelo tiene 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB. Es un proyecto de fin de asignatura de IA en robótica (UAM, 2026) y forma parte de una familia de checkpoints del mismo autor (Luna, Vega, Polaris). La relevancia de esta versión concreta es negativa: el autor la documenta explícitamente como un ejemplo de sobreajuste, con menor pérdida de entrenamiento pero peor tasa de éxito que su predecesor Vega 2.5.

No es un modelo de lenguaje: no genera texto ni soporta conversación, tool calling ni capacidades multilingües. Es una política de imitación que mapea observaciones (estado articular e imágenes) a acciones de control.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con CVAE; ResNet18 (ImageNet), d_model 512, 8 cabezas, FFN 3200, encoder 4 capas, decoder 1 capa, chunk 100, latente CVAE 32, KL 10 |
| Parámetros totales | 51.670.663 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por el chunk de acciones de 100 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura es la ACT por defecto de LeRobot: un backbone ResNet18 preentrenado en ImageNet para procesar las dos cámaras (frontal y de muñeca, 128×128), un transformer encoder de 4 capas con d_model 512, 8 cabezas y FFN de 3200, y un decoder de 1 capa que predice chunks de 100 acciones. Incorpora un CVAE con latente de dimensión 32 y peso KL de 10. La entrada de estado y la salida de acción tienen 7 valores (6 articulaciones más pinza), y la acción representa posiciones objetivo.

El entrenamiento usó 250 episodios y 80.000 fotogramas a 30 fps, con 200.000 pasos de optimización, batch 16 y aproximadamente 40 épocas. El optimizador fue AdamW con learning rate 1e-5 (también en el backbone), weight decay 1e-4 y grad clip 10. Se entrenó en una RTX 5060 Laptop de 8 GB. Según el autor, este checkpoint usa el mismo entrenamiento que Vega 2.5 pero prolongado hasta 200.000 pasos: la pérdida de entrenamiento baja, pero la tasa de éxito empeora, lo que el autor identifica como sobreajuste.

## Capacidades

- Control robótico de imitación para el brazo izquierdo de ALOHA 2 en MuJoCo.
- Tarea de clasificación de formas: agarre e inserción de bloques (círculo, cuadrado, rectángulo) en el orificio correspondiente con holgura de 3,5 mm.
- Predicción de chunks de 100 acciones a partir de estado articular e imágenes de dos cámaras.
- Soporte de temporal ensembling (modo Lens) con `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`, usando los mismos pesos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de sobreajuste en políticas de imitación: el modelo sirve como caso de estudio controlado para comparar pérdida de entrenamiento frente a tasa de éxito real en simulación, dado que el autor documenta explícitamente el fenómeno.
- Benchmark de inserción de precisión en MuJoCo: la holgura de 3,5 mm y la tasa de éxito medida (39/60 sin ensembling, 41/60 con ensembling) permiten usarlo como línea base de una tarea de ensamblaje de tolerancia estrecha.
- Estudio de temporal ensembling: al compartir pesos con el modo Lens, permite aislar el efecto del ensamblado temporal (mejora de 65% a 68%) sin cambiar el modelo entrenado.
- Reproducción de experimentos de LeRobot 0.6.1: el checkpoint y sus hiperparámetros documentados permiten replicar el pipeline de entrenamiento en hardware de consumo (RTX 5060 Laptop de 8 GB).
- Docencia en robótica e IA: proyecto de asignatura con datos, arquitectura y resultados completos, útil como material de referencia para prácticas de imitation learning.
- Comparación dentro de la familia de modelos del autor: sirve para trazar la curva de rendimiento entre Luna 1.0, Vega 2.0, Vega 2.5, Ikar 2.6 y Polaris 3.0 y analizar el punto de sobreajuste.

## Benchmarks y rendimiento

Tasa de éxito definida como bloque insertado en el orificio correcto, evaluada sobre 30 episodios por semilla aleatoria:

| Configuración | Semilla 1000 | Semilla 2000 | Total |
|---|---|---|---|
| Ikar 2.6 | 21/30 | 18/30 | 39/60 (65%) |
| Ikar 2.6 con temporal ensembling (Lens) | 21/30 | 20/30 | 41/60 (68%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y el modelo tiene 51,7 M de parámetros, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU de entrenamiento utilizada: RTX 5060 Laptop de 8 GB.
- GPU recomendadas para inferencia: cualquier GPU de consumo con al menos 8 GB es suficiente; no se han publicado requisitos específicos.
- Despliegue: librería LeRobot 0.6.1 mediante `ACTPolicy.from_pretrained("Jakgal9/Ikar-2.6")`; no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Tasa de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ikar 2.6 | 51,7 M | Clasificación de formas ALOHA 2 | 65% (68% con Lens) | no disponible | Hugging Face |
| Vega 2.5 | no disponible | Clasificación de formas ALOHA 2 | no disponible en la información proporcionada (el autor indica que es mejor que Ikar 2.6) | no disponible | Hugging Face |
| Polaris 3.0 | no disponible | Clasificación de formas ALOHA 2 | no disponible en la información proporcionada (modelo final de la familia) | no disponible | Hugging Face |
| Luna 1.0 | no disponible | Clasificación de formas ALOHA 2 | no disponible en la información proporcionada (primer modelo funcional) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste documentado por el autor: menor pérdida de entrenamiento que Vega 2.5 pero peor tasa de éxito.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Alcance muy restringido: solo brazo izquierdo de ALOHA 2, solo simulación MuJoCo, solo tres formas y una tarea concreta.
- Evaluación limitada a 60 episodios en dos semillas; no hay datos de generalización a otras semillas, posiciones o variantes de la tarea.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingüismo.
- No hay datos de sesgos, alucinación ni robustez fuera del entorno de entrenamiento.
- Proyecto académico sin mantenimiento ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakgal9/Ikar-2.6
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Luna 1.0 Lens: https://huggingface.co/Jakgal9/Luna-1.0-Lens
- Vega 2.0: https://huggingface.co/Jakgal9/Vega-2.0
- Vega 2.0 Lens: https://huggingface.co/Jakgal9/Vega-2.0-Lens
- Vega 2.5: https://huggingface.co/Jakgal9/Vega-2.5
- Vega 2.5 Lens: https://huggingface.co/Jakgal9/Vega-2.5-Lens
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
