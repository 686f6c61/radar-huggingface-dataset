# Manav1011/indic-transcribe-flex-mlx-8bit

## Resumen
Indic-Transcribe-Flex MLX 8-bit es una cuantización en 8 bits de los pesos del modelo de reconocimiento automático del habla (ASR) bodhan-ai/indic-transcribe-flex, desarrollado por Bodhan AI en colaboración con AI4Bharat. La conversión la ha realizado el usuario Manav1011 y está pensada para su ejecución en Apple Silicon mediante la librería MLX, partiendo de una build FP16 en Core ML (BuilderHelm/Indic-Transcribe-Flex-CoreML). El modelo se publica en el repositorio con licencia bodhan-ai-open-model-license y admite tres idiomas: guyaratí (gu), hindi (hi) e inglés (en).

La relevancia de esta ficha radica en que ofrece una ruta de despliegue local para ASR multilingüe en hardware Apple con un consumo de memoria medido de 1,85 GB en pico para una llamada de 10 minutos transcrita en 15,7 s (Mac mini con 16 GB de RAM). No obstante, el paquete adolece de una limitación importante: no incluye código de carga (loader), y el loader estándar de Canary en mlx-audio no lee el tokenizador, el formato de prompt ni el extractor de características de este modelo, por lo que su uso directo requiere trabajo de integración por parte del desarrollador.

La información disponible no detalla arquitectura interna, número de parámetros, contexto máximo ni métricas de calidad (WER) más allá de la diferencia del 0,8 % frente al modelo FP16 Core ML en una única llamada de prueba. Todos esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Canary (familia transformer encoder-decoder de ASR, segun la referencia a `mlx-audio`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica como contexto conversacional; se desconoce la ventana de audio maxima) |
| Tipos de cuantizacion | 8-bit con group size 64 (MLX) |
| Idiomas soportados | guyaratí (gu), hindi (hi), inglés (en) |
| Licencia | bodhan-ai-open-model-license (license: other) |
| Formato de pesos | safetensors (librería MLX, 8-bit) |

## Arquitectura y entrenamiento
La model card indica que las capas siguen el modelo Canary implementado en la librería `mlx-audio`, lo que sitúa a este modelo dentro de la familia de sistemas ASR de tipo encoder-decoder de NVIDIA Canary, aunque no se aportan detalles sobre el número de capas, dimensión oculta, heads de atención ni mecanismos de atención utilizados. El repositorio parte de la build FP16 en Core ML de BuilderHelm, que a su vez deriva del modelo original bodhan-ai/indic-transcribe-flex, y aplica una cuantización de 8 bits con tamaño de grupo 64.

No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas. La única evidencia empírica publicada es una medición en un Mac mini de 16 GB: una llamada de 10 minutos se transcribió en 15,7 s con un pico de memoria MLX de 1,85 GB, y la salida difirió un 0,8 % respecto al modelo FP16 en Core ML en esa misma llamada. El autor indica explícitamente que no se ha medido el WER y que solo se han probado discursos en guyaratí, hindi e inglés.

## Capacidades
- Reconocimiento automático del habla (ASR) en guyaratí, hindi e inglés.
- Procesamiento de audio de larga duración: la prueba publicada cubre una llamada de 10 minutos.
- Ejecución local en Apple Silicon mediante MLX con pesos cuantizados a 8 bits (group size 64).
- No se documentan capacidades de traducción, diarización de hablantes, puntuación, marcas de tiempo ni control por prompts.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento (thinking mode).
- No hay código de carga incluido: el autor advierte que el loader estándar de Canary en `mlx-audio` no es compatible con el tokenizador, el formato de prompt ni el extractor de características de este modelo.

