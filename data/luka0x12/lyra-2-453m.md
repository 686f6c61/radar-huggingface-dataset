# luka0x12/Lyra-2-453M

## Resumen
Lyra-2-453M es un modelo de lenguaje de tipo decoder-only con 452.951.856 parámetros desarrollado por luka0x12 (Luka, Serbia), publicado bajo licencia Apache-2.0. Se ha entrenado desde inicialización aleatoria sobre 11.230 millones de tokens en inglés y serbio, en una única GPU NVIDIA RTX 3060 Ti de 8 GB, sin pesos heredados, sin destilación y sin clúster. La arquitectura propia se denomina SPAN y combina 6 capas iniciales de solo convolución causal con 18 capas de atención con query grouping y ventana deslizante.

La relevancia del modelo radica en su carácter experimental y reproducible: emplea 24,8 tokens por parámetro, un optimizador híbrido Muon/AdamW, un esquema de learning rate WSD y un tokenizador SentencePiece BPE de 32.768 entradas con fallback de bytes y división de dígitos. La ventana de contexto declarada es de 8.192 tokens con RoPE base 10.000. Es un modelo base, no ajustado por instrucciones; para conversación existe la variante Lyra-2-453M-Instruct.

El proyecto destaca como demostración de entrenamiento de un transformer de 453M en hardware de consumo, con una pérdida final en held-out de 3,4140. No obstante, el propio autor advierte de que dos decisiones arquitectónicas (pila inferior solo convolution y puertas residuales aprendidas) no están validadas frente a una línea base emparejada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPAN: transformer decoder-only híbrido (6 capas convolution causal + 18 capas de atención), 24 capas, anchura 1280 |
| Parametros totales | 452.951.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (RoPE base 10000; ventana deslizante de 512 tokens en 3 de cada 4 capas de atención) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en bf16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés y serbio (serbio solo en alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 906 MB) |

## Arquitectura y entrenamiento
La arquitectura SPAN (tres anchuras de campo receptivo en una misma pila) reparte el procesamiento en dos bloques. Las capas 0 a 5 no tienen atención: aplican una convolución causal depthwise de kernel 4 seguida de una proyección pointwise. Las capas 6 a 23 usan atención con grouped-query (10 cabezas de consulta y 2 de clave-valor, head_dim 128) con ventana deslizante de 512 tokens en tres de cada cuatro capas y contexto completo en la cuarta. El bloque MLP emplea SwiGLU con dimensión intermedia 3584. La normalización es RMSNorm con pre-norm y QK-norm; el residual incorpora puertas aprendidas por capa inicializadas en 1/√24, y la cabeza de salida está atada a los embeddings de tokens.

El entrenamiento consumió 11,23B tokens (una pasada sobre el corpus), lo que equivale a 24,8 tokens por parámetro. Los datos provienen de FineWeb-Edu, FineWeb, Cosmopedia v2, FineMath y FineWeb-2 Serbian (srp_Latn y srp_Cyrl); el serbio cirílico se transliteró a latino. El optimizador es Muon para matrices 2D y AdamW para ganancias y puertas, con un schedule WSD (2000 pasos de warmup, fase constante y cooldown coseno en el último 20%). La precisión de entrenamiento fue FP16 con acumulación en bloques, pesos maestros FP32 y escalado dinámico de pérdida. El tiempo de pared fue de unas 334 horas sobre una RTX 3060 Ti de 8 GB y 32 GB de RAM de sistema. El tokenizador es SentencePiece BPE de 32.768 entradas con fallback de bytes y división de dígitos; la muestra de entrenamiento del tokenizador se balanceó 50/50 inglés/serbio, con un coste medido de serbio de 0,84x inglés por palabra. Se descartó `python-edu` de smollm-corpus por carecer de texto.

## Capacidades
- Generación de texto autorregresiva y continuación de texto en inglés y serbio.
- Razonamiento y generación de código o matemáticas solo en la medida en que el entrenamiento con FineMath y FineWeb-Edu lo permita; el autor no declara capacidades específicas de código ni matemáticas.
- Soporte multilingüe limitado a inglés y serbio (latino).
- No dispone de tool calling ni function calling.
- No dispone de modo thinking ni etiquetas think.
- No dispone de capacidades de visión ni audio.
- No incluye memoria entre sesiones ni recuperación.

