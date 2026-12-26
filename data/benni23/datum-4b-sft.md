# benni23/Datum-4B-SFT

## Resumen

Datum-4B-SFT es un modelo de visión-lenguaje de 4.539.265.536 parámetros (unos 4,54 B) orientado a la robótica, concretamente a lo que sus autores denominan agentes nativos de uso de robots (native robot-use agent, RUA). Lo desarrolla el equipo de Chubin Zhang y colaboradores, con el identificador de Hugging Face `benni23`, y se publica bajo el artículo "Datum: A Simple yet Surprisingly Strong Baseline for Native Robot-Use Agents" (arXiv:2612.35146). Es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B, con los pesos ya fusionados y empaquetados en safetensors.

El modelo recibe la instrucción en lenguaje natural, el estado del robot y dos vistas de cámara, y devuelve dos cosas en texto: una explicación del siguiente movimiento y los comandos directos de brazo y pinza. No necesita herramientas externas de percepción ni una biblioteca de habilidades predefinidas. Su relevancia radica en que, con solo 37,5 horas-GPU equivalentes a H100 de post-entrenamiento y datos generados por scripts de simulación (sin demostraciones humanas ni destilación de profesores), alcanza un 74,3 % de éxito en LIBERO (1.485 de 2.000 episodios) y transfiere en zero-shot a un brazo físico distinto del simulado.

El pipeline declarado es `image-text-to-text`, la licencia es Apache 2.0 y el idioma declarado en los metadatos es únicamente inglés. El checkpoint está pensado como punto de partida tanto para evaluar el SFT aislado como para lanzar un entrenamiento por refuerzo posterior; el autor publica también una variante tras 40 actualizaciones de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión y lenguaje (Qwen3.5) con adaptadores LoRA fusionados en las capas de visión y lenguaje; tipo exacto no disponible |
| Parametros totales | 4.539.265.536 (≈ 4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados; repositorio de 9,1 GB) |

Otros datos del Hub: biblioteca `transformers` (la model card indica Transformers 5.10.4 para cargar los pesos directamente, sin descargar el modelo base ni adaptadores), tamaño del repositorio 9,1 GB, 181 descargas y 3 likes en el momento de la consulta, creado el 20 de diciembre de 2026 y actualizado el 25 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se ajusta mediante SFT con LoRA (rango 64, alpha 128, tasa de aprendizaje 5e-5) sobre las capas de visión y lenguaje. Los pesos publicados están fusionados, de modo que la carga con `AutoModelForImageTextToText` y `AutoProcessor` no requiere ni el modelo base ni adaptadores separados. La entrada combina instrucción textual, estado del robot y dos imágenes de cámara; la salida es texto estructurado con la justificación del movimiento y las órdenes de brazo y pinza, lo que evita cualquier capa intermedia de herramientas.

Los datos de entrenamiento no provienen de demostraciones humanas, destilación de profesores ni datos de robot real. Los scripts de simulación generaron 69.177 pares observación-acción distintos sobre 2.543 disposiciones distintas, incluyendo ejemplos de recuperación tras un agarre fallido y variaciones en las convenciones de control. El conjunto de entrenamiento mezcló 98.832 registros de robot con 42.357 registros generales de replay (las cifras incluyen repeticiones), y el ajuste constó de 13.383 actualizaciones supervisadas. El coste total fue de 37,5 horas-GPU equivalentes a H100, incluyendo la generación de replay; la simulación de los datos de robot consumió aparte unas 415 horas-núcleo de CPU.

## Capacidades

