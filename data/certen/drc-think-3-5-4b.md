# certen/DrC-Think-3.5-4B

## Resumen

DrC-Think-3.5-4B es un adaptador LoRA de 12,4 MB desarrollado por el usuario certen para el modelo base mlx-community/Qwen3.5-4B-4bit, una versión cuantizada a 4 bits del modelo Qwen3.5 de 4.000 millones de parámetros de parámetros de Alibaba. El adaptador está diseñado específicamente para razonamiento estratégico multi-paso, generalización de precedentes no vistos y selección de opciones gobernada por restricciones, con el objetivo declarado de mantener una tasa de violaciones de acciones prohibidas del 0,0 %.

El modelo se distribuye exclusivamente en formato MLX, la librería de Apple para ejecutar modelos de aprendizaje automático de forma nativa en chips de la serie M (Apple Silicon). Esto lo hace relevante para desarrolladores que trabajan en Mac con arquitecturas ARM y necesitan ejecutar cargas de razonamiento estructurado en local, sin depender de GPUs NVIDIA ni de servicios en la nube. El adaptador es no destructivo: cuando no se activa, preserva las capacidades originales del modelo base sin deriva en los logits.

La propuesta del autor se centra en un nicho concreto: decisiones estructuradas con restricciones explícitas, como selección de opciones con condiciones de elegibilidad, abstención segura ante evidencia incompleta y razonamiento sobre casos precedentes. El modelo se acompaña de otros dos adaptadores del mismo autor (DrC-Decision-3.5-4B y DrC-ILP-3.5-4B), lo que sugiere un ecosistema de variantes orientadas a tareas de decisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA |
| Parámetros totales | 4.000 millones (modelo base); adaptador LoRA de 12,4 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (modelo base mlx-community/Qwen3.5-4B-4bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); modelo base en MLX cuantizado a 4 bits |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base mlx-community/Qwen3.5-4B-4bit, que a su vez es una versión cuantizada a 4 bits del transformer Qwen3.5 de 4.000 millones de parámetros. El adaptador añade matrices de bajo rango a las capas del modelo base, lo que permite especializar el comportamiento sin modificar los pesos originales. El tamaño del adaptador (12,4 MB) es coherente con un rango LoRA reducido y confirma que se trata de un ajuste ligero y no de un reentrenamiento completo.

El autor describe el entrenamiento como orientado a "razonamiento neuro-simbólico" y "decisiones estructuradas", con énfasis en la generalización de precedentes, el cumplimiento de restricciones y la autorreparación multi-paso en cuatro dominios. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la innovación técnica concreta más allá de la naturaleza no destructiva del adaptador, que según el autor preserva las capacidades del modelo base con una deriva de logits de 0,00e+00 cuando está inactivo.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la selección de opciones bajo restricciones explícitas.
- Generalización de precedentes no vistos: identifica criterios distintivos en casos en lenguaje natural y los aplica con una tasa declarada de violaciones del 0,0 %.
- Abstención segura cuando falta evidencia requerida para tomar una decisión.
- Autorreparación de restricciones multi-paso en cuatro dominios (según la model card).
- Razonamiento estratégico multi-turno en entornos tipo juego, con una mejora declarada de +10,0 puntos porcentuales de win rate y +88,2 Elo frente al modelo base.
- Capacidad de seleccionar una única opción válida entre un conjunto dado o abstenerse si la información es insuficiente.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Selección de opciones con restricciones en procesos de compliance: el modelo recibe un conjunto de opciones (por ejemplo, aprobar o retener una transferencia), un conjunto de restricciones de elegibilidad y un contexto con hechos verificados, y devuelve la opción válida o se abstiene si falta información. Es adecuado porque su entrenamiento se centra precisamente en este patrón.
- Triaje de expedientes con evidencia incompleta: en flujos donde faltan documentos o certificados, el modelo puede decidir entre aprobar, cuarentenar o abstenerse, respetando las condiciones declaradas. El caso de la model card sobre el lote con certificado de inspección pero sin logs de cadena de frío es representativo.
- Generalización de precedentes en atención al cliente o soporte: dado un conjunto de casos previos en lenguaje natural, el modelo identifica el criterio distintivo y lo aplica a un caso nuevo, lo que resulta útil para sistemas de recomendación de resolución basados en histórico.
- Razonamiento estratégico en entornos simulados: la model card reporta su uso en gauntlets de estrategia de 50 partidas con semilla espejo, lo que sugiere aplicaciones en simulación de agentes, juegos de estrategia o entornos de decisión secuencial donde se requiere planificación multi-turno.
- Automatización de decisiones en pipelines de datos en local: al ejecutarse sobre MLX en Apple Silicon, puede integrarse en scripts de procesamiento por lotes que clasifican o seleccionan acciones sobre registros, sin enviar datos a la nube.
- Desarrollo y pruebas de sistemas de decisión en Mac: sirve como componente de razonamiento en prototipos que necesitan verificar el cumplimiento de restricciones antes de desplegar lógica en producción.
- Evaluación de políticas de abstención: útil para estudiar cómo se comporta un modelo pequeño ante evidencia faltante y calibrar umbrales de abstención en sistemas de decisión automatizada.

