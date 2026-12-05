# carlosjaka54/mini-llm

## Resumen

mini-llm es un modelo de lenguaje de 29,5 millones de parámetros desarrollado por carlosjaka54 como proyecto educativo y construido íntegramente desde cero con PyTorch. Se trata de un Transformer decoder-only de estilo GPT entrenado sobre cuentos infantiles en español procedentes del dataset Gabrui/multilingual_TinyStories. No parte de ningún modelo preentrenado: los pesos se inicializaron de forma aleatoria y se entrenaron con un vocabulario BPE propio de 8192 tokens.

El modelo resuelve un problema acotado: generar continuaciones coherentes de cuentos infantiles sencillos en español y, mediante una versión con ajuste fino supervisado (SFT), responder a peticiones del tipo "cuéntame un cuento sobre X". Su relevancia es fundamentalmente didáctica: sirve como referencia completa y reproducible de un pipeline de entrenamiento de un LLM pequeño, con tokenizador propio, arquitectura documentada y métricas publicadas.

Con 8 capas, 8 cabezas de atención, dimensión de embeddings de 512 y una ventana de contexto de solo 256 tokens, el modelo es deliberadamente minimalista. Alcanza una perplejidad de 3,6 en validación, muy por debajo de las líneas base de bigrama (26,3) y unigrama (314,9), lo que demuestra que el entrenamiento funcionó, aunque sus capacidades quedan estrictamente limitadas al dominio de los cuentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT) |
| Parametros totales | 29.499.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (es) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only con 8 capas y 8 cabezas de atención, dimensión de embeddings de 512 y un vocabulario BPE propio de 8192 tokens entrenado específicamente para el corpus. La ventana de contexto es de 256 tokens. El modelo se entrenó desde cero, con inicialización aleatoria de pesos, sobre el dataset Gabrui/multilingual_TinyStories, compuesto por cuentos infantiles en español.

Existe una variante con ajuste fino supervisado (SFT) alojada en la subcarpeta `chat` del repositorio, entrenada con 40.000 pares petición → cuento y con un formato de prompt específico basado en los tokens especiales `<|usuario|>` y `<|asistente|>`. Según la model card, el SFT redujo la perplejidad de la respuesta de 3,7 a 3,4 y elevó del 85 % al 100 % la proporción de respuestas que mencionan el elemento solicitado. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto: continuación de cuentos infantiles en español a partir de un prefijo.
- Generación condicionada por petición (variante chat): responde a instrucciones del tipo "cuéntame un cuento sobre un perro llamado Max".
- Tokenización BPE propia con 8192 tokens, adaptada al dominio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, el modelo está entrenado únicamente en español.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Docencia y aprendizaje de LLMs: el repositorio incluye código completo y explicación del pipeline (tokenizador, entrenamiento, evaluación), lo que lo convierte en una referencia práctica para cursos sobre fundamentos de Transformers.
- Generación de cuentos infantiles cortos: la variante chat produce relatos sencillos en español a partir de una petición con el formato `<|usuario|>...<|asistente|>`, adecuada para prototipos de aplicaciones de cuentacuentos.
- Reproducción de experimentos: sirve como línea base mínima para comparar técnicas de tokenización, tamaños de contexto o estrategias de SFT en modelos de menos de 30 M de parámetros.
- Pruebas de infraestructura de inferencia: por su tamaño reducido (repo de 0,2 GB) puede desplegarse en entornos con recursos mínimos para validar pipelines de serving antes de escalar a modelos mayores.
- Investigación sobre SFT en dominios restringidos: los datos publicados (perplejidad antes y después del ajuste, tasa de menciones) permiten estudiar el efecto del ajuste supervisado en modelos pequeños.
- Generación de datos sintéticos de cuentos: puede utilizarse para producir borradores de relatos infantiles que luego se filtren o editen manualmente.

## Benchmarks y rendimiento

| Modelo | Perplejidad (menos es mejor) |
|---|---|
| Azar | 8192 |
| Unigrama (solo frecuencias) | 314,9 |
| Bigrama (solo el token anterior) | 26,3 |
| mini-llm | 3,6 |

Según la model card, el modelo acierta el siguiente token exacto el 63 % de las veces y lo sitúa entre sus 5 candidatos favoritos el 90 % de las veces. En la variante chat, la perplejidad de la respuesta pasa de 3,7 a 3,4 tras el SFT, y la proporción de respuestas que mencionan lo solicitado sube del 85 % al 100 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (29,5 M de parámetros en fp32 ocupan aproximadamente 118 MB); en fp16, unos 59 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: la model card documenta el uso mediante la librería propia `mini_llm` instalada desde GitHub (`load_from_hub`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF publicados, estas opciones no están disponibles de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mini-llm (carlosjaka54) | 29,5 M | 256 tokens | MIT | Hugging Face + GitHub |
| Modelos TinyStories originales (Eldan y Li, 2023) | ~1 M a 33 M | 256-512 tokens | según implementación | Repositorios de investigación |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face |

La comparación con GPT-2 small es solo orientativa por tamaño y categoría (Transformer decoder-only), ya que mini-llm está entrenado exclusivamente con cuentos en español y no dispone de conocimiento general. Frente a los modelos TinyStories originales, comparte filosofía (modelos pequeños entrenados con cuentos) pero se distingue por el corpus en español y el vocabulario BPE propio. No se dispone de comparaciones de rendimiento publicadas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Proyecto estrictamente educativo: solo sabe escribir cuentos infantiles sencillos en español; no tiene conocimiento del mundo.
- Puede cambiar de personaje a mitad del cuento y perder coherencia narrativa.
- No recuerda conversaciones previas: no hay gestión de historial más allá de la ventana de 256 tokens.
- Ventana de contexto muy corta (256 tokens), insuficiente para documentos o diálogos largos.
- Riesgo de alucinación elevado fuera del dominio de cuentos; no debe usarse para información factual.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero dada la calidad y el alcance del modelo, su uso en producción real es desaconsejable.
- No se documentan tipos de cuantización ni pesos en formatos alternativos (GGUF), lo que limita su integración con herramientas de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carlosjaka54/mini-llm
- Repositorio de código y explicación: https://github.com/carlosjaka54/mini-llm
- Dataset de entrenamiento: https://huggingface.co/datasets/Gabrui/multilingual_TinyStories
