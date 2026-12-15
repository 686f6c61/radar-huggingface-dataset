# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-a-s2

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-tur-a-s2` es un modelo de lenguaje de 125 millones de parámetros entrenado con la arquitectura H-Net (un transformer jerárquico con tokenización dinámica a nivel de byte) dentro del proyecto de investigación `beetle-hnet`, desarrollado por el usuario AdaptiveChunking. El modelo se ha entrenado con un objetivo de proporción de compresión (`objective=ratio`) y decodificación por media exponencial móvil (`dechunk=ema`), sobre un corpus monolingüe de FineWeb de aproximadamente 2.000 millones de bytes, con el turco (`tr`) como idioma principal de esta ejecución (semilla 2).

La relevancia de esta ficha reside en que documenta un experimento de tokenización dinámica byte-level aplicada a un modelo pequeño, con checkpoints intermedios accesibles en ramas `step-N` y trazabilidad completa del estado del entrenador. El repositorio ocupa 25,0 GB e incluye pesos en safetensors, configuraciones, estados de entrenamiento reanudables y sondas de frontera sobre FLORES+.

El modelo no está pensado como un asistente conversacional listo para producción, sino como una pieza de investigación sobre segmentación adaptativa de secuencias de bytes y su efecto en el modelado del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (transformer jerarquico con tokenizacion dinamica byte-level) |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Entrenado sobre corpus con langs `['en', 'de', 'vi', 'tr', 'fi', 'ru', 'el', 'hi', 'ta', 'th', 'zh', 'my']`; ejecucion etiquetada como `tur` (turco) y `monolingual` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch); estado del entrenador en `checkpoint.pt` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura H-Net del proyecto `beetle-hnet` (`architecture=hnet`), una variante jerárquica de transformer que opera sobre bytes y aplica *dynamic chunking*: en lugar de una tokenización BPE fija, el modelo agrupa dinámicamente secuencias de bytes en unidades de mayor nivel antes de procesarlas. El objetivo de entrenamiento es `ratio` (predicción de la proporción de compresión de cada chunk) y la decodificación usa `dechunk=ema`, es decir, media exponencial móvil para reconstruir la segmentación en inferencia.

El entrenamiento se ejecutó durante 19.481 pasos con batch de 32 secuencias de 2.048 bytes, lo que equivale a unos 1,28 miles de millones de bytes procesados por paso acumulado (aproximadamente 2.000 millones de bytes de corpus FineWeb en la configuración `fineweb-2b`). La ejecución corresponde a la semilla 2 y al brazo `monolingual` centrado en turco. El repositorio conserva checkpoints intermedios en ramas `step-N` según un calendario logarítmico por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde cada inicio de fase, más el paso final), cada uno con `model.safetensors`, `config.json`, `training_config.yaml` y `training_state/checkpoint.pt`. No se documenta en la información disponible si hubo RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación dinámica aprendida (dynamic chunking).
- Predicción de proporción de compresión (`objective=ratio`) como señal auxiliar de entrenamiento.
- Reconstrucción de segmentación en inferencia mediante `dechunk=ema`.
- Exposición de checkpoints intermedios reanudables para análisis de dinámica de entrenamiento.
- Sondas de frontera sobre FLORES+ (`probe/`) para evaluar la calidad de la segmentación en límites de palabras y frases.
- Soporte multilingüe limitado al conjunto de idiomas presente en el corpus de entrenamiento (12 idiomas listados), con foco en turco en esta ejecución.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre tokenización dinámica: el modelo permite comparar el efecto de `dechunk=ema` frente a BPE fijo en un mismo corpus, usando las ramas `step-N` para trazar la evolución de la segmentación a lo largo del entrenamiento.
- Análisis de compresión de secuencias: al entrenarse con `objective=ratio`, sirve para estudiar cómo un modelo pequeño aprende a agrupar bytes en chunks de longitud variable y qué ganancia de compresión obtiene frente a tokenizadores estáticos.
- Evaluación de fronteras morfológicas en turco: el turco es una lengua aglutinante con morfología rica; las sondas FLORES+ del repositorio permiten medir si la segmentación dinámica respeta fronteras de morfemas y palabras.
- Reproducción de experimentos: los estados `training_state/checkpoint.pt` permiten reanudar el entrenamiento exactamente desde cualquier checkpoint intermedio, útil para estudios de sensibilidad a la semilla y a la fase del objetivo.
- Baseline para modelos byte-level: con 125 M de parámetros y licencia Apache 2.0, sirve como referencia ligera en comparativas de modelos byte-level frente a transformers con tokenizador BPE de tamaño similar.
- Estudio de transferencia multilingüe: aunque la ejecución es monolingüe en turco, el corpus incluye 12 idiomas, lo que permite analizar cómo un modelo entrenado con foco en un idioma se comporta en los demás si se evalúa con las sondas disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para pesos (125 M × 4 bytes), más activaciones y overhead de PyTorch; en fp16/bf16 rondaría 0,25 GB de pesos.
- El repositorio completo ocupa 25,0 GB por la acumulación de checkpoints intermedios y estados del entrenador; para inferencia basta descargar una rama `step-N` concreta o `main`.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para inferencia en precisión reducida (por ejemplo, RTX 3060, RTX 4060, RTX 4090). Para reanudar entrenamiento se recomienda una GPU con más memoria (A100, H100 o RTX 4090) según el tamaño de batch.
- Cabe en GPU consumer sin problema dado su tamaño de 125 M de parámetros.
- Opciones de despliegue: el modelo se distribuye en PyTorch/safetensors con `library_name: pytorch`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La carga se realiza con `huggingface_hub` y `torch.load` para el estado del entrenador, y con `safetensors` para los pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-tur-a-s2 | 124.979.328 | no disponible | H-Net byte-level con dynamic chunking | apache-2.0 | Hugging Face (AdaptiveChunking) |
| GPT-2 small | 124 M | 1.024 tokens | Transformer decoder con BPE | MIT | Hugging Face (openai-community) |
| SmolLM-135M | 135 M | 2.048 tokens | Transformer decoder con BPE | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| Pythia-160M | 160 M | 2.048 tokens | Transformer decoder con BPE | Apache 2.0 | Hugging Face (EleutherAI) |

La comparativa se ofrece a título orientativo por tamaño de parámetros; no se dispone de resultados de benchmarks del modelo H-Net que permitan una comparación cuantitativa directa con estas alternativas.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni alineado con RLHF/DPO, por lo que no debe usarse como asistente conversacional sin ajuste posterior.
- Sesgos conocidos: no disponible; el corpus FineWeb puede introducir sesgos de dominio web que no se han documentado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 125 M entrenado sobre ~2.000 millones de bytes, la cobertura factual es limitada.
- Limitaciones de contexto: la longitud de contexto no está documentada; el entrenamiento usa secuencias de 2.048 bytes, lo que sugiere un contexto efectivo acotado.
- Limitaciones de idioma: aunque el corpus incluye 12 idiomas, la ejecución está etiquetada como monolingüe en turco; el rendimiento en otros idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no hay restricciones adicionales documentadas.
- Caveat de producción: el repositorio pesa 25,0 GB por los checkpoints intermedios; para despliegue conviene descargar solo la rama `main` o un `step-N` concreto.
- Los pesos usan tensores atados (`tied_weights` en `config.json`); cargar `model.safetensors` requiere respetar ese mapeo para reconstruir el modelo completo.
- No se documenta compatibilidad con runtimes de inferencia optimizados (vLLM, llama.cpp, TGI), lo que limita el despliegue en producción sin trabajo adicional de integración.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-a-s2
- Repositorio del proyecto beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
