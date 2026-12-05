# bishesMaharjan/whisper-small-nepali-onnx

## Resumen

whisper-small-nepali-onnx es la exportación a formato ONNX cuantizado a 8 bits del modelo bishesMaharjan/whisper-small-nepali, una adaptación al nepalí del conocido Whisper Small de OpenAI. Lo desarrolla el usuario de Hugging Face bishesMaharjan y su propósito es permitir la transcripción automática de voz en nepalí directamente en el navegador mediante Transformers.js, sin necesidad de servidores ni infraestructura de GPU dedicada.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper Small, con aproximadamente 244 millones de parámetros, adaptada mediante ajuste fino al idioma nepalí. La versión ONNX conserva esa arquitectura pero emplea pesos cuantizados a 8 bits para reducir el tamaño del repositorio a unos 0,7 GB y hacer viable su ejecución en entornos web con recursos limitados.

Su relevancia radica en la combinación de un modelo de reconocimiento de voz específico para un idioma de bajos recursos como el nepalí con un formato de despliegue ligero y estandarizado para la web. Esto facilita la integración en aplicaciones cliente sin backend, aunque la información pública disponible sobre el proceso de entrenamiento, los datos utilizados y el rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | ~244 millones (heredados de Whisper Small; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small usa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | ONNX 8-bit (dtype "q8") |
| Idiomas soportados | nepalí (según etiquetas del repositorio); lista completa no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Small: un transformer encoder-decoder con atención estándar, diseñado para recibir espectrogramas mel de audio y generar transcripciones token a token. La versión aquí descrita es una exportación ONNX del ajuste fino realizado por bishesMaharjan sobre el modelo base Whisper Small, orientada al reconocimiento de voz en nepalí.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus en nepalí, si se aplicaron técnicas de aumento de datos o si hubo etapas de ajuste adicionales. La model card únicamente indica que se trata de una exportación lista para navegador para Transformers.js y que debe usarse con dtype "q8". No se documentan innovaciones técnicas más allá de la cuantización a 8 bits para reducir el tamaño y el coste computacional.

## Capacidades

- Reconocimiento automático de voz (ASR) en nepalí, con salida de texto a partir de audio.
- Ejecución en navegador mediante Transformers.js y ONNX Runtime Web, sin backend.
- Cuantización a 8 bits que reduce el peso del modelo a aproximadamente 0,7 GB en el repositorio.
- Integración con la API de Transformers.js mediante el pipeline de automatic-speech-recognition.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni modos de razonamiento.
- Capacidades multilingües: no disponibles más allá del nepalí según las etiquetas.

## Casos de uso

- Transcripción de audio en aplicaciones web: el modelo puede cargarse con Transformers.js en el navegador y transcribir grabaciones de voz en nepalí sin enviar el audio a un servidor, lo que mejora la privacidad y reduce la latencia de red.
- Subtitulado de vídeos en nepalí: integrado en un editor web o en una herramienta de accesibilidad, permite generar subtítulos automáticos para contenido audiovisual en este idioma.
- Asistentes de voz para nepalí: serviría como componente ASR en un asistente conversacional que funcione íntegramente en el cliente, especialmente en entornos con conectividad limitada.
- Herramientas educativas de dictado: aplicación para practicar la escritura o la pronunciación en nepalí, transcribiendo la voz del estudiante en tiempo real en el navegador.
- Digitalización de notas de voz: transcripción local de grabaciones cortas en dispositivos de gama media, aprovechando la cuantización a 8 bits para reducir requisitos de memoria.
- Prototipado rápido de pipelines ASR: al ser un modelo ONNX ligero, permite validar flujos de reconocimiento de voz en nepalí en demos web o cuadernos interactivos antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con cuantización a 8 bits y ~244 millones de parámetros, el peso ronda los 0,25-0,3 GB, por lo que la memoria necesaria es moderada.
- GPU recomendadas: no disponibles; al ejecutarse en navegador mediante ONNX Runtime Web, puede usar WebGPU o WebAssembly según el dispositivo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido tras la cuantización, aunque no hay datos oficiales de compatibilidad.
- Opciones de despliegue: Transformers.js (principal), ONNX Runtime Web, ONNX Runtime en servidor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small-nepali-onnx | ~244 M (no confirmado) | no disponible | nepalí | no disponible | ONNX (q8) |
| bishesMaharjan/whisper-small-nepali | ~244 M (no confirmado) | no disponible | nepalí | no disponible | safetensors/PyTorch (no confirmado) |
| openai/whisper-small | ~244 M | ventanas de 30 s de audio | multilingüe (99 idiomas) | MIT (según el modelo original) | safetensors, PyTorch |
| whisper-base | ~74 M | ventanas de 30 s de audio | multilingüe | MIT (según el modelo original) | safetensors, PyTorch |

La comparación se basa en datos públicos de los modelos originales; para las variantes en nepalí no se dispone de información verificada sobre licencia ni rendimiento.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si se permite el uso comercial; es necesario contactar con el autor antes de usarlo en producción.
- No hay información sobre los datos de entrenamiento ni sobre posibles sesgos en el corpus en nepalí, lo que dificulta evaluar su robustez ante acentos, dialectos o ruido de fondo.
- Al ser una cuantización a 8 bits, puede haber una degradación en la precisión de transcripción respecto al modelo original en safetensors, no cuantificada en la información disponible.
- El modelo está orientado al nepalí; no se documenta soporte para otros idiomas ni para code-switching.
- Riesgo de alucinación en pasajes de audio ambiguos o silenciosos, inherente a los modelos Whisper.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso ni validación externa.
- La fecha de creación indicada (2026) resulta anómala y conviene verificarla antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bishesMaharjan/whisper-small-nepali-onnx
- Modelo base: https://huggingface.co/bishesMaharjan/whisper-small-nepali
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Modelo original Whisper Small de OpenAI: https://huggingface.co/openai/whisper-small