- Generación de texto sobre entradas multimodal de visión y lenguaje (pipeline `image-text-to-text`).
- Razonamiento sobre estado del robot y dos vistas de cámara simultáneas para inferir el siguiente movimiento.
- Emisión directa de comandos de brazo y pinza en texto, sin herramientas de percepción ni librería de habilidades.
- Explicación en texto de la siguiente acción junto a los comandos, lo que permite inspeccionar las decisiones (`steps.jsonl`, vídeo `decisions.mp4`).
- Recuperación ante fallos: el conjunto de entrenamiento incluye ejemplos explícitos de agarre fallido y replanificación.
- Tolerancia a cambios en las convenciones de control, siempre que se documenten en el prompt; un ejemplo breve mejora el éxito (de 0 a 91 de 100 ensayos con un nuevo umbral de pinza).
- Transferencia zero-shot de pesos congelados de un Franka simulado a otro brazo físico con vista de muñeca calibrada y mapeo de controlador.
- Soporte de tool calling y de agentes autónomos multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible; el único idioma declarado es inglés.
- Modo de razonamiento explícito, visión adicional o audio: no disponible.

## Casos de uso

- Manipulación en simulación con LIBERO: evaluación directa de tareas de manipulación (spatial, object, goal y LIBERO-10) ejecutando episodios con `datum libero` y MuJoCo con EGL. Es el uso principal documentado y el que respalda el 74,3 % de éxito.
- Transferencia a un brazo físico real: congelar los pesos y conectarlos a un controlador y una vista de muñeca calibrados para tareas de pick-and-place; el autor reporta 15 de 20 ensayos completados con siete objetos distintos.
- Base para entrenamiento por refuerzo: el checkpoint SFT está pensado como punto de arranque de un bucle de RL (el autor publica la versión tras 40 actualizaciones online), por lo que sirve como inicialización estable con capacidad de recuperación ya aprendida.
- Investigación en agentes de uso de robot (RUA): reproducción y ablación del baseline con datos simulados, sin coste de captura con teleoperación ni de datos reales.
- Diagnóstico y depuración de políticas: al emitir texto explicativo y comandos en paralelo, se pueden registrar (`steps.jsonl`) y revisar en vídeo para entender por qué una política falla en un agarre concreto.
- Adaptación a nuevas convenciones de control: dado que el conjunto de entrenamiento varió deliberadamente las convenciones, se puede reorientar el modelo a un manual de control nuevo añadiendo un ejemplo resuelto breve en el prompt antes de escalar a producción.
- Prototipado rápido de pipelines de robótica en investigación: la carga con Transformers 5.10.4 y las rutas de inferencia y simulación del repositorio permiten una primera predicción sin simulador ni robot.

## Benchmarks y rendimiento

Resultados LIBERO publicados por el autor (2.000 episodios en total):

| Evaluacion LIBERO | Spatial | Object | Goal | LIBERO-10 | Total |
|---|---:|---:|---:|---:|---:|
| Exitos | 420 / 500 | 485 / 500 | 368 / 500 | 212 / 500 | 1.485 / 2.000 (74,3 %) |

Otras evaluaciones reportadas:

| Benchmark | Resultado | Nota |
|---|---:|---|
| LIBERO-Plus | 63,6 % | 784 ensayos |
| LIBERO-Pro | 63,4 % | 448 ensayos, cuatro perturbaciones, excluyendo ensayos sin modificar |
| Transferencia a brazo real (pick-and-place) | 15 / 20 | Siete objetos, un único brazo físico |
| Pick-and-place con color indicado (bloque / cesta) | 5 / 5 y 5 / 5 | Color del objeto nombrado en un caso y color de la cesta en otro |
| Pick-and-place sin pista de color | 2 / 10 | Encontrar y colocar la única pareja coincidente |
| Coste de inferencia | 86 segundos-GPU por episodio | Sobre un subconjunto común de LIBERO estándar, incluyendo intentos fallidos |

