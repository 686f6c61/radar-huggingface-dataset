# abdullahnaeem1234/nemotron-streaming-urdu-asr

## Resumen

Nemotron Streaming Urdu ASR es un modelo de reconocimiento automático del habla (ASR) en streaming para urdu, desarrollado por el usuario abdullahnaeem1234 como ajuste fino del modelo NVIDIA `nvidia/nemotron-3.5-asr-streaming-0.6b`. Está diseñado para transcripción en tiempo real con baja latencia, empleando una arquitectura FastConformer con decodificación RNNT (Recurrent Neural Network Transducer) y atención cache-aware para streaming.

El modelo aborda la falta de sistemas ASR de baja latencia para urdu, un idioma de bajos recursos, orientándose a casos de uso como agentes de voz, subtitulado en directo y asistentes conversacionales. Con aproximadamente 0,6 mil millones de parámetros, es lo suficientemente ligero para despliegues en producción con requisitos de hardware moderados.

Su relevancia actual radica en la combinación de streaming de baja latencia, soporte para un idioma de bajos recursos y una licencia permisiva (OpenMDW 1.1), lo que facilita su adopción en aplicaciones comerciales de reconocimiento de voz en urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion RNNT y atencion cache-aware para streaming |
| Parametros totales | Aproximadamente 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Urdu (ur) |
| Licencia | OpenMDW 1.1 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | No disponible (libreria NeMo; tamano del repo 2,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer, una variante optimizada del Conformer que reduce la complejidad computacional mediante downsampling de la secuencia de entrada, combinada con un decodificador RNNT (Recurrent Neural Network Transducer). Incorpora atención cache-aware, técnica que permite procesar audio en streaming manteniendo un estado limitado de contexto, lo que habilita la transcripción incremental con baja latencia sin necesidad de reprocesar todo el audio acumulado.

El modelo es un ajuste fino de `nvidia/nemotron-3.5-asr-streaming-0.6b` sobre datos de voz en urdu. No se dispone de información detallada sobre el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de aumento de datos o regularización específicas. El autor declara resultados en dos conjuntos de evaluación (Common Voice Urdu y UrduSpeech), lo que sugiere un entrenamiento orientado a datos de voz urdu de fuentes públicas.

## Capacidades

- Reconocimiento automático del habla en urdu con transcripción en streaming y baja latencia.
- Procesamiento de audio en tiempo real mediante atención cache-aware, apto para flujos continuos.
- Decodificación RNNT, que permite alineación y transcripción sin necesidad de modelos de lenguaje externos.
- Soporte para aplicaciones de agentes de voz y asistentes conversacionales en urdu.
- Capacidad de transcripción de voz a texto para un único idioma (urdu).
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso ni capacidades multimodales (visión, audio además del ASR).

## Casos de uso

- Subtitulado en directo en urdu: el modelo puede transcribir audio en streaming con baja latencia gracias a su arquitectura cache-aware, lo que lo hace adecuado para generar subtítulos en emisiones de televisión o vídeos en directo en urdu.
- Agentes de voz en urdu: integrado en un pipeline de voz a texto, permite construir asistentes conversacionales que procesan la entrada del usuario en tiempo real y responden con baja latencia.
- Atención al cliente automatizada: el modelo puede transcribir llamadas o mensajes de voz de clientes en urdu para su posterior análisis o enrutamiento, aprovechando su ligereza para despliegues en servidores modestos.
- Transcripción de reuniones y notas de voz: permite convertir grabaciones de audio en urdu en texto para actas, búsqueda o archivo, con la ventaja de funcionar en streaming si la reunión se procesa en directo.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en contenidos hablados en urdu.
- Análisis de contenido multimedia: procesamiento de archivos de audio o vídeo en urdu para extraer transcripciones que alimenten sistemas de búsqueda, indexación o moderación de contenido.
- Integración en pipelines de CI/CD para pruebas de voz: el modelo puede usarse en entornos de desarrollo para validar sistemas de voz en urdu antes de su despliegue, gracias a su tamaño reducido y a la disponibilidad de la librería NeMo.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) son los siguientes:

| Dataset | WER normalizado | CER normalizado |
|---|---|---|
| Common Voice Urdu (197 hablantes held-out) | 17,59 | 6,63 |
| UrduSpeech (60 hablantes held-out) | 28,49 | 16,86 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 0,6 mil millones de parámetros, la inferencia en precisión completa requeriría del orden de 2-3 GB de VRAM, y menos con cuantización, aunque no se especifican formatos de cuantización.
- GPU recomendadas: no disponible; por el tamaño del modelo, es probable que funcione en GPU de gama media y consumer, pero no se confirma en la información proporcionada.
- Cabe en GPU consumer: no disponible de forma confirmada; el tamaño del repositorio (2,6 GB) sugiere que podría caber en GPU con 4-8 GB de VRAM, pero no se especifica.
- Opciones de despliegue: librería NeMo (según la metadata del modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modelo está etiquetado como de baja latencia y streaming en tiempo real, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` es la referencia más directa, pero no se incluyen datos comparativos de rendimiento ni de otros modelos ASR en urdu.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Streaming Urdu ASR | ~0,6B | No disponible | WER 17,59 (Common Voice Urdu); WER 28,49 (UrduSpeech) | OpenMDW 1.1 | Acceso restringido en Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos; al estar entrenado con datos de voz urdu, podría presentar sesgos hacia determinados acentos, géneros o registros.
- Riesgo de alucinación: no se dispone de información específica; en ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: el modelo solo soporta urdu; no se especifica la longitud máxima de audio procesable en streaming.
- Restricciones de licencia: la licencia OpenMDW 1.1 y el acceso restringido (gated) requieren aceptar condiciones en Hugging Face; es necesario revisar los términos para uso comercial.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados; el WER en UrduSpeech (28,49) es notablemente alto, lo que indica un rendimiento limitado en ese conjunto. No se dispone de información sobre cuantización, latencia medida ni throughput, factores críticos para despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahnaeem1234/nemotron-streaming-urdu-asr
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
