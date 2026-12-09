# iamarvind/ayurveda-helper

## Resumen

Ayurveda Helper es una adaptación por ajuste fino del modelo Sarvam-M (24B parámetros) orientada al dominio de la medicina tradicional ayurvédica en hindi e inglés. Lo desarrolla el usuario independiente iamarvind y se distribuye como un modelo MLX de 4 bits ya fusionado, listo para ejecutar en Apple Silicon sin pasos adicionales de cuantización o ensamblaje de adaptadores.

El modelo parte de `sarvamai/sarvam-m`, un transformer denso de 23.572 millones de parámetros con licencia Apache 2.0, y aplica un LoRA de rango 8 sobre 16 capas entrenado con unos 19.600 fragmentos de texto (aproximadamente el 70% en hindi) procedentes de Wikipedia, AI4Bharat Sangraha y FineWeb-2, filtrados por densidad de términos ayurvédicos. El entrenamiento se realizó en un único MacBook Pro M4 Pro de 48 GB, lo que da una idea del perfil de recursos objetivo.

Su relevancia es acotada pero clara: demuestra un flujo completo de adaptación de dominio sobre un modelo indio de gran tamaño usando hardware de consumo y el stack MLX, y ofrece una ventana práctica para experimentar con contenido ayurvédico en hindi. No es un modelo de instrucciones ni un asistente médico: es un modelo de continuación de texto especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Sarvam-M); adaptación mediante LoRA fusionado |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 1.024) |
| Tipos de cuantizacion | 4 bits (MLX), pesos ya fusionados y cuantizados |
| Idiomas soportados | Hindi (hi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La base es Sarvam-M, un transformer denso de 23,6B parámetros. Sobre él se aplicó un LoRA de rango 8 en 16 capas, con learning rate 1e-5, batch size 1, una época y longitud máxima de 1.024 tokens; solo se entrenó el 0,08% de los pesos. El adaptador se fusionó posteriormente en los pesos base ya cuantizados a 4 bits con MLX, de modo que el repositorio contiene el modelo completo plug-and-play (13,3 GB).

Los datos de entrenamiento son 19.600 fragmentos de texto de unos 1.500 caracteres cada uno, con una mezcla aproximada del 70% en hindi: `sangraha_hi` (4.051), `wiki_en` (6.000), `fineweb2_hi` (2.949) y `wiki_hi` (7.000). Las fuentes son Wikipedia en hindi e inglés (CC BY-SA 4.0), documentos en hindi extraídos de AI4Bharat Sangraha (CC BY 4.0) y FineWeb-2, filtrados por densidad de palabras clave ayurvédicas. Se aplicó descontaminación eliminando 116 fragmentos que compartían cualquier secuencia de 8 palabras con preguntas y respuestas de BhashaBench-Ayur, y se excluyeron páginas con aspecto de examen. No hay ajuste por instrucciones ni RLHF/DPO: es un ajuste de dominio sobre texto plano. El modo de razonamiento de Sarvam-M (etiquetas think) está desactivado por defecto y se activa con `enable_thinking=True` en la plantilla de chat.

## Capacidades

- Generación de texto en hindi e inglés con vocabulario y registro del dominio ayurvédico (doshas, hierbas, tratamientos, terminología sánscrita transliterada).
- Continuación de texto estilo libro de texto: responde como prolongación de material documental, no como diálogo instruido.
- Comprensión de contenido en hindi procedente de Wikipedia y corpus indic, incluyendo texto con escritura devanagari.
- Razonamiento opcional en modo thinking heredado de Sarvam-M (desactivado por defecto).
- No dispone de tool calling ni function calling entrenado de forma específica.
- No dispone de capacidades de agente ni de razonamiento multi-paso verificadas.
- No soporta visión, audio ni otras modalidades.
- Capacidad multilingüe limitada a los dos idiomas declarados; no se ha validado el comportamiento en otras lenguas.

## Casos de uso

- Exploración de corpus ayurvédicos: generar resúmenes o continuaciones de pasajes en hindi sobre conceptos como los tridosha, útil para prototipar herramientas de divulgación sobre textos clásicos.
- Búsqueda aumentada sobre documentación: usar el modelo como generador de respuestas en un pipeline RAG donde los documentos recuperados sean textos ayurvédicos en hindi o inglés, aprovechando su vocabulario de dominio.
- Traducción asistida de terminología: borradores de equivalencias hindi-inglés de términos médicos tradicionales, siempre con revisión humana.
- Educación y divulgación: generación de material explicativo preliminar sobre prácticas ayurvédicas para plataformas en hindi, con revisión editorial obligatoria.
- Investigación en adaptación de dominio: caso de referencia para estudiar el efecto de un LoRA de rango 8 sobre un modelo indic de 24B con hardware de consumo.
- Evaluación comparativa de modelos indic: línea base especializada para contrastar con Sarvam-M sin ajustar en tareas de dominio ayurvédico.
- Desarrollo local en Apple Silicon: integración en LM Studio o scripts MLX para experimentar con inferencia 4-bit en un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 13,3 GB en 4 bits MLX; la inferencia requiere al menos unos 14-16 GB de memoria unificada para cargar pesos y trabajar con contexto moderado.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; el autor entrenó en un MacBook Pro M4 Pro de 48 GB, por lo que equipos con 24-48 GB son el rango natural.
- No está pensado para GPU NVIDIA: los pesos están en formato MLX, no en GGUF ni en safetensors estándar de PyTorch.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate`) y LM Studio en Apple Silicon. No es directamente compatible con vLLM, TGI, llama.cpp ni Ollama sin conversión previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Ayurveda Helper | ~23,6B | no disponible | Ayurveda, hi/en | Apache 2.0 | MLX 4-bit |
| sarvamai/sarvam-m | ~23,6B | no disponible | General, indic | Apache 2.0 | safetensors |
| Modelos indic generalistas de tamaño similar | no disponible | no disponible | General multilingüe | variable | variable |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas del modelo ni de su base en la información proporcionada. La diferencia principal frente a Sarvam-M es la especialización de dominio y la cuantización MLX fusionada; frente a modelos generalistas, la ventana de contexto y el rendimiento no son verificables.

## Limitaciones y advertencias

- No es consejo médico: no debe usarse para diagnóstico ni tratamiento.
- Entrenado solo con texto plano, sin ajuste por instrucciones ni chat: las respuestas pueden leerse como continuaciones de libro de texto y no como diálogo.
- El texto extraído de la web puede contener errores y afirmaciones de salud no verificadas; el filtrado por palabras clave no garantiza calidad factual.
- Riesgo elevado de alucinación en un dominio sensible como la salud, especialmente al pedir recomendaciones concretas.
- Contexto de entrenamiento limitado a 1.024 tokens; el contexto real de inferencia no está documentado.
- Solo hindi e inglés; sin validación en otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero las fuentes de datos (Wikipedia CC BY-SA 4.0, Sangraha CC BY 4.0) pueden imponer obligaciones de atribución sobre el contenido derivado.
- Formato MLX exclusivo: no apto para despliegue en infraestructura NVIDIA sin conversión.
- Modelo con muy poca tracción (29 descargas, 0 likes): sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamarvind/ayurveda-helper
- Modelo base Sarvam-M: https://huggingface.co/sarvamai/sarvam-m
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- AI4Bharat Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
