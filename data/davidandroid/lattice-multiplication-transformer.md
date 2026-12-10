# davidandroid/lattice-multiplication-transformer

## Resumen

Lattice Multiplication Transformer es un modelo de investigación de aproximadamente 11,7 millones de parámetros desarrollado por el usuario davidandroid (repositorio he-man-david) para estudiar el aprendizaje de algoritmos latentes en transformers. El caso de estudio es la multiplicación de números de varios dígitos: un frontend aprendido transforma dos operandos en una retícula N × N de representaciones de pares de dígitos, que se introduce en un transformer encoder-decoder estándar. El modelo genera directamente el producto final sin scratchpads, etiquetas de acarreo, productos locales ni sumas diagonales.

La relevancia del trabajo es metodológica: demuestra que alinear la representación de entrada con la estructura del algoritmo (la retícula de multiplicación) permite a un modelo pequeño resolver una tarea aritmética de forma exacta hasta 15 × 15 dígitos, alcanzando un 99,775 % de exactitud agregada en 20 000 ejemplos de evaluación de 1 × 1 a 20 × 20. Se trata de un checkpoint final tras 600 000 pasos de optimización, publicado con licencia MIT junto a un preprint en Zenodo, una demo interactiva en Spaces y el código fuente en GitHub.

No es un modelo de propósito general: no dispone de tokenizer de lenguaje natural, no soporta instrucciones ni conversación, y su ámbito se limita a la multiplicación de enteros dentro del rango entrenado. Cualquier uso en producción requeriría envolverlo en lógica determinista adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con frontend de retícula (lattice) aprendido |
| Parámetros totales | ~11,7 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija N × N de pares de dígitos, N hasta 20) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en fp32 presumiblemente; no se documentan variantes) |
| Idiomas soportados | no disponible (modelo aritmético, sin lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoint con `model_state_dict`, estado del optimizador, estado del currículum, historial de entrenamiento y estados del RNG) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. Primero, un frontend aprendido convierte los dos operandos en una retícula N × N donde cada celda codifica un par de dígitos (el dígito del multiplicando y el del multiplicador correspondientes a esa posición). Esa retícula se procesa con un transformer encoder-decoder convencional que emite directamente los dígitos del producto, sin supervisión intermedia: no hay etiquetas de acarreo, de productos parciales ni de sumas diagonales. La innovación es, por tanto, de representación de entrada y no de arquitectura interna.

El entrenamiento se extendió durante 600 000 pasos de optimización con un currículum (el checkpoint conserva el estado del currículum y el historial de entrenamiento). El autor no documenta en la model card el número de tokens vistos, la composición exacta del dataset ni si hubo RLHF o DPO; dado el dominio, se trata de datos sintéticos de multiplicaciones generadas. El checkpoint incluye estado del optimizador y del generador aleatorio, lo que permite reanudar el entrenamiento de forma determinista.

## Capacidades

- Multiplicación exacta de enteros de hasta 20 dígitos por operando, con exactitud del 100 % hasta 15 × 15 y del 96,5 % en 20 × 20.
- Generación directa del producto sin pasos intermedios explícitos ni scratchpad.
- Representación interna en forma de retícula de pares de dígitos, aprendida de extremo a extremo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de modelos conversacionales.
- No tiene capacidades multilingües ni de lenguaje natural.
- No dispone de modo thinking, visión ni audio.
- No hay pipeline declarado en Hugging Face, por lo que no es compatible con `transformers` de forma nativa; requiere cargar el módulo Python incluido en el repositorio.

## Casos de uso

- Investigación sobre aprendizaje de algoritmos latentes: sirve como banco de pruebas controlado para estudiar si un transformer puede internalizar la estructura de un algoritmo cuando la entrada está alineada con ella, comparando con baselines sin retícula.
- Estudio de generalización de longitud: permite medir la degradación de exactitud al cruzar el límite de 20 dígitos y analizar la brecha entre exactitud de secuencia completa y exactitud por token.
- Reproducción de experimentos: el checkpoint incluye estado del optimizador, currículum y RNG, lo que facilita repetir el entrenamiento y verificar resultados de forma determinista.
- Docencia y divulgación: la demo interactiva en Spaces permite ilustrar visualmente cómo una representación intermedia estructurada facilita una tarea aritmética que los transformers resuelven mal de forma directa.
- Base para experimentos de representación: el frontend de retícula puede sustituirse o combinarse con otras codificaciones (por ejemplo, posicional o logarítmica) para comparar estrategias en tareas algorítmicas.
- Verificación de pipelines de inferencia en PyTorch: por su tamaño reducido (repo de 0,1 GB) y su coste computacional mínimo, es útil como caso de prueba para flujos de carga de checkpoints con `weights_only=False` y módulos personalizados.
- No es adecuado como calculadora en producción: para multiplicación determinista debe usarse aritmética nativa, ya que el modelo puede fallar en los bordes del rango entrenado.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Exactitud exact-match agregada (20 000 ejemplos, 1 × 1 a 20 × 20) | 99,775 % (19 955 aciertos) |
| Exactitud exact-match de 1 × 1 a 15 × 15 | 100 % |
| Exactitud exact-match en 20 × 20 | 96,5 % |
| Exactitud por token en 20 × 20 | ~99,90 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 11,7 millones de parámetros (unos 47 MB de pesos); el checkpoint completo con optimizador ocupa parte del repo de 0,1 GB.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria; funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) e incluso en Raspberry Pi para inferencia en CPU.
- Opciones de despliegue: carga directa en PyTorch con el módulo `lattice_multiplication_transformer.py` incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje con tokenizer estándar.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lattice Multiplication Transformer | ~11,7 M | retícula N × N (N ≤ 20) | Multiplicación de enteros | MIT | Hugging Face, código en GitHub |
| Transformers aritméticos con scratchpad (p. ej. trabajos de chain-of-thought aritmético) | variable, típicamente 10 M–1 B | secuencia de dígitos | Aritmética con pasos intermedios | variable | papers y repos académicos |
| Calculadora determinista (aritmética nativa) | no aplica | no aplica | Multiplicación exacta sin límite de dígitos | no aplica | ubicua |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Rango de entrenamiento limitado a operandos de como máximo 20 dígitos; no logra generalización fiable de longitud más allá de ese límite, aunque la exactitud por token se mantiene alta justo después del borde.
- No es una calculadora: el autor advierte explícitamente que es un modelo de investigación y no un sustituto de software determinista de multiplicación.
- Sin tokenizer de lenguaje natural ni pipeline estándar: la integración requiere el código Python del repositorio y cargar el checkpoint con `weights_only=False`, lo que implica confiar en el origen del archivo.
- No hay información sobre sesgos, pero al entrenarse con datos sintéticos de dígitos, cualquier sesgo relevante sería de distribución (frecuencias de operandos) y no social.
- Riesgo de alucinación en forma de dígitos incorrectos en los casos límite (20 × 20 y superiores), donde la exactitud cae al 96,5 %.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y el carácter de investigación del modelo desaconsejan su uso en producción sin verificación externa.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, safetensors), lo que limita el despliegue en ecosistemas distintos de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidandroid/lattice-multiplication-transformer
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.23195780
- Demo interactiva: https://huggingface.co/spaces/davidandroid/lattice-multiplication-transformer-demo
- Código fuente: https://github.com/he-man-david/learning-multiplication-with-lattice-representation-using-transformer
