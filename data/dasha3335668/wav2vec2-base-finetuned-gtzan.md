# dasha3335668/wav2vec2-base-finetuned-gtzan

## Resumen

`dasha3335668/wav2vec2-base-finetuned-gtzan` es un modelo de clasificación automática de género musical (Music Genre Classification) obtenido mediante fine-tuning de `facebook/wav2vec2-base` sobre el conjunto de datos GTZAN. Lo publica el usuario `dasha3335668` en Hugging Face, con fecha de creación en diciembre de 2026 y apenas 27 descargas y 0 likes, lo que indica un modelo de carácter experimental o académico más que un artefacto listo para producción.

El modelo parte de la arquitectura Wav2Vec2 (transformer convolucional + encoder auto-supervisado sobre audio crudo) y se especializa en la tarea de asignar un género musical a fragmentos de audio. Con 94.571.146 parámetros totales y un repositorio de 1,1 GB en formato safetensors, es un modelo de tamaño medio que puede ejecutarse en GPU de consumo.

Su relevancia es limitada: se trata de un fine-tuning estándar sobre un dataset clásico (GTZAN, 10 géneros, 1000 pistas de 30 segundos) sin información publicada sobre hiperparámetros, métricas ni licencia, por lo que debe tratarse como una referencia técnica más que como un componente fiable de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer encoder sobre audio crudo, fine-tuning de `facebook/wav2vec2-base`) |
| Parámetros totales | 94.571.146 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la configuración de Wav2Vec2; no especificada en la model card) |
| Tipos de cuantización | no disponible (el repo solo publica safetensors en precisión original) |
| Idiomas soportados | no disponible (modelo de audio, no de texto; el idioma no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificación de género musical (GTZAN) |
| Pipeline declarado | no disponible |
| Tamaño del repositorio | 1,1 GB |
| Descargas / likes | 27 / 0 |

## Arquitectura y entrenamiento

El modelo se basa en Wav2Vec2, un encoder transformer que opera directamente sobre la forma de onda de audio tras una etapa de feature extraction convolucional. Wav2Vec2-base se preentrenó de forma auto-supervisada con objetivos de aprendizaje contrastivo sobre audio sin etiquetar, y en este caso se ha realizado un fine-tuning supervisado para clasificación de género musical sobre GTZAN.

No se ha publicado información sobre el número de tokens de audio, la composición exacta del dataset, la duración de los fragmentos, la estrategia de aumentación, ni si se empleó algún tipo de regularización o ajuste de hiperparámetros. Tampoco hay datos sobre si se congelaron capas del encoder o se ajustó el modelo completo. La model card no incluye innovaciones técnicas destacables más allá del fine-tuning estándar.

## Capacidades

- Clasificación de género musical en audio: asigna una de las categorías de GTZAN (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock) a un fragmento de audio.
- Procesamiento de audio crudo: acepta la forma de onda directamente, sin necesidad de extracción manual de características (MFCC, espectrogramas).
- Inferencia sobre fragmentos de audio de duración variable (limitada por la ventana configurada en el modelo).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo textual.
- No se documenta modo thinking ni capacidades multimodales más allá del audio.

## Casos de uso

- Clasificación de bibliotecas musicales: etiquetar automáticamente pistas de una colección personal o de un catálogo pequeño para organizarlas por género, usando el modelo sobre fragmentos de 30 segundos.
- Prototipado de sistemas de recomendación: usar la etiqueta de género como feature de entrada en un recomendador musical sencillo, aprovechando que el modelo trabaja sobre audio crudo.
- Investigación académica en MIR (Music Information Retrieval): servir como línea base reproducible de fine-tuning de Wav2Vec2 sobre GTZAN para comparar con otras aproximaciones (CNN sobre espectrogramas, modelos preentrenados como CLAP).
- Análisis de catálogos de streaming a pequeña escala: clasificar lotes de audio en un pipeline offline para estudios de distribución de géneros, siempre que se valide el rendimiento antes.
- Educación y demos: ilustrar en un curso o tutorial cómo adaptar un modelo auto-supervisado de audio a una tarea supervisada concreta.
- Filtrado previo en pipelines de audio: descartar o agrupar fragmentos por género antes de un procesamiento más costoso (separación de fuentes, transcripción, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta accuracy, F1 ni matriz de confusión sobre GTZAN, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB para los pesos (94,5 M de parámetros × 4 bytes), más overhead de activaciones y buffers de audio; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- VRAM estimada en fp16/bf16: en torno a 0,2 GB de pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante).
- Opciones de despliegue: `transformers` (con `Wav2Vec2ForSequenceClassification`), exportación a ONNX, o integración en pipelines de PyTorch. No se ha verificado compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dasha3335668/wav2vec2-base-finetuned-gtzan` | 94,5 M | audio (ventana no especificada) | Clasificación de género (GTZAN) | no disponible | Hugging Face, 27 descargas |
| `facebook/wav2vec2-base` | 94,5 M | audio | Representaciones auto-supervisadas | MIT (según el repo original) | Hugging Face, ampliamente usado |
| `superb/wav2vec2-base-superb-er` | 94,5 M | audio | Reconocimiento de emociones (SUPERB ER) | no disponible | Hugging Face |
| Modelos CLAP (p. ej. `laion/larger_clap_music`) | cientos de M | audio + texto | Búsqueda y clasificación cero-shot de audio musical | varía | Hugging Face |

La comparativa se limita a modelos de la misma familia (Wav2Vec2-base) o de la misma tarea (clasificación musical). No se dispone de métricas para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no reutilizable en producción.
- Sin métricas publicadas: no hay evidencia de accuracy ni de generalización; el rendimiento sobre GTZAN u otros datasets es desconocido.
- Dataset GTZAN: es un conjunto pequeño (1000 pistas, 10 géneros) con problemas conocidos de duplicados y sesgos de artistas; los modelos entrenados sobre él suelen sobreajustar y generalizar mal a música real.
- Sesgo de dominio: el modelo probablemente funcione peor en grabaciones ruidosas, en directo, con mezclas de géneros o en idiomas/regiones no representadas en GTZAN.
- Sin información sobre preprocesado: se desconoce la frecuencia de muestreo esperada, la duración de los fragmentos y si se requiere normalización, lo que dificulta la reproducibilidad.
- Riesgo de alucinación en la etiqueta: al ser un clasificador, siempre asigna una de las 10 clases, incluso ante audio que no pertenece a ninguna (silencio, voz, ruido).
- Modelo de autor individual con muy poca tracción (27 descargas, 0 likes): no hay garantía de mantenimiento ni de soporte.
- No apto para tareas fuera de la clasificación de género: no genera texto, no responde preguntas, no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/dasha3335668/wav2vec2-base-finetuned-gtzan
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Dataset GTZAN (referencia habitual): https://huggingface.co/datasets/marsyas/gtzan
- Paper original de Wav2Vec2: https://arxiv.org/abs/2006.11477
