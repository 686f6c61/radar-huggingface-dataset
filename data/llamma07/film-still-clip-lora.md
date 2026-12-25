# llamma07/film-still-clip-lora

## Resumen

Film-Still CLIP LoRA es un adaptador LoRA sobre el codificador de texto e imagen CLIP ViT-L/14 de OpenAI, desarrollado por el usuario llamma07 y publicado en Hugging Face. Su propósito es la recuperación de fotogramas de cine (image-text retrieval) a partir de descripciones cinematográficas en lenguaje natural que abarcan escenario, iluminación, paleta de color, encuadre y atmósfera. El modelo base, CLIP ViT-L/14, permanece congelado, y solo se entrena un conjunto reducido de deltas LoRA en las proyecciones de salida de la atención multi-cabeza tanto de la torre visual como de la textual.

Con aproximadamente 10.961 fotogramas extraídos de una colección personal de películas de varias décadas y géneros, el adaptador ajusta el espacio de representación conjunta para captar vocabulario cinematográfico específico que CLIP generalista no distingue bien. La relevancia inmediata es práctica: el adaptador es de rango 4, los pesos ocupan muy poco espacio, la licencia es MIT y se carga sobre la instalación estándar de OpenAI CLIP, con la salvedad de que requiere una implementación LoRA personalizada que no es compatible con PEFT sin adaptaciones. Las métricas publicadas (R@1 del 76,3 % frente al 36,8 % del modelo base) están calculadas sobre un split aleatorio donde los mismos largometrajes aparecen en entrenamiento y prueba, por lo que sobreestiman la generalización a películas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (torre visual ViT-L con parches de 14 px y torre textual transformer) con deltas LoRA en `out_proj` de las 36 capas de atención multi-cabeza (18 en cada torre) |
| Parametros totales | No disponible de forma explícita; el adaptador contiene aproximadamente 72 tensores LoRA de rango 4 (36 bloques × `lora_A` + `lora_B`); el resto de pesos de CLIP ViT-L/14 permanece congelado (alrededor de 427 M parámetros en el modelo base, dato no corroborado en la ficha del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la torre textual de CLIP ViT-L/14 está limitada a 77 tokens por secuencia) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en un checkpoint PyTorch (`lora_best.pt`) y el autor carga el modelo base en `float` |
| Idiomas soportados | No disponible (el autor no documenta multilingüismo; CLIP de OpenAI está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`lora_best.pt`); el modelo base se carga por separado con `clip.load("ViT-L/14")` (formato `torch` propio de OpenAI CLIP) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CLIP ViT-L/14 con todas las capas del modelo base congeladas. La intervención se limita a sustituir el `out_proj` de cada bloque `nn.MultiheadAttention` (visual y textual) por una capa LoRA de rango 4 con `alpha = 32`, es decir, un factor de escala de 8. El delta se materializa como `lora_B @ lora_A` y se suma directamente al peso original mediante una propiedad `.weight`, porque las cabezas de atención de `nn.MultiheadAttention` de PyTorch leen el atributo `.weight` en lugar de invocar el método `forward()` de la proyección. Esto hace que el checkpoint no sea un adaptador PEFT estándar y obliga a reproducir la clase `LoRALayer` del autor. La pérdida de entrenamiento es contrastiva simétrica de tipo InfoNCE con temperatura 0,07. Se entrenó durante 10 épocas como máximo con parada temprana si la pérdida de validación no mejoraba en 3 épocas, usando AdamW con tasa de aprendizaje 1e-3, decaimiento de pesos 0,01, recocido coseno y recorte de gradiente con norma máxima 1,0.

Los datos son 10.961 fotogramas extraídos de una colección personal de películas, repartidos en 80 % de entrenamiento (8.768), 10 % de validación (1.096) y 10 % de prueba (1.097) mediante barajado aleatorio sin semilla fija. Cada fotograma se etiquetó con una única frase generada por un modelo de visión-lenguaje (Gemma servido con Ollama, etiqueta `gemma4:latest`, 9,6 GB) que debía describir escenario, iluminación, paleta, encuadre y atmósfera. El autor indica explícitamente que no hubo curación humana: todas las descripciones automáticas se emplearon tal cual, y la verificación se redujo a una comprobación manual de unas 15 parejas elegidas al azar. El entrenamiento y la evaluación se ejecutaron íntegramente en CPU en un MacBook Air con chip Apple M4 y 16 GB de memoria unificada, sin usar el backend MPS.

