# AdaptiveChunking/tok26s1_moe_script_parB_s2

## Resumen

tok26s1_moe_script_parB_s2 es un checkpoint de investigación publicado por el usuario AdaptiveChunking dentro de la familia de experimentos "beetle-hnet". No es un modelo conversacional al uso, sino un run de tokenización a nivel de byte entrenado con una arquitectura H-Net con enrutado tipo MoE (`architecture=hnet_moe_router`), cuyo objetivo declarado es la "paridad" (`objective=parity`) bajo un esquema de chunking dinámico. El modelo se ha entrenado con el framework beetle-hnet y una programación de fases denominada "B".

El modelo tiene 23.043.328 parámetros y se distribuye como repositorio PyTorch con pesos en safetensors, además de checkpoints intermedios por paso (`step-N`) y el estado completo del entrenador. Se entrenó durante 5.855 pasos con batches de 32 secuencias de 1.024 bytes, sobre datos en seis idiomas: inglés, turco, ruso, hindi, tailandés y chino.

Su relevancia es acotada y de carácter experimental: sirve para estudiar tokenización dinámica y enrutado MoE sobre representaciones byte-level, no como modelo de propósito general. La licencia Apache 2.0 permite reutilización, pero el autor no documenta rendimiento, idiomas de inferencia ni casos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con enrutado MoE (`hnet_moe_router`), tokenización byte-level con chunking dinámico |
| Parametros totales | 23.043.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 1.024 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | entrenado con datos en en, tr, ru, hi, th, zh; soporte de inferencia no documentado |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), además de `checkpoint.pt` de PyTorch para el estado del entrenador |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (red jerárquica con mecanismos de chunking) con un router MoE, orientada a operar directamente sobre bytes en lugar de tokens subword. El objetivo de entrenamiento es "parity" y el esquema de chunking es dinámico con deschunking basado en media móvil exponencial (`dechunk=ema`). El run sigue la programación de fases "B" del framework beetle-hnet y se ejecutó con semilla 2.

El entrenamiento consistió en 5.855 pasos, cada uno con un batch de 32 secuencias de 1.024 bytes, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). El repositorio conserva checkpoints por paso en una programación logarítmica en base 2 (0, 1, 2, 4, 6, 8, 16, …, 2^k desde cada inicio de fase, más el paso final), con el estado resumible completo del entrenador. No se documenta el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Modelo de investigación centrado en tokenización byte-level con chunking dinámico; no se documentan capacidades de generación de texto, razonamiento o código.
- Enrutado MoE a nivel de arquitectura (`hnet_moe_router`), orientado a experimentación con expertos sobre representaciones de bytes.
- Entrenado sobre seis idiomas (en, tr, ru, hi, th, zh); no se especifica calidad multilingüe resultante.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan modos especiales (thinking, visión, audio).
- El repositorio incluye sondas de frontera FLORES+ (`probe/`) generadas al finalizar el run, útiles para evaluar segmentación.

## Casos de uso

- Investigación en tokenización byte-level: usar el checkpoint para reproducir y analizar el comportamiento del chunking dinámico frente a tokenizadores BPE o unigram convencionales.
- Estudio de enrutado MoE sobre bytes: inspeccionar la asignación de expertos del router en secuencias multilingües para entender cómo se distribuye la carga entre idiomas.
- Evaluación de segmentación multilingüe: emplear las sondas FLORES+ incluidas en `probe/` para medir fronteras de chunk en los seis idiomas de entrenamiento.
- Reproducción de experimentos: cargar los checkpoints `step-N` con el estado del entrenador (`training_state/checkpoint.pt`) para reanudar o comparar fases del schedule B.
- Baseline académico: servir como referencia de modelo pequeño (23 M de parámetros) en estudios comparativos de arquitecturas H-Net frente a transformers estándar.
- Análisis de eficiencia de chunking: medir el impacto del deschunking por EMA en la longitud efectiva de secuencia y en el coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23 M de parámetros en fp32, los pesos ocupan aproximadamente 92 MB; en fp16, unos 46 MB. El repo completo ocupa 16,8 GB por incluir todos los checkpoints intermedios y estados del entrenador, no por el tamaño del modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; también CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer; no requiere GPU de datacenter.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` / `safetensors`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia (H-Net con MoE byte-level) ni se documentan métricas que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Modelo de investigación sin documentación de capacidades de inferencia; no debe tratarse como un LLM de propósito general.
- No se documentan sesgos; el corpus multilingüe de seis idiomas puede introducir desequilibrios no medidos.
- Riesgo de alucinación no evaluado; no hay benchmarks ni evaluaciones de calidad.
- Contexto de entrenamiento limitado a secuencias de 1.024 bytes; no se especifica la ventana de inferencia.
- El soporte real de los seis idiomas tras el entrenamiento no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones hace desaconsejable su uso en producción sin validación previa.
- El repositorio de 16,8 GB incluye estados de entrenador y checkpoints intermedios; conviene descargar solo las revisiones necesarias.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_script_parB_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
