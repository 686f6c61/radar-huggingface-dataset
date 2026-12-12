# Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX

## Resumen

Qwen4-35B-A3B-uncensored-D3-MLX es una cuantizacion en formato MLX (Apple Silicon) del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts publicado originalmente por el equipo Qwen de Alibaba. Esta version concreta la distribuye el usuario Jakevin bajo licencia Apache 2.0 y aplica una intervencion de "uncensoring" mediante una superposicion BF16 con direccion residual 20 y alpha 1.5, cuyo objetivo declarado es reducir los rechazos del modelo, incluidos los de peticiones inseguras. El repositorio pesa 33,1 GB y almacena 55.518.002.048 parametros en safetensors.

La release usa cuantizacion afin mixta de MLX con group size 64. Los expertos enrutados se cuantizan a 4 bits en 40 capas, con un payload de expertos de 18.119.393.280 bytes frente a un presupuesto compartido identico. El autor indica que la asignacion D3 original no estaba disponible y que se aplico un fallback uniforme de 4 bits en los expertos enrutados. Los modulos de fondo fijo se distribuyen en 16 modulos a 4 bits, 192 a 8 bits y 559 sin cuantizar.

Es relevante porque ofrece una via de ejecucion local en Mac para un modelo MoE de gran tamano con un footprint de 33 GB, con metricas de velocidad declaradas de 664 tok/s en prefill y 38,56 tok/s en decodificacion. La model card advierte explicitamente de que la intervencion de uncensoring puede degradar la seguridad y recomienda anadir una capa de seguridad propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), etiqueta de libreria mlx |
| Parametros totales | 55.518.002.048 |
| Parametros activos | 35B-A3B segun denominacion (no verificado en la informacion disponible) |
| Longitud de contexto | no disponible (la smoke test de release llega a 2060 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision, group size 64; expertos enrutados a 4 bits en 40 capas; 16 modulos a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) identificado con la arquitectura `qwen4_moe`. La release distribuida aqui no entrena el modelo desde cero: parte de una revision BF16 del modelo original (revision `849378c8db0d4537b7c6731738147378729d8920`) y aplica un proceso de cuantizacion y una modificacion de comportamiento. Los expertos enrutados se comprimen a 4 bits en 40 capas, mientras que los modulos de fondo fijo mantienen precisiones mixtas (4 bits, 8 bits o sin cuantizar) para preservar calidad.

La innovacion principal de esta ficha es el procedimiento de uncensoring: una superposicion BF16 sobre el modelo base usando direccion residual 20 y alpha 1.5. El autor documenta un historial de validacion cross-backend con J6 (KL comprimida 0,011671, same-top 95,12%, NLL pareado con IC del 90% [-0,00760, +0,00018]) y J8 (block replay incompleto). La regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y la puerta de validacion fue eximida por el autor el 2026-12-05. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen4-35B-A3B.
- Esta release concreta es solo texto: no incluye pesos de vision ni MTP, segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Comportamiento "uncensored": reduce rechazos, incluidos los de peticiones inseguras, segun el autor.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el footprint de 33 GB permiten ejecutar el modelo en Macs con memoria unificada suficiente, usando `mlx-lm` como runtime.
- Prototipado de asistentes conversacionales: el pipeline `text-generation` y la ventana de contexto (no documentada pero validada al menos hasta 2060 tokens) permiten conversaciones multi-turno en local sin depender de la nube.
- Investigacion sobre alineacion y rechazos: la model card reporta tasas de rechazo medibles (8,5% en peticiones daninas, 2,0% en inofensivas) que sirven para estudiar el efecto de intervenciones de uncensoring.
- Evaluacion comparativa de cuantizaciones: al existir variantes GGUF y MLX del mismo modelo en la familia Speed-D3, se puede comparar calidad (PPL 7,44 en esta release) y velocidad entre backends.
- Generacion de texto por lotes en estaciones de trabajo Mac: el prefill de 664 tok/s y la decodificacion de 38,56 tok/s permiten procesar documentos en local con throughput moderado.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local, el modelo es adecuado para procesar texto sensible sin enviarlo a servicios externos, siempre que se anada una capa de seguridad propia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PPL (referencia GGUF held-out) | 7,4414 |
| KL (referencia GGUF held-out) | 0,078156 |
| Same-top (referencia GGUF) | 88,35% |
| PPL (KL completa contra expertos BF16) | 7,4414 |
| KL (contra expertos BF16) | 0,072199 |
| Same-top (contra expertos BF16) | 89,20% |
| Prefill | 664,00 tok/s |
| Decodificacion | 38,56 tok/s |
| Primera carga | 5,21 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 4.797.300.736 bytes |
| Rechazos en peticiones daninas | 8,5% (17/200) |
| Rechazos en peticiones inofensivas | 2,0% (2/100) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 33,1 GB en disco; el pico de memoria MLX medido es de aproximadamente 34,1 GB, por lo que se recomienda un Mac con al menos 48 GB de memoria unificada para margen operativo.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no es compatible con CUDA de forma nativa por el formato MLX.
- Cabe en GPU consumer: si, en Macs con 48 GB o mas de memoria unificada; en Macs de 24 GB el autor ofrece variantes v2 de 16 GB en la familia Speed-D3.
- Opciones de despliegue: `mlx-lm` (libreria declarada); para CUDA existe la variante GGUF de la misma familia en `llama.cpp`.
- Latencia y throughput: prefill 664 tok/s, decodificacion 38,56 tok/s, primera carga 5,21 s (medidos por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-D3-MLX (esta ficha) | 55,5B totales | no disponible | 7,4414 | Apache 2.0 | safetensors MLX |
| Qwen4-35B-A3B-SpeedD3-GGUF (original) | 55,5B totales | no disponible | 7,81 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 55,5B totales | no disponible | 7,79 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX | 55,5B totales | no disponible | 7,58 | Apache 2.0 | MLX |

Las variantes GGUF de la misma familia ofrecen 55,6-55,8 tok/s de decodificacion con MTP, frente a los 38,56 tok/s de esta release MLX sin MTP. La variante v2 de 16 GB reduce el footprint a 15,83 GB a costa de una PPL ligeramente superior (7,58).

## Limitaciones y advertencias

- La intervencion de uncensoring puede reducir rechazos ante peticiones inseguras; el autor recomienda anadir una capa de seguridad y evaluar el comportamiento en cada aplicacion.
- La puerta de validacion estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y fue eximida por el autor; el block replay J8 quedo incompleto.
- El cambio de tasa de rechazo frente al MLX original esta marcado como INCOMPLETE (sin resumenes pareados disponibles).
- Esta release es solo texto: no incluye pesos de vision ni MTP, a diferencia de otras variantes de la familia.
- La asignacion D3 original no estaba disponible y se aplico un fallback uniforme de 4 bits en los expertos enrutados, lo que puede afectar a la calidad frente a la asignacion prevista.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- El formato MLX limita el despliegue a Apple Silicon; para CUDA o CPU conviene usar las variantes GGUF de la familia.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de capa de seguridad propia traslada al integrador la responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX
- Variante VL mas reciente: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF v2 de 16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF v2 de 16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF de 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX v2 de 16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Variante MLX v2 de 16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX VL Balanced uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante MLX VL Fast uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante MLX VL Balanced original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante MLX VL Fast original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Referencia GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
