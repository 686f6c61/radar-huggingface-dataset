# GrillingWithJorge/Qwen2.5-Coder-1.5B-oQ8e-fp16

## Resumen

Qwen2.5-Coder-1.5B-oQ8e-fp16 es una distribucion cuantizada del modelo Qwen2.5-Coder-1.5B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta version concreta ha sido publicada por el usuario GrillingWithJorge y ha sido procesada con oQ (oMLX v0.7.0), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX de Apple Silicon. El resultado es un checkpoint de 8 bits con grupo de tamano 64 en formato safetensors MLX, con un total de 1.543.714.304 parametros y un repositorio de 1,6 GB.

El modelo base pertenece a la familia Qwen2.5-Coder, especializada en generacion de codigo, comprension de repositorios y tareas de ingenieria de software, y se apoya en la arquitectura transformer decoder-only de Qwen2. Su relevancia practica radica en que permite ejecutar un modelo de codigo de 1,5B parametros en hardware Apple Silicon con un peso reducido, lo que facilita prototipado local, autocompletado en el editor y tareas de refactorizacion sin depender de GPUs dedicadas.

Cabe senalar que esta ficha describe una cuantizacion concreta, no el modelo original: la model card es minima y no aporta informacion sobre licencia, idiomas ni resultados de evaluacion. Los datos tecnicos del modelo base se indican como referencia y se marcan como no disponibles cuando no constan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | 8 bits, group size 64, precision mixta (oQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y sesgos QKV, tal como corresponde a la familia Qwen2. Esta publicacion no reentrena el modelo, sino que aplica cuantizacion de precision mixta con oQ (oMLX v0.7.0): se cuantizan a 8 bits los tensores seleccionados con grupo de tamano 64, mientras que determinadas capas o tensores se mantienen en fp16 para preservar calidad. El resultado se serializa en safetensors compatible con MLX.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada: numero de tokens, composicion del corpus, fases de RLHF o DPO, ni innovaciones de decodificacion. Tampoco se documenta en la model card el criterio exacto de seleccion de capas en fp16 aplicado por oQ, mas alla de la mencion a la precision mixta.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, heredada del modelo base Qwen2.5-Coder.
- Razonamiento sobre codigo: explicacion, depuracion y refactorizacion de fragmentos.
- Generacion de texto tecnico y documentacion asociada al codigo.
- Relleno de codigo (fill-in-the-middle) segun las capacidades del modelo base; no verificado en esta cuantizacion.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Autocompletado local en el editor: el checkpoint de 1,5B en 8 bits ocupa aproximadamente 1,6 GB, por lo que puede cargarse en un Mac con Apple Silicon y ofrecer sugerencias de codigo con baja latencia sin conexion.
- Refactorizacion asistida por linea de comandos: integrar el modelo en scripts que reescriban funciones o renombren simbolos, aprovechando su entrenamiento especifico en codigo.
- Generacion de tests unitarios: dado un fragmento de codigo, producir casos de prueba en el mismo lenguaje, una tarea para la que los modelos Coder estan optimizados.
- Documentacion automatica de APIs: generar docstrings y descripciones de funciones a partir del codigo fuente en pipelines de integracion continua.
- Prototipado de asistentes de codigo en entornos MLX: servir el modelo con la libreria mlx para experimentar con tecnicas de decodificacion especulativa o comparativas de cuantizacion.
- Traduccion entre lenguajes de programacion: convertir fragmentos pequenos entre lenguajes populares en tareas de migracion controlada.
- Educacion y ensenanza de programacion: explicar errores y proponer correcciones en un entorno local sin enviar codigo a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,6 GB para los pesos en 8 bits, mas overhead de activaciones y cache KV; se recomienda al menos 4 GB de memoria unificada para uso comodo.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la libreria MLX.
- GPU NVIDIA: el formato MLX safetensors no es directamente compatible con CUDA; para GPUs NVIDIA seria necesario reconvertir o usar otra distribucion del modelo base.
- Cabe en GPU de consumo: si, en el ecosistema Apple; en NVIDIA se requeriria una conversion previa a GGUF u otro formato.
- Opciones de despliegue: MLX (mlx-lm) es la via nativa; llama.cpp u Ollama requeririan una conversion del checkpoint; vLLM y TGI no soportan MLX safetensors de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-oQ8e-fp16 (esta ficha) | 1,54B | no disponible | MLX safetensors 8 bits | no disponible | Hugging Face, 13 descargas |
| Qwen2.5-Coder-1.5B (modelo base) | 1,54B | 32.768 tokens (segun documentacion del modelo base) | safetensors fp16/bf16 | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente distribuido |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion del modelo base) | safetensors, GGUF | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente distribuido |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 tokens (segun documentacion del modelo) | safetensors, GGUF | licencia especifica del proyecto | Hugging Face |

Los datos de contexto y licencia de los modelos comparados provienen de su documentacion publica y no se han verificado en esta ficha; se indican como referencia.

## Limitaciones y advertencias

- La model card no declara licencia: no se puede asumir uso comercial sin verificar la licencia del modelo base Qwen2.5-Coder-1.5B (Apache 2.0 segun su documentacion publica) y las condiciones de la herramienta oQ.
- La cuantizacion a 8 bits con precision mixta puede introducir degradaciones en tareas de codigo de alta precision; no se han publicado evaluaciones de esta distribucion concreta.
- Riesgo de alucinacion inherente a los modelos de 1,5B parametros, especialmente en tareas de razonamiento complejo o contextos largos.
- Sesgos conocidos del modelo base no documentados en esta distribucion.
- Idiomas soportados no disponibles; el modelo base esta orientado principalmente al ingles, con soporte limitado de otros idiomas.
- El formato MLX limita el despliegue a hardware Apple; no es portable a CUDA sin conversion.
- Repositorio con muy pocas descargas y sin likes: no hay evidencia de comunidad ni de validacion independiente de la calidad del checkpoint.
- No se documenta el criterio exacto de capas mantenidas en fp16, lo que dificulta reproducir la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen2.5-Coder-1.5B-oQ8e-fp16
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
