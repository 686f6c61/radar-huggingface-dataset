# iamtatsuki05/lenslapse-onnx

## Resumen

LensLapse ONNX es un repositorio de checkpoints en formato ONNX diseñado para alimentar LensLapse, un visor interactivo de logit-lens que muestra cómo cambian las predicciones de siguiente token de un modelo de lenguaje a lo largo de sus capas y de sus pasos de entrenamiento. Lo desarrolla el usuario iamtatsuki05 y su propósito no es la inferencia generativa en producción, sino la interpretabilidad y el estudio de la dinámica de entrenamiento: cada checkpoint expone el backbone y la lente de proyección por separado.

El repositorio agrupa 11 familias de modelos decoder-only de distintos tamaños y arquitecturas: Pythia 14M, 70M y 160M con 20 checkpoints log-espaciados cada una, tres suites multilingües con checkpoints intermedios (MAP-Neo 250M, Aquila 135M y BLOOM 560M) y cinco directorios de checkpoint único con los pesos finales de GPT-2, SmolLM2 135M, Qwen3 0.6B, OPT 125M y Gemma 3 270M. El tamaño total del repositorio es de 32,2 GB.

Su relevancia radica en que empaqueta en fp16 ONNX una interfaz uniforme para aplicar la logit lens a cualquier capa intermedia, cubriendo arquitecturas con RMSNorm estilo Llama, LayerNorm estilo GPT-2 y el RMSNorm con pesos más uno de Gemma 3, lo que permite ejecutar el análisis directamente en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer; GPT-NeoX (Pythia), Llama-style RMSNorm (MAP-Neo, Aquila, SmolLM2, Qwen3), GPT-2-style LayerNorm (GPT-2, BLOOM, OPT), Gemma-style RMSNorm (Gemma 3) |
| Parametros totales | Variable por suite: 14M, 70M, 125M, 135M, 160M, 250M, 270M, 560M y 0.6B |
| Parametros activos | No disponible (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Multilingue (etiqueta del repositorio); no se detallan idiomas concretos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16), dos grafos por checkpoint: `backbone.f16.onnx` y `lens.f16.onnx` |

## Arquitectura y entrenamiento

Cada subdirectorio `step{N}/` contiene dos grafos ONNX. El backbone recibe `input_ids` y `attention_mask` y devuelve el flujo residual previo a la normalización final con forma `[L+1, B, T, H]`, es decir, la salida del embedding y de cada bloque transformer. La lente recibe `hidden [N, H]` y produce `logits [N, V]` aplicando la normalización final y el unembedding. Aplicar la lente a una capa intermedia calcula la logit lens; aplicarla a la capa final reproduce la distribución de salida del modelo.

El exportador (`src/lenslapse/arch.py`) inspecciona de forma genérica la pila de decodificadores, la normalización final y el unembedding, sin asumir el layout GPT-NeoX de Pythia, y verifica una aserción de paridad por checkpoint. Los ejes de pasos de entrenamiento son: Pythia con 20 pasos en `{0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1000, 2000, 4000, 8000, 16000, 32000, 64000, 128000, 143000}`; MAP-Neo 250M con 8 checkpoints expresados en millones de tokens acumulados; Aquila 135M con 6 checkpoints de la fase de pretrain; BLOOM 560M con 8 pasos `global_step`; y un único `step0` con pesos finales para GPT-2, SmolLM2, Qwen3, OPT y Gemma 3. No se documentan datos de entrenamiento propios ni fases de RLHF o DPO: los pesos provienen de los modelos base publicados.

## Capacidades

- Visualización de logit lens capa a capa sobre la distribución de siguiente token.
- Seguimiento de la evolución de predicciones a lo largo de pasos de entrenamiento en las suites con checkpoints intermedios.
- Exportación ONNX ejecutable en navegador mediante el visor LensLapse.
- Cobertura de múltiples familias de decodificadores: GPT-NeoX, Llama-style RMSNorm, GPT-2-style LayerNorm y Gemma-style RMSNorm.
- Soporte multilingüe en las suites MAP-Neo, Aquila y BLOOM (según la etiqueta del repositorio).
- No es un modelo para generación de texto en producción, tool calling ni razonamiento de agentes; su función es de análisis e interpretabilidad.

