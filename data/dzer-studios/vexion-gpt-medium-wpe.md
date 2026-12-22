# DZER-Studios/Vexion-gpt-medium-wpe

## Resumen

Vexion-gpt-medium-wpe es un modelo de lenguaje denso de 345 millones de parametros desarrollado por DZER-Studios, entrenado desde cero en PyTorch puro sobre el corpus multilingue CulturaX, con foco exclusivo en el idioma ruso. Forma parte de la familia Vexion-WPE, que incluye una variante base de 117M y esta version "medium" de 345M, ambas con una ventana de contexto de 1024 tokens y un vocabulario de 40960 entradas.

El proyecto se presenta como un ejercicio de ingenieria para comprender y optimizar el entrenamiento de transformers sin depender de frameworks de terceros pesados, incorporando Flash Attention para reducir el consumo de VRAM y un DataLoader propio que transmite datos binarios directamente. El modelo se entrena con 39.000 millones de tokens durante 570 horas en una unica GPU de consumo (RTX 3060 Ti de 8 GB o RTX 4060 Ti de 16 GB), lo que lo convierte en un caso interesante de entrenamiento de un LLM a escala media en hardware asequible.

Su relevancia actual es limitada pero informativa: no es un modelo competitivo frente a LLMs modernos, sino una referencia tecnica para quienes quieren entender el ciclo completo de preentrenamiento de un transformer denso, con licencia Apache 2.0 y pesos en safetensors. La advertencia principal es que utiliza una arquitectura completamente personalizada que no es compatible con la API estandar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (GPT clasico, sin MoE ni RoPE) |
| Parametros totales | 345.303.040 (~345M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |
| Tamano del repositorio | 1.4 GB |
| Vocabulario | 40960 tokens |
| Dataset de entrenamiento | uonlp/CulturaX |
| Tokens de preentrenamiento | 39.000 millones |
| Loss de entrenamiento / validacion | 2.58 / 2.53 |
| Pasos totales de entrenamiento | 382.500 |
| Compatibilidad con transformers | No (arquitectura custom, requiere scripts propios) |

## Arquitectura y entrenamiento

Vexion-gpt-medium-wpe emplea una arquitectura transformer densa clasica con atencion causal y funciones de activacion GELU/SiLU, sin mecanismos de mezcla de expertos ni codificaciones posicionales rotatorias (RoPE). La configuracion se gestiona mediante un `config.json` compatible con los campos habituales de Hugging Face (`hidden_size`, `num_hidden_layers`, etc.), aunque la implementacion del modelo es completamente propia y vive en el fichero `model.py` del repositorio, lo que impide cargarlo con `AutoModelForCausalLM`.

El entrenamiento se realizo sobre el dataset CulturaX (uonlp/CulturaX), con 39.000 millones de tokens procesados durante 382.500 pasos y un total de 570 horas de computo. Se utilizo Flash Attention para reducir el consumo de memoria y un DataLoader personalizado que transmite ficheros binarios `.bin` evitando el recolector de basura de Python y la cache del sistema en Windows. El optimizador empleado es Adaw, que mantiene los valores en formato de 32 bits para mejorar la convergencia. La perdida final fue de 2.58 en entrenamiento y 2.53 en validacion. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias; se trata de un modelo base preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ruso, con ventana de contexto de 1024 tokens.
- Modelo base de preentrenamiento: no ha pasado por instruccion ni alineamiento, por lo que no esta optimizado para seguir instrucciones complejas ni para mantener dialogos estructurados.
- Generacion de codigo y matematicas: capacidad limitada y no documentada; al ser un modelo base de 345M entrenado solo en ruso, el rendimiento en estas tareas sera bajo.
- Tool calling y function calling: no soportado de forma nativa.
- Razonamiento multi-paso y agentes: no soportado ni documentado.
- Capacidades multilingues: limitadas al ruso; no se reporta soporte para otros idiomas.
- Capacidades especiales: no se documentan modos de razonamiento extendido, vision, audio ni etiquetas think.

## Casos de uso

- Investigacion academica y educativa sobre arquitecturas transformer: el modelo permite estudiar el ciclo completo de preentrenamiento (tokenizacion, batching, Flash Attention, gestion de checkpoints) con un codigo base propio y ligero, ideal para cursos o proyectos de aprendizaje.
- Experimentos de continuacion de preentrenamiento en ruso: al ser un modelo base con licencia Apache 2.0 y pesos abiertos, se puede reentrenar sobre dominios especificos (legal, medico, tecnico) usando los scripts `train.py` incluidos, partiendo de un checkpoint ya entrenado con 39.000 millones de tokens.
- Generacion de texto en aplicaciones de bajo recursos: con 345M de parametros y cuantizacion potencial a 8 bits, puede desplegarse en GPUs de consumo para tareas de completado de texto o generacion creativa en ruso donde no se requiera alta calidad.
- Prototipado de pipelines de inferencia personalizados: sirve como banco de pruebas para implementar y depurar rutinas de generacion (temperatura, penalizacion por repeticion, muestreo top-k/top-p) sin las abstracciones de `transformers`.
- Estudio comparativo de tecnicas de entrenamiento: la familia Vexion-WPE (117M y 345M) permite comparar el efecto del escalado de parametros y pasos de entrenamiento sobre la loss, con curvas de entrenamiento publicadas.
- Base para fine-tuning ligero en tareas de clasificacion o generacion en ruso: aunque no esta alineado, un ajuste supervisado sobre conjuntos pequenos puede adaptarlo a tareas concretas como resumen o generacion de titulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la loss de entrenamiento (2.58) y validacion (2.53) sobre el propio dataset de preentrenamiento, junto con el numero de pasos y tokens procesados. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1.4 GB para los pesos (345M x 4 bytes) mas overhead de activaciones y cache KV, en torno a 1.8-2.2 GB en total.
- VRAM estimada en FP16/BF16: aproximadamente 0.7 GB de pesos mas overhead, alrededor de 1.0-1.3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; el autor reporta entrenamiento en RTX 3060 Ti (8 GB) y RTX 4060 Ti (16 GB).
- Compatibilidad con GPU de consumo: si, cabe holgadamente en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en GPUs de 4-6 GB.
- Opciones de despliegue: no se soporta vLLM, llama.cpp, Ollama ni TGI de forma nativa, ya que la arquitectura es custom y no es compatible con `transformers`. El despliegue debe hacerse con los scripts `generate.py` / `generate_base.py` del repositorio, ejecutando `python generate_base.py --checkpoint ... --device cuda`.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni tiempos de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad transformers | Benchmarks publicados |
|---|---|---|---|---|---|---|
| Vexion-gpt-medium-wpe | 345M | 1024 | Ruso | Apache 2.0 | No (custom) | No |
| Vexion-gpt-wpe | 117M | 1024 | Ruso | Apache 2.0 | No (custom) | No |
| GPT-2 medium (referencia) | 355M | 1024 | Ingles | MIT | Si | Si (perplejidad) |
| RuGPT-3 Small (referencia) | 125M | 2048 | Ruso | Apache 2.0 | Si | No |

La comparativa con GPT-2 medium y RuGPT-3 Small se ofrece como referencia de categoria por tamano y enfoque linguistico, pero no se dispone de datos de rendimiento de Vexion-gpt-medium-wpe que permitan una comparacion cuantitativa directa. La principal diferencia practica es la incompatibilidad con el ecosistema `transformers`, que limita su integracion frente a alternativas como GPT-2 o RuGPT-3.

## Limitaciones y advertencias

- Arquitectura custom incompatible con `transformers`: no se puede cargar con `AutoModelForCausalLM` ni con herramientas estandar como vLLM, TGI, llama.cpp u Ollama. Requiere usar los scripts del repositorio.
- Modelo base sin alineamiento: no ha pasado por instruccion, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable y puede generar contenido incoherente o repetitivo.
- Ventana de contexto muy corta (1024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Entrenado exclusivamente en ruso: el rendimiento en castellano u otros idiomas sera muy pobre.
- Riesgo de alucinacion elevado: al ser un modelo de 345M entrenado con 39.000 millones de tokens, su capacidad de conocimiento factual es limitada y propenso a inventar datos.
- Sesgos: al entrenarse sobre CulturaX (corpus web rastreado), hereda los sesgos del contenido web en ruso; no se documentan analisis de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ofrece garantias de calidad para produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas, lo que dificulta su evaluacion objetiva.
- Documentacion de despliegue limitada a Windows (instrucciones con CMD y rutas de Windows), aunque el codigo PyTorch deberia ser portable.
- No se documentan cuantizaciones oficiales; cualquier cuantizacion requerira conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium-wpe
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Repositorio de scripts: incluido en el propio repositorio de Hugging Face (`model.py`, `generate.py`, `generation.py`, `train.py`, `generate_base.py`)
