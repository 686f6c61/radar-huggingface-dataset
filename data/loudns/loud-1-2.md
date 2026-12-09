# Loudns/loud-1.2

## Resumen

loud-1.2 es un modelo de lenguaje de tipo decoder-only Transformer entrenado desde cero por Loudns, un autor individual que publica bajo el paraguas de la "Loud Architecture". No parte de pesos preentrenados, tokenizador prestado ni fine-tuning: todos los parámetros se inicializan de forma aleatoria y se entrenan sobre un corpus local de código Python (la biblioteca estándar del intérprete del autor) más un pequeño flujo de instrucciones. Es la tercera generación de la línea Loud, tras loud-1.0 y loud-1.1, y supone la release más capaz hasta la fecha.

Con 14.543.616 parámetros, 8 capas, dimensión de embedding 384 y una longitud de contexto de solo 256 tokens, el modelo se sitúa en la categoría de modelos "tiny" orientados a código. Su relevancia no reside en competir con modelos de producción, sino en servir como caso de estudio reproducible de entrenamiento from-scratch: el autor documenta la receta completa (AdamW, learning rate 6e-4, bf16 autocast, 6.338 pasos, ~39M tokens procesados en una única RTX 5060 Ti en unos seis minutos de reloj) y publica métricas honestas de pérdida y perplejidad sobre splits retenidos.

El modelo es explícitamente limitado: el propio autor advierte que "no es un asistente de código" y que responde con fragmentos cercanos en lugar de la respuesta pedida en aproximadamente la mitad de los prompts. Aun así, la mejora respecto a loud-1.1 es medible (pérdida de chat de 1,85 a 0,98; pérdida de código de 2,56 a 1,44), y el modelo genera Python sintácticamente plausible en muchos casos, lo que lo convierte en un banco de pruebas útil para quienes estudian el entrenamiento de transformers pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, implementado desde cero en PyTorch |
| Parametros totales | 14.543.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (el repo incluye GGUF, pero no se detallan variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) y GGUF |
| Capas | 8 |
| Cabezas de atención | 8 (48 dimensiones por cabeza) |
| Dimensión de embedding | 384 |
| Vocabulario | 648 tokens (BPE byte-level) |
| Dropout | 0,1 |
| Codificación posicional | aprendida |
| Embeddings de entrada/salida | atados (tied) |
| Normalización / activación | LayerNorm / GELU |
| Tokenizador | BPE byte-level v2 con alfabeto completo de 256 bytes; tokens especiales [BOS], [EOS], [PAD], [UNK] |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención causal multi-cabeza (8 cabezas de 48 dimensiones), stream residual, LayerNorm final y proyección de salida atada a los embeddings de entrada. La implementación vive en `src/model.py` con las clases `LoudConfig`, `LoudTransformerBlock` (pre-norm) y `Loud10`. La versión 1.2 reutiliza exactamente el mismo código que 1.1, solo cambia la configuración a una más ancha y profunda. El tokenizador es un BPE byte-level de 648 tokens corregido respecto a 1.0 (alfabeto completo de 256 bytes, de modo que cualquier byte hace round-trip en encode/decode).

El entrenamiento parte de inicialización aleatoria y procesa unos 38,9M tokens (batch 24 × 256 tokens, 6.338 pasos, mejor checkpoint en el paso 5.500). Usa AdamW con learning rate 6e-4, warmup de 200 pasos, decaimiento coseno hasta 1e-5, weight decay 0,01 y clipping de gradiente 1,0. Cada paso muestrea del flujo de chat con probabilidad 0,25 y del de código en caso contrario. Los datos son la biblioteca estándar de Python del intérprete local (506 ficheros de entrenamiento, 59 retenidos, división determinista por SHA-256 del path relativo) más un corpus de instrucciones de 4.543 ejemplos de entrenamiento y 494 de validación. No se documenta RLHF ni DPO. El formato de chat es fijo (`### System`, `### User`, `### Assistant`) sin tokens especiales adicionales, con [BOS] antepuesto y [EOS] añadido programáticamente; la generación se detiene en [EOS] o en el siguiente marcador `###`.

## Capacidades

- Generación de texto y código Python a nivel de fragmento: produce funciones y bucles sintácticamente plausibles con nombres razonables.
- Continuación de código con formato correcto en muchos casos (indentación, `def`, `for`, `if`).
- Respuesta a preguntas sencillas sobre docstrings y conceptos básicos de Python (el split de Q&A alcanza 59,66% top-1).
- Seguimiento del formato de chat fijo con secciones de sistema, usuario y asistente.
- Generación multi-turno limitada por la ventana de 256 tokens.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No soporta visión, audio ni otras modalidades.
- Capacidad multilingüe prácticamente nula: solo inglés, con fugas ocasionales de JavaScript y otros lenguajes.

## Casos de uso

