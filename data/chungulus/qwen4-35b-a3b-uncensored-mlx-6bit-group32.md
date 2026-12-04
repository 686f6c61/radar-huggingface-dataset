# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit-Group32

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit-Group32 es una conversión cuantizada a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "uncensored" (sin los ajustes de rechazo habituales) de la familia Qwen4. La publica el usuario Chungulus y está pensada específicamente para ejecutarse sobre el framework MLX de Apple, lo que la hace apta para inferencia en hardware Apple Silicon (chips M-series). El pipeline declarado es image-text-to-text, es decir, el paquete conserva el codificador visual del modelo original y admite entradas multimodales de imagen y texto.

El modelo base sigue una arquitectura Mixture-of-Experts (MoE) con aproximadamente 35B parámetros totales y 3B activos por token (de ahí el sufijo A3B), aunque el recuento real de parámetros en los safetensors asciende a 55.964.637.075 (unos 56B), lo que sugiere que el total incluye el codificador visual y/u otros componentes además del tronco lingüístico. La cuantización es de 6 bits con tamaño de grupo 32 (Group32), un compromiso que reduce el peso del repositorio a 51,2 GB manteniendo una fidelidad numérica alta respecto al original en bf16.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización MLX reproducible para un MoE multimodal de gran tamaño; por otro, al tratarse de una variante sin censura, conviene evaluar con cuidado sus implicaciones de uso, sesgos y responsabilidad en producción. La licencia declarada es Apache 2.0, lo que facilita su redistribución y uso comercial dentro de los términos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con codificador visual; tag `qwen4_moe` |
| Parametros totales | 55.964.637.075 (≈56B, segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | ≈3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 32 (MLX-6bit-Group32); pesos cuantizados en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP nativo en `mtp-drafter/` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de la familia Qwen4: un tronco transformer con capas MoE en las que solo se activan aproximadamente 3B parámetros por token de un total nominal de 35B, lo que reduce el coste de cómputo por token a cambio de un mayor requisito de memoria para almacenar todos los expertos. El paquete incluye además un codificador visual (pipeline image-text-to-text) y un drafter MTP (Multi-Token Prediction) nativo en el subdirectorio `mtp-drafter/`, lo que habilita decodificación especulativa para acelerar la generación.

Esta ficha concreta no aporta información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo etapas de RLHF o DPO en el modelo original; tampoco documenta el proceso de "uncensoring" aplicado por OpenUncensored. La contribución de Chungulus se limita a la conversión y cuantización a MLX 6-bit Group32, con los ajustes de cuantización registrados en `config.json` y checksums de los ficheros verificados según la model card. El tokenizador proviene del checkpoint fuente original y requiere Python del repositorio fijado.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Comprensión de imágenes y texto combinados (image-text-to-text) gracias al codificador visual conservado.
- Razonamiento y generación de código, heredados del modelo base Qwen4 (no verificado con benchmarks en esta ficha).
- Decodificación especulativa mediante el drafter MTP incluido en `mtp-drafter/`, que puede acelerar la inferencia.
- Ejecución nativa en Apple Silicon a través de MLX-VLM con soporte Qwen4.
- Variante "uncensored": no aplica los rechazos por defecto del modelo alineado, lo que amplía el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible explícitamente; presumiblemente heredadas del base, sin confirmar.

## Casos de uso

- Asistente conversacional local en Mac: desplegar el modelo con MLX-VLM en un equipo Apple Silicon para mantener conversaciones multi-turno sin conexión a la nube, aprovechando el formato MLX optimizado para memoria unificada.
- Análisis de imágenes en local: usar el pipeline image-text-to-text para describir capturas, extraer texto de imágenes o responder preguntas sobre fotografías en flujos de trabajo privados.
- Prototipado de investigación sobre alineación: al ser una variante sin censura, sirve para estudiar el comportamiento del modelo ante prompts sensibles y comparar con la versión alineada.
- Generación de código en entornos de desarrollo: integrar el modelo en asistentes de programación locales para autocompletar y explicar código, siempre que se validen las salidas.
- Experimentación con decodificación especulativa: emplear el drafter MTP incluido para medir ganancias de throughput en MLX frente a generación autoregresiva estándar.
- Evaluación de cuantización: usar este paquete como referencia para estudiar la degradación de calidad de un MoE multimodal a 6 bits frente al original en bf16.
- Generación creativa sin filtros: redacción de ficción, guiones o contenido editorial donde los rechazos del modelo alineado resultan limitantes, con revisión humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 51,2 GB, por lo que se necesita al menos ~52 GB de memoria unificada para cargar los pesos en 6 bits, más overhead de contexto y del codificador visual.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 64 GB o superior (M2/M3/M4 Max o Ultra). En GPUs NVIDIA no es el formato natural, ya que MLX está orientado a Apple.
- ¿Cabe en GPU consumer? En tarjetas con 24 GB (RTX 4090) no cabe; requiere equipos Apple con 64 GB+ o GPUs profesionales con 80 GB (A100/H100) si se reconvirtiera el formato.
- Opciones de despliegue: MLX-VLM (con soporte Qwen4, rama indicada en la model card) mediante `python -m mlx_vlm.generate`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta conversión.
- Latencia y throughput: no disponibles; el drafter MTP puede mejorar la velocidad de generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit-Group32 | ≈56B (3B activos) | no disponible | MLX safetensors 6-bit | Apache 2.0 | Variante sin censura, multimodal, para Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ≈35B (3B activos) | no disponible | safetensors (bf16 presumible) | no disponible en esta ficha | Modelo base sin cuantizar |
| Qwen4-35B-A3B (alineado, referencia) | ≈35B (3B activos) | no disponible | safetensors | no disponible en esta ficha | Versión con alineación estándar; menor riesgo de contenido inapropiado |

La comparativa con alternativas de otros fabricantes (por ejemplo, MoE multimodales de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored", puede generar contenido ofensivo, ilegal o peligroso; no es apta para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos generativos; no se han aportado evaluaciones de fidelidad.
- Longitud de contexto e idiomas soportados no documentados; no asumir capacidades multilingües sin verificar.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a CUDA sin reconversión.
- La cuantización a 6 bits puede introducir degradación de calidad respecto al modelo base en bf16, especialmente en tareas de razonamiento fino y matemáticas.
- El recuento real de parámetros (≈56B) difiere del nominal (35B), lo que complica estimar requisitos de memoria a partir del nombre.
- Requiere usar la rama específica de MLX-VLM con soporte Qwen4 y el tokenizador del checkpoint fuente; versiones no fijadas pueden romper la carga.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura puede conllevar obligaciones legales y de responsabilidad adicionales según la jurisdicción.
- No hay datos de benchmarks que permitan validar el rendimiento real de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit-Group32
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
