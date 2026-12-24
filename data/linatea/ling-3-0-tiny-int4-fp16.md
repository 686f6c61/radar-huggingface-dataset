# LinaTea/Ling-3.0-Tiny-INT4-FP16

## Resumen

Ling-3.0-Tiny-INT4-FP16 es un checkpoint cuantizado en INT4 con escalas FP16 (formato W4A16) del modelo inclusionAI/Ling-3.0-tiny, publicado por el usuario LinaTea en Hugging Face. No es un modelo entrenado desde cero, sino una conversión del modelo base Ling-3.0-tiny a un formato empaquetado de 4 bits que reduce el espacio en disco a unos 5,2 GB y que incorpora una capa de QAT (entrenamiento con cuantización simulada) a escala reducida sobre el camino de atención MLA y sobre las capas lineales.

El modelo base pertenece a la familia BailingMoE3 (arquitectura `bailing_hybrid`) con 7.900 millones de parámetros totales y aproximadamente 1.300 millones activos por token, con una ventana de contexto de 131.072 tokens y soporte para inglés y chino. La investigación asociada a este repositorio es la de demostrar el empaquetado de pesos INT4 con escalas FP16 y la cuantización Q4_0 del KV cache en atención MLA, algo no trivial dado que las capas KDA mantienen un estado recurrente que no se trata como KV.

