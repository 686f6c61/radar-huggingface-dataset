# Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-grpo-60f

## Resumen

MLPRobot 1.5B + 100M MLP + Online MuJoCo GRPO es una política visuomotora robótica publicada por el usuario de Hugging Face Mikeyyyyhyyhyyyyyh. Combina un codificador visual CNN con CoordConv sobre 60 fotogramas RGB, un LLM congelado Qwen/Qwen2.5-1.5B-Instruct como núcleo multimodal y un MLP residual escalable que fusiona las representaciones y predice acciones continuas del efector final (dx, dy, dz, dyaw y pinza). El resultado es un modelo capaz de traducir instrucciones en lenguaje natural y una trayectoria de observaciones y acciones en comandos de control para brazos robóticos.

El modelo se entrenó exclusivamente con 180 demostraciones de plegado de ropa en MuJoCo (5 épocas de SFT) y después con GRPO online en el mismo simulador, sin datos de otras tareas. A pesar de ello, el autor reporta transferencia zero-shot a cocina, clasificación con obstáculos y apilamiento de torres, lo que resulta relevante para evaluar si las políticas visuomotoras basadas en LLM generalizan fuera de su distribución de entrenamiento.

El repositorio almacena únicamente los pesos entrenables (unos 110,8 M de parámetros, archivo de 211,6 MB en safetensors), mientras que el modelo base Qwen2.5-1.5B-Instruct se carga congelado desde el Hub al instanciar el modelo. Requiere `trust_remote_code=True` por el código personalizado de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: CNN CoordConv de 60 fotogramas + LLM congelado Qwen2.5-1.5B-Instruct con `lm_head` entrenable + fusion multimodal + MLP residual Pre-LN de 3 bloques |
| Parametros totales | 1.655B (110,84M entrenables + Qwen2.5-1.5B congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la política consume 60 fotogramas RGB de 64x64 y 60 acciones previas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (solo pesos entrenables; el modelo base se descarga aparte) |
| Tamano del repositorio | 0,2 GB |
| Dimension de entrada visual | 60 x 3 x 64 x 64 (RGB) |
| Dimension de salida | 5 valores continuos en [-1, 1]: dx, dy, dz, dyaw, grip |

## Arquitectura y entrenamiento

La arquitectura tiene tres componentes principales. Primero, una CNN de visión con CoordConv (`FrameHistoryCNN`) que codifica los últimos 60 fotogramas RGB en tokens visuales por fotograma de dimensión 128 y un vector visual fusionado temporalmente de 1024 dimensiones (`z_vis`). Segundo, el LLM congelado Qwen2.5-1.5B-Instruct recibe tres modalidades intercaladas con normalización RMS (pares `(frame_t, action_t)`) más la instrucción en lenguaje natural, con un diseño de chat que preserva el attention sink en la posición 0, y un `lm_head` entrenable produce un vector robótico de 1024 dimensiones (`z_llm`). Tercero, un MLP residual Pre-LN escalable concatena `z_llm` (1024), `z_vis` (1024) y las últimas 60 acciones aplanadas (300), formando una entrada de 2348 dimensiones, con `hidden_dim=3890` y 3 bloques residuales, que predice las 5 acciones continuas.

El entrenamiento se realizó en dos fases: 5 épocas de SFT sobre 180 demostraciones de plegado de ropa en MuJoCo y, a continuación, GRPO online con estabilización por región de confianza, usando únicamente recompensas de plegado de ropa. No se emplearon datos de apilamiento, clasificación ni cocina, de modo que las evaluaciones en esas tareas son estrictamente zero-shot fuera de distribución. El autor declara una ganancia de +8,4 puntos en apilamiento de torres zero-shot atribuida al GRPO online.

## Capacidades

- Generación de acciones visuomotoras continuas a partir de instrucciones en lenguaje natural y de una ventana de 60 fotogramas RGB más 60 acciones previas.
- Política de control para brazo robótico con 5 grados de acción: desplazamiento en x, y, z, giro en yaw y apertura de pinza.
- Transferencia zero-shot a tareas fuera de distribución: cocina (transferencia de sartén), clasificación con obstáculos y distractores y apilamiento preciso de torres.
- Interpretación de instrucciones en lenguaje natural cambiantes, con evaluación en instrucciones vistas y no vistas en la tarea de plegado.
- Seguimiento de dirección lingüística (direction cosine medio de +0,43 en las tres tareas OOD).
- Integración con `transformers` mediante `AutoModel` y carga con `trust_remote_code=True`.
- No dispone de tool calling, modo de razonamiento explícito, capacidades de audio ni generación de texto libre.

## Casos de uso

- Plegado de ropa en brazos robóticos de laboratorio: el modelo acepta una instrucción como "Fold the left edge of the cloth cleanly onto the right edge" junto con 60 fotogramas de la cámara y 60 acciones previas, y devuelve la siguiente acción del efector; su llamada directa es la tarea para la que se entrenó, con un 54,2 % de éxito en instrucciones vistas y un 45,8 % en instrucciones no vistas.
- Investigación en aprendizaje por refuerzo con GRPO sobre políticas visuomotoras: el repositorio sirve como base reproducible para experimentar con recompensas simuladas en MuJoCo y evaluar el efecto de la estabilización por región de confianza.
- Evaluación de transferencia zero-shot: útil para medir cuánto generaliza una política entrenada con una sola tarea (plegado) a cocina, clasificación o apilamiento, con métricas ya publicadas de 25,0 %, 20,8 % y 29,2 %.
- Prototipado de interfaces lenguaje-acción: el diseño con instrucciones en lenguaje natural permite probar cómo influye la formulación de la orden en la trayectoria del brazo, útil para estudiar la sensibilidad al prompt en robótica.
- Benchmarking comparativo de arquitecturas visuomotoras: el autor compara 12 modelos entrenados y 1.152 episodios de evaluación, por lo que el modelo puede usarse como referencia en estudios de arquitectura CNN + LLM + MLP frente a alternativas.
- Simulación de control en tiempo real en MuJoCo: con 64x64 de resolución de entrada y un checkpoint de 211,6 MB más el LLM base, el modelo es ligero para ejecutarse por episodio en GPU de gama media-alta, adecuado para bucles de control en simulación fuera de línea.
- Docencia y divulgación sobre políticas visuomotoras multimodales: el ejemplo de carga con `AutoModel` y `trust_remote_code=True` permite ilustrar la integración de un LLM congelado como codificador de instrucciones en una política robótica.

## Benchmarks y rendimiento

| Benchmark | Tasa de exito | Puntuacion continua | Diagnostico clave |
|---|---|---|---|
| Plegado de ropa en dominio (instrucciones vistas) | 54,2 % | 0,635 | Error medio de borde: 6,55 cm |
| Plegado de ropa en dominio (instrucciones no vistas) | 45,8 % | 0,611 | Error medio de borde: 6,84 cm |
| Cocina zero-shot (transferencia de sartén) | 25,0 % | 0,523 | Agarre 70,8 %; coseno de dirección +0,64 |
| Clasificación con obstáculos zero-shot (distractores + muro de 5,8 cm) | 20,8 % | 0,341 | Agarre objetivo 33,3 %; superación de barrera 25,0 %; integridad 66,7 %; coseno de dirección +0,30 |
| Apilamiento preciso de torres zero-shot (pedestal dinámico) | 29,2 % | 0,627 | Agarre 91,7 %; elevación 62,5 %; base intacta 100,0 %; coseno de dirección +0,34 |
| Agregado zero-shot de 3 tareas (cocina + clasificación + apilamiento) | No disponible | 0,497 | Coseno de dirección lingüística medio OOD: +0,43 |

El autor indica que la evaluación se realizó con 24 episodios emparejados por tarea y que todos los modelos comparados se entrenaron únicamente con plegado de ropa en MuJoCo. El modelo se presenta como número uno en apilamiento preciso de torres (29,2 %, +8,4 puntos respecto a sin GRPO online) y empatado en el primer puesto en clasificación con obstáculos (20,8 %). No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint entrenable ocupa 211,6 MB en `bfloat16` y el modelo base Qwen2.5-1.5B-Instruct se añade en memoria al cargarse, por lo que conviene presupuestar al menos el tamaño del LLM base más las activaciones del CNN de 60 fotogramas y del MLP residual.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPU de consumo con al menos ~4-6 GB de VRAM efectivos según el `dtype`, aunque el autor no especifica GPU de referencia.
- Cabida en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060/4060/4090 con 8-16 GB de VRAM, dado que el LLM base es de 1,5B y el resto del modelo ronda los 111M de parámetros; debe verificarse con la carga real del código personalizado.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `dtype=torch.bfloat16` en CUDA. El autor no menciona vLLM, llama.cpp, Ollama ni TGI; dado que la salida es un vector de acción y no texto, estos motores de servicio de LLM no aplican de forma directa.
- Latencia y throughput: no disponibles.
- Dependencia de red: el repositorio solo almacena los pesos entrenables; el modelo base Qwen2.5-1.5B-Instruct debe descargarse del Hub aparte, por lo que se requiere acceso a Hugging Face en el arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLPRobot 1.5B + 100M MLP + GRPO 60f (este modelo) | 1,655B totales (110,84M entrenables) | No disponible (ventana de 60 fotogramas) | 54,2 % en plegado, 29,2 % apilamiento zero-shot, 20,8 % clasificación zero-shot | Apache-2.0 | Hugging Face Hub |
| Otros 12 modelos del benchmark del autor | No disponibles en la información | No disponible | La matriz de capacidades incluye 1.152 episodios; cifras individuales no disponibles | No disponible | No disponible |
| Alternativas visuomotoras tipo RT-1/RT-2 o políticas CNN+transformer | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye especificaciones detalladas de los otros modelos comparados en la matriz de capacidades; por tanto, la comparativa con alternativas concretas queda marcada como no disponible.

## Limitaciones y advertencias

- Entrenado solo con plegado de ropa en MuJoCo: los porcentajes de éxito zero-shot en tareas nuevas son bajos (20,8 % en clasificación, 25,0 % en cocina y 29,2 % en apilamiento), lo que limita su uso en aplicaciones reales fuera de la tarea de entrenamiento.
- Brecha simulación-real no documentada: no hay resultados en robots físicos, por lo que no se puede asumir transferencia al mundo real.
- Sensibilidad a la instrucción: aunque evalúa instrucciones no vistas (45,8 % frente a 54,2 %), las tasas caen y el coseno de dirección lingüística medio OOD es de +0,43, bajo.
- Resolución visual reducida: los fotogramas de entrada son de 64x64, lo que limita la percepción de objetos pequeños o escenas densas.
- Especificidad de la acción: la salida son 5 valores continuos ligados a un efector concreto; adaptarlo a otra cinemática requiere reentrenamiento.
- Requiere `trust_remote_code=True`: la carga ejecuta código personalizado del autor, con el riesgo de seguridad que implica en entornos de producción.
- Dependencia de descarga del modelo base: el checkpoint no es autocontenido, lo que afecta a despliegues aislados o sin red.
- Datos de benchmarks estándar de lenguaje ausentes: no hay MMLU, HumanEval ni GSM8K, de modo que no debe usarse como LLM de propósito general.
- Licencia Apache-2.0 heredada del modelo base, con las obligaciones habituales de atribución y aviso de cambios; el autor no añade restricciones adicionales.
- Popularidad y validación externa nulas en el momento de la consulta: 0 descargas y 0 likes, por lo que los resultados son autorreportados y no han sido replicados de forma independiente.
- No se dispone de información sobre sesgos, idiomas soportados ni cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-grpo-60f
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Recursos visuales citados en la model card (rutas relativas al repositorio): `assets/capability_matrix_5tasks_chart.png`, `assets/complex_tasks_comparison_chart.png`, `assets/ours_1.5b_100m_grpo_stack_montage.png`, `assets/ours_1.5b_100m_grpo_sort_montage.png`, `assets/ours_1.5b_100m_grpo_cooking_montage.png`
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
