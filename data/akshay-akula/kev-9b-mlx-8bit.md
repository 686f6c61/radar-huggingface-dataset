# Akshay-Akula/kev-9b-mlx-8bit

## Resumen

Kev-9B MLX 8-bit es una conversión del modelo de decisión Kev-9B (desarrollado por Jared Palmer) al formato nativo de MLX para Apple Silicon, publicada por Akshay-Akula. El modelo original parte de Qwen3.5-9B-Base (revisión `68c46c4b`) y le incorpora un adaptador LoRA entrenado para emitir decisiones calibradas sobre registros estructurados, más una cabeza de puntero (`head.pt`) en fp32 que produce las probabilidades finales. Esta versión fusiona el adaptador en el backbone y cuantiza los pesos a 8 bits con `quantize_model` de mlx-lm (cuantización afín, group size 64, 8.5 bits por peso).

La relevancia de esta ficha es doble: por un lado, es un ejemplo de empaquetado reproducible de un modelo con cabeza auxiliar en MLX, con métricas de degradación por cuantización medidas sobre hardware real (M4 Max de 64 GB); por otro, muestra que la cuantización a 8 bits apenas altera las decisiones (un cambio de argmax en 300 registros) mientras reduce el pico de memoria de 30,1 GB a 9,9 GB frente a la ruta LoRA original. Con 8.953.801.728 parámetros y pesos en safetensors, es un modelo de 9B pensado para inferencia local en Mac, no para despliegue en GPU CUDA.