## Casos de uso
- Experimentación académica con arquitecturas híbridas: su pila convolución + atención y sus puertas residuales aprendidas permiten estudiar empíricamente el efecto de las anchuras de campo receptivo en modelos de 450M.
- Reproducción de entrenamiento en hardware de consumo: el proyecto demuestra que 11,23B tokens caben en una RTX 3060 Ti de 8 GB en ~334 horas, sirviendo de referencia para réplicas con bajo presupuesto.
- Generación de texto en inglés y serbio como modelo base: continuación de prompts y plantillas en esos dos idiomas, usando el `chat.py` incluido en el repositorio con `--base`.
- Investigación de tokenización multilingüe: el tokenizador con división de dígitos y fallback de bytes, y el ratio de 0,84x inglés/serbio, permiten analizar el coste de tokenización en lenguas de recursos medios.
- Evaluación de pérdida y escalado con 24,8 tokens por parámetro: útil como punto de comparación para estudios de leyes de escalado en el rango de 0,4B de parámetros.
- Punto de partida para fine-tuning posterior: al ser un modelo base Apache-2.0, puede usarse como inicialización de ajustes supervisados en inglés o serbio, por ejemplo para clasificación o resumen.
- Despliegue en CPU para pruebas: el modo `--cpu` funciona con unos 2 GB de RAM de sistema, adecuado para prototipos offline sin GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo reportado es la pérdida final en held-out de 3,4140.

## Requisitos de hardware
- Inferencia en bf16: los pesos ocupan 906 MB; con caché KV y activaciones se requiere aproximadamente entre 2 y 4 GB de VRAM, aunque el autor no detalla cifras exactas.
- GPU recomendadas: RTX 3060 Ti de 8 GB (la empleada en entrenamiento); cabría esperar margen suficiente en cualquier GPU consumer con 6-8 GB o más, como RTX 3060, RTX 4070 o RTX 4090, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: sí, dado el tamaño de 452,95M parámetros en bf16.
- Despliegue: el repositorio incluye `model.py` y `chat.py` autocontenidos; depende de PyTorch, safetensors, SentencePiece y numpy. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- CPU: el modo `--cpu` funciona con unos 2 GB de RAM de sistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay benchmarks ni medidas publicados que permitan una comparativa cuantitativa fiable. A modo de referencia informativa:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lyra-2-453M | 452,95M | 8192 | Apache-2.0 | Hugging Face (luka0x12/Lyra-2-453M) |
| Lyra-2-453M-Instruct | 452,95M | 8192 | Apache-2.0 | Hugging Face (variante chat del mismo autor) |
| Alternativas de 0,4-0,5B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de parámetros equivalentes (p. ej. familias de 0,5B ampliamente difundidas) sin inventar cifras.

## Limitaciones y advertencias
- Los hechos son poco fiables: el autor advierte de que el modelo puede nombrar con seguridad una capital incorrecta; 453M parámetros no aportan conocimiento factual sólido.
- Riesgo elevado de alucinación en preguntas de conocimiento.
- Sin uso de herramientas, sin recuperación y sin memoria entre sesiones.
- El serbio solo se soporta en alfabeto latino; el cirílico se transliteró durante el entrenamiento.
- Solo inglés y serbio; no hay soporte declarado para otros idiomas.
- No está ajustado por instrucciones: para conversación hay que usar la variante Instruct.
- Dos decisiones de arquitectura (pila inferior solo convolución y puertas residuales aprendidas) no están validadas contra una línea base emparejada, según el propio autor.
- No se publican cuantizaciones alternativas (GGUF, etc.) ni mediciones de latencia o throughput.
- Aunque la licencia es Apache-2.0, no se documentan cláusulas adicionales; el uso comercial se rige por los términos estándar de Apache-2.0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/luka0x12/Lyra-2-453M
- Variante Instruct: https://huggingface.co/luka0x12/Lyra-2-453M-Instruct
- Código de entrenamiento: https://github.com/luka0x12/lyra2
- Contacto del autor: luka0x12.business@gmail.com
