# armasarturo/one-whisper-small-q4_0

## Resumen

one-whisper-small-q4_0 es una distribucion cuantizada del modelo Whisper Small de OpenAI, publicada por el usuario armasarturo en Hugging Face. El nombre indica que se trata de una conversion del checkpoint original de Whisper Small a formato GGUF con cuantizacion q4_0, el esquema de cuantizacion de 4 bits de la familia GGML/GGUF. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un modelo de unos 244 millones de parametros comprimido a 4 bits.

Whisper es un modelo de reconocimiento automatico del habla (ASR) basado en una arquitectura encoder-decoder transformer entrenada sobre una gran cantidad de audio multilingue debilmente supervisado. La version Small es el punto medio de la familia original (tiny, base, small, medium, large) y esta pensada para transcripcion con un equilibrio entre precision y coste computacional. Esta distribucion concreta no aporta pesos nuevos ni fine-tuning: es una reempaquetado del modelo original para su uso en runtimes compatibles con GGUF, presumiblemente whisper.cpp.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva (solo la linea de licencia), no declara pipeline, no especifica idiomas y no registra descargas ni interacciones. Se debe tratar como un artefacto de conversion no verificado oficialmente, util unicamente si se confia en el proceso de cuantizacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small, OpenAI) |
| Parametros totales | aproximadamente 244 millones (heredado de Whisper Small; no declarado en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q4_0 (4 bits, formato GGUF) |
| Idiomas soportados | no disponible en el repositorio (Whisper Small original soporta multilingue, ~99 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizacion q4_0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Small: un transformer encoder-decoder con atencion estandar, entrenado por OpenAI sobre aproximadamente 680.000 horas de audio multilingue y multitarea extraido de la web. El modelo original realiza tres tareas simultaneas: deteccion de actividad de voz, clasificacion de idioma y transcripcion/traduccion. Esta distribucion no documenta ningun reentrenamiento, fine-tuning ni proceso de alineacion adicional; se limita a aplicar cuantizacion q4_0 sobre los pesos del checkpoint original.

La cuantizacion q4_0 reduce cada peso a 4 bits con un factor de escala por bloque, lo que disminuye el tamano del modelo a aproximadamente una cuarta parte del original en fp32 (el repo declara 0,1 GB). Esta compresion introduce una perdida de precision que, en modelos ASR, suele manifestarse como un incremento moderado de la tasa de error de palabras (WER), especialmente en audio con ruido o acentos marcados. No hay informacion sobre el proceso exacto de conversion, la herramienta empleada ni verificacion de calidad.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en el modelo base Whisper Small.
- Traduccion de voz a texto en ingles desde otros idiomas, segun las capacidades del checkpoint original.
- Deteccion de idioma y segmentacion por actividad de voz (tareas multitarea de Whisper).
- Procesamiento de ventanas de audio de hasta 30 segundos por pasada.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades de vision ni de audio mas alla de la transcripcion.
- El soporte multilingue depende del checkpoint original; el repo no lo declara explicitamente.

## Casos de uso

- Transcripcion local en dispositivos con recursos limitados: el formato GGUF q4_0 permite ejecutar el modelo en CPU mediante whisper.cpp, sin GPU, para transcribir reuniones o notas de voz en un portatil.
- Subtitulado automatizado de video: se puede integrar en pipelines de postproduccion que generen archivos SRT a partir de pistas de audio, usando la ventana de 30 segundos caracteristica de Whisper.
- Prototipado de asistentes de voz: util para validar un flujo completo de captura de audio, transcripcion y respuesta de texto antes de invertir en modelos mayores.
- Indexacion de archivos de audio: transcripcion por lotes de grabaciones para hacerlas buscables en un sistema de gestion documental.
- Aplicaciones de accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos controlados.
- Investigacion y docencia: reproduccion de experimentos de ASR con un modelo pequeno y cuantizado, sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER ni comparaciones con el checkpoint original en fp32 o fp16.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en q4_0; el modelo puede ejecutarse enteramente en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 o superior, RTX 3060, RTX 4090) acelera la inferencia, pero no es imprescindible.
- Cabe en cualquier GPU consumer y en sistemas embebidos con suficiente RAM (el repo ocupa 0,1 GB).
- Opciones de despliegue: whisper.cpp (formato nativo GGUF), llama.cpp con soporte de audio si aplica, o conversiones a otros runtimes; vLLM y TGI no soportan Whisper de forma estandar.
- Latencia y throughput: no disponibles; dependen del hardware y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| one-whisper-small-q4_0 | ~244 M (cuantizado) | ventanas de 30 s | GGUF q4_0 | MIT | Hugging Face (repo no verificado) |
| Whisper Small (original OpenAI) | ~244 M | ventanas de 30 s | PyTorch / safetensors | MIT | OpenAI, Hugging Face |
| Whisper Base | ~74 M | ventanas de 30 s | PyTorch / safetensors | MIT | OpenAI, Hugging Face |
| faster-whisper (Small) | ~244 M | ventanas de 30 s | CTranslate2 | MIT | GitHub / Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de rendimiento publicados para esta distribucion concreta que permitan contrastarla con alternativas de otros autores.

## Limitaciones y advertencias

- El repositorio no incluye model card descriptiva: solo declara la licencia MIT, sin informacion sobre el proceso de cuantizacion ni verificacion de calidad.
- No se declaran idiomas soportados; el comportamiento multilingue depende del checkpoint original y puede degradarse con la cuantizacion.
- La cuantizacion q4_0 puede aumentar el WER respecto al modelo en fp16, especialmente en audio ruidoso o con acentos.
- Riesgo de alucinacion en pasajes de silencio o audio ininteligible, comportamiento conocido de Whisper.
- Sesgos heredados del dataset de entrenamiento original de OpenAI (dominio de ingles y ciertos acentos).
- La licencia MIT del repo no garantiza que los pesos derivados mantengan las mismas condiciones que el modelo original; conviene verificar la procedencia.
- Sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No apto para aplicaciones criticas sin una evaluacion previa del WER en el dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/armasarturo/one-whisper-small-q4_0
- Modelo original Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- whisper.cpp (runtime GGUF): https://github.com/ggerganov/whisper.cpp
- faster-whisper (alternativa CTranslate2): https://github.com/SYSTRAN/faster-whisper
