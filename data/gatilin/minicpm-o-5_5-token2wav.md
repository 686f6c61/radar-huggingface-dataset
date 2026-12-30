# gatilin/minicpm-o-5_5-token2wav

## Resumen

`gatilin/minicpm-o-5_5-token2wav` es un paquete de artefactos de audio autónomo derivado de `openbmb/MiniCPM-o-5_5`, la familia multimodal de OpenBMB. No es un modelo de lenguaje: contiene exclusivamente la cadena de síntesis de voz (token2wav) del modelo, es decir, el vocodificador causal HiFT, el modelo de flujo acústico con estimador DiT de 16 capas, el tokenizador de habla ONNX a 25 Hz y el extractor de embeddings de hablante (estilo CAM++). El bundle pesa 1,3 GB y está distribuido por el usuario `gatilin` (marca VisionScope) con licencia Apache 2.0.

Su interés ahora es de tipo operativo: permite reproducir el componente de audio de MiniCPM-o 5.5 de forma aislada en CPU, con scripts de verificación propios y un cargador para exportar el submodelo DiT a Safetensors. Es un caso claro de redistribución de asset + tooling que facilita auditorías numéricas de la parte audio sin arrastrar el resto del runtime del LLM. Para generar voz completa hace falta, además, el predictor de tokens de habla `gatilin/minicpm-o-5_5-tts` y, para el modelo de extremo a extremo, el runtime oficial de OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de síntesis: tokenizador de habla ONNX + modelo de flujo acústico con estimador DiT + vocoder HiFT (causal y offline) |
| Parametros totales | 114.555.472 en el submodelo estimador DiT (width 512, 16 bloques, 8 cabezas); total del bundle no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un LM; el tokenizador opera a 25 códigos por segundo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`speech_tokenizer_v2_25hz.onnx`, `campplus.onnx`), PyTorch (`flow.pt`, `hift.pt`, `hift_original.pt`), exportación opcional a Safetensors |
| Tamano del repositorio | 1,3 GB |
| Modelo base | openbmb/MiniCPM-o-5_5 |

## Arquitectura y entrenamiento

El paquete replica byte a byte el directorio oficial `assets/token2wav_causal_vocoder` de MiniCPM-o 5.5. Incluye cuatro piezas: el tokenizador de habla `speech_tokenizer_v2_25hz.onnx` (25 códigos/segundo), el extractor de embeddings de hablante `campplus.onnx` (dimensión 192), el modelo de flujo acústico `flow.pt` + `flow.yaml` con un estimador DiT de 16 bloques, ancho 512 y 8 cabezas por bloque, y el vocodificador `hift.pt` + `config.yaml` junto a la versión offline `hift_original.pt`.

No hay información sobre datos de entrenamiento, número de tokens de audio ni procesos de ajuste (RLHF/DPO) en la documentación disponible. La innovación técnica destacable está en el andamiaje añadido por el redistribuidor: `verify.py` valida las siete entradas SHA-256, ejecuta ambos grafos ONNX, carga estrictamente `flow.pt` y los dos vocoders y simula diez pasos de flujo; `acoustic_dit.py` permite aislar y exportar los 394 tensores del estimador (`decoder.estimator.`) a un Safetensors plano. Con una grabación real del Free Spoken Digit Dataset, 25 códigos generaron 50 tramas mel y 24.000 muestras a 24 kHz en ambos vocoders.

## Capacidades

- Conversión de tokens de habla a forma de onda (token2wav) mediante flujo acústico y vocoder causal HiFT.
- Extracción de embeddings de hablante de 192 dimensiones para condicionamiento de voz.
- Tokenización de habla a 25 códigos por segundo con un grafo ONNX.
- Inferencia en CPU verificada numéricamente (no se ha probado la sesión CUDA original).
- Exportación del estimador DiT a Safetensors para inspección o integración aislada.
- No incluye generación de texto, razonamiento, tool calling ni capacidades de agente: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, visión ni audio de entrada propio más allá del tokenizador.

## Casos de uso

