# japathak/whisper-tiny-mlx

## Resumen

`japathak/whisper-tiny-mlx` es una conversion del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-tiny` al formato nativo de MLX, el framework de aprendizaje automatico de Apple para silicio propio (Apple Silicon). El modelo ha sido generado por el usuario japathak a partir del fichero de pesos original de OpenAI, aplicando el script `convert.py` del repositorio `ml-explore/mlx-examples` sin modificaciones, sin entrenamiento adicional y sin cuantizacion.

El modelo resuelve la necesidad de ejecutar Whisper tiny en Macs con chips M1/M2/M3/M4 mediante la libreria `mlx-whisper`, evitando la dependencia de PyTorch y aprovechando la GPU unificada de Apple. Es relevante porque permite transcripcion de voz local, de baja latencia y con consumo de memoria reducido (el repositorio ocupa aproximadamente 0,1 GB) en un portatil, sin enviar audio a servicios en la nube.

No aporta innovaciones tecnicas propias: es una conversion de pesos a punto flotante de 16 bits en `safetensors` compatible con versiones antiguas de `mlx-whisper`. Al derivar directamente de Whisper tiny, hereda su arquitectura transformer encoder-decoder, sus 39 millones de parametros y su ventana de atencion de 30 segundos con procesamiento por fragmentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny, segun el modelo base `openai/whisper-tiny`) |
| Parametros totales | 39 millones (dato del modelo base; no indicado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por fragmento (heredado de Whisper; no indicado en la model card) |
| Tipos de cuantizacion | FP16 (los pesos se convierten a 16-bit floats; no se aplica cuantizacion) |
| Idiomas soportados | No disponible en la model card (el modelo base Whisper soporta multilingue, incluido espanol) |
| Licencia | MIT |
| Formato de pesos | safetensors (`weights.safetensors`), formato de `mlx-whisper` |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado ni ajustado: la model card indica explicitamente que "Nothing was trained, tuned or quantised". Los pesos provienen del fichero `tiny.pt` que descarga el paquete `openai-whisper`, con SHA-256 `65147644a518d12f04e32d6f3b26facc3f8dd46e5390956a9424a650c0ce22b9`, y se convirtieron a coma flotante de 16 bits con el script `whisper/convert.py` de `ml-explore/mlx-examples` en el commit `796f5b53cab69a3d48a44233ce21aae889e94a08`. El fichero resultante, `weights.safetensors`, tiene SHA-256 `64a626bc42762297c27ca3d5ddb5b730b48cba6b031072fe33a9a4eae3dec211` y se nombra asi para mantener compatibilidad con versiones antiguas de `mlx-whisper`.

La arquitectura subyacente es la de Whisper tiny: un encoder que procesa espectrogramas log-Mel de 80 canales y un decoder autorregresivo de tokens de texto, con atencion multi-cabeza estandar. La conversion no introduce decodificacion especulativa, atencion lineal ni tecnicas de optimizacion adicionales; el beneficio practico reside unicamente en el soporte nativo de MLX sobre Apple Silicon y en la reduccion de peso del formato. No consta informacion sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la model card proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Integracion con `mlx-whisper` en una linea de codigo: `mlx_whisper.transcribe("speech.wav", path_or_hf_repo="japathak/whisper-tiny-mlx")`.
- Compatibilidad con versiones antiguas de `mlx-whisper` gracias al nombre del fichero de pesos.
- Ejecucion local en Apple Silicon con pesos en coma flotante de 16 bits.
- No consta soporte explicito de tool calling, function calling, agentes, modo thinking, vision o audio enriquecido (como salida); estas capacidades no se mencionan en la model card.
- Los idiomas soportados no se detallan en la model card; el modelo base `openai/whisper-tiny` hereda el soporte multilingue de Whisper.

## Casos de uso

- **Transcripcion local de reuniones en Mac**: procesar grabaciones de audio con `mlx_whisper.transcribe` en equipos Apple Silicon sin subir datos a la nube, gracias a la ejecucion nativa de MLX y al tamano reducido del modelo (0,1 GB).
- **Subtitulado de videos y podcasts**: generar transcripciones por fragmentos de 30 segundos con un modelo de 39 millones de parametros, adecuado para procesado rapido en portatil.
- **Dictado por voz en aplicaciones de escritorio**: integrar transcripcion offline en apps macOS que usan Python, usando el pipeline ASR de `mlx-whisper` y los pesos `safetensors` incluidos.
- **Pipelines de accesibilidad**: convertir audio en texto en tiempo casi real en entornos sin conexion, donde el modelo tiny ofrece baja huella de memoria y no requiere GPU dedicada.
- **Prototipado e investigacion ASR**: evaluar y comparar el comportamiento de Whisper tiny en MLX frente a PyTorch en benchmarks internos, con la ventaja de que la conversion es directa y verificable (hashes SHA-256 documentados).
- **Preprocesado de datos de audio**: transcribir lotes de grabaciones en un flujo de trabajo local antes de alimentar modelos de texto, aprovechando que el repositorio es ligero y su licencia MIT permite uso comercial.
- **Despliegue en entornos educativos y de desarrollo**: utilizar un paquete ligero con licencia permisiva para demostrar pipelines de ASR sin dependencias de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Plataforma objetivo**: Apple Silicon (chips M1, M2, M3, M4 y posteriores), requisito de MLX.
- **Memoria estimada**: el repositorio ocupa 0,1 GB; con pesos FP16 de un modelo de 39 millones de parametros, la inferencia cabe en memoria unificada de cualquier Mac con Apple Silicon.
- **GPU recomendadas**: no aplica en el sentido de GPU dedicada NVIDIA/AMD; el modelo esta pensado para la GPU integrada de Apple Silicon. No se documenta soporte para A100, H100 o RTX 4090 mediante `mlx-whisper`.
- **Consumer GPU**: cabe holgadamente en cualquier Mac con Apple Silicon, incluso modelos base con 8 GB de memoria unificada.
- **Opciones de despliegue**: `mlx-whisper` (libreria oficial para ejecutar el modelo). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `japathak/whisper-tiny-mlx` | 39 millones (heredados de Whisper tiny) | 30 s de audio por fragmento | safetensors / mlx-whisper | MIT | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| `openai/whisper-tiny` (modelo base) | 39 millones | 30 s de audio por fragmento | PyTorch / openai-whisper | MIT | Hugging Face, ampliamente utilizado |
| Otras conversiones Whisper tiny a MLX | 39 millones | 30 s de audio por fragmento | safetensors / mlx-whisper | MIT (presumible) | No disponible en la informacion proporcionada |

No se dispone de datos de benchmark que permitan comparar el rendimiento numerico entre estas variantes; todas comparten los mismos pesos de origen y solo difieren en el formato y la libreria de ejecucion.

## Limitaciones y advertencias

- **Sesgos conocidos**: no hay informacion especifica en la model card; al heredar los pesos de Whisper tiny, el modelo arrastra los sesgos del modelo base de OpenAI.
- **Riesgo de alucinacion**: Whisper, y en especial su variante tiny, puede inventar texto en segmentos con silencio, ruido o audio de baja calidad. No se documenta ningun mecanismo de mitigacion en esta conversion.
- **Limitaciones de contexto y audio**: el modelo procesa fragmentos de 30 segundos; audios mas largos requieren segmentacion, con riesgo de cortes en frases.
- **Idiomas**: la model card no detalla los idiomas soportados; conviene verificar el comportamiento en espanol y otros idiomas con pruebas propias.
- **Dependencia de plataforma**: MLX solo funciona en Apple Silicon; no es desplegable en servidores Linux con GPU NVIDIA sin reconvertir los pesos.
- **Licencia**: MIT, permisiva para uso comercial, tanto para los pesos de Whisper como para el conversor (Copyright 2023 Apple Inc.).
- **Madurez**: repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversion personal sin senales de mantenimiento continuado.
- **Produccion**: no se han publicado metricas de latencia ni pruebas de calidad de transcripcion en la informacion disponible; conviene validar el modelo con datos propios antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/japathak/whisper-tiny-mlx
- Repositorio de mlx-whisper (mlx-examples): https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Fichero de pesos original de OpenAI (tiny.pt): https://openaipublic.azureedge.net/main/whisper/models/65147644a518d12f04e32d6f3b26facc3f8dd46e5390956a9424a650c0ce22b9/tiny.pt