No se publican MMLU, HumanEval ni GSM8K en la información disponible. El modelo base es Qwen3.5-4B y el entrenamiento incluyó el split de test de MMLU-Pro en el replay general, lo que invalida usarlo como evaluación reservada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; un modelo denso de 4,54 B con pesos en bf16/fp16 requiere del orden de 9 GB solo en pesos, a lo que hay que sumar el codificador de visión y la caché si se procesan dos imágenes por paso.
- El repositorio ocupa 9,1 GB en safetensors, coherente con pesos en precisión completa o casi completa (16 bits).
- GPU recomendadas: no disponibles; el ajuste se midió en equivalentes a H100, pero el entrenamiento no equivale a la inferencia. En inferencia, un modelo de este tamaño cabría probablemente en GPUs consumer de gama alta, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue documentadas: Transformers 5.10.4 con `AutoModelForImageTextToText` y `AutoProcessor` (dtype automático), más el paquete del repositorio con extras `[inference]` y `[inference,sim]` para la simulación LIBERO (MuJoCo con EGL). vLLM, llama.cpp, Ollama y TGI no están documentados en la model card.
- Latencia y throughput: el autor reporta un coste medio de 86 segundos-GPU por episodio de LIBERO en un subconjunto común, incluyendo intentos fallidos. No se publican métricas de tokens por segundo.
- Para la simulación se requiere un entorno Linux con EGL y MuJoCo; la generación de los datos de entrenamiento consumió unas 415 horas-núcleo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Datum-4B-SFT | 4,54 B | no disponible | 74,3 % (1.485 / 2.000) | Apache 2.0 | Hugging Face, pesos safetensors |
| Datum-4B-SFT+RL (mismo equipo) | no disponible | no disponible | no disponible en esta ficha (se publica tras 40 actualizaciones de RL) | Apache 2.0 | Hugging Face (`benni23/Datum-4B-RL`) |
| Qwen3.5-4B (modelo base) | no disponible | no disponible | no aplica (modelo generalista, no RUA) | Apache 2.0 | Hugging Face (`Qwen/Qwen3.5-4B`) |
| Otros agentes robóticos nativos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de manipulación alternativos (políticas de control continuo tipo diffusion policy o modelos basados en librerías de skills) no se puede fundamentar con los datos proporcionados, ya que la model card no incluye comparaciones con terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos de género, idioma o contenido en la model card; datos no disponibles.
- Riesgo de alucinación: el modelo genera comandos de brazo y pinza en texto libre; el autor advierte explícitamente de que el texto generado sin filtrar no debe entrar en canales de mando de hardware. Hay que validar la salida antes de enviarla a una interfaz de control.
- Idioma: solo se declara inglés; no hay garantía de funcionamiento correcto en castellano u otros idiomas.
- Contaminación de evaluación: el replay general de SFT incluyó prompts del split de test de MMLU-Pro, por lo que ese benchmark debe excluirse en evaluaciones reservadas.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B; conviene revisar el fichero `NOTICE` y la licencia del modelo base antes de redistribuir.
- Alcance de la evidencia: los resultados provienen de un único entrenamiento y de un único brazo físico. Las tareas multi-etapa siguen siendo difíciles (LIBERO-10 logra 212 / 500).
- Convenciones de control: si se cambian las convenciones para las que se entrenó, hay que probar el manual exacto que se vaya a usar; sin un ejemplo resuelto el éxito puede caer a 0 de 100 ensayos.
- Transferencia real: los resultados de robot físico (15 / 20 en pick-and-place, 2 / 10 sin pista de color) cubren un solo brazo; la generalización a otros robots y cámaras no está establecida.
- Interfaz real: un robot físico requiere una interfaz de cámara y control validadas; el ejemplo del repositorio apunta a la simulación LIBERO.
- Robustez: LIBERO-Plus (63,6 %) y LIBERO-Pro (63,4 %) muestran degradación apreciable frente al LIBERO estándar (74,3 %) bajo cambios de tarea y escena.

## Enlaces

- Hugging Face: https://huggingface.co/benni23/Datum-4B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a)
- Checkpoint tras RL: https://huggingface.co/benni23/Datum-4B-RL
- Artículo: https://arxiv.org/abs/2612.35146
- Página del proyecto: https://bennidict23.github.io/Datum-4B/
- Código y evaluación: https://github.com/bennidict23/Datum-4B
- Ejemplo con robot real: https://github.com/bennidict23/Datum-4B/tree/main/examples/real_robot
- Evaluación LIBERO: https://github.com/bennidict23/Datum-4B#run-a-libero-episode
- Dataset MMLU-Pro (replay): https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
