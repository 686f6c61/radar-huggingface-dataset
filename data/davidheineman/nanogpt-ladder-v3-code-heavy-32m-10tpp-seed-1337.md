# davidheineman/nanogpt-ladder-v3-code-heavy-32m-10tpp-seed-1337

## Resumen

NanoGPT 32M — Code heavy — 10 tokens per parameter es un modelo de lenguaje de escala reducida (32 millones de parámetros) entrenado por el autor independiente davidheineman dentro de una línea de trabajo denominada "science-of-rl-data". El modelo forma parte de una familia de experimentos etiquetada como "ladder" (escalera), en la que se entrenan variantes de distinto tamaño y composición de datos para estudiar cómo afecta la mezcla del corpus al rendimiento final. La variante concreta que nos ocupa usa una mezcla de datos con sesgo hacia código ("code-heavy") y un presupuesto de entrenamiento de 10 tokens por parámetro.

Se trata de una implementación basada en NanoGPT, el repositorio de referencia de Andrej Karpathy para entrenar GPT-2 a pequeña escala con PyTorch puro. No es, por tanto, un modelo destinado a producción ni a evaluación de capacidades generales, sino una pieza de un experimento controlado sobre datos de entrenamiento y aprendizaje por refuerzo. La semilla del entrenamiento es la 1337, lo que confirma el carácter reproducible y experimental del artefacto.

Su relevancia es metodológica más que práctica: sirve como punto de comparación dentro de la "ladder" para aislar el efecto de la composición del dataset (proporción de código frente a texto natural) manteniendo constante el tamaño del modelo y el presupuesto de cómputo. El repositorio es pequeño (0,1 GB) y las descargas son muy bajas (32), lo que refleja su uso como material de investigación abierto y no como modelo de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementación NanoGPT) |
| Parámetros totales | 32 M (aproximado, según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo, checkpoint NanoGPT); código de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT, tal como la define la implementación NanoGPT: atención multi-cabeza causal, capas de normalización y feed-forward estándar, sin innovaciones arquitectónicas adicionales documentadas en la model card. El repositorio incluye el fichero `model.py` con la definición exacta de la red, lo que permite reproducir la arquitectura sin depender de librerías externas de alto nivel.

El entrenamiento se realizó sobre una mezcla de datos con sesgo hacia código ("code-heavy") durante 10 tokens por parámetro, es decir, aproximadamente 320 millones de tokens para un modelo de 32 M de parámetros. La model card no detalla la composición exacta del corpus, el número de pasos, la tasa de aprendizaje ni si hubo fases de ajuste fino con RLHF o DPO. La etiqueta "science-of-rl-data" y la pipeline declarada como "reinforcement-learning" sugieren que el modelo forma parte de un estudio más amplio sobre datos para aprendizaje por refuerzo, pero no se especifica en la información disponible qué papel juega exactamente este checkpoint dentro de ese estudio. La semilla 1337 indica que el entrenamiento es reproducible.

## Capacidades

- Generación de texto autoregresiva a pequeña escala, limitada por sus 32 M de parámetros.
- Generación de código, favorecida por la mezcla de datos "code-heavy" empleada en el preentrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica; los idiomas soportados figuran como no disponibles.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.

## Casos de uso

- Estudio controlado de mezclas de datos: el modelo sirve como punto de la "ladder" para medir el efecto de una proporción alta de código en el corpus sobre la pérdida de validación, manteniendo fijos tamaño y presupuesto de tokens.
- Reproducción de experimentos de scaling laws: con 32 M de parámetros y 10 tokens por parámetro, encaja en la franja pequeña de curvas de escalado y permite validar recetas de entrenamiento antes de escalar.
- Docencia y formación en entrenamiento de LLM: el repositorio incluye `model.py` y pesos en formato nativo, lo que facilita recorrer el pipeline completo de NanoGPT en un entorno de laboratorio.
- Generación de código en entornos de bajo recurso: para tareas de autocompletado muy acotadas o generación de snippets simples donde el coste computacional es crítico y la calidad exigida es baja.
- Baseline para investigación en RL sobre datos: al estar etiquetado dentro de "science-of-rl-data", puede emplearse como referencia previa al ajuste por refuerzo en estudios de selección o curación de datos.
- Experimentos de ablación de semilla: al estar entrenado con la semilla 1337, permite comparar contra otras semillas de la misma familia para estimar la varianza del entrenamiento.
- Prototipado rápido de pipelines de inferencia: su tamaño reducido permite probar integraciones con frameworks de inferencia en local sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (32 M de parámetros a fp32 ocupan aproximadamente 128 MB de pesos); en fp16 o bf16, alrededor de 64 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4090 o incluso una GPU integrada con soporte CUDA puede ejecutar el modelo con holgura.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU para inferencia interactiva.
- Opciones de despliegue: al estar en formato PyTorch nativo (`model.pt`) con código en `model.py`, requiere cargar el checkpoint con la definición de arquitectura incluida; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, y sería necesario convertir los pesos a GGUF u otro formato para usarlos con esas herramientas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 32M code-heavy 10tpp (este modelo) | 32 M | no disponible | no disponible | Hugging Face, 32 descargas |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| NanoGPT reproducciones de la comunidad | variable (10 M–124 M) | variable | variable | Hugging Face, múltiples repositorios |
| Pythia 70M (EleutherAI) | 70 M | 2048 tokens | Apache 2.0 | Hugging Face, con checkpoints intermedios |

La comparación con GPT-2 small y Pythia 70M es aproximada: este modelo es entre dos y cuatro veces más pequeño y no publica resultados de evaluación, por lo que no es posible comparar rendimiento de forma cuantitativa. Su interés radica en la reproducibilidad del experimento y en la mezcla de datos, no en la competitividad frente a esos modelos.

## Limitaciones y advertencias

- Tamaño muy reducido (32 M de parámetros): la calidad de generación será baja en comparación con modelos actuales, con alta probabilidad de incoherencias y repeticiones.
- Riesgo elevado de alucinación y de generar código sintácticamente plausible pero incorrecto.
- No se documentan sesgos conocidos, pero al ser un modelo pequeño entrenado sobre un corpus no especificado, puede reproducir sesgos presentes en esos datos.
- La licencia figura como no disponible: no se puede asumir uso comercial sin consultar al autor.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento fuera del inglés o con entradas largas.
- Formato de pesos nativo de NanoGPT: requiere el `model.py` del repositorio para cargarse; no es directamente compatible con frameworks de inferencia estándar.
- No apto para producción: sin benchmarks, sin evaluación de seguridad y con un volumen de descargas muy bajo, no hay evidencia de robustez.
- El nombre del repositorio incluye la semilla 1337; comparaciones con otras semillas de la familia son necesarias para separar señal de ruido experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-32m-10tpp-seed-1337
- Repositorio NanoGPT de referencia: https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
