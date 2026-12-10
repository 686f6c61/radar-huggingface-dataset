# Lucasgitguy-co/Kev-Improved-0.8B-MLX

## Resumen

Kev-Improved-0.8B-MLX es la conversión al formato MLX del modelo Kev-Improved-0.8B, desarrollado por el usuario Lucasgitguy-co. No se trata de un modelo de lenguaje generativo convencional, sino de un "decision model" (modelo de decisión) con arquitectura propia y un adaptador LoRA entrenado sobre el checkpoint base. El repositorio contiene únicamente los tensores entrenados en contenedores sin pérdida, con nombres, formas y dtypes originales, y con el SHA-256 de cada tensor verificado tras la escritura.

La relevancia de esta ficha es doble: por un lado, documenta una conversión MLX de un modelo de nicho con muy poca tracción (31 descargas, 0 likes); por otro, ejemplifica un caso de empaquetado de pesos que no es directamente ejecutable con las herramientas estándar del ecosistema. La model card advierte explícitamente de que, al ser una arquitectura personalizada, llama.cpp, Ollama y mlx-lm no pueden ejecutar estos pesos directamente: hay que cargarlos con el script `tensor_export.py` incluido y el código del proyecto.

El modelo base es Kev-Improved-0.8B, con aproximadamente 0,8 mil millones de parámetros según su nombre, licencia Apache 2.0 y etiquetas que lo identifican como modelo de decisión con LoRA y con un "failed-gate" (puerta fallida) en su pipeline de entrenamiento. Los detalles de arquitectura, contexto, idiomas y datos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (no compatible con llama.cpp, Ollama ni mlx-lm); adaptador LoRA sobre el checkpoint base Kev-Improved-0.8B |
| Parametros totales | Aproximadamente 0,8B (inferido del nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es un modelo MoE según la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo MLX contiene tensores en sus dtypes originales, sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores MLX (arrays MLX) y state dict de PyTorch mediante `tensor_export.py`; existe tambien una version GGUF en otro repo |
| Tamano del repo | 0,0 GB (2 archivos, 376 tensores) |
| Libreria | mlx |
| Modelo base | Lucasgitguy-co/Kev-Improved-0.8B |

## Arquitectura y entrenamiento

La arquitectura es personalizada y no se detalla en la información disponible. La model card indica que los pesos son contenedores sin pérdida de los tensores entrenados, con los nombres, formas y dtypes originales preservados, y que cada tensor tiene su SHA-256 registrado en `parameters.json` y verificado tras la escritura. El modelo se distribuye como un adaptador LoRA (etiqueta `lora`) sobre el checkpoint base Kev-Improved-0.8B, y las etiquetas incluyen `decision-model` y `failed-gate`, lo que sugiere un modelo orientado a tareas de decisión y un fallo en alguna puerta de validación del proceso de entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card remite a `training/` en el repositorio de GitHub para explicar cómo se entrenó el modelo y cómo hacer fine-tuning, y a `calibration/README.md` para la calibración aplicable a este repo. El repositorio de herramientas de calibración es `lvw-calibrate`.

## Capacidades

- Modelo de decisión: las etiquetas `decision-model` y `lora` indican que el modelo está orientado a tomar decisiones sobre entradas, no a generación de texto libre, aunque la naturaleza exacta de la tarea no está documentada.
- Carga programática: los pesos se cargan mediante `load_weights` (arrays MLX) o `torch_state` (state dict de PyTorch) desde `tensor_export.py`, lo que permite integrarlos en el código del proyecto original.
- Verificación de integridad: cada tensor incluye su SHA-256 en `parameters.json`, lo que permite comprobar la integridad de los pesos tras la descarga.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Integración en el pipeline del proyecto original: cargar los pesos con `tensor_export.py` y `torch_state` para reproducir el comportamiento del checkpoint base Kev-Improved-0.8B en PyTorch, útil para quien ya trabaja con el código de Gitguy268/kev-improved.
- Verificación de integridad de pesos en producción: usar los hashes SHA-256 de `parameters.json` para auditar que los tensores desplegados coinciden con el checkpoint original en el commit `09c5cc0`, un requisito habitual en entornos regulados.
- Evaluación comparativa de formatos: al existir versiones Original, GGUF y MLX del mismo modelo, sirve para comparar el comportamiento de los mismos pesos en distintos runtimes (MLX frente a GGUF) sin cambios numéricos.
- Investigación sobre modelos de decisión personalizados: el repo documenta un caso de arquitectura no estándar con adaptador LoRA y un fallo de validación (`failed-gate`), útil como referencia metodológica.
- Desarrollo de herramientas de exportación: el par `tensor_export.py` / `verify_container.py` / `verify_pair.py` sirve como base para construir utilidades de conversión y verificación de contenedores de pesos.
- Reproducción de calibración: aplicar la calibración descrita en `calibration/README.md` con `lvw-calibrate` para ajustar el modelo a un dominio concreto antes de desplegarlo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks propios; indica que, al ser los pesos idénticos valor a valor al checkpoint original en el commit `09c5cc0`, los resultados de la tarjeta de Kev-Improved-0.8B se aplican sin cambios a esta copia MLX. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para un modelo de aproximadamente 0,8B en fp16 se puede estimar en torno a 1,6 GB solo de pesos, más overhead de activaciones y del runtime MLX, pero esta cifra es una estimación general y no un dato del autor.
- GPU recomendadas: MLX está diseñado para Apple Silicon (M1, M2, M3, M4 y superiores); no se documentan requisitos para GPU NVIDIA o AMD.
- GPU de consumo: por tamaño, un modelo de 0,8B cabría en cualquier GPU de consumo moderna, pero la arquitectura personalizada impide ejecutarlo con llama.cpp, Ollama o mlx-lm, por lo que la compatibilidad práctica depende de portar el código del proyecto.
- Opciones de despliegue: carga mediante `tensor_export.py` y el código del proyecto en GitHub; existe una versión GGUF en un repo separado; vLLM, llama.cpp, Ollama, TGI y mlx-lm no pueden ejecutar estos pesos directamente según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (modelo de decisión personalizado de 0,8B con LoRA), y las alternativas estándar de 0,8B (por ejemplo, modelos generativos pequeños) no son directamente comparables por arquitectura y tarea.

## Limitaciones y advertencias

- Arquitectura personalizada: llama.cpp, Ollama y mlx-lm no pueden ejecutar estos pesos directamente; es necesario usar el código del proyecto y `tensor_export.py`.
- El repositorio contiene solo los tensores del adaptador, no un modelo listo para inferencia con herramientas estándar.
- La etiqueta `failed-gate` sugiere que el entrenamiento no superó alguna validación; conviene revisar `training/` y `calibration/` antes de usarlo en producción.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador sobre un modelo base conviene verificar también la licencia del checkpoint base.
- Tracción muy baja (31 descargas, 0 likes): no hay evidencia de uso en producción ni comunidad que valide el modelo.
- El tamaño del repo figura como 0,0 GB, lo que puede indicar que los pesos no están completamente subidos o que el tamaño se redondea; verificar antes de confiar en la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-GGUF
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/kev-improved
- Scripts de verificacion: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
