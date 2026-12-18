# LinOP888/Qwen4-35B-A3B-v26

## Resumen

Qwen4-35B-A3B-v26 es una cuantización personalizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario LinOP888. Se trata de un artefacto derivado (relación `quantized` respecto al modelo base) que convierte los pesos en formato BF16 originales a un formato propietario denominado `.v26`, de 26 niveles de cuantización (5 bits empaquetados por código) con escalas en fp16 por grupo de 64 elementos.

El objetivo del autor es reducir drásticamente el peso en disco del modelo base: pasa de 111,04 GB de pesos BF16 descargados por streaming a un repositorio de 38,3 GB (35,68 GiB), con un presupuesto efectivo de 5,520 bits por peso sobre el total del modelo. La cuantización se aplica únicamente a los bloques de decoder (40 capas) y a la tabla PLE (ngram embedding), excluyendo la torre de visión y el módulo MTP; router, norm, embedding y lm_head se conservan en BF16 sin cuantizar.

El modelo base es un MoE de la familia Qwen4 con 35B de parámetros nominales, aunque el recuento real asciende a unos 55,52B al incluir la tabla PLE de aproximadamente 20,50B parámetros. Es relevante para quienes necesitan ejecutar un MoE de gran tamaño en hardware con memoria limitada, pero con la advertencia de que el formato es propietario y no es directamente cargable por frameworks de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (decoder de 40 capas) con PLE (ngram embedding); torre de visión y MTP excluidos de la cuantización |
| Parametros totales | 55,52B (según model card; el nombre comercial indica 35B) |
| Parametros activos | No disponible (el modelo base es MoE A3B, pero la model card no detalla el reparto exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato propietario `.v26`: 26 niveles (code 0–25), 5 bits empaquetados (8 codes = 5 bytes) + escalas fp16 por grupo de 64; 5,250 bits/peso en el subconjunto cuantizado, 5,520 bits/peso global |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.v26` (propietario, magic `V26Q`) y `.raw` (bytes safetensors sin empaquetar); no es GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino una conversión de cuantización post-entrenamiento (PTQ) del modelo base Qwen/Qwen4-35B-A3B. El proceso descargó 111,04 GB de pesos BF16 por streaming, tensor a tensor, y aplicó cuantización de 26 niveles a los bloques de atención, expertos, shared expert y PLE. Los tensores de router, norm, embedding y lm_head se mantuvieron en BF16 original. El resultado son 1102 tensores (520 en formato v26 y 582 en raw) que ocupan 38,31 GB.

La innovación técnica principal es el propio formato `.v26`: un header JSON con nombre, forma, tamaño de grupo (64) y niveles, seguido de códigos de 5 bits empaquetados y escalas fp16 por grupo a lo largo de la última dimensión (0,25 bits/peso adicionales). El autor proporciona `v26_tools.py`, que solo depende de numpy, para verificar y dequantizar los archivos. No se documenta el dataset de entrenamiento ni procesos de RLHF/DPO, ya que se trata de una cuantización y no de un entrenamiento.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se detallan en la model card.
- Código y matemáticas: no disponible de forma explícita en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: la model card menciona que el modelo base incluye torre de visión y MTP, pero ambos quedan excluidos de la cuantización y no se incluyen en este artefacto.

## Casos de uso

- Investigación sobre cuantización de MoE: el formato `.v26` y las métricas de error (rel_mse mediano 0,00846, máximo 0,00921) sirven como caso de estudio para evaluar esquemas de 5 bits con escalas por grupo en modelos MoE de gran tamaño.
- Almacenamiento y distribución de modelos en entornos con ancho de banda limitado: reduce el peso de 111 GB a 38,3 GB, lo que facilita la transferencia y el archivado del modelo base.
- Experimentación con dequantización selectiva: los scripts `v26_tools.py` permiten cargar tensores individuales y comparar su comportamiento frente al BF16 original en tareas concretas.
- Validación de integridad de artefactos: el manifest con sha256 por tensor y las herramientas de verificación permiten auditar la conversión y detectar corrupciones, como los dos archivos reparados durante la publicación.
- Desarrollo de kernels o cargadores personalizados: al no ser compatible con GGUF ni safetensors estándar, el formato sirve como base para implementar un loader propio en frameworks de inferencia.
- Benchmarking de precisión de cuantización: comparar la perplejidad del modelo dequantizado frente al BF16 original en dominios específicos, aunque la propia model card advierte que la cuantización del PLE no está validada con ppl.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo reporta métricas de error de cuantización: rel_mse mediano de 0,00846, media ponderada de 0,00834 y máximo de 0,00921 (RMS relativo aproximado del 9,1%) sobre los 520 tensores v26. También cita un Δppl de +3,10% de un experimento previo (EP06) que solo cuantizaba atención y expertos, con un alcance distinto al de este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 38,3 GB en disco; en memoria, el modelo dequantizado a BF16 requeriría del orden de 111 GB, mientras que una carga en el formato `.v26` con dequantización bajo demanda podría situarse en torno a 40 GB, aunque no se documenta un runtime de inferencia.
- GPU recomendadas: no disponible; el formato propietario no es compatible con frameworks estándar, por lo que no hay guías de despliegue.
- Cabe en GPU de consumo: no disponible; 38,3 GB supera la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB), por lo que requeriría múltiples GPU o memoria del sistema.
- Opciones de despliegue: no compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa; solo se proporciona `v26_tools.py` para verificación y dequantización con numpy.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-v26 (este) | 55,52B (35B nominales) | No disponible | `.v26` propietario + `.raw` | Apache 2.0 | Hugging Face, 38,3 GB |
| Qwen/Qwen4-35B-A3B (base) | 55,52B (35B nominales) | No disponible | BF16 safetensors | Apache 2.0 | Hugging Face, 111,04 GB |
| Cuantizaciones GGUF de Qwen4-35B-A3B | 35B nominales | No disponible | GGUF | Apache 2.0 | No disponible en la información proporcionada |

La comparativa se limita al modelo base, ya que no se dispone de datos sobre otras cuantizaciones publicadas de este mismo modelo. La diferencia principal frente al base es el tamaño (38,3 GB frente a 111,04 GB) y la compatibilidad: el base usa safetensors estándar y el artefacto v26 requiere herramientas propias.

## Limitaciones y advertencias

- El formato `.v26` es propietario y no puede cargarse directamente en vLLM, llama.cpp, Ollama, TGI ni otros frameworks de inferencia habituales.
- La cuantización del PLE no está validada con perplejidad; la model card lo advierte explícitamente.
- El error de cuantización es notable: rel_mse máximo de 0,00921 (RMS relativo aproximado del 9,1%), lo que puede degradar tareas sensibles a la precisión numérica.
- Durante la publicación se detectaron dos archivos corruptos (`layers.18.mlp.experts.gate_up_proj` y `layers.29.mlp.experts.down_proj`) que fueron reparados; conviene ejecutar `v26_tools.py verify --sha256` tras la descarga.
- Los scripts originales de conversión (`convert_v26.py`, `verify_v26.py`) dependen de módulos no incluidos en el repositorio; solo `v26_tools.py` es autónomo.
- El repositorio tiene 0 descargas y 0 likes, y no hay pipeline declarado ni idiomas documentados, lo que indica que es un artefacto experimental sin validación comunitaria.
- La torre de visión y el módulo MTP del modelo base quedan excluidos, por lo que este artefacto no soporta capacidades multimodales ni de decodificación especulativa.
- Licencia Apache 2.0: permite uso comercial, pero el formato propietario y la ausencia de runtime dificultan su adopción en producción sin trabajo de integración adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LinOP888/Qwen4-35B-A3B-v26
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de verificación y dequantización: `v26_tools.py` (incluida en el repositorio)
- Manifest de tensores: `manifest.jsonl` (incluido en el repositorio)
- Log de verificación sha256: `verify_sha256.log` (incluido en el repositorio)
