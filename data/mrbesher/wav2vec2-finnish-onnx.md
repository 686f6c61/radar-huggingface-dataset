# mrbesher/wav2vec2-finnish-onnx

## Resumen

`mrbesher/wav2vec2-finnish-onnx` es una conversión a ONNX del modelo finlandés de reconocimiento automático del habla (ASR) `GetmanY1/wav2vec2-base-fi-150k-finetuned`, desarrollado originalmente por Yaroslav Getman, Tamás Grósz, Tommi Lehtonen y Mikko Kurimo (2025). El modelo base es un Wav2Vec2-base ajustado para finlandés, y esta versión lo empaqueta en formato ONNX con cuantización mixta: pesos de matriz en 4 bits y pesos de convolución en 8 bits, lo que reduce el tamaño del repositorio a aproximadamente 0,1 GB.

El problema que resuelve es la transcripción de voz en finlandés con un modelo ligero y desplegable en entornos con recursos limitados. La entrada esperada es audio mono normalizado a 16 kHz y la salida son logits CTC, lo que permite integrarlo en pipelines de inferencia ONNX Runtime sin depender de PyTorch. Su relevancia radica en que el finlandés es un idioma con menos recursos que el inglés, y disponer de una variante cuantizada y portable facilita su uso en producción y en dispositivos con poca memoria.

El modelo está orientado exclusivamente a finlandés, tiene licencia Apache 2.0 y se publica como un artefacto de conversión; no se documentan datos propios de entrenamiento ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-base (transformer convolucional + encoder) con cabeza CTC |
| Parametros totales | no disponible (modelo base Wav2Vec2-base, cifra exacta no indicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio definida por la arquitectura Wav2Vec2, no documentada en la ficha) |
| Tipos de cuantizacion | pesos de matriz en 4 bits y pesos de convolución en 8 bits |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura corresponde a Wav2Vec2-base con cabeza de clasificación CTC para ASR. El modelo original fue ajustado por Getman, Grósz, Lehtonen y Kurimo (2025) sobre finlandés, partiendo de un modelo base etiquetado como `wav2vec2-base-fi-150k-finetuned`. La conversión a ONNX aplica cuantización mixta: matrices en 4 bits y convoluciones en 8 bits, lo que reduce el tamaño del artefacto a unos 0,1 GB.

No se dispone en la información proporcionada de datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia cuantización mixta para despliegue ONNX.

## Capacidades

- Reconocimiento automático del habla en finlandés a partir de audio mono normalizado a 16 kHz.
- Salida en forma de logits CTC, apta para decodificación greedy o con modelos de lenguaje externos.
- Inferencia mediante ONNX Runtime, sin necesidad de PyTorch en el entorno de despliegue.
- Modelo cuantizado (4 bits en matrices, 8 bits en convoluciones) para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidad multilingüe limitada al finlandés.

## Casos de uso

- Transcripción de reuniones y llamadas en finlandés: el modelo convierte audio mono a 16 kHz en logits CTC que se decodifican a texto, adecuado para actas automáticas en entornos corporativos finlandeses.
- Subtitulado de vídeo y audio en finlandés: integrable en pipelines de procesamiento por lotes con ONNX Runtime para generar transcripciones y subtítulos.
- Atención al cliente con voz en finlandés: transcripción de llamadas grabadas para análisis de calidad y búsqueda de texto en archivos de audio.
- Asistentes de voz locales en dispositivos con recursos limitados: el tamaño reducido (0,1 GB) y la cuantización permiten ejecución en CPU o dispositivos embebidos.
- Indexación y búsqueda de archivos de audio: transcripción previa para habilitar búsqueda textual sobre grabaciones en finlandés.
- Investigación en ASR de bajos recursos: punto de partida cuantizado y portable para experimentos con finlandés sin requerir GPU de gran memoria.
- Integración en aplicaciones web o servidores ligeros: el formato ONNX facilita el despliegue en servicios con ONNX Runtime y contenedores pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB, lo que sugiere una huella de memoria muy reducida compatible con CPU.
- GPU recomendadas: no disponible; al ser un modelo cuantizado y pequeño, es viable en CPU y en GPU consumer, aunque no se documentan modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de memoria, aunque no se especifican cifras.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrbesher/wav2vec2-finnish-onnx | no disponible (Wav2Vec2-base) | no disponible | no disponible | Apache 2.0 | Hugging Face, ONNX |
| GetmanY1/wav2vec2-base-fi-150k-finetuned | no disponible (Wav2Vec2-base) | no disponible | no disponible | no disponible en la información | Hugging Face |
| Wav2Vec2-base (original, inglés) | ~95 M (referencia pública) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a señalar que este modelo es una conversión ONNX cuantizada del modelo finlandés de Getman et al.; no hay datos de rendimiento ni de parámetros exactos en la información proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo entrenado en finlandés, su cobertura dialectal y de acentos puede ser desigual.
- Riesgo de alucinación: en ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o con habla solapada; no hay evaluación publicada.
- Limitaciones de contexto o idioma: solo finlandés; no soporta otros idiomas ni tareas distintas de ASR.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar la licencia del modelo base por si difiere.
- Caveats para producción: la cuantización a 4 bits en matrices puede degradar la precisión frente al modelo original; no se han publicado métricas comparativas. La entrada debe ser audio mono a 16 kHz normalizado; no se documenta el preprocesado exacto ni el vocabulario CTC.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mrbesher/wav2vec2-finnish-onnx
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-fi-150k-finetuned
