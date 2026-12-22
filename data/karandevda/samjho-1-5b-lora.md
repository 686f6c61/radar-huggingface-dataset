# KaranDevda/samjho-1.5b-lora

## Resumen

`samjho-1.5b-lora` es un adaptador LoRA (rank 8, aplicado sobre 16 capas) entrenado por KaranDevda sobre el modelo base cuantizado a 4 bits `mlx-community/Qwen2.5-1.5B-Instruct-4bit`. Se distribuye como un repositorio de adaptador PEFT/MLX, no como un modelo completo, y esta pensado para cargarse junto al checkpoint base mediante la libreria `mlx_lm` en hardware Apple Silicon.

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros con una ventana de contexto de 32.768 tokens, cuantizado a 4 bits para reducir el uso de memoria. El adaptador se selecciono como el checkpoint con menor perdida de validacion durante el entrenamiento, segun indica el autor.

Su relevancia actual es limitada: el repositorio no presenta datos de evaluacion, no especifica el dataset de entrenamiento ni la tarea objetivo, y se publica bajo licencia Apache 2.0. Resulta util como ejemplo de flujo de ajuste fino con LoRA sobre MLX, pero no hay evidencia publicada que justifique su uso en produccion frente al modelo base sin adaptar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre modelo base |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5); el adaptador no la modifica |
| Tipos de cuantizacion | Modelo base en 4 bits (formato MLX) |
| Idiomas soportados | No disponibles en la ficha; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX/PEFT (libreria `mlx`); el modelo base en formato MLX cuantizado a 4 bits |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion completa, normalizacion RMSNorm y capas de alimentacion hacia delante con activacion SwiGLU. El adaptador LoRA tiene rank 8 y se inserta en 16 capas del modelo, lo que reduce el numero de parametros entrenables frente al ajuste completo. El modelo base se carga cuantizado a 4 bits en formato MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la tarea especifica (por ejemplo, instrucciones, traduccion o dominio concreto) ni sobre el uso de RLHF o DPO. El autor indica unicamente que se selecciono el checkpoint con menor perdida de validacion. El codigo de entrenamiento esta en el repositorio GitHub `KaranDevda/LLM`, pero no se detallan hiperparametros ni resultados en la model card.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y resolucion de problemas de complejidad baja o media, limitado por el tamano de 1.500 millones de parametros.
- Generacion de codigo en lenguajes comunes, con calidad propia de un modelo de 1.5B.
- Capacidad multilingue heredada del modelo base (Qwen2.5 soporta varios idiomas), aunque el adaptador puede alterar el comportamiento en los idiomas no representados en su dataset de entrenamiento.
- Soporte de tool calling y function calling del modelo base, sujeto a la compatibilidad del adaptador.
- No se indica soporte de vision, audio ni modo de razonamiento extendido (etiquetas think).
- El adaptador no anade capacidades nuevas documentadas; su efecto concreto sobre el modelo base no esta descrito.

## Casos de uso

- Prototipado local en Apple Silicon: cargar el adaptador con `mlx_lm.load` junto al modelo base cuantizado a 4 bits permite probar ajustes finos en un Mac sin GPU dedicada, aprovechando la memoria unificada.
- Evaluacion de flujos LoRA en MLX: sirve como referencia reproducible para comparar el proceso de entrenamiento y carga de adaptadores PEFT sobre modelos cuantizados.
- Asistentes de texto ligeros en local: el modelo base de 1.5B en 4 bits ocupa aproximadamente 1 GB, por lo que puede ejecutarse en portatiles con memoria unificada para tareas de resumen o generacion de texto breve.
- Generacion de codigo asistida en entornos sin conexion: el modelo base puede completar funciones o explicar fragmentos de codigo, siempre que el adaptador no degrade esa capacidad (no verificado).
- Clasificacion o extraccion de informacion en documentos cortos: con 32.768 tokens de contexto del modelo base, puede procesar contratos o articulos breves para extraer campos estructurados.
- Base para experimentos de ajuste adicional: al ser un adaptador LoRA de rank 8, es facil de fusionar o combinar con otros adaptadores en investigacion sobre composicion de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base sin adaptar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el modelo base cuantizado a 4 bits, mas la sobrecarga del adaptador LoRA (muy pequena, rank 8 en 16 capas) y la memoria del runtime MLX.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3 y M4), que es el objetivo de la libreria MLX; no esta pensado para GPUs NVIDIA con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; en GPUs NVIDIA requeriria conversion previa del formato MLX a otro formato, no documentada.
- Opciones de despliegue: `mlx_lm` (carga con `adapter_path`), y la version fusionada `KaranDevda/samjho-1.5b` para despliegue sin adaptador separado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| samjho-1.5b-lora (este) | 1.5B (base) + LoRA rank 8 | 32.768 (base) | Apache 2.0 | MLX/PEFT | Adaptador sin evaluacion publicada |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 | Apache 2.0 | Safetensors, GGUF, MLX | Modelo de referencia con benchmarks publicados |
| Llama 3.2 1B Instruct | 1.2B | 131.072 | Llama 3.2 Community License | Safetensors, GGUF | Alternativa de tamano similar con contexto mayor |
| Gemma 2 2B Instruct | 2.6B | 8.192 | Gemma Terms of Use | Safetensors, GGUF | Alternativa de Google con contexto menor |

El adaptador no aporta datos de rendimiento que permitan compararlo con estas alternativas; la comparacion relevante es con su propio modelo base, que cuenta con evaluaciones publicadas por el equipo de Qwen.

## Limitaciones y advertencias

- No hay informacion sobre el dataset de entrenamiento, por lo que se desconocen los sesgos introducidos por el adaptador.
- Riesgo de alucinacion propio de un modelo de 1.500 millones de parametros, potencialmente agravado si el ajuste se realizo sobre datos limitados o de dominio estrecho.
- El adaptador esta entrenado sobre una version cuantizada a 4 bits del modelo base; cargarlo sobre la version sin cuantizar puede producir resultados distintos a los esperados.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni condiciones de atribucion en la model card.
- El repositorio tiene 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar correctamente subidos o son de muy pocos bytes; conviene verificar la integridad antes de usarlo.
- No se documenta compatibilidad con frameworks distintos de MLX, lo que limita su despliegue a entornos Apple.
- No hay informacion sobre idiomas soportados tras el ajuste; el adaptador podria degradar el multilingueismo del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/KaranDevda/samjho-1.5b-lora
- Version fusionada: https://huggingface.co/KaranDevda/samjho-1.5b
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
- Codigo de entrenamiento: https://github.com/KaranDevda/LLM
