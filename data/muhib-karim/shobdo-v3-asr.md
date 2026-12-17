# muhib-karim/shobdo-v3-asr

## Resumen

`muhib-karim/shobdo-v3-asr` es un adaptador LoRA (PEFT) publicado sobre el modelo base `openai/whisper-large-v3-turbo`, orientado a reconocimiento automático del habla (ASR). El repositorio contiene únicamente los pesos del adaptador en formato safetensors junto con la configuración de PEFT, no los pesos completos del modelo base, que deben descargarse por separado desde el repositorio de OpenAI. El nombre del modelo sugiere un ajuste orientado al idioma bengalí ("shobdo" significa "palabra" o "sonido" en bengalí), aunque la model card no lo confirma de forma explícita.

El modelo se publica con la librería `peft` y la etiqueta `lora`, lo que implica que la inferencia requiere cargar primero `openai/whisper-large-v3-turbo` y aplicar después el adaptador. La model card es una plantilla sin rellenar: todos los campos de descripción, datos de entrenamiento, evaluación y licencia figuran como "[More Information Needed]". El repositorio ocupa 1,0 GB, coherente con un adaptador LoRA de rango relativamente alto sobre un modelo de aproximadamente 809 millones de parámetros.

La relevancia de esta ficha es limitada por la ausencia casi total de documentación: se trata de un adaptador de bajo uso (1 descarga, 0 likes) sin métricas publicadas ni licencia declarada, por lo que cualquier evaluación en producción exige validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptador LoRA |
| Parametros totales | No disponible (modelo base Whisper large-v3-turbo: aproximadamente 809 M; adaptador LoRA: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper large-v3-turbo procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite fp16/bf16 e int8) |
| Idiomas soportados | No disponible (el modelo base Whisper large-v3-turbo cubre multitud de idiomas; el ajuste específico no está documentado) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `openai/whisper-large-v3-turbo` |
| Libreria | peft (PEFT 0.22.0) |
| Tamano del repositorio | 1,0 GB |
| Fecha de creacion | 2026-12-17 |
| Descargas / likes | 1 / 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre `openai/whisper-large-v3-turbo`, un modelo de reconocimiento automático del habla de arquitectura transformer encoder-decoder con aproximadamente 809 millones de parámetros. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas mel y genera transcripciones y traducciones de forma autoregresiva. La variante "turbo" reduce el número de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo la calidad de transcripción.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o horas de audio utilizadas, la composición del dataset, el rango y los módulos objetivo del adaptador LoRA, ni sobre si se aplicaron técnicas de ajuste fino supervisado, destilación o preferencias. La model card no documenta hiperparámetros de entrenamiento, régimen de precisión (fp16, bf16, fp32) ni infraestructura de cómputo. Tampoco se indica si el adaptador modifica el encoder, el decoder o ambos.

## Capacidades

- Transcripción de voz a texto (ASR) heredada del modelo base Whisper large-v3-turbo.
- Traducción de audio a texto en inglés, capacidad nativa de Whisper (no confirmada para este adaptador concreto).
- Detección de idioma y transcripción multilingüe, en la medida en que el ajuste LoRA no haya degradado esas capacidades; no hay evaluación publicada al respecto.
- Procesamiento de audio en ventanas de hasta 30 segundos por segmento, con encadenamiento para audios más largos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento, ya que no son capacidades propias de un modelo ASR.
- No se documentan capacidades de visión, audio generativo ni síntesis de voz.

## Casos de uso

- Transcripción de reuniones y llamadas: el adaptador se aplicaría sobre Whisper large-v3-turbo para transcribir audio de forma local; es adecuado si el ajuste LoRA mejora la precisión en el dominio o idioma objetivo, algo que debe validarse con datos propios antes de usarlo en producción.
- Subtitulado automático de vídeo: se segmentaría el audio en ventanas de 30 segundos y se generarían transcripciones con marcas temporales; la variante turbo del modelo base reduce la latencia frente a large-v3.
- Dictado por voz en aplicaciones de escritorio o móviles: el tamaño del modelo base (aproximadamente 809 M de parámetros) permite ejecución en GPU de consumo con cuantización, y el adaptador añade un coste mínimo de memoria.
- Anonimización y análisis de grabaciones de atención al cliente: transcripción previa a pipelines de búsqueda, clasificación o cumplimiento normativo; requiere validar la tasa de error en el dominio concreto.
- Generación de actas y resúmenes a partir de audio: la transcripción alimentaría un modelo de lenguaje posterior; el adaptador solo cubre la etapa ASR.
- Investigación en ajuste fino de ASR para idiomas de bajos recursos: el repositorio sirve como ejemplo de adaptador LoRA sobre Whisper, aunque la falta de documentación limita su reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (Word Error Rate), CER ni comparaciones con el modelo base u otros sistemas ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Whisper large-v3-turbo (aproximadamente 809 M de parámetros) ocupa en torno a 1,6 GB en fp16 y alrededor de 3,2 GB en fp32; con cuantización int8 puede bajar de 1 GB. El adaptador LoRA añade una cantidad de memoria no especificada, acorde con el tamaño del repositorio (1,0 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño de modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), siempre que se cargue el modelo base junto con el adaptador.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; el modelo base puede servirse con vLLM (soporte de Whisper), Faster-Whisper o whisper.cpp si se exporta a GGUF, aunque la conversión del adaptador LoRA a esos formatos no está documentada.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, de la duración del audio y de si se usa la variante turbo del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| muhib-karim/shobdo-v3-asr | Adaptador LoRA sobre Whisper large-v3-turbo (aproximadamente 809 M en el base) | Ventanas de 30 s | No disponible | Hugging Face (1 descarga) |
| openai/whisper-large-v3-turbo | Aproximadamente 809 M | Ventanas de 30 s | MIT (según el repositorio de OpenAI) | Hugging Face, ampliamente usado |
| openai/whisper-large-v3 | Aproximadamente 1,55 B | Ventanas de 30 s | MIT (según el repositorio de OpenAI) | Hugging Face |
| faster-whisper (implementación de Whisper) | Según el modelo base elegido | Ventanas de 30 s | MIT | Repositorio de GitHub |

No se dispone de datos de rendimiento del adaptador que permitan compararlo cuantitativamente con el modelo base ni con otras variantes de Whisper.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre datos de entrenamiento, evaluación, licencia ni uso previsto, lo que impide verificar la calidad y la procedencia del ajuste.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y verificar la licencia del modelo base (Whisper se distribuye bajo MIT en el repositorio de OpenAI).
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en segmentos con silencio, ruido o audio de baja calidad; este riesgo no está evaluado para el adaptador.
- Sesgos desconocidos: no se documenta la composición del dataset de ajuste, por lo que pueden existir sesgos de acento, género, edad o dominio.
- Cobertura de idiomas no confirmada: aunque el modelo base es multilingüe, el ajuste LoRA podría degradar el rendimiento en idiomas distintos del objetivo; debe validarse por idioma.
- Requiere el modelo base: el repositorio no es autocontenido; sin `openai/whisper-large-v3-turbo` el adaptador no puede ejecutarse.
- Uso en producción: con 1 descarga y 0 likes, no hay evidencia comunitaria de robustez; se recomienda evaluar con un conjunto de validación propio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de PEFT (referenciado en los tags, arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Paper de Whisper (referencia del modelo base): https://arxiv.org/abs/2212.04356
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
