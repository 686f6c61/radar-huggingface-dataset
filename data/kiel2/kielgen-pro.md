# kiel2/KielGen-Pro

## Resumen

KielGen-Pro (denominado Kiel-2.1-Omni en su model card) es un modelo multimodal de 2.089 millones de parámetros derivado de deepseek-ai/Janus-Pro-1B mediante fine-tuning con un currículo personalizado y fusión de adaptadores LoRA. Lo publica el usuario kiel2 en Hugging Face y combina dos capacidades en un mismo modelo: generación de texto a imagen y comprensión visual conversacional (image understanding y chat multimodal).

El modelo se distribuye en formato safetensors para la librería transformers, con soporte declarado para carga en 16 bits y en 4 bits mediante BitsAndBytes (cuantización NF4 con doble cuantización). Al estar basado en Janus-Pro-1B, hereda la arquitectura de causal LM multimodal de DeepSeek, con un codificador de visión acoplado a un language model que genera tanto tokens de texto como tokens de imagen de forma autorregresiva.

Su relevancia práctica radica en que ofrece generación y comprensión de imagen en un único checkpoint de tamaño compacto (en torno a 2.000 millones de parámetros), lo que permite desplegarlo en GPUs de consumo con cuantización de 4 bits. No obstante, la información pública disponible es escasa: no hay licencia declarada, ni idiomas especificados, ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal causal LM basada en Janus-Pro-1B (decodificador autorregresivo con codificador de vision) |
| Parametros totales | 2.089.297.547 (aproximadamente 2,09 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16-bit (float16) y 4-bit (BitsAndBytes NF4 con doble cuantizacion) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 49,7 GB |
| Modelo base | deepseek-ai/Janus-Pro-1B |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

KielGen-Pro se construye sobre Janus-Pro-1B, un modelo multimodal de DeepSeek que desacopla la codificación visual y la generación de imagen en dos espacios separados: un codificador de comprensión visual para interpretar imágenes de entrada y un tokenizador de imagen discreto para la generación de imágenes autorregresiva. El decodificador es un transformer causal que procesa tanto tokens de texto como tokens de imagen, permitiendo que un mismo backbone realice tareas de descripción de imagen y de síntesis de imagen a partir de texto.

El proceso de ajuste declarado por el autor consiste en un fine-tuning con "currículo personalizado" sobre el modelo base, seguido de la fusión de los adaptadores LoRA en los pesos finales (etiqueta lora-merged). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla si hubo ajuste del codificador de visión o solo del language model. La model card únicamente documenta los procedimientos de carga en 16 y 4 bits y ejemplos de inferencia para chat multimodal y generación de imagen.

## Capacidades

- Generación de texto a imagen autorregresiva: produce imágenes a partir de prompts descriptivos mediante tokens de imagen discretos.
- Comprensión de imágenes: describe escenas, estilos arquitectónicos, iluminación y contenido visual a partir de una imagen de entrada.
- Chat multimodal multi-turno: soporta conversaciones con marcadores de imagen intercalados en el prompt.
- Generación de texto: pipeline declarado como text-generation, con decodificación por muestreo (temperatura y top-p configurables).
- Carga con cuantización de 4 bits: permite ejecutar el modelo con menor huella de memoria usando BitsAndBytes.
- Integración con el ecosistema transformers y el procesador VLChatProcessor de Janus.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripción automática de imágenes para catálogos de producto: el modelo puede recibir una fotografía y generar una descripción detallada del estilo, la iluminación y la composición, útil para enriquecer fichas de e-commerce sin intervención manual.
- Generación de ilustraciones a partir de descripciones textuales: mediante el modo text-to-image, se pueden crear bocetos o ilustraciones para prototipos de interfaces, presentaciones o material editorial a partir de prompts en lenguaje natural.
- Asistentes conversacionales con entrada visual: el soporte de chat multimodal permite construir asistentes que interpretan capturas de pantalla, diagramas o fotografías dentro de una conversación multi-turno.
- Accesibilidad y alt-text: generación automática de texto alternativo para imágenes en plataformas de contenido, aprovechando la capacidad de comprensión visual del modelo.
- Moderación y análisis de contenido visual: el modelo puede analizar imágenes entrantes y producir descripciones textuales que alimenten pipelines de revisión de contenido.
- Prototipado rápido en investigación multimodal: al ser un checkpoint de ~2.000 millones de parámetros con cuantización de 4 bits, es adecuado para experimentar con pipelines de visión-lenguaje en una única GPU de consumo.
- Enriquecimiento de datasets: generar descripciones o variaciones de imágenes para ampliar conjuntos de datos de entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en 16 bits: aproximadamente 4-5 GB para los pesos del modelo (2,09 mil millones de parámetros en float16), más memoria adicional para el codificador de visión, el procesador y las cachés de atención durante la generación.
- VRAM estimada en 4 bits (NF4): aproximadamente 1,5-2,5 GB para los pesos, con overhead adicional de activaciones y del codificador visual.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para 16 bits; GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 son suficientes en 4 bits. Para mayor throughput en producción, A100 o H100.
- Cabe en GPU de consumo: sí, especialmente con cuantización de 4 bits.
- Opciones de despliegue: carga nativa con transformers y trust_remote_code mediante la clase MultiModalityCausalLM de Janus; cuantización con BitsAndBytes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La generación de imagen autorregresiva es inherentemente más lenta que la generación de texto, ya que requiere decodificar cientos de tokens de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KielGen-Pro (Kiel-2.1-Omni) | ~2,09 mil millones | No disponible | Texto a imagen y comprensión visual | No disponible | Hugging Face (kiel2/KielGen-Pro) |
| deepseek-ai/Janus-Pro-1B | ~2 mil millones | No disponible en esta ficha | Texto a imagen y comprensión visual | No disponible en esta ficha | Hugging Face (modelo base) |
| Janus-Pro-7B | ~7 mil millones | No disponible en esta ficha | Texto a imagen y comprensión visual | No disponible en esta ficha | Hugging Face (familia Janus-Pro) |

KielGen-Pro es un fine-tuning comunitario de Janus-Pro-1B, por lo que su comparación natural es con el propio modelo base y con la variante de 7B de la misma familia. Frente a Janus-Pro-1B, KielGen-Pro añade adaptadores LoRA fusionados y un currículo de ajuste propio, aunque no hay benchmarks públicos que cuantifiquen la mejora. Frente a Janus-Pro-7B, KielGen-Pro es aproximadamente 3,5 veces más pequeño, lo que reduce los requisitos de VRAM a costa de capacidad potencial.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo, lo que impide determinar si el uso comercial está permitido. Es un riesgo relevante para producción.
- Idiomas no especificados: no hay información sobre el soporte multilingüe; el modelo base Janus-Pro está orientado principalmente al inglés.
- Sin benchmarks publicados: no existen métricas objetivas de calidad para generación de imagen ni para comprensión visual en este checkpoint concreto.
- Riesgo de alucinación: como todo modelo generativo, puede producir descripciones inexactas de imágenes o imágenes que no correspondan fielmente al prompt.
- Longitud de contexto desconocida: no se documenta la ventana de contexto, lo que dificulta planificar conversaciones largas.
- Procedencia comunitaria: el autor es un usuario individual (kiel2) con 131 descargas y 1 like en el momento de la consulta; no hay evidencia de validación externa ni de auditoría del proceso de entrenamiento.
- Dependencia de trust_remote_code: la carga requiere ejecutar código remoto del repositorio, lo que implica un riesgo de seguridad que debe evaluarse antes de desplegar.
- Repositorio de gran tamaño: 49,7 GB, probablemente por incluir múltiples variantes de pesos; conviene revisar qué archivos se descargan antes de clonar.
- Generación de imagen lenta: la decodificación autorregresiva de tokens de imagen implica latencias altas en comparación con modelos de difusión.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/KielGen-Pro
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