## Capacidades

- Recuperación multimodal de fotogramas de cine a partir de texto descriptivo: dado un prompt como "plano general de un paso de montaña nevado al anochecer, tonos azules fríos, figura solitaria, aislamiento", devuelve los fotogramas del corpus indexado más próximos en el espacio de embeddings.
- Codificación de texto e imagen con la API estándar de CLIP (`encode_image` y `encode_text`), intercambiables con cualquier pipeline que use CLIP ViT-L/14.
- Alineación con vocabulario cinematográfico: escenario interior o exterior, tipo de localización, calidad y dirección de la luz, temperatura de color, paleta dominante, encuadre (general, medio, corto) y registro emocional o atmósfera.
- Búsqueda texto-a-imagen y búsqueda imagen-a-imagen o imagen-a-prompt sobre un índice vectorial, mediante similitud del coseno.
- Clasificación cero-disparos de fotogramas si se compara con descripciones candidatas, dentro del esquema de zero-shot de CLIP.
- No ofrece generación de texto, ni visión generativa, ni razonamiento de múltiples pasos, ni tool calling, ni soporte de agentes: es un modelo de representación y recuperación.
- No se documenta capacidad multilingüe; la distribución de las descripciones es inglés, derivado de los prompts de etiquetado y del modelo de captioning.

## Casos de uso

- Búsqueda por lenguage natural en archivos audiovisuales y videotecas: indexar previamente los fotogramas con `encode_image` y almacenar sus embeddings en un motor vectorial (FAISS, Milvus, Qdrant) para que un documentalista consulte con frases largas de estilo cinematográfico y recupere planos concretos en milisegundos.
- Referencia visual para guion y preproducción: dado un párrafo del guion o una nota de dirección sobre paleta e iluminación, obtener un tablero de referencias de planos de películas existentes con tono equivalente.
- Recuperación de inspiración de color y luz para dirección de fotografía: el modelo discrimina temperatura de color y dirección de luz porque así se le describieron las etiquetas, lo que lo hace útil para seleccionar planos de referencia por esquema lumínico.
- Construcción de datasets de cine etiquetados: usar las recuperaciones para agrupar planos por atmósfera y buscar etiquetas coherentes en corpus no etiquetados.
- Demonstration de patrones de lazy loading y fine-tuning ligero sobre CLIP: el autor publica el código de carga, lo que convierte este repositorio en una referencia reproducible para adaptar CLIP con LoRA en entornos sin GPU dedicadas.
- Evaluación de pipelines de recuperación multimodal en investigación: sirve como baseline ajustado de dominio para comparar contra CLIP genérico o contra CLIP ViT-L/14 con otras técnicas de adaptación, con la cautela del sesgo de split descrito.
- Prototipado educativo y demostraciones interactivas de búsqueda semántica sobre colecciones pequeñas de imágenes, ya que el adaptador añade mínimos requisitos de almacenamiento y no necesita reentrenar el backbone.

## Benchmarks y rendimiento

Métricas de Recall@k sobre un conjunto de prueba retenido de 1.097 parejas (imagen, descripción), con recuperación contra todo el conjunto de prueba:

| Metrica | CLIP ViT-L/14 base | Film-Still CLIP LoRA |
|---|---|---|
| R@1 | 36,8 % | 76,3 % |
| R@5 | 59,6 % | 93,2 % |
| R@10 | 68,4 % | 96,6 % |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u análogos) además de los recR@k anteriores. Advertencia metodológica: el reparto entrenamiento/validación/prueba se realizó barajando fotogramas individuales sin fijar semilla, de modo que fotogramas del mismo largometraje y de escenas casi idénticas aparecen a la vez en entrenamiento y prueba; las cifras deben interpretarse como cota superior del rendimiento en películas no vistas.

## Requisitos de hardware

