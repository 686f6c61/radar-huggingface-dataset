# AnkitAI/Parable-Qwen3-4B-Claude-Fable-5-MLX-4bit

## Resumen

Parable-Qwen3-4B-Claude-Fable-5-MLX-4bit es una cuantizacion en 4 bits para MLX de un ajuste fino de Qwen3-4B, publicada por el usuario independiente AnkitAI. El modelo base es un fine-tune entrenado sobre trazas reales de sesiones agénticas de varios pasos (planificacion, uso de herramientas y razonamiento con etiquetas think) extraidas de trabajo de agentes de Claude Fable 5 y GPT-5.5, en lugar de pares sinteticos de pregunta-respuesta. Esta version concreta reempaqueta esos pesos en formato MLX para ejecucion nativa en Apple Silicon, con un tamano de repositorio de 2,3 GB y una precision declarada de 4,501 bits por peso.

El modelo resuelve el problema de disponer de un asistente de codigo y agentico de 4.000 millones de parametros que quepa comodamente en cualquier Mac de la serie M, sin depender de llama.cpp ni de capas de compatibilidad. La relevancia es practica: permite experimentar con un modelo afinado para tareas de agente (tool calling, planificacion multi-paso, generacion de codigo) en hardware de consumo, con licencia Apache-2.0 heredada del modelo base.

La ficha se centra en la build MLX 4-bit; los datos de entrenamiento, la receta de ajuste y las metricas publicadas corresponden al modelo de precision completa del que deriva, y la propia model card advierte que la cuantizacion introduce una perdida de precision que sus tablas no miden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B; no confirmada por el autor) |
| Tipos de cuantizacion | 4 bits MLX (4,501 bits por peso); existe variante MLX 8-bit y GGUF del mismo fine-tune |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only denso de 4.000 millones de parametros. Sobre esa base, el autor aplico un ajuste fino con LoRA sobre trazas de agente reales, empleando una mezcla de replay para limitar el olvido catastrofico y perdida calculada solo sobre las completaciones (completion-only loss), de modo que el modelo aprende de las respuestas y no de los prompts. La receta v3.1 combina dos semillas cuyos pesos se promedian (soup) y se fusionan en el modelo base con un factor de escala de 0,6 para acotar la deriva respecto a los pesos originales.

Los datasets declarados son Glint-Research/Fable-5-traces y Roman1111111/gpt5.5-terminal, orientados a sesiones de terminal, uso de herramientas y razonamiento multi-paso. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del corpus. Esta build concreta no introduce entrenamiento adicional: es una cuantizacion post-entrenamiento a 4 bits en MLX, con 4,501 bits por peso y 2,3 GB de repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia (apply_chat_template).
- Generacion y edicion de codigo, con enfasis en tareas de terminal y scripting.
- Razonamiento multi-paso con etiquetas think, segun la model card del modelo base.
- Uso de herramientas y flujos agenticos: planificacion, ejecucion de pasos y encadenamiento de acciones.
- Ajuste especifico para escenarios de terminal (dataset gpt5.5-terminal), lo que sugiere familiaridad con comandos y salidas de shell.
- Inferencia nativa en Apple Silicon mediante MLX, sin dependencia de llama.cpp.
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.

## Casos de uso

- Asistente de codigo local en Mac: el modelo se carga con mlx_lm en una unica llamada y genera funciones completas, como el ejemplo de reintentos HTTP con backoff exponencial que incluye la propia model card. Es adecuado porque el tamano de 2,3 GB permite mantenerlo residente en memoria mientras se trabaja.
- Automatizacion de tareas de terminal: al estar afinado sobre trazas de sesiones de terminal, puede proponer secuencias de comandos y planes de ejecucion para tareas de administracion o desarrollo, con el desarrollador validando cada paso.
- Prototipado de agentes multi-paso: sirve como modelo de pruebas para disenar bucles de planificacion y uso de herramientas antes de pasar a modelos mayores, gracias a su bajo coste de ejecucion en hardware de consumo.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en scripts locales de pre-commit o generacion de tests, invocando mlx_lm desde Python sin servicio externo ni coste por token.
- Educacion y experimentacion con cuantizacion: la existencia de variantes 4-bit, 8-bit, GGUF y safetensors del mismo fine-tune permite comparar el impacto de la precision en la calidad de salida sobre una misma tarea.
- Asistencia offline en entornos sin conectividad: al ejecutarse de forma local, es utilizable en portatiles sin acceso a APIs externas, con la contrapartida de un rendimiento inferior al de modelos de mayor tamano.
- Evaluacion de fine-tunes sobre Qwen3: investigadores que estudien el efecto de entrenar con trazas agénticas reales pueden usar esta build como referencia ligera y reproducible.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al modelo de precision completa (base frente a v3.1), medidos en una sola sesion y un solo harness. La model card advierte explicitamente que la cuantizacion a 4 bits no esta medida en esa tabla y que los valores deben tratarse como techo de esta build, no como su rendimiento real.

