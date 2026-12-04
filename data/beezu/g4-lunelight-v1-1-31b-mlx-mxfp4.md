# beezu/G4-LuneLight-v1.1-31B-mlx-mxfp4

## Resumen

G4-LuneLight-v1.1-31B-mlx-mxfp4 es una conversión al formato MLX del modelo zerofata/G4-LuneLight-v1.1-31B, un modelo de generación de texto de aproximadamente 30.700 millones de parámetros construido sobre la arquitectura Gemma 4 (según la etiqueta `gemma4` del repositorio). La conversión la ha realizado el usuario beezu mediante la librería mlx-lm en su versión 0.32.2, y el resultado se distribuye en cuantización de 4 bits con formato MXFP4, lo que reduce el peso del repositorio hasta unos 16,3 GB.

El modelo resuelve el problema de ejecutar un LLM de tamaño medio-grande (31B) en hardware Apple Silicon, aprovechando el framework MLX de Apple para inferencia nativa y eficiente en memoria unificada. Se trata de un fine-tune sobre el modelo base Gemma 4, orientado a generación de texto y conversación, publicado bajo licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas conversiones MLX disponibles de este fine-tune concreto; por otro, advierte de que la información publicada por el autor es muy escasa (sin model card técnica, sin benchmarks, sin idiomas declarados), por lo que muchas especificaciones deben tratarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según etiqueta `gemma4`) |
| Parámetros totales | 30.697.345.280 (~30,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits, formato MXFP4 (según etiqueta `4-bit` y nombre del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo deriva de zerofata/G4-LuneLight-v1.1-31B y que la etiqueta de familia es `gemma4`, lo que apunta a una arquitectura transformer decoder-only de la familia Gemma 4. No se especifican en la información proporcionada detalles sobre el número de capas, dimensión oculta, mecanismo de atención (si usa atención lineal, sliding window o decodificación especulativa), ni sobre el proceso de entrenamiento del fine-tune original (número de tokens, composición del dataset, uso de RLHF o DPO).

La conversión a MLX se realizó con mlx-lm 0.32.2, que transforma los pesos originales al formato nativo de MLX y aplica cuantización MXFP4 de 4 bits. No se documenta si el proceso de cuantización preserva capas críticas en mayor precisión ni qué recetas de calibración se emplearon.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredado del fine-tune sobre Gemma 4.
- Ejecución nativa en Apple Silicon mediante MLX.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades de visión o audio: no disponible en la información.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede desplegarse con mlx-lm en equipos Apple Silicon con memoria unificada suficiente, gestionando diálogos multi-turno sin conexión a servicios externos.
- Prototipado rápido de aplicaciones de texto en macOS: gracias al formato MLX y a la cuantización de 4 bits, permite iterar sobre prompts y flujos conversacionales con latencia baja en hardware de consumo.
- Generación de contenido y redacción asistida: adecuado para tareas de escritura, resumen y reescritura en local, evitando el envío de datos a la nube.
- Investigación y evaluación de fine-tunes: sirve como base para comparar el comportamiento del fine-tune LuneLight frente al Gemma 4 original en tareas de razonamiento y conversación.
- Desarrollo de chatbots de dominio específico: al ser un fine-tune, puede adaptarse mediante prompting a dominios concretos y desplegarse en estaciones de trabajo Apple.
- Pruebas de cuantización y calidad: útil para estudiar la degradación de un modelo de ~30B al pasar a MXFP4 de 4 bits frente a otras cuantizaciones.
- Automatización de tareas de texto por lotes: procesamiento de documentos y clasificación textual en local con un modelo de tamaño medio-grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 16,3 GB en MXFP4 de 4 bits; se recomienda al menos 20-24 GB de memoria unificada para inferencia con margen para el contexto.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra) por el uso de MLX; no aplica a GPU NVIDIA/AMD en este formato.
- ¿Cabe en consumer GPU? En el ecosistema Apple, sí en equipos con 24 GB o más de memoria unificada; en GPU de consumo tradicionales haría falta convertir a otro formato (GGUF, etc.).
- Opciones de despliegue: mlx-lm (librería nativa del repo); para otros entornos sería necesaria una conversión a GGUF, vLLM o TGI, no incluida en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beezu/G4-LuneLight-v1.1-31B-mlx-mxfp4 | ~30,7B | no disponible | MXFP4 4-bit (MLX) | Apache 2.0 | Hugging Face |
| zerofata/G4-LuneLight-v1.1-31B (base) | ~30,7B | no disponible | pesos completos | Apache 2.0 | Hugging Face |
| Gemma 4 (modelo base de la familia) | no disponible en esta ficha | no disponible | múltiples | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card del autor de la conversión no incluye información técnica sustantiva: no hay benchmarks, idiomas declarados ni detalles del fine-tune original.
- El fine-tune original (zerofata/G4-LuneLight-v1.1-31B) no está documentado en la información disponible, por lo que se desconocen sus sesgos y su calidad real.
- La cuantización MXFP4 de 4 bits puede introducir degradación en tareas de razonamiento y matemáticas frente a los pesos completos; no se han publicado evaluaciones al respecto.
- Riesgo de alucinación inherente a los LLM de esta escala; no hay datos específicos de mitigación.
- El formato MLX limita el despliegue a hardware Apple Silicon; para otras plataformas se requiere conversión adicional.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Gemma 4, que pueden imponer restricciones adicionales de uso.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/G4-LuneLight-v1.1-31B-mlx-mxfp4
- Modelo base del fine-tune: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- Librería mlx-lm: no disponible en la información proporcionada (referenciada en la model card como versión 0.32.2)
