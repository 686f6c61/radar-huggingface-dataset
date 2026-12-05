# mumumedia/stable-audio-3-medium-mlx-int8

## Resumen

Stable Audio 3 Medium para MLX es una conversión del modelo de generación de audio y música Stable Audio 3 Medium de Stability AI, empaquetada por Mu Mu Media Ltd para su ejecución local en Macs con Apple Silicon mediante el framework MLX. El repositorio contiene una cuantización de 8 bits de los pesos lineales del transformador de difusión (DiT-Medium), mientras que el autoencoder SAME-L y el codificador de texto T5Gemma se mantienen en FP32 y FP16 respectivamente, sin alteraciones respecto al lanzamiento oficial.

El modelo resuelve la generación de audio condicionada por texto (text-to-audio) en dispositivos de consumo, evitando la dependencia de GPUs dedicadas o servicios en la nube. Está pensado para integrarse en aplicaciones de música en dispositivo, como la app de Mu Mu Media, y es relevante porque demuestra la viabilidad de ejecutar un pipeline completo de difusión de audio (codificador de texto, DiT y autoencoder) en memoria unificada de Apple Silicon con un tamaño de repositorio de 5,5 GB.

La arquitectura subyacente combina un transformador de difusión (DiT-Medium) con un autoencoder SAME-L y el codificador de texto T5Gemma. La licencia es la Stability AI Community License, con restricciones para uso comercial según el volumen de ingresos de la organización. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT-Medium (transformador de difusión) + autoencoder SAME-L + codificador de texto T5Gemma |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (MLX affine, group size 64) en pesos lineales del DiT; FP16/FP32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Stability AI Community License (modelo base); Gemma Terms of Use (T5Gemma) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de difusión para audio compuesto por tres componentes. El DiT-Medium es un transformador de difusión que opera sobre representaciones latentes; en esta conversión, sus pesos lineales con anchura de entrada múltiplo de 64 (fuera del conditioner) se cuantizan con cuantización afín de MLX a 8 bits con group size 64, mientras que los tensores unidimensionales se almacenan en FP32 y el resto en FP16. El autoencoder SAME-L, que codifica y decodifica entre audio y espacio latente, se mantiene en FP32 sin cambios (1,70 GB por cada mitad, encoder y decoder). El codificador de texto T5Gemma, en FP16, procesa las indicaciones textuales y cuenta con su propio tokenizer (0,57 GB).

La conversión parte del lanzamiento oficial en MLX de Stability AI (`stabilityai/stable-audio-3-optimized`, carpeta `MLX/`, revisión `08c64b96b1e59942aade69759f60fb88c58c90c4`). SAME-L y T5Gemma se convirtieron de `.npz` a `.safetensors` conservando nombres y dtypes de los tensores. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de audio y música condicionada por texto (text-to-audio).
- Pipeline completo en dispositivo: codificación de texto, difusión latente y decodificación de audio.
- Ejecución optimizada para Apple Silicon mediante MLX, con cuantización INT8 del DiT para reducir huella de memoria.
- Componentes separados y versionados con SHA-256 en `manifest.json`, lo que facilita la verificación de integridad.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aplicaciones de música en dispositivo: integración del pipeline completo en una app de macOS o iOS con Apple Silicon, generando clips musicales a partir de descripciones textuales sin conexión a la nube, aprovechando la cuantización INT8 del DiT para reducir el uso de memoria unificada.
- Prototipado de bandas sonoras: generación rápida de fragmentos musicales para vídeo, podcasts o juegos en un Mac de desarrollo, con la ventaja de que el modelo corre localmente y no requiere cuotas de API.
- Investigación en generación de audio: uso del repositorio como base reproducible para experimentar con cuantización, ya que incluye manifiesto de hashes y separación clara de componentes.
- Evaluación de MLX frente a otros runtimes: comparación del rendimiento de un pipeline de difusión de audio en MLX con implementaciones en PyTorch o GGUF, útil para decidir la pila de despliegue en macOS.
- Generación de variaciones musicales en herramientas creativas: integración en editores de audio que necesiten producir borradores rápidos condicionados por texto, con la ventaja de que el autoencoder en FP32 preserva la calidad de reconstrucción.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local, los prompts y el audio generado no salen del dispositivo, lo que encaja en flujos de trabajo con datos sensibles o en investigación con contenido licenciado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 5,5 GB; la inferencia requiere cargar el DiT cuantizado (1,56 GB), el decoder SAME-L (1,70 GB), el encoder SAME-L (1,70 GB) y T5Gemma (0,57 GB), por lo que se recomienda al menos 8-16 GB de memoria unificada libre para acomodar pesos y activaciones.
- GPU recomendadas: Apple Silicon con MLX (series M1, M2, M3, M4 y superiores). No está pensado para GPUs NVIDIA ni AMD en este formato.
- Cabe en equipos de consumo: sí, en Macs con Apple Silicon y memoria unificada suficiente; no aplica a GPUs de consumo tipo RTX.
- Opciones de despliegue: MLX (librería `mlx`), con los pesos en safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mumumedia/stable-audio-3-medium-mlx-int8 | no disponible | no disponible | safetensors (MLX, INT8) | Stability AI Community License | Hugging Face |
| stabilityai/stable-audio-3-optimized | no disponible | no disponible | MLX (oficial) | Stability AI Community License | Hugging Face |
| Stable Audio 3 Medium (original) | no disponible | no disponible | no disponible | Stability AI Community License | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Stability AI Community License permite uso gratuito para investigación y uso no comercial, y uso comercial solo para individuos u organizaciones con ingresos anuales inferiores a 1 millón de dólares, con registro obligatorio ante Stability AI. Es imprescindible revisar los términos completos y la Acceptable Use Policy.
- El componente T5Gemma está sujeto además a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, lo que añade restricciones adicionales.
- El autor declara no estar afiliado ni respaldado por Stability AI ni por Google.
- La cuantización INT8 del DiT puede introducir degradación en la calidad del audio respecto al modelo original en FP16/FP32; no se documentan métricas de dicha degradación.
- Solo funciona en Apple Silicon con MLX; no es portable a otras plataformas sin reconversión.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- Verificar la integridad de los pesos mediante `manifest.json` (SHA-256) antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mumumedia/stable-audio-3-medium-mlx-int8
- Modelo base oficial en MLX: https://huggingface.co/stabilityai/stable-audio-3-optimized
- MLX (framework): https://github.com/ml-explore/mlx
- Stability AI Acceptable Use Policy: https://stability.ai/use-policy
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Licencia del modelo (LICENSE.md) y avisos (NOTICE): disponibles en el propio repositorio