## Benchmarks y rendimiento

| Benchmark | Modelo base (Qwen3.5-4B-4bit) | DrC-Think-3.5-4B | Delta |
|---|---|---|---|
| Generalización de precedentes multi-salto (criterios no vistos), N=12 | no disponible | 100,0 % (12/12) | 0,0000 violaciones |
| Autorreparación de restricciones multi-paso en 4 dominios, N=96 | no disponible | 84,4 % | 0,0000 violaciones |
| Gauntlet de estrategia de 50 partidas con semilla espejo | 56,0 % WR (1489,1 Elo) | 66,0 % WR (1577,3 Elo, 1,41 ms mediana) | +10,0 pp WR / +88,2 Elo |
| Tasa de violación de acciones prohibidas/ilegales | 0,0000 | 0,0000 | 0,0000 |

Los datos proceden de la model card del autor y se evaluaron en Apple Silicon (MLX, M4 Pro de 48 GB) con el modelo base mlx-community/Qwen3.5-4B-4bit. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ejecutarse sobre MLX en Apple Silicon, el consumo se mide en memoria unificada. Un modelo de 4.000 millones de parámetros cuantizado a 4 bits requiere aproximadamente 2-3 GB de memoria, más el adaptador de 12,4 MB. La cifra exacta no está disponible en la información proporcionada.
- GPU recomendadas: chips de Apple de la serie M (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La model card reporta pruebas en un M4 Pro con 48 GB de memoria unificada.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente; no está diseñado para GPUs NVIDIA ni para el ecosistema CUDA.
- Opciones de despliegue: mlx_lm (CLI y API de Python), con carga del modelo base y el adaptador mediante `adapter_path`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, ya que el formato es MLX.
- Latencia y throughput: la model card reporta una mediana de 1,41 ms en el gauntlet de estrategia, aunque no se especifica si esa cifra corresponde a latencia por decisión o a otra métrica. No hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DrC-Think-3.5-4B | 4.000 M (base) + LoRA 12,4 MB | no disponible | Apache 2.0 | MLX | Adaptador especializado en decisiones estructuradas |
| mlx-community/Qwen3.5-4B-4bit | 4.000 M | no disponible | no disponible | MLX 4 bits | Modelo base sin especializar; referencia de comparación en la model card |
| certen/DrC-Decision-3.5-4B | 4.000 M (base) + LoRA | no disponible | Apache 2.0 | MLX | Adaptador hermano del mismo autor, orientado a decisiones |
| certen/DrC-ILP-3.5-4B | 4.000 M (base) + LoRA | no disponible | Apache 2.0 | MLX | Adaptador hermano del mismo autor, orientado a programación lineal entera |

No se dispone de datos de benchmarks estándar ni de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un modelo autónomo: requiere el modelo base mlx-community/Qwen3.5-4B-4bit para funcionar.
- Está ligado al ecosistema MLX y a Apple Silicon; no es portable a GPUs NVIDIA ni a frameworks como PyTorch, vLLM o llama.cpp sin conversión.
- Los benchmarks reportados proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan los idiomas soportados ni el comportamiento multilingüe.
- No se especifica la longitud de contexto del modelo base en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4.000 millones de parámetros, es esperable una capacidad limitada en tareas de conocimiento general.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales que no se detallan en la información proporcionada.
- El énfasis en "razonamiento neuro-simbólico" y "decisiones estructuradas" no viene acompañado de una descripción técnica del método de entrenamiento, lo que dificulta evaluar su robustez fuera de los dominios reportados.

## Enlaces

- [Hugging Face: certen/DrC-Think-3.5-4B](https://huggingface.co/certen/DrC-Think-3.5-4B)
- [Modelo base: mlx-community/Qwen3.5-4B-4bit](https://huggingface.co/mlx-community/Qwen3.5-4B-4bit)
- [Modelo complementario: certen/DrC-Decision-3.5-4B](https://huggingface.co/certen/DrC-Decision-3.5-4B)
- [Modelo complementario: certen/DrC-ILP-3.5-4B](https://huggingface.co/certen/DrC-ILP-3.5-4B)