## Casos de uso
- Transcripción local de reuniones y llamadas en Mac: el modelo procesa audio de 10 minutos en 15,7 s con 1,85 GB de pico de memoria, lo que permite transcribir reuniones en un Mac mini de 16 GB sin recurrir a servicios en la nube, siempre que se implemente el loader correspondiente.
- Subtitulado de contenido en hindi y guyaratí: útil para medios o canales que publican vídeo en lenguas índicas y necesitan una transcripción offline con licencia abierta.
- Grabación de notas de voz y dictado en aplicaciones de escritorio para macOS: la cuantización 8-bit reduce el consumo de memoria y hace viable el despliegue en portátiles Apple con 16 GB de RAM.
- Análisis de centros de llamadas en inglés y hindi: el rendimiento medido sobre llamadas de 10 minutos encaja con el procesamiento por lotes de conversaciones de atención al cliente, aunque antes debe validarse el WER en el dominio concreto.
- Investigación en ASR multilingüe: sirve como punto de partida para comparar cuantizaciones (FP16 Core ML frente a MLX 8-bit) y medir la degradación del 0,8 % observada en una llamada, ampliándola a un conjunto de evaluación mayor.
- Integración en pipelines de procesamiento de audio por lotes: al ser un modelo autocontenido en safetensors MLX, puede embeberse en scripts de transcripción masiva en entornos Apple sin dependencias de red.
- Base para desarrolladores que quieran contribuir un loader compatible a `mlx-audio`: el propio autor señala la carencia como trabajo pendiente, por lo que el modelo es un buen caso de estudio para implementar el soporte de tokenizador y extractor de características.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (WER, MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas cifras publicadas son las mediciones del autor en un Mac mini de 16 GB:

| Metrica | Valor | Contexto |
|---|---|---|
| Tiempo de transcripcion | 15,7 s | Llamada de 10 minutos |
| Memoria pico MLX | 1,85 GB | Mac mini, 16 GB |
| Diferencia frente a FP16 Core ML | 0,8 % | Misma llamada de prueba |
| WER | no medido | no disponible |
| Idiomas evaluados | gu, hi, en | Pruebas informales |

## Requisitos de hardware
- Memoria: el autor reporta 1,85 GB de pico en MLX durante la transcripción de una llamada de 10 minutos; el tamaño del repositorio es de 1,4 GB, coherente con pesos de 8 bits.
- Hardware: probado en un Mac mini con 16 GB de memoria unificada; al ser pesos MLX, está diseñado para Apple Silicon (M1/M2/M3/M4).
- GPU CUDA: no disponible; la cuantización MLX no está pensada para ejecutarse en NVIDIA A100, H100 ni RTX 4090.
- Despliegue: MLX (librería `mlx`), con integración pendiente en `mlx-audio`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,7 s para 10 minutos de audio en el Mac mini de prueba, es decir, aproximadamente 38 veces tiempo real.
- Advertencia de integración: el loader estándar de Canary en `mlx-audio` no funciona con este repositorio porque no lee su tokenizador, prompt ni extractor de características; sin código adicional no es ejecutable de forma directa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|---|
| Manav1011/indic-transcribe-flex-mlx-8bit | ASR Canary cuantizado 8-bit | no disponible | no disponible (prueba de 10 min) | gu, hi, en | bodhan-ai-open-model-license | safetensors MLX, 1,4 GB, sin loader |
| bodhan-ai/indic-transcribe-flex | ASR Canary original | no disponible | no disponible | gu, hi, en (segun tags del derivado) | bodhan-ai-open-model-license | pesos originales, disponible en HF |
| BuilderHelm/Indic-Transcribe-Flex-CoreML | ASR Canary en FP16 Core ML | no disponible | no disponible | no disponible | heredada del original | Core ML FP16, disponible en HF |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa de rendimiento entre estas variantes más allá de la diferencia del 0,8 % reportada entre la versión MLX 8-bit y la FP16 Core ML en una única llamada.

## Limitaciones y advertencias
- No incluye código de carga: el loader de Canary en `mlx-audio` no es compatible con su tokenizador, prompt ni extractor de características, por lo que el repositorio no es utilizable de forma inmediata.
- El WER no se ha medido; la única validación es una llamada de 10 minutos en un Mac mini y una diferencia del 0,8 % frente a FP16, insuficiente para estimar calidad en producción.
- Solo se han probado discursos en guyaratí, hindi e inglés; no hay evidencia para otras lenguas ni para acentos o dominios diversos.
- Licencia bodhan-ai-open-model-license (license: other): es necesario revisar LICENSE.md para conocer restricciones de uso comercial, redistribución y atribución antes de desplegar en producción.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un modelo ASR existe riesgo de transcripciones erróneas en audio ruidoso o con cambio de idioma, sin datos que lo cuantifiquen.
- No se conocen los límites reales de duración de audio soportada; la prueba de 10 minutos no garantiza comportamiento estable con audios más largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay señal de uso comunitario ni validación externa.
- La fecha de creación y actualización es 2026-12-26, lo que indica un artefacto muy reciente y sin rodaje.
- No hay soporte documentado para CUDA ni para servidores de inferencia estándar (vLLM, TGI); el despliegue queda restringido a Apple Silicon si no se reconvierten los pesos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Manav1011/indic-transcribe-flex-mlx-8bit
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Build FP16 Core ML de origen: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/Manav1011/indic-transcribe-flex-mlx-8bit/blob/main/LICENSE.md
- Librería MLX: no disponible en la información proporcionada
- Librería mlx-audio (referenciada en la model card): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
