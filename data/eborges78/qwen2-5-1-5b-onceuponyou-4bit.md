# eborges78/Qwen2.5-1.5B-OnceUponYou-4bit

## Resumen
Qwen2.5-1.5B-OnceUponYou-4bit es un ajuste fino (fine-tune) cuantizado a 4 bits del modelo base Qwen2.5-1.5B de Alibaba, publicado por el usuario eborges78 en Hugging Face. Está orientado a la generación de texto conversacional en inglés y se distribuye en formato MLX, la librería de Apple para ejecutar modelos de forma nativa en Apple Silicon (chips M1/M2/M3/M4).

El modelo deriva de la familia Qwen2.5, de arquitectura transformer densa con 1.500 millones de parámetros aproximados en su versión original. El autor documenta el proceso de entrenamiento en un artículo titulado "Teaching a pocket-sized AI to tell stories", lo que sugiere que el fine-tune está orientado a la narración de historias.

Su relevancia radica en que permite ejecutar un modelo conversacional en equipos de consumo con memoria unificada de Apple sin necesidad de GPUs dedicadas, aunque el número de descargas (3) y likes (0) indica que se trata de un experimento personal con escaso respaldo de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen2) |
| Parametros totales | No disponible (el recuento sin verificar indica 1.5B en el nombre del modelo, según la información de Hugging Face) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso de la familia Qwen2. Se distribuye cuantizado a 4 bits en formato MLX, con pesos en safetensors compatibles con el ecosistema de Apple Silicon.

El autor indica en la model card que el fine-tune se realizó con el método descrito en su artículo "Teaching a pocket-sized AI to tell stories", enmarcado en la generación de narraciones. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se detalla si el ajuste se hizo sobre la versión cuantizada o sobre el modelo en precisión completa.

## Capacidades
- Generación de texto conversacional en inglés.
- Narración de historias, orientación declarada del fine-tune según el artículo del autor.
- Generación de texto encadenada multi-turno (pipeline: text-generation, con etiqueta "conversational").
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, tool calling ni uso de agentes.

## Casos de uso
- Generación de cuentos y microrrelatos: el modelo puede crear narraciones breves en inglés de forma local en un Mac, sin conexión a la nube ni coste de API, aprovechando su orientación al storytelling.
- Prototipado de chatbot conversacional en Apple Silicon: permite validar flujos conversacionales básicos con inferencia nativa MLX antes de escalar a un modelo mayor.
- Aplicaciones de escritorio o móviles en macOS/iOS: la cuantización de 4 bits reduce el consumo de memoria y permite integrar el modelo en apps locales de edición de texto creativo.
- Educación y experimentación: útil como ejemplo didáctico para aprender a hacer fine-tunes pequeños en MLX y comparar su rendimiento con el modelo base.
- Filtros de generación creativa offline: contextos sin conexión o con requisitos de privacidad, donde el texto generado no sale del dispositivo.
- Evaluación de técnicas de cuantización: permite estudiar la degradación de la calidad narrativa al comparar con el Qwen2.5-1.5B original en precisión completa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: el repositorio ocupa 0,9 GB, por lo que el modelo cabe fácilmente en la memoria unificada de cualquier chip Apple Silicon (M1 y superiores).
- GPUs recomendadas: Apple Silicon (M1, M1 Pro/Max/Ultra, M2, M3, M4). No es compatible de forma nativa con CUDA; para GPU NVIDIA habría que exportar a otro formato, no documentado por el autor.
- Consumer GPU: en el ecosistema Apple cabe en todos los equipos actuales; en NVIDIA sería necesario convertir los pesos a GGUF o safetensors estándar y usar una GPU con al menos 2-3 GB de VRAM.
- Despliegue: MLX (mlx-lm) es la vía principal; también podría convertirse a GGUF para llama.cpp/Ollama, aunque no está documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-OnceUponYou-4bit | 1.5B (según nombre, sin verificar) | No disponible | No disponible | No disponible | Hugging Face, MLX, 3 descargas |
| Qwen2.5-1.5B (original) | 1.5B | 32K tokens (según documentación oficial de Alibaba, no verificada aquí) | Benchmarks publicados por Alibaba | Apache 2.0, según el modelo base | Amplia en Hugging Face, múltiples formatos |
| Llama 3.2 1B | 1.2B | 128K tokens | Benchmarks publicados por Meta | Llama 3.2 Community License | Amplia en Hugging Face, GGUF/MLX |
| Gemma 2 2B | 2.6B | 8K tokens | Benchmarks publicados por Google | Gemma Terms of Use | Amplia en Hugging Face |

Nota: los datos de contexto y licencia de los modelos alternativos provienen de conocimiento general y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias
- Sesgos conocidos: al ser un fine-tune de Qwen2.5 hereda los sesgos del modelo base. No hay documentación específica sobre sesgos introducidos por el dataset narrativo.
- Riesgo de alucinación: alto en contenido factual, ya que el entrenamiento se enfoca en narración; no es apto para tareas de precisión factual sin verificación.
- Limitaciones de idioma y contexto: solo se declara inglés; la longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con conversaciones largas.
- Licencia: la licencia no está disponible en la model card, por lo que no se puede confirmar si se permite el uso comercial. Antes de uso en producción, debe verificarse tanto la licencia del fine-tune como la licencia del modelo base (Qwen2.5 original, Apache 2.0 según Alibaba).
- Caveats de producción: el formato MLX limita su despliegue a Apple Silicon; las 3 descargas y 0 likes indican un proyecto experimental sin validación de la comunidad. El autor advierte de que el recuento de parámetros de Hugging Face no está verificado, lo que añade incertidumbre sobre el tamaño real.
- Cuantización 4-bit: puede degradar la calidad de generación respecto al modelo original; no hay evidencia publicada sobre la magnitud de esta degradación.

## Enlaces
- Hugging Face: https://huggingface.co/eborges78/Qwen2.5-1.5B-OnceUponYou-4bit
- Blog del autor sobre el entrenamiento: https://www.eborges.fr/tiny-ai-tells-stories/
- Repositorio MLX de Apple: https://github.com/ml-explore/mlx
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