## Casos de uso

- Investigación en interpretabilidad: aplicar la lente a capas intermedias para estudiar en qué profundidad emerge una predicción concreta, usando los grafos separados de backbone y lente.
- Estudio de la dinámica de entrenamiento: comparar la misma consulta en los 20 checkpoints de Pythia para observar cómo evoluciona la distribución de siguiente token desde el paso 0 hasta 143000.
- Análisis multilingüe comparado: usar las suites MAP-Neo, Aquila y BLOOM para contrastar la formación de representaciones en modelos entrenados con vocabularios y datos no ingleses.
- Docencia y divulgación: el visor en navegador permite mostrar de forma interactiva cómo un transformer construye su predicción, sin necesidad de infraestructura GPU.
- Validación de pipelines de exportación: los directorios de checkpoint único (GPT-2, SmolLM2, Qwen3, OPT, Gemma 3) sirven para probar el conversor ONNX frente a nuevas familias de decodificadores.
- Auditoría de modelos base pequeños: inspeccionar la paridad entre la lente aplicada a la capa final y la distribución real del modelo, usando las métricas de paridad registradas en `manifest.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta métricas de paridad de exportación por checkpoint en los ficheros `manifest.json`, sin valores concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: variable según la suite. Los backbones van de ~16 MB (Pythia 14M) a ~1197 MB (Qwen3 0.6B) en fp16; las lentes de ~13 MB a ~514 MB (BLOOM 560M).
- Al ser grafos ONNX en fp16, la inferencia puede ejecutarse en CPU y en navegador mediante ONNX Runtime Web.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para las suites pequeñas, y las suites de 560M y 0.6B caben holgadamente en 8 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador) y el propio visor LensLapse; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LensLapse ONNX (este repo) | 14M a 0.6B (multi-suites) | No disponible | Checkpoints ONNX para logit lens | Apache 2.0 | Hugging Face, 32,2 GB |
| Pythia (EleutherAI) | 14M a 12B | 2048 | Modelos base con checkpoints de entrenamiento | Apache 2.0 | Hugging Face |
| SmolLM2 135M | 135M | No disponible en esta ficha | Modelo base pequeno | Apache 2.0 | Hugging Face |
| Qwen3 0.6B | 0.6B | No disponible en esta ficha | Modelo base pequeno | Apache 2.0 | Hugging Face |

La diferencia clave frente a los modelos base es que LensLapse ONNX no busca rendimiento generativo, sino exponer la lente de proyección y los checkpoints intermedios en un formato uniforme y ejecutable en navegador.

## Limitaciones y advertencias

- No es un modelo para generación en producción: la interfaz está pensada para logit lens, no para chat ni agentes.
- Los datos de contexto, idiomas concretos y benchmarks no están disponibles en la información proporcionada.
- El repositorio ocupa 32,2 GB, lo que puede ser un obstáculo para descargas en entornos con ancho de banda limitado.
- Solo cinco de las once suites incluyen checkpoints intermedios; el resto únicamente trae los pesos finales, por lo que no permiten estudiar la evolución temporal.
- La suite de Aquila omite la fase de annealing para mantener monótono el eje de pasos, lo que limita el análisis de esa fase.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base subyacentes pueden tener condiciones propias que conviene revisar.
- Al ser checkpoints de modelos pequeños (14M a 0.6B), su calidad predictiva es limitada y no representa el comportamiento de modelos de mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/lenslapse-onnx
- Paper (AACL 2026 Demo): https://aclanthology.org/2026.aacl-demo.9/
- Codigo (GitHub): https://github.com/iamtatsuki05/lenslapse
- PyPI: https://pypi.org/project/lenslapse/
- Documentacion: https://lenslapse.iamtatsuki05.com/docs/
- Pagina del proyecto: https://lenslapse.iamtatsuki05.com/about/
- Demo en video (YouTube): https://www.youtube.com/watch?v=OBnvG9Ru3j8
- Visor LensLapse: https://lenslapse.iamtatsuki05.com/
