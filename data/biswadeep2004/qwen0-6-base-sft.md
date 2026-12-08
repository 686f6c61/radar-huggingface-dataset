# biswadeep2004/qwen0.6-base-sft

## Resumen

Qwen0.6-base-sft es un ajuste fino supervisado (SFT) del modelo Qwen3-0.6B-Base, desarrollado por el usuario biswadeep2004 como ejercicio de aprendizaje para comparar el comportamiento del modelo base frente al modelo tras el entrenamiento. Se trata de un modelo causal de aproximadamente 596 millones de parámetros (0,6B), construido sobre la arquitectura Qwen3 y entrenado con la librería TRL sobre el conjunto de datos banghua/DL-SFT-Dataset, compuesto por conversaciones de un solo turno en formato usuario/asistente.

El objetivo declarado por el autor no es producir un modelo listo para producción, sino demostrar de forma práctica cómo el SFT modifica el formato y el estilo de las respuestas sin aportar conocimiento nuevo. El entrenamiento se realizó con ajuste completo de parámetros en una única GPU NVIDIA T4 de Google Colab, lo que da una idea de la escala reducida del experimento.

Su relevancia es principalmente didáctica: sirve como referencia para quien quiera entender el flujo completo de un SFT con TRL, el formato ChatML y la gestión de la pérdida solo sobre tokens del asistente. No obstante, su tamaño reducido, la ausencia de benchmarks y el carácter experimental del ajuste lo desaconsejan para cualquier uso en producción o para respuestas con requisitos de fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento usó max length 1024) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | Mayoritariamente inglés (según model card) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base, un transformer causal denso de la familia Qwen3 con aproximadamente 0,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado completo (no LoRA) mediante `SFTTrainer` de TRL, con los siguientes hiperparámetros: learning rate 1e-5 con scheduler coseno y 20 pasos de warmup, 2 épocas, batch size por dispositivo de 1 con acumulación de gradiente de 16, longitud máxima de 1024 tokens, precisión mixta fp16 y gradient checkpointing. Todo el entrenamiento se ejecutó en una única NVIDIA T4.

Los datos provienen de banghua/DL-SFT-Dataset, un conjunto de conversaciones de un solo turno en formato usuario/asistente, formateadas con ChatML (etiquetas `im_start` / `im_end`) y con la pérdida calculada únicamente sobre los tokens del asistente (`assistant_only_loss=True`). El autor indica que el conjunto tiene aproximadamente 3000 ejemplos. No se menciona uso de RLHF, DPO ni ninguna innovación arquitectónica adicional; el SFT enseña formato y estilo de respuesta, no conocimiento nuevo.

## Capacidades

- Generación de texto conversacional de un solo turno en formato ChatML.
- Respuesta a instrucciones simples con el estilo aprendido del dataset de SFT.
- Plantilla de chat integrada en el tokenizador (`apply_chat_template`).
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- Capacidades multilingües: limitadas; el autor indica que el modelo es mayoritariamente en inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta una ventana de contexto efectiva más allá de la longitud máxima de entrenamiento (1024 tokens).

## Casos de uso

- Experimentación educativa con SFT: sirve para reproducir el flujo de ajuste fino con TRL, comparar salidas antes y después del entrenamiento y entender el efecto del formato ChatML en las respuestas.
- Prototipado rápido de chatbots de un solo turno: al ser un modelo de 0,6B, puede desplegarse en entornos con recursos muy limitados para validar interfaces de chat antes de pasar a modelos mayores.
- Pruebas de pipelines de inferencia: útil para verificar integraciones con transformers, text-generation-inference u Ollama en máquinas modestas o en CPU.
- Docencia y talleres: su tamaño permite entrenar y ejecutar el modelo en una GPU de consumo o incluso en Colab, lo que facilita demostraciones en clase.
- Evaluación de técnicas de formateo y enmascarado de pérdida: el uso de `assistant_only_loss=True` lo convierte en un ejemplo práctico para estudiar cómo se calcula la pérdida solo sobre tokens del asistente.
- Generación de texto de relleno o borradores en entornos de prueba: para tareas no críticas donde no se requiera precisión factual, como maquetación de interfaces o pruebas de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la evaluación fue únicamente cualitativa, mediante comparación informal antes/después en un puñado de prompts, y que no hay puntuaciones de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo para los pesos (596M parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6-0,8 GB; en 4 bits: alrededor de 0,4-0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; cabe en NVIDIA T4, RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (probado por el autor), text-generation-inference (según tags), llama.cpp y Ollama si se convierten los pesos a GGUF, vLLM para serving.
- Latencia y throughput: no disponibles; al ser un modelo de 0,6B se espera una latencia baja y un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| biswadeep2004/qwen0.6-base-sft | ~0,6B | No disponible (entrenado a 1024) | Apache 2.0 | Hugging Face | SFT experimental sobre Qwen3-0.6B-Base, sin benchmarks |
| Qwen/Qwen3-0.6B-Base | ~0,6B | No disponible en la informacion | Apache 2.0 | Hugging Face | Modelo base original, sin ajuste conversacional |
| Qwen/Qwen3-0.6B | ~0,6B | No disponible en la informacion | Apache 2.0 | Hugging Face | Versión instruct oficial de Qwen, con ajuste alineado |
| SmolLM2-360M-Instruct | ~0,36B | 8.192 tokens (según documentación pública) | Apache 2.0 | Hugging Face | Alternativa pequeña orientada a instrucciones |

La comparación con Qwen3-0.6B (versión instruct oficial) es la más directa: este ajuste comunitario reproduce parte del comportamiento conversacional, pero sin la alineación ni la evaluación del modelo oficial. Frente a SmolLM2-360M-Instruct, el modelo aquí descrito tiene más parámetros pero carece de benchmarks y de un contexto documentado.

## Limitaciones y advertencias

- Modelo entrenado con aproximadamente 3000 ejemplos: el SFT enseña formato y estilo, no conocimiento nuevo, por lo que puede alucinar y cometer errores aritméticos o factuales.
- El propio autor lo declara no apto para producción ni para respuestas factuales o de seguridad crítica.
- Idiomas: mayoritariamente inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Contexto: la longitud máxima de entrenamiento fue de 1024 tokens, lo que limita la coherencia en conversaciones largas o documentos extensos.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo base pequeño, es probable que reproduzca sesgos presentes en los datos de entrenamiento originales y del dataset de SFT.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo experimental sin garantías, su uso comercial no está recomendado por el autor.
- No hay resultados de benchmarks ni evaluación cuantitativa, por lo que no es posible comparar su rendimiento de forma objetiva.
- El campo de pérdida final de entrenamiento quedó sin rellenar en la model card (`<fill in from your run>`), lo que impide verificar la convergencia del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biswadeep2004/qwen0.6-base-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de SFT: https://huggingface.co/datasets/banghua/DL-SFT-Dataset
- Librería TRL: https://github.com/huggingface/trl
- Librería transformers: https://github.com/huggingface/transformers