- Estudio de entrenamiento from-scratch: sirve como referencia reproducible para quien quiera replicar el pipeline completo (tokenizador, corpus, receta AdamW, evaluación por splits) en hardware de consumo, gracias a que el autor documenta cada hiperparámetro.
- Docencia de fundamentos de transformers: el código en `src/model.py` es lo bastante pequeño (8 capas, 384 de dimensión) para leerlo entero y trazar el flujo de tensores en una sola sesión.
- Generación de esqueletos de funciones Python: para prompts muy concretos y cortos ("escribe una función que sume dos números") produce plantillas útiles que un humano puede corregir, como muestra el ejemplo de `add(a, b)` con aserciones.
- Pruebas de pipelines de inferencia: su tamaño (14,5M parámetros, repo de 0,2 GB) permite validar integraciones con llama.cpp, Ollama o vLLM sin consumir recursos significativos.
- Benchmark de tokenizadores byte-level: al garantizar round-trip de los 256 bytes, es útil para comparar estrategias de tokenización en corpus de código.
- Experimentos de currículum y mezcla de datos: la proporción 0,25 chat / 0,75 código es un punto de partida documentado para estudiar cómo afecta la mezcla al olvido catastrófico (el autor observa regresión en Q&A al entrenar más tiempo sobre los mismos datos).
- Prototipado de evaluación: los splits retenidos y el script de muestreo (`benchmarks/loud12_samples.json`) permiten montar un arnés de evaluación pequeño y comparar variantes.

## Benchmarks y rendimiento

Resultados sobre splits retenidos completos con `checkpoints/loud-1.2.pt`:

| Split | Tokens | Loss | Perplexity | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| Q&A | 1.232 | 2,4463 | 11,55 | 59,66% | 77,60% |
| Chat | 115.046 | 0,9828 | 2,67 | 75,36% | 89,49% |
| Code | 467.675 | 1,4353 | 4,20 | 65,03% | 84,17% |

Pérdida combinada en entrenamiento en el paso 5.500: 1,6518 (loud-1.1: 2,1766). El split de Q&A empeoró respecto a 1.1 (de 2,2227 a 2,4463). No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (14,5M parámetros ≈ 58 MB de pesos) y menos aún en cuantizaciones de 8 o 4 bits; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor entrenó en una RTX 5060 Ti. Para inferencia basta una GTX 1650, RTX 3050 o superior, e incluso CPU.
- Cabe holgadamente en cualquier GPU consumer y en Raspberry Pi / CPU modesta.
- Opciones de despliegue: llama.cpp y Ollama (hay pesos GGUF en el repo), PyTorch nativo con el tokenizador `tokenizer.json`, y potencialmente vLLM o TGI aunque no se documenta soporte explícito.
- Latencia y throughput: no disponibles de forma medida; por tamaño, la generación de 256 tokens debería completarse en milisegundos en GPU consumer y en pocos segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| loud-1.2 | 14,5M | 256 | no disponible | From-scratch, código Python, inglés |
| loud-1.1 | no disponible | no disponible | no disponible | Generación previa de la misma línea, peor pérdida (2,18 combinada) |
| TinyStories-style (p. ej. modelos ~10-15M) | ~10-15M | 256-512 | variable | From-scratch sobre corpus sintético de cuentos |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Preentrenado a gran escala, multilingüe |

La comparación con modelos de la misma categoría (tiny from-scratch) es difícil porque las releases públicas de ese tamaño suelen ser juguetes sin métricas. Frente a SmolLM-135M, loud-1.2 es un orden de magnitud menor y con contexto 8 veces más corto, por lo que no es un sustituto: la comparación relevante es con su propia generación anterior (loud-1.1) y con otros experimentos didácticos de tamaño similar.

## Limitaciones y advertencias

- No es un asistente de código utilizable en producción: el autor reconoce que en torno a la mitad de los prompts recibe un fragmento cercano en lugar de la respuesta pedida.
- Fuga de JavaScript y otros lenguajes en prompts que piden otro lenguaje distinto de Python (ejemplo documentado con una petición de JavaScript que produce código corrupto).
- Regresión en el split de Q&A respecto a 1.1: entrenar más tiempo sobre los mismos datos memoriza el flujo de instrucciones en lugar de generalizarlo.
- Ventana de contexto de solo 256 tokens, insuficiente para la mayoría de tareas reales de código.
- Vocabulario de 648 tokens: cobertura limitada, aunque el BPE byte-level garantiza round-trip de cualquier byte.
- Solo inglés; sin capacidades multilingües.
- Riesgo alto de alucinación y de generar código sintácticamente plausible pero semánticamente incorrecto.
- Sesgos: no documentados, pero al entrenarse sobre la biblioteca estándar de Python y un corpus pequeño de instrucciones, hereda los sesgos de ese material y carece de alineación.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Sin soporte de tool calling, agentes, visión ni modo de razonamiento.
- El tokenizador de loud-1.0 (`checkpoints/tokenizer.json`) es incompatible; debe usarse el v2 incluido.

## Enlaces

- Hugging Face: https://huggingface.co/Loudns/loud-1.2
- Repositorio de loud-1.0 y 1.1: https://huggingface.co/Loudns/loud-1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
