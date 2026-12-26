# dagiaelgag/CallTranslator-Models

## Resumen

CallTranslator-Models es un repositorio de modelos ONNX publicados por el usuario `dagiaelgag` como almacenamiento complementario del proyecto abierto jmdx-code/CallTranslator, una aplicación de traducción de llamadas. El repositorio no contiene un modelo generativo único, sino dos componentes empaquetados: un sistema de reconocimiento automático del habla (ASR) para birmano basado en Conformer y exportado a ONNX Runtime, y los pesos ONNX de Kokoro-82M para síntesis de voz (TTS) multilingüe en CPU.

El problema que resuelve es empaquetar en un formato portátil y sin dependencias de PyTorch los modelos necesarios para transcribir, traducir y locutar llamadas en tiempo real. El ASR ocupa aproximadamente 78 MB y el conjunto del repositorio ronda los 5,5 GB, incluyendo una distribución offline sin modelo separada en `releases/v0.2.0/`. El resto de modelos del proyecto (Qwen3-ASR-0.6B-GGUF, Hy-MT2-1.8B-GGUF, F5-Myanmar-TTS, Piper y MMS-TTS) no se alojan aquí y se descargan bajo demanda desde los repositorios originales.

Es relevante por su enfoque de despliegue en CPU sin memoria de vídeo y por el empaquetado ONNX de un ASR en un idioma de bajos recursos como el birmano, verificado con 1.086 segmentos de audio real sin pérdida de precisión frente a la versión PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer para ASR (ONNX Runtime) y Kokoro basada en StyleTTS2/ISTFTNet para TTS; resto de pipelines no especificado |
| Parametros totales | 82 M en el componente Kokoro TTS; no disponible para el ASR Conformer |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | ONNX optimizado para CPU; cuantizacion concreta no disponible |
| Idiomas soportados | Birmano en ASR; multilingüe en Kokoro (chino, japonés, inglés y otros segun la model card); no disponible en detalle |
| Licencia | MIT |
| Formato de pesos | ONNX (ONNX Runtime); repositorio de 5,5 GB con distribucion portable adicional |

## Arquitectura y entrenamiento

El componente ASR es un Conformer exportado a ONNX (`asr/myanmar_conformer_onnx/`), derivado del modelo `freococo/myanmar_asr`. La exportación mantiene la paridad de precisión con la versión original en PyTorch: en una prueba de 1.086 segmentos de audio real se reporta una diferencia de precisión de cero. El tamaño resultante es de unos 78 MB. El componente TTS corresponde a Kokoro-82M, un modelo de voz natural multilingüe de 82 millones de parámetros pensado para inferencia en CPU con 0 VRAM, distribuido como pesos ONNX en `tts/kokoro_82m_onnx/`.

No se documentan en la información disponible el número de tokens o horas de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni innovaciones técnicas específicas más allá de la exportación a ONNX Runtime. La distribución `releases/v0.2.0/` es un paquete verde sin modelos que incorpora un gestor de modelos para descargar solo los idiomas necesarios.

## Capacidades

- Reconocimiento automático del habla en birmano mediante ONNX Runtime en CPU.
- Síntesis de voz multilingüe (Kokoro-82M) con voces naturales en chino, japonés, inglés y otros idiomas.
- Ejecución en CPU sin uso de VRAM en ambos componentes.
- Empaquetado portátil para uso offline con descarga selectiva de modelos por idioma.
- Integración prevista con pipelines de traducción de llamadas (ASR, traducción y TTS encadenados).
- No se documentan capacidades de razonamiento, generación de código, tool calling ni visión.

## Casos de uso

