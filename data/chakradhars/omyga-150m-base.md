# ChakradharS/Omyga-150m-base

## Resumen

Omyga-150M Base es un modelo de lenguaje causal (decoder-only) de 149,3 millones de parámetros desarrollado por ChakradharS y entrenado desde cero sobre aproximadamente 3.000 millones de tokens en una única GPU. Se trata de un modelo base de preentrenamiento: su función es continuar texto, no seguir instrucciones ni mantener conversaciones. La arquitectura es un transformer decoder-only con 22 capas, dimensión oculta de 640, 10 cabezas de atención (con 10 cabezas KV) y MLP SwiGLU, con una longitud de contexto de 4.096 tokens.

El modelo destaca por ser un ejercicio de transparencia y reproducibilidad: el autor publica el código completo de entrenamiento en GitHub, los registros por paso (`training/metrics.jsonl`) y una descripción detallada del pipeline de datos. El corpus de entrenamiento combina FineWeb-Edu (45 %), DCLM Baseline 1.0 (33,3 %), FineMath 4+ (10 %), Wikipedia en inglés (7,5 %) y OpenWebMath (4,2 %), tokenizado con el tokenizador BPE byte-level de GPT-2 (vocabulario de 50.257 tokens).

Es relevante como referencia educativa y como punto de partida para experimentos de preentrenamiento a pequeña escala, no como modelo listo para producción. El autor indica explícitamente que no está pensado para uso en producción y que el modelo solo maneja inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, con RMSNorm, QK-norm y RoPE (theta 10.000) |
| Parametros totales | 149.341.696 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con normalización previa (pre-norm) de 22 capas, dimensión oculta 640, 10 cabezas de atención con dimensión de cabeza 64 y 10 cabezas KV (atención multi-query/grouped según el detalle de 10 KV heads). El MLP usa SwiGLU con expansión 640 → 1.920 → 640. Se aplica RMSNorm con epsilon 1e-5, además de QK-norm sobre queries y keys, y codificación posicional rotatoria (RoPE) con theta 10.000. Los embeddings de entrada y salida están atados (50.257 × 640). No hay sesgos ni dropout. El tokenizador es el BPE byte-level de GPT-2 con vocabulario de 50.257 tokens.

El entrenamiento se realizó desde cero con precisión mixta BF16 sobre 5.722 pasos de optimizador, con un batch efectivo de 524.288 tokens por paso (4 secuencias × 32 pasos de acumulación × 4.096 tokens). El learning rate tuvo un warmup lineal hasta 6e-4 durante 200 pasos y después decaimiento coseno. El pico de memoria GPU fue de 27,0 GB y el cómputo total de aproximadamente 12,2 horas, con un throughput de unos 68,4K tokens por segundo en una RTX 5090. Los datos se dividieron en 60 shards de entrenamiento de 50M tokens cada uno más un shard de validación de 3M tokens, con splits deterministas a nivel de documento. La pérdida de validación final fue de 3,0848 (perplejidad 21,86).

## Capacidades