| Benchmark | Base (4B precision completa) | v3.1 (4B precision completa) |
|---|---|---|
| HumanEval+ | 0,616 | 0,683 |
| MBPP+ | 0,603 | 0,638 |

No se han publicado resultados de benchmarks para esta build MLX 4-bit en la informacion disponible. Tampoco hay datos de MMLU, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 2,3 GB de pesos mas overhead de runtime; en la practica, entre 3 y 4 GB de memoria unificada para inferencia comoda.
- Hardware objetivo: cualquier Mac con chip de la serie M (M1 en adelante). La model card indica que cabe comodamente en cualquier Mac M-series.
- GPU CUDA: no aplicable; MLX esta disenado para Apple Silicon. Para NVIDIA existen las variantes GGUF y safetensors del mismo fine-tune.
- Despliegue: mlx-lm (CLI mlx_lm.generate y API Python load/generate). Para otras plataformas, usar la build GGUF con llama.cpp, LM Studio u Ollama, o la build safetensors con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Parable-Qwen3-4B-Claude-Fable-5-MLX-4bit | 4,02 B | no disponible | MLX safetensors 4-bit | Apache-2.0 | Fine-tune agéntico sobre Qwen3-4B, solo Apple Silicon |
| Parable-Qwen3-4B-Claude-Fable-5-MLX-8bit | 4,02 B | no disponible | MLX safetensors 8-bit | Apache-2.0 | Mismo fine-tune, mayor fidelidad y mayor huella de memoria |
| Parable-Qwen3-4B-Claude-Fable-5-GGUF | 4,02 B | no disponible | GGUF | Apache-2.0 | Mismo fine-tune para llama.cpp, LM Studio y Ollama |
| Qwen3-4B (base) | 4,02 B | no disponible | safetensors, GGUF, MLX | Apache-2.0 | Modelo original sin ajuste agéntico; referencia de partida |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles declarado; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La cuantizacion a 4 bits degrada la precision respecto al modelo de precision completa; las metricas publicadas (HumanEval+ 0,683, MBPP+ 0,638) no reflejan esta build.
- Riesgo de alucinacion inherente a un modelo de 4.000 millones de parametros, especialmente en razonamiento largo y en tareas de terminal donde un comando incorrecto puede tener consecuencias.
- El ajuste se realizo sobre trazas de agentes de terceros (Claude Fable 5, GPT-5.5); pueden aparecer sesgos y estilos heredados de esos datos, no documentados por el autor.
- La longitud de contexto no esta confirmada en la model card; conviene verificarla en el tokenizador antes de usarla en produccion.
- Dependencia de Apple Silicon: no ejecutable con CUDA sin recurrir a las variantes GGUF o safetensors.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; el modelo es un proyecto independiente con 81 descargas y 1 like en el momento de la consulta.
- No hay informacion sobre evaluaciones de seguridad, filtrado de contenido ni alineacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnkitAI/Parable-Qwen3-4B-Claude-Fable-5-MLX-4bit
- Modelo base (precision completa): https://huggingface.co/AnkitAI/Parable-Qwen3-4B-Claude-Fable-5
- Variante GGUF: https://huggingface.co/AnkitAI/Parable-Qwen3-4B-Claude-Fable-5-GGUF
- Variante MLX 8-bit: https://huggingface.co/AnkitAI/Parable-Qwen3-4B-Claude-Fable-5-MLX-8bit
- Dataset Glint-Research/Fable-5-traces: https://huggingface.co/datasets/Glint-Research/Fable-5-traces
- Dataset Roman1111111/gpt5.5-terminal: https://huggingface.co/datasets/Roman1111111/gpt5.5-terminal
- Repositorio de assets del proyecto: https://github.com/ankit-aglawe/parable-assets
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
