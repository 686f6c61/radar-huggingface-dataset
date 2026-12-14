# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una conversión a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con los mecanismos de rechazo ablacionados (refusal-ablated) del Qwen4-35B-A3B original de Qwen. El resultado es un modelo de arquitectura MoE (Mixture of Experts) con 35 mil millones de parámetros totales y 3 mil millones activos por token, pensado para ejecutarse en Apple Silicon mediante la librería MLX.

El modelo resuelve el problema de desplegar un MoE grande en hardware de Apple con una pérdida de calidad mínima: la cuantización a 6 bits mantiene una perplejidad de 9.033 frente a 9.035 del modelo en bf16, con un tamaño en disco de 45,2 GB. Además incorpora la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, que eleva el rendimiento de decodificación de 53,6 a 195,9 tok/s en un M3 Ultra.

Es relevante ahora porque la arquitectura `qwen4_moe` todavía no está soportada por la versión publicada de `mlx-lm` (0.32.2), y este repositorio documenta el parche necesario (rama `qwen4-moe` de un fork), además de medir empíricamente la tasa de retención de la ablación de rechazo en cada precisión, algo que los editores del modelo base no habían verificado. El contexto declarado es de 1.048.576 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcladores de hiperconexión sobre cuatro flujos residuales |
| Parámetros totales | 35B (recuento sin verificar según la información disponible) |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | 6 bits (6,5 bits por peso); el proyecto ofrece también 4-bit, 8-bit y bf16 |
| Idiomas soportados | no disponible (la model card no detalla idiomas; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |
| Tamaño en disco | 45,2 GB (el repositorio ocupa 91,0 GB en total) |
| Memoria pico | 47,8 GB a 16K de contexto |
| Visión | no (existe un modelo hermano VL para imágenes) |
| Cabeza MTP | sí, una capa MoE, 31 tensores |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE de tipo `qwen4_moe`: 35B parámetros totales con 3B activos por token. Una particularidad técnica destacable es el uso de mezcladores de hiperconexión (hyper-connection mixers) que combinan cuatro flujos residuales; según la model card, estos módulos son los más sensibles a la cuantización, ya que una cuantización uniforme a 4 bits con grupo 64 degrada la perplejidad de 8,913 a 11,945. La receta de 6 bits es uniforme porque ya iguala al bf16.

El modelo base es una edición con ablación de rechazo (abliterated) de Qwen/Qwen4-35B-A3B, es decir, se han eliminado o atenuado los comportamientos de negativa del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card no los detalla. La cabeza de predicción multi-token (MTP) fue entrenada sobre el modelo original y se conserva sin modificar en esta edición; permite que un borrador proponga varios tokens y el modelo completo los verifique en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think) activado por defecto en la plantilla de chat.
- Modo de respuesta directa mediante `enable_thinking=False`, recomendable para evitar que un `max_tokens` pequeño devuelva solo razonamiento.
- Generación de código, aritmética, JSON e instrucciones, verificado en las pruebas de sanidad del autor (6/6).
- Capacidades multilingües parciales: las pruebas de sanidad incluyen turco y ruso, aunque no se detalla la lista completa de idiomas.
- Decodificación especulativa mediante cabeza MTP (hasta 195,9 tok/s en M3 Ultra con oMLX).
- Modelo solo texto: no procesa imágenes; para visión existe un modelo hermano VL.
- Comportamiento sin rechazo (uncensored) por la ablación del modelo base.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con MLX en Apple Silicon con 47,8 GB de memoria pico a 16K de contexto, lo que permite un asistente privado sin conexión en un Mac Studio con 512 GB de RAM unificada.
- Generación de código en el editor: con 3B parámetros activos por token y decodificación a 53,6 tok/s (o 195,9 tok/s con MTP), es viable para autocompletado y explicación de código en local, sin enviar el código a un servicio externo.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite resumir o extraer información de libros, expedientes o bases de código completas en una sola pasada, aunque la memoria pico crece con el contexto (47,8 GB a 16K).
- Investigación sobre alineación y seguridad: al ser una edición con ablación de rechazo, sirve para estudiar cómo varía la tasa de rechazo con la cuantización, precisamente lo que este repositorio mide en cada precisión.
- Generación de datos sintéticos y pruebas de robustez: el modo sin rechazo y el modo de pensamiento configurable permiten generar respuestas directas o razonadas según el experimento.
- Despliegue en pipelines de inferencia por lotes en Mac: con prefill de aproximadamente 2.538 tok/s a 16K, es adecuado para tareas de clasificación, extracción o resumen por lotes en hardware Apple.
- Evaluación comparativa de cuantizaciones: el repositorio incluye builds de 4, 6, 8 bits y bf16 con perplejidad y velocidad medidas, útiles para decidir el equilibrio entre tamaño y calidad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de perplejidad, velocidad y memoria medidas en un Apple M3 Ultra con 512 GB:

