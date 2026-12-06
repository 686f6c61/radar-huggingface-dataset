# Lucasgitguy-co/Kev-Improved-0.8B-MLX

## Resumen

Kev-Improved-0.8B-MLX es la conversión al formato MLX de Kev-Improved-0.8B, un modelo de decisión de 0,8 mil millones de parámetros desarrollado por el usuario Lucasgitguy-co. No se trata de un modelo de lenguaje generativo convencional, sino de un adaptador LoRA entrenado sobre una arquitectura personalizada, orientado a tareas de decisión y clasificación. La model card lo etiqueta explícitamente como "decision-model" y "failed-gate", lo que sugiere que el entrenamiento no superó los criterios de validación previstos por el autor.

El repositorio contiene únicamente los tensores entrenados en contenedores sin pérdida (nombres, formas y dtypes originales, con verificación SHA-256 de cada tensor registrada en `parameters.json`). El tamaño del repo es de 0,0 GB, lo que confirma que se distribuyen solo los pesos del adaptador y no un modelo completo con tokenizador y configuración de inferencia estándar.

Su relevancia es limitada para uso general: la arquitectura es personalizada y las herramientas habituales de inferencia (llama.cpp, Ollama, mlx-lm) no pueden ejecutarlo directamente. Para cargarlo es necesario usar el script `tensor_export.py` incluido y el código del proyecto alojado en GitHub, lo que lo convierte en un artefacto de investigación más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (no transformer estándar; adaptador LoRA sobre red propia) |
| Parametros totales | 0,8B (según denominación del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen tensores en dtypes originales; existe variante GGUF en repo separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores MLX de tensores (arrays MLX y state dict de PyTorch vía `tensor_export.py`); variante GGUF en repo aparte |

## Arquitectura y entrenamiento

La arquitectura es explícitamente personalizada según la model card, y el modelo se distribuye como un adaptador LoRA (etiqueta "lora") entrenado sobre el modelo base Lucasgitguy-co/Kev-Improved-0.8B. No se especifica en la información disponible si la red subyacente es un transformer, un SSM o un híbrido; la model card solo indica que "llama.cpp, Ollama y mlx-lm cannot run them directly", lo que descarta las arquitecturas estándar soportadas por esas herramientas.

No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La etiqueta "failed-gate" sugiere que el modelo no superó una puerta de calidad o validación durante el entrenamiento. El autor remite a `calibration/README.md` y al directorio `training/` del repositorio de GitHub para obtener detalles sobre calibración, entrenamiento y fine-tuning, así como a la herramienta `lvw-calibrate`.

## Capacidades

- Modelo de decisión: orientado a tareas de clasificación o selección, no a generación de texto libre.
- Adaptador LoRA: los pesos distribuidos son los tensores del adaptador, no un modelo generativo completo.
- Exportación a PyTorch: `torch_state()` permite obtener un state dict para la red original.
- Exportación a MLX: `load_weights()` devuelve arrays MLX nativos para ejecución en Apple Silicon.
- Variante GGUF disponible en repositorio separado para otros entornos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión ni audio.

## Casos de uso

- Investigación de arquitecturas personalizadas: cargar los tensores con `tensor_export.py` y el código del proyecto para estudiar el diseño de la red y el adaptador LoRA.
- Reproducción de experimentos de calibración: usar `lvw-calibrate` junto con `calibration/README.md` para replicar el proceso de calibración del autor.
- Fine-tuning sobre el adaptador: el directorio `training/` documenta cómo continuar el entrenamiento, útil para experimentar con variantes del modelo de decisión.
- Evaluación comparativa de formatos: contrastar la variante MLX con la GGUF y la original para medir diferencias de precisión y velocidad en distintas plataformas.
- Despliegue en Apple Silicon: usar los arrays MLX para inferencia local en Macs con chip M-series, aprovechando la integración nativa de MLX.
- Auditoría de integridad de pesos: verificar los SHA-256 de cada tensor contra `parameters.json` para validar que la conversión es sin pérdida.
- Estudio de fallos de entrenamiento: analizar el caso "failed-gate" como ejemplo de modelo que no superó los criterios de validación, útil en docencia o investigación sobre pipelines de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un adaptador LoRA de 0,8B, la huella es reducida, pero depende de la red base completa.
- GPU recomendadas: no disponible. La variante MLX está pensada para Apple Silicon (chips M1/M2/M3/M4); la variante GGUF podría ejecutarse en GPU NVIDIA o CPU según el backend.
- Cabe en GPU consumer: probablemente sí por el tamaño (0,8B), pero no confirmado por el autor.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni mlx-lm de forma directa. Requiere `tensor_export.py` y el código del proyecto en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El modelo emplea una arquitectura personalizada y un formato de distribución no estándar (contenedores de tensores LoRA), por lo que no existen alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta "failed-gate" indica que el modelo no superó la validación de calidad del autor; no se recomienda su uso en producción.
- Arquitectura personalizada: no funciona con las herramientas estándar de inferencia (llama.cpp, Ollama, mlx-lm, vLLM, TGI).
- Requiere código específico del proyecto (`tensor_export.py` y el repositorio de GitHub) para cargar los pesos.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por terceros.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la falta de documentación y de validación desaconseja cualquier uso en producción.
- El tamaño del repo (0,0 GB) y la ausencia de pipeline sugieren que no se incluyen tokenizador ni configuración de inferencia listos para usar.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-MLX
- Repositorio Hugging Face (original): https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B
- Repositorio Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-GGUF
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/kev-improved
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
