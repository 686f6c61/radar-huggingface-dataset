# engrai-initiative/llama-3.2-3b-it-mlx

## Resumen

`engrai-initiative/llama-3.2-3b-it-mlx` es una conversión al formato MLX del modelo `mlx-community/Llama-3.2-3B-Instruct`, que a su vez deriva del Llama 3.2 3B Instruct de Meta. Se distribuye como un repositorio de 1,8 GB en cuantización de 4 bits, pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX de Apple. La model card es prácticamente la plantilla heredada del modelo base, con los campos de idioma, licencia y etiquetas de MLX, sin documentación técnica adicional del proceso de conversión.

El modelo resuelve el caso de uso de inferencia local de un LLM conversacional de 3B parámetros en equipos Mac (portátiles y de sobremesa con chip M), donde MLX ofrece un backend nativo más eficiente que alternativas genéricas. Es relevante para desarrolladores que quieren prototipar asistentes, clasificadores o pipelines de generación de texto sin depender de la nube y con un consumo de memoria bajo gracias a la cuantización 4-bit.

Al tratarse de una conversión comunitaria sin descargas ni validación publicada, conviene tratarlo como un artefacto de conveniencia más que como una release oficial: la referencia fiable para el comportamiento del modelo es el Llama 3.2 3B Instruct original de Meta y la conversión MLX de `mlx-community`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), según el modelo base |
| Parametros totales | 3B (según el nombre del modelo; recuento sin verificar en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el Llama 3.2 3B Instruct original soporta 128K tokens) |
| Tipos de cuantizacion | 4-bit (etiqueta `4-bit` en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (8 idiomas según la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors en formato MLX (tamaño del repo: 1,8 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Llama 3.2 de Meta: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base es `mlx-community/Llama-3.2-3B-Instruct`, una conversión a MLX del Llama 3.2 3B Instruct oficial, que a su vez es la variante instruida (ajustada con datos de instrucciones y preferencias) del modelo preentrenado. Esta ficha no aporta detalles propios sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos pertenecen a la documentación oficial de Meta y no están reproducidos aquí.

La innovación relevante de esta release es puramente de despliegue: la conversión a MLX con cuantización de 4 bits permite ejecutar el modelo en Apple Silicon con memoria unificada, aprovechando kernels optimizados para GPU y Neural Engine de Apple. No hay modificaciones arquitectónicas ni de entrenamiento atribuibles al autor de la conversión.

## Capacidades

- Generación de texto conversacional multi-turno en modo instruct.
- Razonamiento básico y respuesta a preguntas de conocimiento general.
- Generación y explicación de código en lenguajes habituales.
- Aritmética y problemas matemáticos sencillos de nivel escolar.
- Capacidades multilingües en 8 idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), con inglés como idioma principal.
- Soporte de instrucciones con formato de chat (roles system/user/assistant según la plantilla de Llama 3).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en esta conversión.
- No se documenta visión, audio ni otras modalidades: es un modelo exclusivamente de texto.

## Casos de uso

- Asistentes locales en Mac: ejecución de un chatbot conversacional completamente offline en un MacBook con chip M, usando MLX para aprovechar la memoria unificada y la cuantización 4-bit que reduce la huella a menos de 2 GB.
- Prototipado rápido de aplicaciones de texto: validación de prompts, plantillas de chat y flujos de generación en un portátil antes de desplegar en un entorno de producción con un modelo mayor.
- Clasificación y extracción de información: resumen de correos, extracción de entidades o etiquetado de documentos en pipelines batch donde la latencia no es crítica y el coste de nube es un factor.
- Generación de código asistida en el editor: autocompletado y explicación de fragmentos de código en un entorno local, adecuado por el tamaño reducido y la respuesta rápida en Apple Silicon.
- Traducción y reescritura multilingüe: cobertura de los 8 idiomas declarados para tareas de traducción informal o reescritura de textos, con calidad superior en inglés y aceptable en el resto.
- Educación y tutoría básica: resolución de dudas de matemáticas o ciencias de nivel escolar en un entorno sin conexión, útil en contextos con restricciones de privacidad.
- Evaluación comparativa de cuantizaciones: uso del repo como referencia para medir la degradación de calidad de 4-bit frente a versiones de mayor precisión en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes, ni comparaciones con otros modelos. Cualquier cifra de rendimiento debería obtenerse ejecutando evaluaciones propias sobre el modelo base Llama 3.2 3B Instruct, ya que la cuantización 4-bit puede introducir degradación adicional no cuantificada en este repo.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 1,8 GB en disco; en inferencia con cuantización 4-bit se espera un consumo de memoria unificado del orden de 2 a 3 GB, incluyendo overhead del runtime MLX y la caché KV para contextos moderados.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA o AMD, ya que MLX es un framework específico de Apple.
- Cabe en consumer: sí, en cualquier Mac con chip M y al menos 8 GB de memoria unificada; cómodo en configuraciones de 16 GB o más.
- Opciones de despliegue: `mlx-lm` (librería de Apple para inferencia y servidor local), `mlx_lm.server` para exponer una API compatible con OpenAI, y scripts propios basados en MLX. Las etiquetas del repo incluyen `transformers` y `text-generation-inference`, pero el formato de pesos es MLX, por lo que vLLM, llama.cpp, Ollama o TGI no son compatibles directamente con estos pesos sin reconversión.
- Latencia y throughput: no disponibles en la información proporcionada. Dependen del chip concreto y de la longitud de contexto; en Apple Silicon se espera una generación interactiva de decenas de tokens por segundo para un modelo de 3B en 4-bit, pero no hay mediciones publicadas en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engrai-initiative/llama-3.2-3b-it-mlx | 3B | No disponible (128K en el original) | MLX 4-bit | Llama 3.2 Community | Hugging Face, conversión comunitaria sin descargas |
| mlx-community/Llama-3.2-3B-Instruct | 3B | 128K (según Meta) | MLX (varias precisiones) | Llama 3.2 Community | Hugging Face, referencia de la conversión |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K | safetensors (BF16/FP16) | Llama 3.2 Community | Hugging Face, release oficial de Meta |
| Qwen2.5-3B-Instruct | 3B | 32K (versión base) | safetensors, GGUF | Apache 2.0 | Hugging Face, licencia permisiva |

La diferencia principal frente a `mlx-community/Llama-3.2-3B-Instruct` es únicamente el empaquetado y la reputación del publicador: el repo de `mlx-community` es la referencia mantenida, mientras que esta conversión no tiene descargas ni validación. Frente al modelo oficial de Meta, la ventaja es el formato MLX listo para Apple Silicon y la cuantización 4-bit; la desventaja es la falta de garantías de fidelidad de la conversión. Frente a Qwen2.5-3B-Instruct, la licencia Apache 2.0 de este último es más permisiva que la Llama 3.2 Community License.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia pública de que la conversión haya sido validada por terceros.
- La model card no documenta el proceso de conversión ni pruebas de fidelidad frente al modelo base; posibles diferencias de comportamiento no están cuantificadas.
- La cuantización 4-bit introduce degradación de calidad respecto al modelo en BF16/FP16, especialmente en tareas de razonamiento y matemáticas.
- Riesgo de alucinación propio de un modelo de 3B parámetros: no es fiable para tareas de alta precisión sin verificación humana.
- Ventana de contexto: no se especifica en el repo; asumir 128K puede ser incorrecto si la conversión no la preserva.
- Licencia Llama 3.2 Community: uso comercial permitido con obligaciones de atribución ("Built with Llama"), política de uso aceptable y cláusula de licencia adicional si se superan 700 millones de usuarios mensuales.
- El modelo está orientado a Apple Silicon; no es desplegable directamente en GPU NVIDIA/AMD ni en servidores Linux sin GPU Apple.
- Idiomas: el rendimiento en hindi, tailandés y otros idiomas no ingleses es inferior al inglés y no está medido en este repo.
- No se documenta soporte de tool calling ni de agentes multi-paso; no asumir estas capacidades en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/engrai-initiative/llama-3.2-3b-it-mlx
- Modelo base de la conversión: https://huggingface.co/mlx-community/Llama-3.2-3B-Instruct
- Modelo oficial de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de Llama 3.2: https://llama.meta.com/doc/overview
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy
- Descargas de Llama: https://www.llama.com/llama-downloads
- Librería MLX: https://github.com/ml-explore/mlx
- MLX LM (inferencia y servidor): https://github.com/ml-explore/mlx-lm