| Build | Tamaño | Decodificación | Decodificación a 16K | Prefill a 16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

La perplejidad se midió sobre 64 muestras fijas de 512 tokens; el bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar son ruido. Con MTP activado, la decodificación del build de 6 bits alcanza 195,9 tok/s (M3 Ultra, oMLX, prompt de 4K, pensamiento desactivado). Son ejecuciones únicas en una sola máquina, no una suite de benchmarks.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 47,8 GB de memoria pico a 16K de contexto para el build de 6 bits; 38,3 GB para el de 4 bits y 61,6 GB para el de 8 bits.
- GPU recomendadas: Apple Silicon de gama alta; el autor midió en un Mac Studio con M3 Ultra y 512 GB de memoria unificada. No hay datos para GPU NVIDIA ni AMD en la información disponible.
- No cabe en GPU de consumo con memoria dedicada convencional (RTX 4090, 24 GB) por el tamaño del build; requiere memoria unificada de al menos unos 48 GB para el de 6 bits.
- Opciones de despliegue: `mlx-lm` (requiere la rama `qwen4-moe` del fork de jundot hasta que se fusione el PR ml-explore/mlx-lm#2140) y oMLX (`brew install jundot/omlx/omlx`), que además permite activar la cabeza MTP.
- Dependencias: `pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar`; el tokenizador es código remoto, por lo que hay que pasar `trust_remote_code`.
- Latencia y throughput: 53,6 tok/s de decodificación (48,5 a 16K) y 2.538 tok/s de prefill a 16K en M3 Ultra; 195,9 tok/s con MTP en las condiciones indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B totales, 3B activos | 1.048.576 | MLX 6 bits, 45,2 GB | apache-2.0 | Hugging Face, requiere parche de mlx-lm |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B totales, 3B activos | 1.048.576 | MLX 4 bits, 35,7 GB | apache-2.0 | Hugging Face, misma familia |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales, 3B activos | 1.048.576 | MLX 8 bits, 59,0 GB | apache-2.0 | Hugging Face, misma familia |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 35B totales, 3B activos | 1.048.576 | MLX bf16, 111,1 GB | apache-2.0 | Hugging Face, misma familia |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada; la comparación se limita a las distintas precisiones de la misma familia, donde el build de 6 bits ofrece la perplejidad más cercana al bf16 (9,033 frente a 9,035) con un 59 % del tamaño.

## Limitaciones y advertencias

- Modelo uncensored: la ablación de rechazo elimina parte de las negativas de seguridad del modelo original, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- La arquitectura `qwen4_moe` no está soportada por la versión publicada de `mlx-lm` (0.32.2); sin el parche de la rama `qwen4-moe` el modelo no carga.
- El tokenizador es código remoto y requiere `trust_remote_code`, lo que implica ejecutar código del repositorio.
- El modo de pensamiento está activado por defecto en la plantilla de chat; con `max_tokens` pequeño se puede devolver solo razonamiento y ninguna respuesta.
- Solo texto: no procesa imágenes.
- La lista de idiomas soportados no está documentada; las pruebas de sanidad cubren turco y ruso además del inglés.
- Las métricas de rendimiento proceden de una única máquina (M3 Ultra) y ejecuciones únicas; no deben tomarse como benchmark reproducible.
- El tamaño del repositorio (91,0 GB) incluye más artefactos que el build de 6 bits (45,2 GB), lo que afecta a la descarga.
- Licencia apache-2.0 permite uso comercial, pero el comportamiento sin rechazo puede incumplir políticas de plataformas o normativas sectoriales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Fork de mlx-lm con soporte: https://github.com/jundot/mlx-lm
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
