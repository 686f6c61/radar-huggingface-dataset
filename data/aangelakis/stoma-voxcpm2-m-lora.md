# aangelakis/STOMA-VoxCPM2-M-LoRA

## Resumen

STOMA-VoxCPM2-M-LoRA es un adaptador LoRA publicado por el usuario aangelakis que especializa el modelo base de síntesis de voz openbmb/VoxCPM2 en la voz del hablante masculino M del corpus griego STOMA. No es un modelo independiente: el repositorio contiene únicamente los pesos del adaptador (LoRA de rango 8), por lo que requiere cargar VoxCPM2 como modelo base para funcionar. El resultado es un sistema de text-to-speech en griego moderno que reproduce la identidad vocal de un hablante real del corpus.

El adaptador se entrenó sobre 4.108 clips de audio en griego (aproximadamente 8,46 horas de habla leída, con duraciones de 3 a 30 segundos), resampleados a 16 kHz para el codificador AudioVAE del modelo base, que a su vez genera audio a 48 kHz. El entrenamiento se realizó en una única RTX 4070 Ti de 12 GB durante 1.500 pasos, lo que lo convierte en un ejemplo accesible de ajuste fino de TTS con recursos de consumo.

Su relevancia radica en dos factores: amplía la cobertura de un idioma con pocos recursos en TTS de código abierto como es el griego, y demuestra un flujo de trabajo reproducible de adaptación de voz con LoRA sobre un modelo base Apache-2.0, con evaluación de inteligibilidad publicada (CER y WER) frente al modelo base y a grabaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VoxCPM2 (language model + diffusion transformer); `enable_lm: true`, `enable_dit: true`, `enable_proj: false` |
| Parametros totales | No disponible (el repositorio contiene solo pesos LoRA; el tamaño del repo figura como 0.0 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego moderno (código `el`) |
| Licencia | Apache-2.0 (la del modelo base); el corpus STOMA es CC-BY-4.0 |
| Formato de pesos | Pesos LoRA (formato exacto no disponible); se carga mediante `lora_weights_path` o `model.load_lora(...)` |
| Rango / alpha / dropout LoRA | 8 / 16 / 0.0 |
| Frecuencia de audio | Entrada 16 kHz (AudioVAE encoder); salida 48 kHz |
| Librería | voxcpm |

## Arquitectura y entrenamiento

El adaptador modifica dos componentes del modelo base VoxCPM2: el language model y el diffusion transformer (DiT), dejando sin adaptar la proyección (`enable_proj: false`). Se trata de un LoRA de rango 8 con alpha 16 y dropout 0.0, entrenado con tasa de aprendizaje 1e-4, weight decay 0.01 y 100 pasos de warm-up. El lote se configuró con `max_batch_tokens: 4096` y todo el entrenamiento se ejecutó en una RTX 4070 Ti de 12 GB. El checkpoint publicado corresponde al paso 1500 de los 1500 planificados.

Los datos provienen del hablante M del corpus STOMA: 4.108 clips de habla leída en griego de entre 3 y 30 segundos, unas 8,46 horas en total. El audio se resampleó a 16 kHz para el codificador AudioVAE. El preprocesamiento de texto normalizó espacios y mapeó letras latinas visualmente similares a letras griegas (por ejemplo, "H" u "O" latinas) a sus equivalentes griegos, dejando intactos los extranjeros y acrónimos genuinos como BBC o Facebook. La validación se hizo con sesiones de grabación completas reservadas (aproximadamente el 5 % de los grupos de sesión), de modo que ninguna frase de validación comparte sesión con el entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en griego moderno con la identidad vocal del hablante M del corpus STOMA.
- Generación de audio a 48 kHz a partir de texto griego, con el decodificador del modelo base VoxCPM2.
- Carga y descarga dinámica del adaptador en tiempo de ejecución mediante `model.load_lora(...)`, `model.unload_lora()` y `model.set_lora_enabled(False)`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; el pipeline declarado es exclusivamente `text-to-speech`.
- Capacidad multilingüe limitada al griego: el adaptador se entrenó solo con datos en griego y el modelo base puede tener otras capacidades, pero no se documentan en esta ficha.

## Casos de uso

- Audiolibros y narración en griego: el adaptador produce voz masculina consistente para textos largos en griego moderno, con la ventaja de que el modelo base sintetiza a 48 kHz y mantiene la identidad vocal del hablante en todo el texto.
- Locución de boletines y avisos: para leer noticias, avisos meteorológicos o comunicados en griego, como ilustran las muestras publicadas (pronóstico del tiempo, presentación de voz sintética).
- Contenido educativo y accesible: generación de material de audio para estudiantes o personas con discapacidad visual a partir de apuntes en griego, aprovechando la inteligibilidad medida (CER 1,66 %, WER 3,77 % en validación).
- Prototipado de asistentes de voz en griego: integración en pipelines de TTS para asistentes o interfaces conversacionales, usando la API de Python de voxcpm y la posibilidad de activar o desactivar el LoRA en caliente.
- Investigación en adaptación de voz con LoRA: el repositorio documenta el proceso completo (hiperparámetros, datos, evaluación) y sirve como referencia reproducible para ajustar VoxCPM2 a otros hablantes o idiomas con una GPU de 12 GB.
- Doblaje y preproducción de contenidos: generación de pistas de voz temporales para vídeos o animaciones en griego antes de una grabación humana definitiva.
- Evaluación de sistemas TTS: uso como referencia de un sistema adaptado a un hablante concreto para comparar métricas de inteligibilidad (CER/WER) frente al modelo base.

## Benchmarks y rendimiento

Evaluación de inteligibilidad sobre 40 frases de validación reservadas del hablante, transcritas con `openai/whisper-large-v3-turbo` sin ajuste fino y puntuadas en CER y WER tras pasar a minúsculas y eliminar acentos y puntuación:

| Sistema | CER | WER |
|---|---|---|
| Grabaciones reales (suelo del transcriptor) | 2,00 % | 4,43 % |
| VoxCPM2 base | 2,36 % | 5,57 % |
| Este adaptador (paso 1500) | 1,66 % | 3,77 % |

El autor advierte de que la muestra es pequeña y que diferencias de unas décimas de punto están dentro del ruido. Que el adaptador puntúe por debajo de las grabaciones reales significa que el transcriptor no cometió más errores sobre el habla sintética que sobre las grabaciones, no que la salida sea mejor que la humana. Solo se midió inteligibilidad; no se realizó ninguna prueba formal de escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento del adaptador cupo en una RTX 4070 Ti de 12 GB, por lo que la inferencia con el modelo base más el LoRA debería ser viable en GPUs de consumo con VRAM similar o superior.
- GPU recomendadas: no documentadas; el único dato concreto de hardware es la RTX 4070 Ti de 12 GB usada para entrenar.
- Cabe en GPU de consumo: sí, al menos en una RTX 4070 Ti de 12 GB durante el entrenamiento; no se especifica el requisito exacto de inferencia.
- Opciones de despliegue: librería `voxcpm` (Python) con `VoxCPM.from_pretrained(...)` y `lora_weights_path`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota de entorno: en Windows es común un error de `torch.compile` o Triton; el autor recomienda pasar `optimize=False` a `VoxCPM.from_pretrained`. Se puede desactivar el denoiser con `load_denoiser=False`.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Contexto | Rendimiento documentado |
|---|---|---|---|---|---|
| STOMA-VoxCPM2-M-LoRA | LoRA sobre VoxCPM2 | Griego (`el`) | Apache-2.0 | No disponible | CER 1,66 %, WER 3,77 % (validación, 40 frases) |
| VoxCPM2 base (openbmb) | Modelo TTS base | No disponible en esta ficha | Apache-2.0 | No disponible | CER 2,36 %, WER 5,57 % (misma evaluación) |
| Otros adaptadores LoRA de la familia STOMA | LoRA sobre VoxCPM2 | Griego (`el`) | Apache-2.0 | No disponible | No disponible |

No se dispone de datos sobre otros modelos TTS comparables en la información proporcionada; la única comparación cuantitativa documentada es frente al modelo base VoxCPM2.

## Limitaciones y advertencias

- Entrenado solo con habla leída de un único hablante y una única configuración de grabación; no se ha probado con otros estilos, emociones o condiciones ruidosas.
- La pronunciación de números, abreviaturas y nombres extranjeros puede ser poco fiable. El autor recomienda escribir los números como palabras ("δέκα επτά τοις εκατό", no "17 %") y usar letras griegas en lugar de homoglifos latinos.
- Los clips de entrenamiento duraron entre 3 y 30 segundos, por lo que entradas muy cortas (una sola palabra) no se vieron en entrenamiento y pueden ser menos estables.
- La calidad del audio, incluido el ancho de banda, la determina en gran medida el decodificador preentrenado de VoxCPM2; el adaptador solo modifica el language model y el diffusion transformer.
- Riesgo de uso indebido: el adaptador reproduce la voz de una persona real grabada para STOMA. El autor pide etiquetar el audio como generado por IA y prohíbe su uso para suplantación, fraude o desinformación, en línea con la licencia del modelo base.
- La evaluación se limita a inteligibilidad con 40 frases y un transcriptor automático; no hay prueba formal de escucha ni evaluación de naturalidad.
- Licencia: pesos del adaptador bajo Apache-2.0; el corpus STOMA es CC-BY-4.0 y requiere atribución.
- El repositorio contiene solo el adaptador; sin el modelo base `openbmb/VoxCPM2` no es funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/STOMA-VoxCPM2-M-LoRA
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Artículo del corpus STOMA (Raptakis et al., 2026, Language Resources and Evaluation, vol. 61, n.º 1, p. 11, DOI 10.1007/s10579-026-09973-1): https://doi.org/10.1007/s10579-026-09973-1
- Muestras de audio del adaptador: samples/001.wav, samples/002.wav, samples/003.wav, samples/004.wav, samples/005.wav (dentro del repositorio de Hugging Face)