- Generación y continuación de texto en inglés (modelo base de preentrenamiento, no ajustado a instrucciones).
- Razonamiento básico y respuesta a preguntas de conocimiento simple, con resultados por encima del azar en SciQ, PIQA y ARC-Easy.
- Capacidad limitada de razonamiento aritmético elemental (exact match de 0,85 en el conjunto aritmético de GPT-3 con operaciones de 2 y 3 dígitos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: únicamente inglés.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- La inferencia en esta versión se realiza sin KV cache (correcta pero más lenta); la KV cache se añadió en los modelos posteriores de post-entrenamiento.

## Casos de uso

- Experimentación educativa con preentrenamiento: el repositorio incluye el código completo de datos, modelo, entrenamiento y evaluación, por lo que sirve para reproducir un pipeline de preentrenamiento de un modelo de ~150M parámetros en una sola GPU y estudiar el efecto del presupuesto de tokens (3B) en la pérdida de validación.
- Investigación sobre dinámicas de entrenamiento a pequeña escala: el registro por paso (`training/metrics.jsonl`) con pérdida, learning rate, norma de gradiente y throughput permite analizar curvas de convergencia y comparar con configuraciones alternativas.
- Generación de texto de dominio general en inglés como línea base: puede usarse para completar fragmentos de texto y medir perplejidad en corpus de evaluación, estableciendo una referencia frente a modelos del mismo tamaño.
- Estudio de arquitecturas con QK-norm y RoPE: al ser un modelo pequeño y completamente documentado, es adecuado para ablaciones sobre normalización, codificación posicional y tamaño de vocabulario.
- Fine-tuning posterior como punto de partida: al ser un modelo base, puede servir de inicialización para ajustes supervisados o experimentos de instruction tuning en inglés, aunque el autor advierte que no está pensado para producción.
- Evaluación de tokenizadores: al usar el tokenizador GPT-2 con vocabulario de 50.257 tokens, permite comparar el impacto del tokenizador en el rendimiento de modelos pequeños sobre los mismos datos.

## Benchmarks y rendimiento

Evaluación 0-shot sobre splits completos de test/validación; las tareas de conocimiento se puntúan por log-verosimilitud de cada opción de respuesta y `acc_norm` es la media de log-probabilidad por token.

| Benchmark | Metrica | Azar | Omyga-150M Base |
|---|---|---|---|
| SciQ | acc_norm | 25 % | 65,30 |
| PIQA | acc_norm | 50 % | 60,94 |
| ARC-Easy | acc_norm | 25 % | 42,55 |
| OpenBookQA | acc_norm | 25 % | 28,60 |
| HellaSwag | acc_norm | 25 % | 28,26 |
| ARC-Challenge | acc_norm | 25 % | 24,40 |
| WinoGrande | acc_norm | 50 % | 51,30 |
| Aritmética (conjunto GPT-3: +, −, × de 2 y 3 dígitos) | greedy exact match | – | 0,85 |
| GSM8K | 5-shot, greedy | – | 1,36 |

SciQ, PIQA y ARC-Easy están claramente por encima del azar. HellaSwag, ARC-Challenge, WinoGrande y OpenBookQA están cerca del azar, algo esperable para este tamaño de modelo y presupuesto de tokens. No se han publicado comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 300 MB (149,3M parámetros × 2 bytes), por lo que caben holgadamente en cualquier GPU consumer. El pico de memoria durante el entrenamiento fue de 27,0 GB.
- GPU recomendadas: para entrenamiento, el autor usó una RTX 5090; para inferencia, cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` mediante `AutoModelForCausalLM` y `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF publicados en la información disponible.
- Latencia y throughput: el throughput de entrenamiento fue de unos 68,4K tokens por segundo en una RTX 5090 en BF16. No se proporcionan cifras de latencia ni throughput de inferencia. Esta versión genera sin KV cache, lo que la hace más lenta que una implementación con caché.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos comparables en la información disponible. Como referencia de categoría, modelos de tamaño similar (por ejemplo, GPT-2 de 124M o modelos de ~150M parámetros entrenados sobre corpus web en inglés) comparten orden de magnitud en parámetros y contexto, pero no hay datos de benchmarks de Omyga-150M frente a ellos en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Omyga-150M Base | 149,3M | 4.096 | No disponible | Hugging Face (ChakradharS/Omyga-150m-base) |
| Alternativas de ~150M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base únicamente: completa texto y no sigue instrucciones ni mantiene conversaciones.
- Entrenado sobre solo 3B tokens: produce con frecuencia hechos incorrectos o inventados y es débil en razonamiento y aritmética.
- Solo inglés: no soporta otros idiomas.
- El autor indica explícitamente que no está pensado para uso en producción.
- Licencia no disponible: no se especifican condiciones de uso comercial, por lo que no se puede asumir su uso en productos sin aclaración previa.
- Requiere `trust_remote_code=True` por incluir código de modelo personalizado; conviene revisar el código y fijar una `revision` para uso reproducible.
- Esta versión genera sin KV cache, lo que implica mayor latencia en secuencias largas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque al entrenarse sobre corpus web en inglés es esperable heredar los sesgos de esas fuentes.
- Riesgo de alucinación: alto, coherente con un modelo de 150M parámetros y 3B tokens de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ChakradharS/Omyga-150m-base
- Código de entrenamiento en GitHub: https://github.com/chakri-cse/omyga-150m
- Diagrama del pipeline (imagen en el repo): https://huggingface.co/ChakradharS/Omyga-150m-base/resolve/main/omyga_walkthrough.png