- Transcripción offline de llamadas en birmano: el ASR Conformer ONNX puede transcribir audio telefónico directamente en CPU sin GPU, lo que permite procesar llamadas grabadas en equipos modestos.
- Traducción de llamadas en tiempo real: combinado con un módulo de traducción externo (como Hy-MT2-1.8B-GGUF que el proyecto descarga por separado), el ASR y el TTS forman un pipeline de extremo a extremo para conversaciones entre idiomas.
- Locución de respuestas en atención al cliente: Kokoro-82M genera voz natural en varios idiomas en CPU, adecuado para reproducir mensajes traducidos o avisos automáticos en centralitas.
- Despliegue en entornos sin GPU: al ser ONNX de bajo consumo, ambos componentes pueden ejecutarse en mini-PC, Raspberry Pi o contenedores sin aceleración, reduciendo costes de inferencia.
- Aplicaciones de accesibilidad para sordos y personas con dificultades auditivas: transcripción y locución de llamadas en dispositivos locales sin conexión ni envío de audio a la nube.
- Sistema de gestión de modelos por idioma: la distribución verde con gestor de modelos permite a usuarios finales descargar solo los idiomas que necesitan, reduciendo el espacio en disco y el tráfico de red.
- Pruebas y prototipado de pipelines de voz: al usar ONNX Runtime, los desarrolladores pueden integrar los modelos en aplicaciones escritas en distintos lenguajes sin depender de PyTorch.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks reconocidos (MMLU, HumanEval, GSM8K, WER, etc.). Únicamente se reporta una comprobación de paridad de precisión del ASR birmano frente a la versión PyTorch original en 1.086 segmentos de audio real, con diferencia de precisión de cero y un tamaño de 78 MB. El resto de métricas de rendimiento no está disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 VRAM en ambos componentes; los modelos están diseñados para ejecutarse en CPU.
- GPU recomendadas: no requieren GPU; el proyecto apunta a ejecución en CPU. No se documentan requisitos específicos por GPU.
- Cabe en cualquier CPU relativamente moderna, incluidos ordenadores de consumo y dispositivos de placa única. No se especifican requisitos mínimos de RAM.
- Opciones de despliegue: ONNX Runtime como runtime principal; la distribución portable `releases/v0.2.0/` permite ejecución directa sin instalación de dependencias pesadas.
- Latencia y rendimiento: no disponibles en la información proporcionada. El tamaño reducido del ASR (78 MB) y de Kokoro-82M sugiere una inferencia ligera en CPU, pero no hay cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CallTranslator-Models (ASR birmano) | ASR Conformer | No disponible | MIT | ONNX | Hugging Face (este repo) |
| CallTranslator-Models (Kokoro TTS) | TTS | 82 M | MIT | ONNX | Hugging Face (este repo) |
| F5-Myanmar-TTS | TTS birmano | No disponible | No disponible en esta info | No disponible | Repositorio original en Hugging Face |
| MMS-TTS | TTS multilingüe | No disponible | No disponible en esta info | No disponible | Repositorio oficial Meta |
| Piper | TTS | No disponible | No disponible en esta info | ONNX/otro | Repositorio original |
| Qwen3-ASR-0.6B-GGUF | ASR | 0,6 B | No disponible en esta info | GGUF | Hugging Face (repo original) |

La comparativa se basa en los modelos mencionados en la propia model card; no hay datos de rendimiento ni de tamanos completos para los modelos externos en la información disponible.

## Limitaciones y advertencias

- La model card indica explícitamente que el repositorio es una copia de respaldo para uso personal, gratuito y no comercial offline del proyecto CallTranslator, pese a la licencia MIT declarada; conviene revisar las condiciones reales antes de un uso comercial.
- El soporte de idiomas del ASR se limita al birmano; el multilingüismo del TTS no está detallado idioma por idioma.
- La longitud de contexto y las condiciones de entrenamiento no están documentadas, lo que dificulta evaluar robustez ante audio fuera de dominio o con ruido.
- El repositorio no contiene el pipeline de traducción completo; depende de modelos externos descargados por la aplicación, por lo que el rendimiento extremo a extremo no se puede medir con lo aquí disponible.
- No hay benchmarks públicos ni estudios de sesgos; el riesgo de alucinación o errores de transcripción en audio de baja calidad no está cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni mantenimiento verificado.
- La fecha de creación y actualización (2026-12-26) es reciente, por lo que la estabilidad del empaquetado ONNX puede variar con futuras actualizaciones del proyecto original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dagiaelgag/CallTranslator-Models
- Proyecto CallTranslator (GitHub): https://github.com/jmdx-code/CallTranslator
- Modelo ASR birmano original: https://huggingface.co/freococo/myanmar_asr
- Modelo Qwen3-ASR-0.6B-GGUF (referenciado, repo original no enlazado en la info): no disponible
- Modelo Hy-MT2-1.8B-GGUF (referenciado, repo original no enlazado en la info): no disponible
- Modelo Kokoro-82M (repo original no enlazado en la info): no disponible