Es relevante ahora porque permite desplegar un modelo MoE de 7,9 mil millones de parámetros en GPUs de consumo con memoria muy ajustada, a cambio de un código de carga personalizado y de una validación de calidad todavía limitada a pruebas de humo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoE3 (`bailing_hybrid`): 24 capas, 18 KDA + 6 MLA, MoE |
| Parametros totales | 7,9 mil millones (7.9B) |
| Parametros activos | ~1.300 millones (~1.3B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | INT4 con signo (W4A16, grupo 32) en 9.066 capas lineales; escalas FP16; cuantizacion Q4_0 en KV cache MLA; tensores no cuantizados en FP16 |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | MIT |
| Formato de pesos | `model_int4.safetensors` (pesos empaquetados: `.qweight` uint8 y `.weight_scale` fp16), mas codigo remoto personalizado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido con 24 capas, de las cuales 18 usan KDA (atención lineal recurrente) y 6 usan MLA (atención multicabeza latente). El checkpoint publicado solo almacena los pesos empaquetados: 9.066 tensores `.qweight` en uint8 y 9.066 tensores `.weight_scale` en fp16, con empaquetado de dos valores INT4 con signo por byte (nibble bajo para índice K par, nibble alto para índice K impar) y grupo de cuantización de tamaño 32 sobre la dimensión de entrada. No existe copia FP16/BF16 de las capas cuantizadas en el repositorio. Los tensores no cuantizados (embeddings, `lm_head`, normalizaciones, router MoE, convoluciones KDA/A_log/dt_bias y normalizaciones MLA) se guardan en FP16.

El entrenamiento consiste en un QAT de escala muy reducida: 32 pasos, secuencia de 128 tokens, batch size 1, optimizador Adafactor con `lr=1e-5`, gradient checkpointing, precisión FP16 y una única RTX 6000D de 85 GiB, con un coste de aproximadamente 212 segundos. El corpus de QAT se muestreó de archivos de código Python del entorno miniconda local (64 fragmentos de entrenamiento y 12 de evaluación).

En concreto, existieron dos mecanismos: W4A16 QAT, que envuelve las 9.066 capas lineales (salvo `lm_head`) con una cuantización falsa de INT4 con signo, grupo 32, escala FP16 y STE, manteniendo los pesos maestros en FP16; y Q4_0 KV QAT, que modificó la ruta de atención MLA para cuantizar K/V con el mismo esquema. Las capas KDA, por usar estado recurrente, no se trataron como KV.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y resolución de tareas de código y matemáticas heredadas del modelo base.
- Soporte de tool calling y function calling (propio del modelo base).
- Operación como agente con razonamiento en múltiples pasos.
- Ventana de contexto de 131.072 tokens que permite procesar documentos largos y mantener conversaciones extensas.
- Capacidad de cuantización del KV cache MLA a Q4_0 para reducir la huella de memoria durante la inferencia.
- No incluye capacidades de visión ni audio.

## Casos de uso

- Atención al cliente multi-turno: la ventana de 131.072 tokens permite conservar historiales largos y referencias a conversaciones previas en inglés o chino, con un coste de KV reducido gracias a la cuantización Q4_0.
- Generación de código en entornos con VRAM limitada: el modelo puede desplegarse en GPUs de consumo de 12–16 GB con la cuantización INT4, adecuado para tareas de autocompletado y generación asistida en estaciones de desarrollo.
- Evaluación de pipelines de cuantización: el repositorio incluye `quant_config.json`, `validation_report.json` y scripts de carga, lo que lo convierte en un banco de pruebas para validar la metodología W4A16 con escalas FP16 en modelos MoE con atención híbrida.
- Servidores de inferencia offline sin acceso a Hugging Face Hub: el loader soporta `USE_HUB_KERNELS=0` para evitar descargas en tiempo de ejecución, útil en entornos aislados o de alta seguridad.
- Procesamiento de documentos largos: análisis de informes extensos o transcripciones de más de 100.000 tokens, manteniendo la coherencia entre secciones.
- Despliegue educativo o de investigación: la licencia MIT y el tamaño compacto facilitan experimentos académicos con arquitecturas MoE híbridas sin requerir clústeres.

## Benchmarks y rendimiento

Los datos proporcionados corresponden a perplejidad medida localmente, no a benchmarks oficiales de instrucción como MMLU o HumanEval.

Principio de cross-entropy por token sobre 12 fragmentos retenidos de 128 tokens en Python (1.536 tokens):

| Configuracion | Loss | PPL | Delta vs FP16 base |
|---|---:|---:|---:|
| FP16 base | 2.0258 | 7.582 | — |
| W4A16 PTQ | 2.0838 | 8.035 | +0.0580 |
| W4A16 PTQ + Q4_0 KV | 2.0741 | 7.957 | +0.0483 |
| W4A16 QAT + Q4_0 KV (evaluacion en proceso) | 2.0757 | 7.970 | +0.0499 |
| W4A16 QAT + Q4_0 KV (checkpoint empaquetado recargado con `load_int4.py`, atención eager) | 2.0422 | 7.708 | +0.0164 |

WikiText-2, test slice de 16.384 tokens (32 fragmentos de 512 tokens):

| Configuracion | Loss | PPL | Delta vs FP16 base |
|---|---:|---:|---:|
| FP16 base | 2.7002 | 14.883 | — |
| Packed W4A16 QAT, FP16 KV | 2.7107 | 15.040 | +0.0105 loss / +1.05% PPL |
| Packed W4A16 QAT, Q4_0 KV | 2.7199 | 15.179 | +0.0197 loss / +1.99% PPL |

El autor advierte que la evaluación de 1.536 tokens es ruidosa y que las diferencias entre configuraciones pueden quedar dentro del margen de error de esta prueba de humo.

## Requisitos de hardware

- VRAM estimada de inferencia: el repositorio ocupa 5,2 GB; con pesos INT4 activados y KV cache FP16 debe caber en GPUs de 8–12 GB para contextos cortos, creciendo con la longitud del contexto.
- GPU recomendadas: cualquier GPU con soporte FP16 y al menos 8–12 GB para contextos cortos; para aprovechar la ventana completa de 131.072 tokens serían necesarias GPUs con 40+ GB (A100, H100) o cuantizar el KV cache a Q4_0 como recomienda el autor.
- Compatible con GPU de consumo: sí, probablemente en RTX 3060 12 GB, RTX 4070 Ti y superiores para contextos moderados; el autor indica que el QAT se ejecutó en una única RTX 6000D de 85 GiB para el entrenamiento, no para la inferencia.
- Opciones de despliegue: el repositorio proporciona `load_int4.py` para Hugging Face `transformers` con código remoto; no se ha validado con vLLM, llama.cpp u Ollama, que no soportan este empaquetado INT4 personalizado de forma nativa.
- Latencia y throughput: no disponibles. El modelo requiere atención `eager`, lo que reduce el rendimiento frente a SDPA o FlashAttention.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Disponibilidad | Formato |
|---|---:|---:|---|---|---|
| Ling-3.0-Tiny-INT4-FP16 (este) | 7,9B / 1,3B | 131.072 | MIT | Hugging Face (comunidad) | INT4 empaquetado + FP16 |
| inclusionAI/Ling-3.0-tiny (base) | 7,9B / 1,3B | 131.072 | MIT | Hugging Face | BF16/FP16 |
| Otros MoE 7B–8B cuantizados | no disponible | no disponible | no disponible | Hugging Face | no disponible |

Comparativa limitada a los datos disponibles; el autor no ofrece comparación con otros modelos.

## Limitaciones y advertencias

- El QAT es de escala muy reducida (32 pasos, secuencia de 128, corpus de código Python local); no constituye una recuperación general de calidad de instrucción, y el autor recomienda evaluación downstream.
- La evaluación publicada se limita a perplejidad en 1.536 tokens de Python y en 16.384 tokens de WikiText-2; no hay benchmarks de instrucción, razonamiento o código.
- Riesgo de alucinación y sesgos heredados del modelo base, no mitigados por la cuantización.
- Solo inglés y chino; no está verificado el comportamiento en castellano.
- Licencia MIT del checkpoint, heredada del modelo base; verificar términos adicionales del modelo inclusionAI/Ling-3.0-tiny.
- No existe copia BF16/FP16 de las capas cuantizadas en el checkpoint; la reconstrucción requiere el código `load_int4.py` incluido.
- La atención debe ejecutarse en modo `eager` por compatibilidad con el QAT; el uso de SDPA o FlashAttention puede degradar la calidad.
- La cuantización Q4_0 del KV cache MLA debe reproducirse en inferencia (grupo 32, INT4 con signo) para igualar el comportamiento de entrenamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de terceros no auditado en producción.
- En entornos sin red, hay que definir `USE_HUB_KERNELS=0` o `use_kernels=False` para evitar intentos de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/LinaTea/Ling-3.0-Tiny-INT4-FP16
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
