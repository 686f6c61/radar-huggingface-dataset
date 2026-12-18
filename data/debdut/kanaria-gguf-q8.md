# debdut/kanaria-gguf-q8

## Resumen

Kanaria v1.0 GGUF (q8) es una conversión al formato GGUF del modelo base `Parakeet-Inc/kanaria`, un modelo de reconocimiento automático del habla (ASR) de arquitectura RNN-T (Recurrent Neural Network Transducer) orientado exclusivamente al idioma japonés. Lo publica el usuario `debdut` en Hugging Face y su propósito es permitir la inferencia local del modelo mediante `transcribe-cpp`, una implementación en C++ para transcripción de audio.

El modelo conserva las características del original: extracción de características Kaldi de 80 bins (fbank), un decodificador RNN-T sin estado con contexto de 2 tokens y decodificación voraz (greedy). Los pesos están cuantizados en Q8_0 para las capas lineales/matmul y en F16 para convoluciones, normalizaciones y embeddings, lo que reduce el tamaño en disco a unos 287 MB.

Su relevancia es limitada pero concreta: ofrece una alternativa ligera y ejecutable en CPU para transcripción de audio en japonés, sin dependencias de frameworks pesados. No obstante, la información pública disponible es muy escasa (sin licencia declarada, sin benchmarks publicados y con cero descargas), por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Recurrent Neural Network Transducer) con decodificador sin estado de contexto 2 tokens |
| Parametros totales | 263.272.577 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de texto generativo) |
| Tipos de cuantizacion | Q8_0 (lineales/matmul), F16 (convoluciones, normalizaciones, embeddings) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`kanaria` architecture, 1171 tensores) |

## Arquitectura y entrenamiento

Kanaria emplea una arquitectura RNN-T, un paradigma clásico de reconocimiento automático del habla que combina un encoder acústico, un predictor de red y una red de unión (joint network). El decodificador es sin estado y utiliza un contexto de 2 tokens, lo que simplifica la inferencia en streaming o por segmentos. Las características de entrada son fbank de Kaldi con 80 bins, estándar en pipelines ASR.

La decodificación es voraz (greedy), sin búsqueda por haz (beam search) ni modelos de lenguaje externos, lo que prioriza velocidad y simplicidad sobre precisión máxima. No se dispone de información sobre el dataset de entrenamiento, el número de tokens/horas de audio utilizadas, ni si hubo técnicas de ajuste como RLHF o fine-tuning específico. El autor tampoco documenta innovaciones técnicas adicionales más allá de la preservación de las características del modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés.
- Extracción de características acústicas mediante fbank de Kaldi (80 bins).
- Decodificación RNN-T voraz con contexto de 2 tokens.
- Inferencia local mediante `transcribe-cpp` (implementación en C++).
- Compatible con el ecosistema GGUF (lectura con `gguf.GGUFReader`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No dispone de modo de razonamiento ni capacidades de agente.
- Multilingüismo limitado exclusivamente al japonés.

## Casos de uso

- Transcripción de audio en japonés en entornos sin GPU: el modelo cabe en CPU y ocupa unos 287 MB en disco, lo que permite ejecutarlo en dispositivos con recursos limitados mediante `transcribe-cpp`.
- Subtitulado offline de contenido en japonés: al ser un modelo ligero y sin dependencias pesadas, puede integrarse en pipelines de procesamiento por lotes para generar transcripciones de archivos de audio.
- Aplicaciones de escritorio o embebidas: su formato GGUF y su tamaño reducido facilitan la integración en aplicaciones locales que necesiten transcripción de voz en japonés sin conexión a internet.
- Prototipado de sistemas ASR: sirve como punto de partida para experimentar con la arquitectura RNN-T y el formato GGUF en proyectos de investigación o docencia.
- Procesamiento de grabaciones de reuniones o llamadas en japonés: el decodificador sin estado con contexto de 2 tokens permite procesar audio por segmentos de forma sencilla.
- Evaluación de `transcribe-cpp` como runtime alternativo: el modelo actúa como caso de prueba para validar la compatibilidad de la herramienta con modelos GGUF de arquitectura `kanaria`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato objetivo documentado es el tamaño en disco (287,3 MB) y el número de tensores (1171), verificado con `gguf.GGUFReader`. No hay métricas de WER (Word Error Rate), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU necesariamente; el modelo pesa unos 287 MB en disco y puede ejecutarse en CPU con `transcribe-cpp`.
- GPU recomendadas: no disponible (no se documentan requisitos específicos de GPU).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) por su tamaño reducido, aunque no se especifica si `transcribe-cpp` aprovecha aceleración por GPU.
- Opciones de despliegue: `transcribe-cpp` (runtime principal documentado), lectura directa con `gguf.GGUFReader`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (ASR en japonés en formato GGUF). No obstante, se puede contextualizar:

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanaria v1.0 GGUF (q8) | 263.272.577 | Japones | GGUF | no disponible | Hugging Face (0 descargas) |
| Alternativas ASR japonés (p. ej. Whisper, ReazonSpeech) | no disponible en esta ficha | japones/multilingue | safetensors/GGUF | variable | no disponible en esta ficha |

No se han encontrado en la información proporcionada modelos comparables con datos verificables, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; es un riesgo importante para producción.
- Sin benchmarks publicados: no hay evidencia objetiva de precisión (WER) ni de rendimiento en condiciones reales.
- Cero descargas y cero likes: el modelo no ha sido validado por la comunidad, lo que aumenta el riesgo de errores o incompatibilidades.
- Idioma único (japonés): no apto para otros idiomas.
- Decodificación voraz sin modelo de lenguaje: la precisión puede ser inferior a la de sistemas con beam search o LM externo.
- Arquitectura RNN-T sin estado con contexto de 2 tokens: puede tener limitaciones en audio muy largo o con cambios de hablante frecuentes.
- Riesgo de alucinación en transcripción: como todo ASR, puede producir texto incorrecto en audio con ruido, acentos o vocabulario técnico.
- Documentación mínima: no se detalla el dataset de entrenamiento ni sesgos conocidos.
- Dependencia de `transcribe-cpp`: el ecosistema de ejecución es reducido frente a alternativas como llama.cpp o ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/kanaria-gguf-q8
- Modelo base: `Parakeet-Inc/kanaria` (referenciado en la model card, sin URL directa proporcionada)
- Runtime: `transcribe-cpp` (referenciado en los tags, sin URL directa proporcionada)