- El almacenamiento del adaptador es mínimo: 72 tensores LoRA de rango 4 sobre proyecciones de salida de 768 y 1024 dimensiones, con un tamaño del orden de unas decenas de megabytes o menos según la precisión del checkpoint.
- El grueso del requisito corresponde al modelo base CLIP ViT-L/14. En `float16` o `bfloat16` la inferencia ocupa del orden de 1-2 GB de VRAM, más el coste de procesar los lotes de imágenes; en `float32`, como carga el autor, del orden de 2-3 GB.
- Cabe en cualquier GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4080 y RTX 4090 lo ejecutan sin problemas. También es viable en placas con 4-6 GB si se limita el tamaño de lote.
- Opciones de despliegue: scripts propios de OpenAI CLIP con PyTorch, `clip.load("ViT-L/14")` más la clase `LoRALayer` del autor; exportación a ONNX o a un motor como TensorRT tras fusionar los deltas de forma permanente en el peso; también es posible usar `transformers` de Hugging Face si se adapta la inyección de pesos. Las variantes GGUF no están disponibles para este adaptador en la información facilitada.
- El autor entrenó y evaluó en CPU sobre un MacBook Air M4 con 16 GB de memoria unificada; no se han publicado cifras de latencia ni de throughput. La cuantización de una torre ViT-L/14 a FP16 o INT8 mediante frameworks de inferencia aceleraría tanto el entrenamiento como la extracción de embeddings.
- Almacenamiento de embeddings para el índice: 768 dimensiones por fotograma de la torre visual de ViT-L/14, unos 3 KB por imagen en `float32` y 1,5 KB en `float16`; el corpus de 10.961 fotogramas cabe en decenas de megabytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (R@1 en su test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Film-Still CLIP LoRA (este) | Adaptador LoRA sobre ~427 M del backbone | 77 tokens en torre textual | 76,3 % (split con fuga entre películas) | MIT | Hugging Face |
| CLIP ViT-L/14 de OpenAI | Alrededor de 427 M | 77 tokens | 36,8 % en el mismo test | MIT | Repositorio oficial de OpenAI y Mirrors |
| CLIP ViT-B/32 de OpenAI | Alrededor de 151 M | 77 tokens | No evaluado en este repositorio | MIT | Repositorio oficial de OpenAI |
| SigLIP de Google | Distintos tamaños | 64 tokens | No disponible en la información proporcionada | Apache-2.0 en la mayoría de variantes según documentación de Google | Hugging Face |

La comparación directa solo es honesta dentro del mismo conjunto de prueba del autor; las cifras de SIGLIP y ViT-B/32 no se han medido con su distribución de descripciones cinematográficas. Frente a CLIP genérico, la ventaja es el vocabulario de iluminación, paleta y encuadre; frente a modelos como SIGLIP, esta ficha no tiene datos comparativos.

## Limitaciones y advertencias

- Las descripciones de entrenamiento las generó automáticamente un modelo de visión-lenguaje (Gemma por Ollama) y no se curaron ni filtraron manualmente; errores, descripciones genéricas o desajustes pueden estar presentes en toda la distribución.
- La evaluación se hizo únicamente con ese mismo estilo de descripción y en el mismo dominio de fotogramas, con fuga de películas entre particiones de entrenamiento y prueba; se espera una caída notable en películas nuevas y ante formulaciones de consulta distintas.
- No se ha evaluado el sesgo demográfico ni de representación sobre el corpus de fotogramas.
- La torre textual de CLIP ViT-L/14 codifica hasta 77 tokens, lo que limita la longitud de las consultas descriptivas ricas; descripciones más largas hay que truncarlas o trocearlas y promediar embeddings.
- El adaptador no es un PEFT estándar; cargarlo con `peft.AutoPeftModel` u otros flujos habituales no funciona y requiere la implementación de `LoRALayer` del autor, con el riesgo de errores silenciosos si se fuerza `strict=False` con claves incorrectas.
- El split se generó sin semilla fija, de modo que las ejecuciones no son reproducibles de forma exacta.
- Riesgo de alucinación nulo en el sentido de generación de texto (no genera texto), pero el modelo puede devolver falsos positivos en recuperaciones ambiguas si el corpus es heterogéneo y las consultas usan el estilo equivocado.
- Aunque la licencia MIT es permisiva, la del modelo base CLIP está sujeta a los términos de uso de OpenAI que el usuario debe verificar; el repo no hereda la licencia MIT necesariamente para los pesos base.
- Las etiquetas del etiquetador `gemma4:latest` de Ollama pueden variar entre descargas, por lo que no se acredita la precisión exacta del modelo que generó las etiquetas.
- No se proporciona información sobre soporte multilingüe; para consultas en español se recomienda comprobar la calidad de recuperación antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/llamma07/film-still-clip-lora
- Repositorio de OpenAI CLIP: https://github.com/openai/CLIP
- Modelo base en Hugging Face: https://huggingface.co/openai/clip-vit-large-patch14
- Página de Gemma en Ollama (etiquetador usado en el pipeline de captions): https://ollama.com/library/gemma
