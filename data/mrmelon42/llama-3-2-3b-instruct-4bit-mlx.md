# MrMelon42/llama-3.2-3b-instruct-4bit-mlx

## Resumen
Este repositorio contiene una cuantizacion de 4 bits en formato MLX del modelo Llama 3.2 3B Instruct, publicada por el usuario MrMelon42. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint oficial `mlx-community/Llama-3.2-3B-Instruct` realizada con la libreria MLX de Apple, orientada a la ejecucion eficiente en hardware Apple Silicon (chips M1, M2, M3, M4). El modelo base fue desarrollado por Meta como parte de la familia Llama 3.2, publicada en septiembre de 2024.

Llama 3.2 3B Instruct es un transformer decoder-only denso de aproximadamente 3.210 millones de parametros, disenado para tareas de generacion de texto y conversacion con un contexto nativo de 128.000 tokens. La version cuantizada a 4 bits reduce el peso en memoria a aproximadamente 1,8-2 GB, lo que permite ejecutarlo en portatiles y equipos de sobremesa con Apple Silicon sin GPU dedicada.

La relevancia de esta ficha radica en que ilustra el flujo tipico de despliegue local de un modelo instructivo pequeno: cuantizacion para reducir huella, formato especifico de plataforma (MLX) y licencia heredada de Meta (Llama 3.2 Community License). Es un artefacto de conveniencia, no un modelo nuevo, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.210 millones (modelo base Llama 3.2 3B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (nativo en Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | 4 bits en formato MLX (cuantizacion por grupos, segun la practica habitual de MLX) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (segun la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (formato MLX, empaquetado en safetensors); no se distribuye GGUF en este repo |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Llama 3.2 3B emplea un vocabulario de 128.256 tokens y fue entrenado por Meta sobre un corpus multilingue de varios billones de tokens (Meta no publica el numero exacto para esta variante; la cifra precisa no esta disponible en la informacion proporcionada). El ajuste instructivo incluye supervision (SFT) y optimizacion por preferencias humanas (RLHF con DPO), segun la documentacion publica de Meta para la familia Llama 3.2.

La innovacion de este repositorio concreto no esta en el entrenamiento, sino en la conversion: se aplica cuantizacion de 4 bits con las utilidades de MLX (`mlx_lm.convert`), que agrupa pesos en bloques y almacena escalas y sesgos por grupo. Esto reduce el peso en disco y en memoria a aproximadamente una cuarta parte del modelo en bf16, a costa de una perdida pequena pero no nula de calidad. No hay entrenamiento adicional ni fine-tuning en este artefacto; es una conversion directa del checkpoint instructivo.

## Capacidades
- Generacion de texto y conversacion multi-turno en modo instructivo.
- Razonamiento basico y tareas de sentido comun de dificultad moderada.
- Generacion de codigo en lenguajes populares (Python, JavaScript, etc.) a nivel de asistente junior.
- Matematicas elementales y aritmetica; limitado en problemas complejos.
- Soporte multilingue para los ocho idiomas declarados (en, de, fr, it, pt, hi, es, th), con calidad desigual segun el idioma.
- Capacidad de seguir instrucciones y mantener formato de salida (listas, tablas, JSON simple).
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode); Llama 3.2 3B es solo texto.
- Tool calling y function calling: no documentado de forma explicita en la model card de este repositorio; el modelo base Llama 3.2 3B Instruct admite plantillas de herramientas, pero la fiabilidad en este formato cuantizado no esta verificada.

## Casos de uso
- Asistente local en portatil Apple Silicon: el modelo cabe en memoria unificada de 8 GB o mas y permite conversaciones privadas sin conexion, adecuado para prototipos y uso personal.
- Generacion de borradores de texto y resumenes: con 128k de contexto puede procesar documentos largos, aunque en la practica la calidad decae en contextos muy extensos y el coste de atencion crece.
- Automatizacion de tareas de oficina: redaccion de correos, clasificacion de texto y extraccion de campos simples mediante prompts estructurados.
- Asistente de programacion ligero: autocompletado y explicacion de fragmentos de codigo en editores, integrado via MLX o mediante un servidor local compatible con la API de OpenAI.
- Chatbot de atencion al cliente de bajo volumen: suficiente para FAQ y flujos guiados, con la salvedad de que requiere validacion humana en dominios sensibles.
- Traduccion asistida entre los idiomas declarados: util para borradores internos, no para traduccion profesional sin revision.
- Educacion y experimentacion: banco de pruebas para comparar cuantizacion 4-bit MLX frente a bf16 en tareas concretas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion concreta. El modelo base Llama 3.2 3B Instruct reporta cifras en la documentacion oficial de Meta (por ejemplo, en MMLU, GSM8K y HumanEval), pero este repositorio no incluye mediciones propias ni comparaciones con el checkpoint sin cuantizar. Cualquier cifra que se cite para el modelo base no debe atribuirse automaticamente a esta version de 4 bits.

## Requisitos de hardware
- VRAM/memoria estimada: aproximadamente 1,8-2 GB para los pesos en 4 bits; sumar KV cache y overhead, lo que en la practica supone 3-4 GB para contextos moderados.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; MLX no esta pensado para GPUs NVIDIA.
- Cabe en equipos consumer con 8 GB de memoria unificada; 16 GB recomendable para contextos largos.
- Despliegue: libreria MLX (`mlx-lm`), servidor local compatible con API de OpenAI mediante `mlx_lm.server`; no es compatible directamente con vLLM, TGI o llama.cpp sin conversion previa a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Llama 3.2 3B Instruct 4-bit MLX) | 3,21B | 128k | MLX safetensors 4-bit | Llama 3.2 Community | Optimizado para Apple Silicon |
| mlx-community/Llama-3.2-3B-Instruct (bf16) | 3,21B | 128k | MLX safetensors bf16 | Llama 3.2 Community | Referencia sin cuantizar, mayor calidad y mas memoria |
| Llama 3.2 3B Instruct (Meta original) | 3,21B | 128k | safetensors PyTorch | Llama 3.2 Community | Checkpoint oficial, requiere conversion para MLX |
| Qwen2.5 3B Instruct | ~3,1B | 32k (128k en variantes) | safetensors, GGUF | Apache 2.0 | Alternativa permisiva con buen rendimiento en codigo y multilingue |

## Limitaciones y advertencias
- La cuantizacion a 4 bits introduce degradacion de calidad respecto al modelo en bf16; no se han publicado evaluaciones que cuantifiquen esa perdida en este repositorio.
- Riesgo de alucinacion inherente a un modelo de 3B: puede inventar hechos, citas y APIs; requiere verificacion en produccion.
- Ventana de contexto de 128k nominal, pero el rendimiento real en contextos muy largos es limitado en modelos de este tamano.
- Calidad multilingue desigual: los idiomas con menos datos de entrenamiento (por ejemplo, th o hi) rinden peor que en y varios idiomas europeos.
- Licencia Llama 3.2 Community: permite uso comercial con condiciones, incluida la obligacion de mostrar "Built with Llama" y solicitar licencia a Meta si se superan 700 millones de usuarios activos mensuales; incluye politica de uso aceptable.
- El repositorio tiene muy pocas descargas y ningun "like"; no hay garantia de mantenimiento ni de que la conversion se haya validado mas alla de la publicacion.
- Formato MLX: no es portable a GPUs NVIDIA ni a la mayoria de stacks de servidor; para produccion en cloud conviene usar el checkpoint original o una conversion GGUF/vLLM.
- No se documentan capacidades de tool calling verificadas en esta cuantizacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MrMelon42/llama-3.2-3b-instruct-4bit-mlx
- Modelo base en MLX Community: https://huggingface.co/mlx-community/Llama-3.2-3B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentacion de Llama 3.2: https://llama.meta.com/doc/overview
- Politica de uso aceptable: https://www.llama.com/llama3_2/use-policy
- Descarga de modelos Llama: https://www.llama.com/llama-downloads
- Libreria MLX: https://github.com/ml-explore/mlx
- MLX LM (utilidades de conversion e inferencia): https://github.com/ml-explore/mlx-examples/tree/main/llms
