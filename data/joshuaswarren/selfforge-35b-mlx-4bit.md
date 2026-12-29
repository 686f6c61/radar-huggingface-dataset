# joshuaswarren/SelfForge-35B-MLX-4bit

## Resumen

SelfForge-35B-MLX-4bit es una version cuantizada a 4 bits del modelo SelfForge-35B, publicada por el usuario joshuaswarren y distribuida en formato MLX para su uso con la libreria MLX-LM en Apple Silicon. Se construye fusionando el adaptador Gen-8.2 sobre el modelo base Qwen/Qwen4-35B-A3B y aplicando despues una cuantizacion afin de 4 bits con grupos de 64.

El modelo hereda la arquitectura Qwen4 de tipo MoE (35.000 millones de parametros totales con aproximadamente 3.000 millones activos, segun la nomenclatura A3B del modelo base), e incluye soporte para la variante experimental `qwen4_exp` en MLX-LM. Su proposito principal es la generacion de texto en ingles, con enfasis declarado en codigo, dentro del ecosistema de Apple Silicon, donde permite ejecutar un modelo de gran tamano en memoria unificada de equipos Mac.

Es relevante ahora por ser una de las pocas distribuciones de un modelo MoE de 35B cuantizado especificamente para MLX con licencia Apache 2.0, lo que facilita su adopcion en entornos de desarrollo locales sobre hardware Apple. La model card no acompana datos de entrenamiento, benchmarks ni especificaciones detalladas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (heredada de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (inferido de la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con grupos de 64 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. Sobre esa base se fusiona el adaptador Gen-8.2 desarrollado por el autor (joshuaswarren), cuyo contenido y proceso de entrenamiento no se detallan en la model card.

Tras la fusion, los pesos se someten a una cuantizacion afin de 4 bits con tamano de grupo 64, generando un checkpoint autonomo utilizable con MLX-LM. El modelo incorpora soporte para la ruta de codigo `qwen4_exp`, una implementacion experimental dentro de MLX-LM para esta familia de modelos. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con enfoque conversacional y de codigo (etiquetas `code`, `text-generation`, `conversational`).
- Ejecucion local en Apple Silicon mediante MLX-LM.
- Soporte de la ruta experimental `qwen4_exp` en MLX-LM.
- Generacion de codigo: el ejemplo de la model card muestra la generacion de una funcion Python para comprobar palindromos.
- Capacidades heredadas del modelo base Qwen4-35B-A3B no documentadas explicitamente en la model card.
- Tool calling, razonamiento multi-paso, agentes y capacidades multilingues: no documentados en la informacion disponible.

## Casos de uso

- Asistencia de codigo local en Mac: ejecutar el modelo via MLX-LM para autocompletar y generar funciones en Python u otros lenguajes directamente en memoria unificada de Apple Silicon, sin enviar codigo a servicios externos.
- Prototipado de pipelines de generacion de texto en entornos de desarrollo con hardware Apple: integrar el modelo con `mlx_lm.generate` o `mlx_lm.server` para experimentar con prompts en ingles sin infraestructura GPU dedicada.
- Evaluacion de adaptadores Gen-8.2: usar este checkpoint para comparar el comportamiento del adaptador fusionado frente al modelo base Qwen4-35B-A3B en tareas de codigo.
- Generacion offline de documentacion tecnica en ingles: producir docstrings, comentarios y textos tecnicos en lotes sobre datasets locales, aprovechando que el modelo corre sin conexion.
- Chat conversacional en ingles de un solo equipo: servir el modelo como asistente personal mediante MLX en un Mac con memoria unificada suficiente.
- Investigacion sobre cuantizacion MLX: emplear el checkpoint como referencia de una cuantizacion affine de 4 bits con grupos de 64 sobre un MoE de 35B, midiendo calidad frente al modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con memoria unificada (tags `apple-silicon`, libreria `mlx`); el modelo no esta pensado para CUDA ni GPUs NVIDIA.
- VRAM/memoria estimada: no disponible de forma verificada. La model card advierte que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni memoria; el tamano del repositorio (63,0 GB) incluye todos los archivos y no equivale a la huella de memoria en ejecucion.
- GPU recomendadas: no disponibles; el requisito es un Mac con Apple Silicon y memoria unificada suficiente para un modelo MoE de 35B en 4 bits.
- Cabe en GPU consumer: si, en equipos Apple Silicon con suficiente memoria unificada; no aplica a GPUs NVIDIA/AMD convencionales por el formato MLX.
- Opciones de despliegue: MLX-LM (`mlx_lm.generate`, `mlx_lm.server`); vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con el formato MLX safetensors salvo conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B-MLX-4bit | ~35B totales / ~3B activos (no verificado) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (143 descargas, 14 likes) |
| SelfForge-35B (base del adaptador) | no disponible | no disponible | no disponible | no disponible | Hugging Face, enlazado como base_model |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos (segun nomenclatura) | no disponible | no disponible | no disponible | Hugging Face |
| Otras alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los tres modelos enlazados en la informacion proporcionada; no hay datos de rendimiento ni de contexto para contrastar.

## Limitaciones y advertencias

- La cuantizacion affine de 4 bits con grupos de 64 introduce perdida de calidad frente al modelo en precision completa; el grado de degradacion no esta documentado.
- Idioma: solo se declara ingles; el comportamiento en castellano u otros idiomas no esta garantizado.
- El alcance del recuento de parametros no esta verificado y no debe usarse para estimar memoria ni pesos.
- Formato exclusivo para MLX en Apple Silicon; no es directamente ejecutable en CUDA ni en entornos x86 sin conversion previa.
- La ruta `qwen4_exp` es experimental en MLX-LM, lo que puede implicar cambios de API o comportamiento inestable.
- El adaptador Gen-8.2 no documenta datos de entrenamiento ni alineacion; no se puede evaluar el riesgo de sesgos o alucinaciones a partir de la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus condiciones.
- La model card no incluye benchmarks ni datos de evaluacion; el uso en produccion requiere una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-4bit
- Modelo base SelfForge-35B: https://huggingface.co/joshuaswarren/SelfForge-35B
- Adaptador Gen-8.2: https://huggingface.co/joshuaswarren/SelfForge-35B/tree/gen-8.2/gen8.2/mlx
- Modelo upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
