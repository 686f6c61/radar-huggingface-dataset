# davidheineman/nanogpt-ladder-v3-web-heavy-64m-10tpp-seed-1337

## Resumen

NanoGPT 64M — Web heavy — 10 tokens per parameter es un modelo de lenguaje de pequeno tamano (64 millones de parametros) entrenado con el framework NanoGPT sobre una mezcla de datos orientada a la web ("web-heavy") durante 10 tokens por parametro. Lo publica el usuario davidheineman en Hugging Face bajo el paraguas de la etiqueta science-of-rl-data, una linea de trabajo centrada en estudiar el efecto de los datos de entrenamiento y del aprendizaje por refuerzo en modelos pequenos y reproducibles.

Su relevancia no reside en capacidades de produccion, sino en su valor como artefacto de investigacion: es un checkpoint concreto (semilla 1337, 10 tokens por parametro, mezcla web-heavy) dentro de una familia de experimentos controlados, lo que permite comparar variantes de mezcla de datos y presupuesto de entrenamiento manteniendo constante la arquitectura. El repo pesa 0,3 GB e incluye los pesos finales en formato nativo de PyTorch junto con el codigo de arquitectura.

No es un modelo instructivo ni conversacional: no hay indicios de ajuste fino supervisado, RLHF ni alineacion. Es un modelo base de escala juguete, pensado para analisis empirico y no para despliegue en aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementacion NanoGPT) |
| Parametros totales | 64M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible (entrenado presumiblemente sobre datos web) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT implementado en NanoGPT, el repositorio de referencia de Andrej Karpathy para entrenamiento reproducible de modelos de lenguaje a pequena escala. Con 64M de parametros, se situa en el rango de los modelos de juguete empleados en investigacion de scaling laws y de mezclas de datos.

El entrenamiento se realizo sobre una mezcla "web-heavy" durante 10 tokens por parametro, es decir, aproximadamente 640 millones de tokens procesados. El nombre incluye la semilla 1337, lo que sugiere que forma parte de una retícula experimental ("ladder") de variantes con distintas mezclas de datos, presupuestos de tokens y semillas, orientada a la ciencia de los datos de RL. No se dispone de informacion sobre composicion exacta del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (64M).
- Modelado de lenguaje de dominio general sobre texto web; no hay evidencia de capacidades de razonamiento, matematicas o codigo destacables.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; probablemente limitadas a los idiomas presentes en la mezcla web empleada.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de vision ni audio.

## Casos de uso

- Investigacion sobre mezclas de datos: sirve como punto de comparacion frente a otras variantes de la retícula "ladder" (por ejemplo, mezclas mas orientadas a codigo o a libros) para medir el efecto de la composicion del corpus en la perdida de validacion.
- Estudios de scaling y presupuesto de tokens: al estar entrenado a 10 tokens por parametro, permite contrastar con checkpoints a 1, 5 o 20 tokens por parametro y estimar curvas de rendimiento en regimen de subentrenamiento.
- Reproducibilidad de experimentos: la semilla 1337 y el codigo en `model.py` permiten replicar el entrenamiento en una sola GPU consumer y verificar resultados.
- Educacion y docencia: util como ejemplo minimo y ejecutable de un transformer GPT completo, con pesos reales, para cursos de aprendizaje profundo.
- Pruebas de infraestructura de entrenamiento: su tamano (0,3 GB) lo hace adecuado para validar pipelines de datos, checkpoints y logging antes de escalar a modelos mayores.
- Generacion de texto de bajo coste en entornos con recursos minimos: puede ejecutarse en CPU para tareas de completado de texto sin requisitos de calidad, por ejemplo en pruebas de integracion de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (64M parametros x 4 bytes ≈ 256 MB de pesos, mas activaciones y overhead).
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con memoria compartida; tambien funciona en CPU.
- GPU recomendadas: cualquiera con al menos 1-2 GB de memoria libre; no requiere A100 ni H100.
- Opciones de despliegue: PyTorch nativo con `model.py` y `model.pt`; la conversion a GGUF para llama.cpp u Ollama requeriria trabajo adicional no documentado. vLLM y TGI no estan soportados de forma nativa para esta arquitectura de juguete.
- Latencia y throughput: no disponibles; en una GPU moderna se espera un throughput muy alto por el reducido numero de parametros, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NanoGPT 64M web-heavy (este modelo) | 64M | no disponible | no disponible | PyTorch (`model.pt`) | Checkpoint de investigacion, semilla 1337 |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | PyTorch, safetensors, GGUF | Modelo base ampliamente usado como referencia |
| Pythia-70M (EleutherAI) | 70M | 2048 | Apache 2.0 | safetensors | Suite de investigacion con checkpoints intermedios |
| SmolLM-135M (Hugging Face) | 135M | 2048 | Apache 2.0 | safetensors, GGUF | Modelo pequeno moderno con datos curados |

La comparacion con alternativas consolidadas es desfavorable en documentacion, licencia y ecosistema; su interes es exclusivamente experimental.

## Limitaciones y advertencias

- Modelo base sin alineacion: puede generar contenido sesgado, toxico o factualmente incorrecto sin filtros.
- Riesgo elevado de alucinacion por su reducida capacidad (64M) y su regimen de entrenamiento limitado.
- Longitud de contexto e idiomas no documentados; no debe asumirse soporte multilingue ni ventanas largas.
- Licencia no disponible: no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin datos de benchmarks ni evaluacion de calidad; no apto para aplicaciones en produccion.
- Formato de pesos nativo de NanoGPT: requiere el codigo de `model.py` para cargar el modelo, lo que anade friccion frente a formatos estandar.
- El nombre incluye "reinforcement-learning" en las etiquetas, pero la model card no documenta ningun proceso de RL aplicado a este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-64m-10tpp-seed-1337
- Repositorio NanoGPT (referencia de arquitectura): https://github.com/karpathy/nanoGPT
