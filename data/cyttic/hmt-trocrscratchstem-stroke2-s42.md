# cyttic/hmt-trocrscratchstem-stroke2-s42

## Resumen

`cyttic/hmt-trocrscratchstem-stroke2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) desarrollado por el usuario cyttic, entrenado con cabeza CTC sobre una arquitectura derivada de TrOCR. Forma parte de un estudio de aumento de datos (*augmentation study*, `htr-metrics-transfer`) en el que se compara el efecto de distintas estrategias de aumentación sobre la transferencia de métricas HTR; en concreto, esta variante corresponde a la aumentación `stroke2` con semilla 42.

El modelo trabaja exclusivamente con hebreo (`he`) y está orientado a la transcripción de líneas o fragmentos de escritura manuscrita en hebreo. Con aproximadamente 24,9 millones de parámetros, es un modelo compacto, pensado para experimentación y para despliegue ligero más que para producción a gran escala.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para investigaciones sobre aumentación de datos en HTR, y como punto de partida para quien necesite un modelo CTC de hebreo con licencia no comercial. El autor reporta un CER de 0,0776 y un WER de 0,3526 sobre el conjunto de test `HHD Option-B` con decodificación greedy y sin modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo TrOCR (encoder-decoder) con cabeza CTC; etiqueta `ctc`, origen `trocrscratchstem` |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo TrOCR (variante `trocrscratchstem`, es decir, inicializada desde cero en lugar de partir de un checkpoint preentrenado de TrOCR), con una cabeza de conexión temporal CTC para el reconocimiento de secuencias. Con 24,9 millones de parámetros, el backbone es sustancialmente menor que los TrOCR estándar (que rondan los 300 millones), lo que refuerza su carácter experimental y su orientación a un entrenamiento desde cero sobre datos limitados.

El entrenamiento se realizó sobre el split `train` del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores que aparecen en el conjunto de desarrollo. La variable de estudio es la aumentación `stroke2` con semilla 42. La evaluación reportada se hizo sobre el test `HHD Option-B` con decodificación greedy y sin modelo de lenguaje, lo que significa que los resultados miden la capacidad bruta del modelo sin rescoring externo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (poco habituales en HTR).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo (HTR) con salida de secuencia (transcripción de líneas).
- Decodificación CTC greedy; el modelo no depende de un modelo de lenguaje externo en la configuración evaluada.
- Entrenamiento desde cero con aumentación específica de trazos (`stroke2`), lo que lo hace sensible a variaciones de estilo de escritura.
- No incluye capacidades de generación libre, diálogo, tool calling, agentes, visión general ni audio: su única tarea es la transcripción HTR.
- Capacidad multilingüe: no; únicamente hebreo.

## Casos de uso

- Transcripción de manuscritos hebreos históricos: el modelo convierte líneas de texto manuscrito en texto digital, facilitando la digitalización de archivos y bibliotecas con fondos en hebreo.
- Estudio de transferencia de métricas HTR: por su diseño como experimento controlado (aumentación `stroke2`, semilla 42), sirve para comparar el efecto de distintas aumentaciones sobre CER y WER en investigación.
- Generación de líneas base (*baselines*) en papers de HTR: al ser un checkpoint pequeño y con licencia abierta no comercial, permite reproducir resultados y comparar arquitecturas CTC de bajo coste.
- Prototipado de pipelines de digitalización en entornos de investigación: con ~25 millones de parámetros y un repo de 0,1 GB, puede integrarse en experimentos de bajo presupuesto de cómputo.
- Análisis de errores en hebreo manuscrito: el CER de 0,0776 y WER de 0,3526 permiten estudiar qué tipos de caracteres y palabras fallan, por ejemplo por la similitud entre letras hebreas.
- Experimentos de aumentación sintética: el modelo puede servir como punto de partida para estudiar cómo adaptar datos de entrenamiento con trazos sintéticos o degradaciones controladas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | Condiciones |
|---|---|---|---|
| HHD Option-B (test) | CER | 0,0776 | Decodificacion greedy, sin LM |
| HHD Option-B (test) | WER | 0,3526 | Decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; dichos benchmarks no son aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~24,9 millones de parámetros en safetensors (peso FP32 ≈ 100 MB) el modelo cabe holgadamente en cualquier GPU consumer; en FP16/BF16 rondaría los 50-60 MB de pesos, y en CPU también es viable para lotes pequeños.
- GPU recomendadas: no requiere GPU de gama alta; funciona en RTX 3060/4060 o inferiores, así como en A100/H100 para procesamiento de lotes grandes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch/Transformers; no consta disponibilidad de GGUF/runtime tipo llama.cpp ni de Ollama. El despliegue con vLLM o TGI no está documentado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-stroke2-s42 | 24,9 M | no disponible | CER 0,0776 / WER 0,3526 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face (repo 0,1 GB) |
| TrOCR estándar (microsoft/trocr-base) | ~334 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Otros checkpoints del estudio `cyttic/hmt-*` | no disponible | no disponible | no disponible | depende del repo | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial del modelo y obliga a compartir bajo la misma licencia los derivados.
- Solo hebreo (`he`): no es multilingüe y cualquier intento de transcripción en otro idioma producirá resultados sin garantía.
- Evaluación con WER de 0,3526 sin modelo de lenguaje: el rendimiento bruto de palabras es limitado; el CER de 0,0776 es bajo pero se explica en parte por las características del hebreo y del conjunto de evaluación.
- Modelo experimental de estudio de aumentación, entrenado desde cero sobre un subconjunto del train de `cyttic/hhd-optionb-split` excluyendo los escritores de dev: la generalización a otros escritores o dominios no está garantizada y no se reportan métricas fuera de `HHD Option-B`.
- Riesgo de alucinación en HTR: se manifiesta como confusiones de caracteres o palabras en escritura ambigua, especialmente sin rescoring lingüístico.
- No se documentan cuantizaciones ni formatos alternativos (GGUF), lo que limita el despliegue en runtimes orientados a LLM.
- Ausencia de resultados de benchmarks externos o comparativos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-stroke2-s42
- No se han encontrado en la información proporcionada enlaces adicionales (papers, blogs, repos, demos).
