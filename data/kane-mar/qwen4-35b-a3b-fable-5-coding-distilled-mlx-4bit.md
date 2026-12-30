# kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit es una conversión a formato MLX cuantizado a 4 bits del ajuste fino Qwen4-35B-A3B-Fable-5-Coding-Distilled, que destila flujos de trabajo de codificación y depuración de "Fable 5" sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario kane-mar, mientras que el ajuste fino original y el modelo base pertenecen a banyohavlusu23 y a Qwen respectivamente; esta variante no reentrena pesos, solo cambia la serialización de BF16 safetensors a safetensors cuantizados para MLX.

Se trata de un modelo de mezcla de expertos (MoE) de arquitectura Qwen4 con 35 000 millones de parámetros totales y 3000 millones activos por token, lo que permite inferencia local en Apple Silicon con un coste computacional por token mucho menor que un denso equivalente. La cuantización aplicada es de 4 bits con `group_size=64` en modo afín, con un promedio real de 4,505 bits por peso, y el repositorio ocupa 31,3 GB.

Su relevancia actual es doble: por un lado ofrece un asistente especializado en generación y depuración de código que corre en un Mac con memoria unificada; por otro, ilustra el patrón habitual de publicación de un derivado en formato de conversión, con licencia Apache 2.0 heredada del modelo base. El modelo está orientado únicamente a texto y declara solo el idioma inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (attention + GatedDeltaNet + shared expert), módulo `qwen4_exp` en mlx-lm |
| Parámetros totales | 35B (según nomenclatura del base model) |
| Parámetros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (`group_size=64`, `bits=4`, `mode=affine`, 4,505 bits/weight) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (`.safetensors` cuantizado) |
| Librería | mlx / mlx-lm |
| Dataset de ajuste | DSFFGFG456/fable-5-coding-and-debugging-traces |
| Tamaño del repositorio | 31,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos por token; la model card indica que la cómputo activo se reparte entre capas de atención, GatedDeltaNet y un experto compartido (shared expert). El ajuste fino Fable-5 se realizó con un LoRA nativo en BF16 de una época, con rango r=32 y alfa=32, posteriormente fusionado en los pesos base. El dataset utilizado son trazas de codificación y depuración atribuidas a "Fable 5".

Esta variante concreta es una conversión de formato: los pesos pasaron de BF16 safetensors a safetensors cuantizados para Apple MLX en 4 bits afines con grupos de 64, sin reentrenamiento adicional más allá de la fusión del LoRA del autor original. La model card no documenta número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO; tampoco menciona técnicas de decodificación especulativa ni modo de razonamiento extendido.

## Capacidades

- Generación de texto orientada a código: escritura de funciones y fragmentos en distintos lenguajes de programación.
- Depuración de código: análisis de errores y trazas de depuración, según la naturaleza del dataset de ajuste.
- Razonamiento técnico sobre problemas de programación multi-paso dentro de una conversación.
- Generación en modo conversacional con plantilla de chat del modelo base.
- Compatibilidad con `mlx_lm.generate` y con el servidor OpenAI-compatible `mlx_lm.server`.
- Soporte limitado a texto; no se declaran capacidades de visión, audio ni multimodales.
- Tool calling y function calling: no documentados en la información disponible.
- Capacidades multilingües: no documentadas; el modelo declara solo inglés.

## Casos de uso

- Asistente de código en local para desarrolladores en Mac: el modelo responde peticiones de escritura de funciones mediante `mlx_lm.generate` o `mlx_lm.server`, con 3B de parámetros activos por token para mantener latencia baja en Apple Silicon.
- Autocompletado y generación de utilidades en investigación personal: útil para prototipado rápido de scripts en Python y otros lenguajes sin depender de API externa.
- Depuración asistida en un flujo iterativo: el ajuste sobre trazas de depuración permite analizar errores y proponer correcciones en sesiones de chat.
- Integración en infraestructura existente vía API compatible OpenAI: `mlx_lm.server` expone un endpoint que agentes o IDEs pueden consumir como backend local.
- Reproducción de experimentos de ajuste fino y cuantización: el repositorio incluye BUILD.md con una receta reproducible (merge de LoRA, conversión MLX y cuantización), útil para investigar pipelines de derivación.
- Evaluación de cuantización 4-bit frente a 8-bit en un caso real de código: la misma familia ofrece una variante MLX-8bit con la que comparar calidad y tamaño de forma directa.
- Experimentación académica con modelos MoE en Apple Silicon: sirve como caso de estudio de despliegue de una MoE de 35B activa de 3B en memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos en disco: 31,3 GB para la variante 4-bit; la model card afirma que el modelo corre con eficiencia en Apple Silicon gracias a los 3B activos por token.
- Memoria disponible: la conversión cuantizada ocupa 31,3 GB, por lo que encaja en Mac con memoria unificada de 36-48 GB o superior; no se especifica VRAM mínima en la información disponible.
- GPU NVIDIA: el formato MLX está orientado a Apple Silicon; para CUDA se debe usar la variante GGUF del autor original (banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF), cuyo tamaño estimado y VRAM por cuantización no están disponibles en esta ficha.
- Despliegue en Apple: `mlx-lm` desde `git main` (incluye el módulo `qwen4_exp`), con `mlx_lm.generate` o `mlx_lm.server` como servidor OpenAI-compatible.
- Despliegue alternativo con CUDA: no disponible para esta variante; consultar la versión GGUF del proyecto progenitor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit | 35B totales / 3B activos | no disponible | MLX safetensors 4-bit (~4,505 bits/weight) | Apache 2.0 | Hugging Face, 124 descargas |
| kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit | 35B totales / 3B activos | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales / 3B activos | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Hugging Face, ajuste original |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, modelo base |

## Limitaciones y advertencias

- Solo se declara inglés; no hay información sobre calidad en castellano ni en otros idiomas, por lo que no es recomendable para tareas en castellano sin evaluación previa.
- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste fino sobre un modelo base Qwen, hereda los sesgos no publicados del modelo original.
- Riesgo de alucinación en código: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la tasa de respuestas incorrectas en tareas de programación.
- Longitud de contexto no especificada: impide planificar casos de uso con ventanas largas (por ejemplo, razonamiento sobre repositorios completos) sin consultar el modelo base.
- Licencia Apache 2.0: permite uso comercial con cumplimiento de la licencia; mantener la atribución al modelo base Qwen y al ajuste fino original.
- Es una conversión de formato: no se ha reentrenado ni validado calidad más allá de la cuantización; el autor indica que los pesos no se modificaron salvo la fusión de LoRA original y la cuantización.
- Dependencia de `mlx-lm` desde `git main` para soportar `qwen4_exp`: el despliegue puede romperse con versiones publicadas que no incluyan ese módulo.
- Formato MLX restringido a Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin recurrir a la variante GGUF.
- Cifra de descargas baja (124) y sin likes: ecosistema de validación por terceros muy limitado; conviene probar exhaustivamente antes de usos productivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit
- Ajuste fino original en GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de ajuste: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Documentación del proceso de construcción: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit/blob/main/BUILD.md
