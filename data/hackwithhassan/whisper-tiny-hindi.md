# Hackwithhassan/whisper-tiny-hindi

## Resumen

whisper-tiny-hindi es un ajuste fino de openai/whisper-tiny sobre el conjunto de entrenamiento de FLEURS Hindi, desarrollado por el usuario Hackwithhassan. El modelo resuelve un problema concreto y bien documentado: la versión original de whisper-tiny transcribe el hindi en caracteres latinos romanizados o en inglés en lugar de usar el alfabeto devanagari, lo que lo hace prácticamente inutilizable para hindi real. Tras el ajuste fino, el modelo pasa a producir salida en devanagari, con una mejora drástica en las métricas.

La particularidad técnica más relevante no es el modelo en sí, sino el entorno en el que se ejecuta: el autor ha reimplementado Whisper desde cero en PyTorch (front-end de audio, encoder-decoder, tokens multitarea, identificación de idioma y búsqueda por haces con caché KV). El checkpoint publicado es un state dict de PyTorch para esa implementación propia, no un modelo compatible con la librería `transformers`.

El modelo es deliberadamente pequeño: 39 millones de parámetros y unas 2.115 muestras de entrenamiento. Con un WER del 49,2 % en el conjunto de test de FLEURS Hindi, es una pieza demostrativa y educativa, no una solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), reimplementado desde cero en PyTorch |
| Parametros totales | 39 M (según la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) |
| Licencia | MIT |
| Formato de pesos | State dict de PyTorch (`.pt`) para la clase `Whisper` del repositorio del autor; no es un modelo `transformers` |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-tiny, un transformer encoder-decoder con 39 millones de parámetros diseñado para transcripción de audio en ventanas de 30 segundos. La inferencia se realiza sobre una reimplementación completa en PyTorch del pipeline de Whisper, que incluye el front-end de audio, el encoder-decoder, los tokens multitarea, la identificación de idioma y la búsqueda por haces con caché KV.

El ajuste fino se realizó sobre el conjunto de entrenamiento de FLEURS Hindi (2.115 clips de audio), durante 4.000 pasos con batch de 4 y acumulación de gradiente de 2, tasa de aprendizaje de 1e-5, 400 pasos de calentamiento y sin dropout. El entrenamiento completo tardó 83 minutos en un Apple M1 Pro. El WER de validación (100 clips) bajó del 58,9 % en el paso 500 al 48,6 % en el paso 1.500, y después se mantuvo entre el 48 % y el 50 %, lo que indica que el modelo ha agotado lo que este volumen de datos puede aportar. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en hindi con salida en alfabeto devanagari.
- Identificación de idioma integrada en el pipeline de inferencia (`--langs hi` para forzar hindi).
- Decodificación greedy y búsqueda por haces configurable (`--beam 5`).
- Funcionamiento sobre audio de hasta 30 segundos por ventana, según el diseño estándar de Whisper tiny.
- Ejecución local en CPU o GPU mediante la implementación propia del repositorio, sin dependencia de `transformers`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio generativo ni otras modalidades más allá de ASR.

## Casos de uso

- Demostración educativa de ajuste fino de ASR: el modelo sirve para ilustrar cómo un ajuste fino con pocos datos corrige el colapso de un modelo multilingüe hacia la romanización en un idioma con alfabeto no latino.
- Prototipado rápido de transcripción en hindi: con 39 M de parámetros y un checkpoint de 0,2 GB, se puede desplegar en un portátil para validar ideas antes de invertir en modelos mayores.
- Evaluación de pipelines ASR propios: al ejecutarse sobre una reimplementación desde cero de Whisper, es útil para comparar el comportamiento de esa implementación frente a la de referencia de OpenAI.
- Pruebas de integración en aplicaciones de dictado en hindi en entornos con recursos muy limitados, donde un modelo tiny es la única opción viable.
- Investigación sobre sesgos de romanización: permite estudiar por qué whisper-tiny original produce salidas en caracteres latinos y cómo el ajuste fino lo corrige.
- Generación de datos de entrenamiento sintéticos en devanagari a pequeña escala, siempre con revisión humana dado el nivel de error.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test completo de FLEURS Hindi, con decodificación greedy:

| Modelo | WER | CER |
|---|---|---|
| openai/whisper-tiny original | 138,9 % | 122,7 % |
| whisper-tiny-hindi (este modelo) | 49,2 % | 21,2 % |

El WER superior al 100 % del modelo original refleja que su salida en romanización o en inglés no coincide con la referencia en devanagari. El autor no publica comparaciones con otros modelos ajustados a hindi.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 39 M de parámetros, más el coste del front-end de audio; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el entrenamiento se completó en un Apple M1 Pro en 83 minutos, lo que da una idea del reducido coste computacional.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650) e incluso en CPU para audio corto.
- Opciones de despliegue: únicamente la implementación propia del repositorio `whisper-from-scratch` (scripts `evaluate.py` y clase `Whisper`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con el pipeline de `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | WER FLEURS Hindi | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-tiny-hindi | 39 M | Hindi | 49,2 % (declarado) | MIT | State dict PyTorch |
| openai/whisper-tiny | 39 M | Multilingüe | 138,9 % (declarado por el autor) | MIT | Safetensors / transformers |
| openai/whisper-small | 244 M | Multilingüe | No disponible | MIT | Safetensors / transformers |
| openai/whisper-medium | 769 M | Multilingüe | No disponible | MIT | Safetensors / transformers |

No se dispone de datos de benchmarks de otros modelos ajustados específicamente a hindi en la información proporcionada, por lo que la comparación con alternativas equivalentes queda limitada a los tamaños superiores de la familia Whisper, cuyas métricas en FLEURS Hindi no se han publicado aquí.

## Limitaciones y advertencias

- El propio autor advierte que un WER del 49 % es aceptable para una demostración, pero no para producción.
- Entrenado únicamente con habla leída de FLEURS: el rendimiento empeora con audio ruidoso, conversacional o con code-mixing hindi-inglés (hinglish).
- Solo 2.115 clips de entrenamiento; el WER de validación se estancó entre el 48 % y el 50 %, señal de que el modelo ha alcanzado el techo de estos datos.
- Riesgo alto de errores de transcripción y de alucinación de texto, habitual en modelos Whisper pequeños.
- El checkpoint no es un modelo `transformers`: requiere clonar el repositorio del autor y usar su clase `Whisper`, lo que limita la portabilidad y la integración con herramientas estándar.
- Licencia MIT, que permite uso comercial, pero sin garantías de ningún tipo por parte del autor.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente.
- Sin soporte documentado de cuantización ni de aceleración con kernels optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hackwithhassan/whisper-tiny-hindi
- Repositorio de la implementación desde cero: https://github.com/ANDROIDHASSAN/whisper-from-scratch
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