- Integración en el runtime oficial de MiniCPM-o 5.5: apuntando `init_tts(model_dir=...)` a este directorio se obtiene el asset de audio esperado por `modeling_minicpmo.py` sin descargar el resto del repositorio base.
- Verificación de integridad de assets en CI: `verify.py` comprueba los siete hashes SHA-256 y ejecuta las dos redes ONNX, lo que sirve para validar despliegues reproducibles de la cadena de voz.
- Auditoría numérica del estimador DiT: `acoustic_dit.py` permite comparar predicciones del DiT con entradas sintéticas y exportar `estimator.safetensors` para análisis de pesos o diff entre versiones.
- Investigación sobre vocoders causales: separar `hift.pt` (causal) y `hift_original.pt` (offline) permite medir diferencias de calidad y latencia entre ambos en un banco de pruebas propio.
- Clonación y condicionamiento de voz: el extractor CAM++ de 192 dimensiones permite obtener el embedding de hablante y usarlo como condición del flujo acústico en pipelines de TTS.
- Prototipado de TTS en entornos sin GPU: los grafos ONNX y el flujo se ejecutan en CPU con PyTorch y torchaudio, útil para pruebas de interfaz y diagnósticos numéricos en estaciones de desarrollo.
- Reproducción byte a byte con fines de trazabilidad: el paquete conserva nombres y formatos originales, lo que facilita auditorías de procedencia frente al commit `b2edea78` del repositorio de OpenBMB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo constan diagnósticos numéricos de validación: con una grabación del Free Spoken Digit Dataset, 25 códigos de habla produjeron 50 tramas mel y 24.000 muestras a 24 kHz en ambos vocoders; los archivos `validation.json`, `noise_test.json` y `tensors.json` recogen esos resultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el bundle pesa 1,3 GB y el estimador DiT tiene 114,5 millones de parámetros, por lo que la inferencia completa en precisión nativa debería caber con holgura en 8-12 GB.
- GPU recomendadas: no disponibles en la documentación; el autor indica que la sesión CUDA original de OpenBMB no se ha ejecutado en este paquete.
- GPU de consumo: la validación publicada se ha hecho en CPU (Python 3.12, PyTorch y torchaudio); no hay datos de ejecución en GPUs consumer como RTX 4090.
- Despliegue: el uso previsto es el runtime oficial de OpenBMB (`modeling_minicpmo.py`) con `init_tts(model_dir=...)`; los grafos `speech_tokenizer_v2_25hz.onnx` y `campplus.onnx` pueden ejecutarse con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte explícitamente de que la validación no cubre calidad de voz, generación semántica abierta ni latencia de streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `gatilin/minicpm-o-5_5-token2wav` | 114,5 M en el DiT; total no disponible | No aplica | Apache 2.0 | Hugging Face, 0 descargas | Redistribución no oficial de assets de audio con verificación local |
| `openbmb/MiniCPM-o-5_5` (assets `token2wav_causal_vocoder`) | No disponible | No disponible | Apache 2.0 (según este repo) | Hugging Face, repositorio oficial | Incluye el modelo de lenguaje y el runtime completo |
| `gatilin/minicpm-o-5_5-tts` | No disponible | No aplica | No disponible | Hugging Face | Predictor de tokens de habla complementario; sin él no hay generación end-to-end |

No se han identificado en la información disponible otros vocoders o paquetes de síntesis de voz comparables de la misma categoría.

## Limitaciones y advertencias

- El paquete no contiene el modelo de lenguaje de MiniCPM-o 5.5 ni el predictor de tokens de habla; sin ellos no produce voz completa.
- La redistribución es no oficial (VisionScope/gatilin) respecto a OpenBMB; conviene contrastar hashes con el repositorio upstream antes de usarla en producción.
- No se ha probado la ruta CUDA original: el rendimiento y la corrección en GPU no están verificados.
- La validación publicada comprueba interfaz y comportamiento numérico, pero no calidad de voz, generación semántica abierta ni latencia de streaming.
- El wrapper omite los búferes de streaming no usados, por lo que la inferencia en streaming requiere el runtime oficial.
- Uso de grabaciones de voz sujeto a derechos y consentimiento explícito del hablante; los embeddings de hablante son datos biométricos.
- No hay datos sobre sesgos, idiomas soportados ni cuantizaciones disponibles.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y aviso deben mantenerse al redistribuir.

## Enlaces

- Repositorio: https://huggingface.co/gatilin/minicpm-o-5_5-token2wav
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Assets originales (commit `b2edea78`): https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/b2edea784972888c43d42ce5c76d97ea5814d4b9/assets/token2wav_causal_vocoder
- Código de inferencia upstream: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/b2edea784972888c43d42ce5c76d97ea5814d4b9/modeling_minicpmo.py
- Model card upstream: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Predictor de tokens de habla: https://huggingface.co/gatilin/minicpm-o-5_5-tts
- Licencia Apache 2.0: https://huggingface.co/gatilin/minicpm-o-5_5-token2wav/blob/main/LICENSE
- Diagnósticos y manifiestos incluidos en el repo: `validation.json`, `noise_test.json`, `tensors.json`, `dit_test.json`, `extraction.json`, `manifest.json`, `SHA256SUMS`