No se trata de un modelo generativo de propósito general: la interfaz de servicio es `MLXDecisionModel` del repositorio Kev, que expone `probs()` sobre registros codificados. El backbone sí es un mlx-lm estándar cargable con `mlx_lm.utils.load_model`, pero las decisiones requieren la cabeza de puntero que añade el loader incluido en `code/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base) con adaptador LoRA fusionado y cabeza de puntero para decisión |
| Parametros totales | 8.953.801.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín (group size 64, 8.5 bits por peso); existe build bf16 y build 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más `head.pt` en fp32 |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-9B-Base, un transformer denso de aproximadamente 9B parámetros. Sobre él se aplica un adaptador LoRA (Kev-9B, revisión `db029f08`) que se fusiona en fp32 sobre CPU, se redondea una vez a bf16 y después se cuantiza a 8 bits. La cabeza de puntero `head.pt` se mantiene intacta en fp32, incluyendo su temperatura ajustada, lo que es clave para conservar la calibración de las probabilidades. El proceso de exportación usa `kev.mlx_export`, un módulo pequeño añadido al repositorio Kev, más un parche (`mlx_model.patch`) que lee el hidden size desde la capa de normalización final para que una tabla de embeddings cuantizada siga dimensionando correctamente la cabeza.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el protocolo de evaluación: 300 registros limpios de "decision-v7 development", sobre los que se mide la diferencia máxima de probabilidad respecto a bf16, los cambios de argmax, la accuracy y el coste de carga y memoria. La innovación técnica destacable no está en el entrenamiento sino en el empaquetado: la fusión del adaptador y la cuantización se hacen con la misma ruta que sirve el backend MLX propio de Kev, de modo que el resultado es bit a bit equivalente a bf16 en la ruta LoRA (diferencia 0.0000) y prácticamente idéntico en la versión 8-bit.

## Capacidades

- Emisión de decisiones calibradas sobre registros estructurados mediante `model.probs(model.encode(tok, record))`, devolviendo probabilidades por clase.
- Clasificación y puntuación de registros con umbrales calibrados (la temperatura de la cabeza se conserva en fp32).
- Carga como modelo mlx-lm estándar para el backbone, lo que permite reutilizar utilidades de mlx-lm sobre la parte generativa.
- Inferencia en Apple Silicon (MLX), con pico de memoria de 9,9 GB en 8 bits.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles (el modelo base Qwen3.5 es multilingüe, pero esta ficha no aporta datos específicos).

## Casos de uso

- Enrutamiento de decisiones en pipelines locales de Mac: dado un registro estructurado (por ejemplo, una solicitud con metadatos), el modelo devuelve probabilidades por clase que se comparan con umbrales calibrados; encaja porque la cabeza en fp32 conserva la calibración y el build 8-bit solo cambia 1 de cada 300 argmax.
- Clasificación por lotes en estaciones de trabajo Apple Silicon: con 9,9 GB de pico y 0,38 s por registro en un M4 Max, se pueden procesar colas de cientos de registros sin GPU dedicada.
- Evaluación de modelos de decisión en investigación: el build bf16 reproduce exactamente la ruta LoRA de Kev (0 cambios de argmax) con una décima parte del tiempo de carga (3,8 s frente a 43,8 s), lo que lo hace útil como referencia para comparar cuantizaciones.
- Prototipado de agentes con etapa de decisión: el backbone mlx-lm se puede cargar por separado para tareas generativas, mientras la cabeza se usa como módulo de selección de acción; útil en demos locales sin infraestructura cloud.
- Despliegue en portátiles con memoria unificada limitada: el build 4-bit cabe en 5,9 GB, pero solo es recomendable si no se usan umbrales calibrados, ya que mueve probabilidades hasta 0,54; el 8-bit es el equilibrio recomendado por el autor.
- Reproducibilidad y auditoría de linaje: al incluir `source-README.md` y `source-provenance.json`, sirve para verificar la procedencia del adaptador y del backbone en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

Medido en un M4 Max (64 GB) sobre 300 registros limpios de decision-v7 development:

| Build | max \|dp\| vs bf16 | argmax flips | accuracy | s / registro | carga | pico MLX |
|---|---|---|---|---|---|---|
| bf16 | 0 | 0 | 0.893 | 0.40 | 3.8 s | 17.5 GB |
| Ruta LoRA MLX de Kev | 0.0000 | 0 | 0.893 | 0.40 | 43.8 s | 30.1 GB |
| 8-bit (recomendado) | 0.12 | 1 | 0.891 | 0.38 | 1.9 s | 9.9 GB |
| 4-bit | 0.54 | 11 | 0.889 | 0.38 | 1.1 s | 5.9 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,9 GB de pico MLX en 8-bit; 17,5 GB en bf16; 5,9 GB en 4-bit.
- Hardware de referencia: Apple M4 Max con 64 GB de memoria unificada; no se documentan pruebas en otras configuraciones.
- GPU CUDA: no aplica de forma nativa, ya que el formato es MLX; para A100, H100 o RTX 4090 habría que recurrir al modelo base en otro formato (no disponible en esta ficha).
- ¿Cabe en GPU de consumo? En Apple Silicon, sí: un Mac con al menos 16 GB de memoria unificada debería poder cargar el build 8-bit, aunque no se aportan medidas para esos equipos.
- Opciones de despliegue: MLX con el loader de Kev (`kev.mlx_export.load`) y `mlx_lm.utils.load_model` para el backbone; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 0,38 s por registro en 8-bit y 4-bit, 0,40 s en bf16; el coste es prefill limitado por cómputo, no por lectura de pesos, por lo que la velocidad es prácticamente igual entre cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-9B MLX 8-bit (este) | 8.953.801.728 | no disponible | accuracy 0.891 en decision-v7 dev (300 registros) | Apache-2.0 | Hugging Face, formato MLX |
| Kev-9B MLX bf16 (mismo autor) | 8.953.801.728 | no disponible | accuracy 0.893, 0 cambios de argmax vs ruta LoRA | Apache-2.0 | Hugging Face, formato MLX |
| Kev-9B original (jaredpalmer) | no disponible | no disponible | accuracy 0.893 vía ruta LoRA MLX | Apache-2.0 | Hugging Face, adaptador LoRA + cabeza |
| Qwen3.5-9B-Base | ~9B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con modelos de decisión de la misma categoría.

## Limitaciones y advertencias

- El build 8-bit cambia 1 de cada 300 argmax y mueve probabilidades hasta 0,12; aceptable para la mayoría de umbrales, pero conviene revalidar la calibración si el caso de uso es sensible.
- El build 4-bit no es adecuado para umbrales calibrados: cambia aproximadamente 1 de cada 27 respuestas y desplaza probabilidades hasta 0,54.
- El loader requiere aplicar un parche (`code/mlx_model.patch`) y copiar `code/mlx_export.py` al repositorio Kev; no es un paquete instalable estándar, lo que añade fricción y riesgo de incompatibilidad con revisiones futuras (probado contra Kev `0588f85`).
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni safetensors para transformers/CUDA en esta publicación.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de decisión-v7; el uso generativo del backbone no está evaluado en esta ficha.
- Riesgo de alucinación en la parte generativa del backbone: no evaluado; la cabeza de decisión está calibrada solo para el dominio de registros de desarrollo.
- Aunque la licencia es Apache-2.0 (adaptador, cabeza y Qwen3.5-9B-Base según el autor), conviene verificar los términos del modelo base Qwen3.5-9B-Base de forma independiente antes de uso comercial.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema mínimo, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Akshay-Akula/kev-9b-mlx-8bit
- Modelo base Kev-9B: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio Kev: https://github.com/jaredpalmer/kev
- mlx-lm: https://github.com/ml-explore/mlx-lm
