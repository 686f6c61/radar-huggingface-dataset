# AryanK123/Llama-3.2-1B-GRPO-DeepMath-01-berta

## Resumen

Llama-3.2-1B-GRPO-DeepMath-01-berta es un ajuste fino del modelo AryanK123/Llama-3.2-1B-Instruct_SFT_Math-220kv00.04, que a su vez deriva del Llama 3.2 1B Instruct de Meta. Lo desarrolla el usuario AryanK123 y se ha entrenado con TRL aplicando GRPO (Group Relative Policy Optimization), la tecnica de aprendizaje por refuerzo introducida en DeepSeekMath para mejorar el razonamiento matematico en modelos de lenguaje abiertos. El modelo resuelve el problema de dotar de capacidades de razonamiento matematico a un modelo pequeno de 1B parametros mediante RL sobre una base ya sometida a SFT en matematicas.

El interes tecnico reside en que aplica GRPO, un algoritmo de RL sin critic (value model), sobre un modelo de solo 1B parametros, lo que lo convierte en un caso de estudio de como el RL puede mejorar el razonamiento en modelos de escala reducida. El repositorio ocupa 0,4 GB, lo que es coherente con pesos en safetensors en precision bf16/fp16 para 1B parametros. La model card es muy escasa: no documenta datos de entrenamiento, hiperparametros, benchmarks ni limitaciones.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset de RL, los idiomas soportados ni la licencia efectiva. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un experimento personal sin validacion externa. Debe tratarse como un artefacto de investigacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 1B Instruct) |
| Parametros totales | 1B (aproximado, segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128k tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo "licence: license" sin contenido) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.14.1, Transformers 5.18.0, PyTorch 2.13.0, Datasets 5.0.1, Tokenizers 0.23.2 |
| Metodo de entrenamiento | GRPO (Group Relative Policy Optimization) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 1B Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). El modelo parte de un checkpoint intermedio (AryanK123/Llama-3.2-1B-Instruct_SFT_Math-220kv00.04) que ya fue sometido a un ajuste supervisado (SFT) orientado a matematicas, segun sugiere el nombre. Sobre esa base se aplica GRPO mediante TRL.

GRPO es un algoritmo de aprendizaje por refuerzo que elimina el modelo critico de PPO y estima la ventaja relativa de cada respuesta comparandola con un grupo de respuestas muestreadas para la misma pregunta. Esto reduce el coste de memoria frente a PPO y es especialmente util en tareas con recompensa verificable, como las matematicas. La model card no especifica la funcion de recompensa, el tamano del grupo, la tasa de aprendizaje, el numero de pasos ni el dataset de prompts utilizado. No se documenta si hubo filtrado de datos, verificacion formal de respuestas o curriculum de dificultad.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base Llama 3.2 1B Instruct.
- Razonamiento matematico reforzado mediante GRPO, orientado a problemas con respuesta verificable.
- Generacion de cadenas de razonamiento paso a paso (el entrenamiento con GRPO suele fomentar cadenas de pensamiento largas, aunque no se documenta explicitamente).
- Soporte de chat multi-turno mediante la plantilla de mensajes del modelo base (el ejemplo de la model card usa el formato de roles user/assistant).
- Capacidades multilingues: no disponibles de forma especifica; hereda las del modelo base, pero no se documentan.
- Tool calling / function calling: no documentado para este ajuste.
- Capacidades de agente y multi-step reasoning: no documentadas.
- Vision y audio: no soportados (modelo solo texto).
- Modo thinking explicito: no documentado; no se confirma el uso de etiquetas think.

## Casos de uso

- Experimentacion academica con GRPO: sirve como referencia reproducible de como aplicar RL sin critico a un modelo de 1B parametros, util para estudiar la estabilidad del entrenamiento y el efecto del RL en modelos pequenos.
- Generacion de soluciones paso a paso para problemas de matematicas de nivel escolar y preuniversitario: el modelo puede producir razonamientos encadenados y una respuesta final, adecuado para prototipos de tutoria automatica.
- Evaluacion comparativa de tecnicas de RL: al ser un ajuste aislado sobre una base SFT conocida, permite aislar el efecto de GRPO frente al SFT en tareas de razonamiento.
- Prototipado de pipelines de verificacion de respuestas: combinado con un verificador externo (por ejemplo, un comprobador simbolico), puede usarse para explorar generacion y filtrado de soluciones candidatas.
- Fine-tuning posterior como punto de partida: al ser un modelo pequeno y con licencia no confirmada, puede servir de base para experimentos de destilacion o de RL adicional en entornos de investigacion.
- Despliegue en entornos con recursos muy limitados para pruebas de concepto: con 1B parametros y 0,4 GB de pesos, cabe en GPUs de consumo y permite validar integraciones de transformers antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, GSM8K, MATH, HumanEval ni ninguna otra evaluacion, ni comparaciones con el modelo base o con el checkpoint SFT previo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 2-3 GB para los pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,5-2 GB; en 4 bits, alrededor de 1 GB (no se distribuyen pesos cuantizados oficialmente, habria que generarlos).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. Cabe en GPUs de consumo modernas.
- Despliegue: compatible con transformers (pipeline de text-generation), y previsiblemente con vLLM, TGI y llama.cpp/Ollama si se convierten los pesos a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput: no disponibles. Para un modelo de 1B en una RTX 4090 se puede esperar un throughput alto, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-GRPO-DeepMath-01-berta | 1B | no disponible | SFT matematicas + GRPO | no disponible | Hugging Face, 0 descargas |
| Llama 3.2 1B Instruct (Meta) | 1,24B | 128k | SFT + RLHF | Llama 3.2 Community License | Amplia, ampliamente validado |
| DeepSeekMath 7B | 7B | 4k (tipico) | Pretraining + GRPO | DeepSeek License | Hugging Face, con benchmarks publicados |
| Qwen2.5-Math-1.5B | 1,5B | 32k | Pretraining + SFT/RL en matematicas | Apache 2.0 | Hugging Face, con benchmarks publicados |

La comparativa es orientativa: no hay datos de rendimiento de este checkpoint que permitan una comparacion cuantitativa con las alternativas. DeepSeekMath y Qwen2.5-Math son las referencias naturales por tamano y dominio, pero este modelo no publica metricas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el GRPO haya mejorado el rendimiento frente al checkpoint SFT o al modelo base.
- Model card incompleta: no se documentan datos de entrenamiento, recompensa, hiperparametros ni evaluacion, lo que impide reproducir o auditar el ajuste.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el campo de licencia de la model card esta vacio. Al derivar de Llama 3.2, se heredarian las restricciones de la Llama 3.2 Community License, pero no esta confirmado.
- Riesgo de alucinacion: como todo modelo de 1B, la probabilidad de razonamientos incorrectos y respuestas inventadas es alta, especialmente en problemas matematicos complejos.
- Sesgos: no evaluados; hereda los sesgos del modelo base y del dataset de SFT, no documentados.
- Limitaciones de contexto e idioma: no documentadas; el modelo base soporta 128k tokens, pero no se confirma que este ajuste conserve esa ventana ni el multilingue.
- Sin validacion externa: 0 descargas y 0 likes indican que no ha sido probado por la comunidad.
- Adecuado solo para investigacion y prototipado; no recomendado para produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanK123/Llama-3.2-1B-GRPO-DeepMath-01-berta
- Modelo base (SFT matematicas): https://huggingface.co/AryanK123/Llama-3.2-1B-Instruct_SFT_Math-220kv00.04
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Paper de Llama 3.2 (Meta): no disponible en la informacion proporcionada
