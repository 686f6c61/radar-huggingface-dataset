# mrfakename/voice-isolator-onnx

## Resumen
Voice Isolator v1 (ONNX) es una conversion al formato ONNX del modelo de aislamiento de voz y supresion de ruido desarrollado originalmente por Inworld AI, publicada por el usuario mrfakename bajo licencia Apache-2.0. No se trata de un modelo de lenguaje, sino de un modelo de mejora de senal de audio (pipeline audio-to-audio) que separa la voz humana del ruido de fondo en grabaciones de 48 kHz en mono. El repositorio unicamente cambia el formato de los pesos originales; toda la autoria del modelo corresponde a Inworld.

La relevancia de esta version radica en que el grafo ONNX se ha adaptado especificamente para ejecutarse en el navegador mediante WebGPU a traves de onnxruntime-web, lo que permite desplegar supresion de ruido de calidad en cliente sin infraestructura de servidor. El modelo procesa ventanas de 8 segundos (801 frames) y emplea un esquema de solapamiento con crossfades lineales de 2 segundos para audio de mayor duracion. El repositorio ocupa 1,6 GB y los pesos se distribuyen en fp32.

La arquitectura interna combina capas de tipo Mamba con scans selectivos, exportados como un scan bloqueado exacto para mantener la fidelidad numerica respecto al modelo original. El modelo no dispone de metadatos de idioma declarados y su ambito es puramente acustico, no linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de aislamiento de voz con capas Mamba y scans selectivos (base: inworld/voice-isolator) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 8 s (801 frames); dinamica por frames, audio mas largo mediante ventanas con crossfade de 2 s |
| Tipos de cuantizacion | fp32 (grafo ONNX en fp32) |
| Idiomas soportados | no disponible (modelo acustico, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, fp32) |

Parametros adicionales de la senal:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo | 48 kHz, mono |
| Entrada | `spec` float32 `[1, frames, 1025, 2]` (parte real/imaginaria de la STFT) |
| Salida | `correction` float32 `[1, frames, 1025, 2]` (espectro de correccion complejo) |
| STFT | `n_fft=2048`, `hop=480`, ventana Hann periodica, `center=True` (reflect padding) |
| Reconstruccion | voz = `audio + istft(correction)`; fondo eliminado = `audio - voice` |

## Arquitectura y entrenamiento
El modelo original de Inworld emplea una arquitectura basada en capas Mamba con scans selectivos que operan sobre la representacion espectral de la senal. La entrada es la STFT de la forma de onda (parte real e imaginaria), y la salida es un espectro de correccion complejo que, sumado a la STFT original, produce la voz limpia tras la ISTFT. La ventana de entrenamiento fue de 8 segundos (801 frames).

La conversion a ONNX mantiene el grafo en opset 17 y fp32. Para preservar la fidelidad numerica, los scans selectivos de Mamba se exportan como un scan bloqueado exacto en lugar de un bucle por frame: cada scan se divide en trozos de 64 frames, se escanean en paralelo desde un estado cero, una recurrencia corta entre trozos aporta el estado inicial real de cada trozo y una pasada final paralela emite las salidas. El resultado coincide con la recurrencia original salvo por diferencias de redondeo en coma flotante. En CPU, las salidas coinciden con la exportacion simple en torno a 128 dB de SNR.

Para compatibilidad con WebGPU se aplicaron varias transformaciones: los nodos `Concat` tienen como maximo 6 entradas, los flips de secuencia se escriben como `Gather` con indices calculados en lugar de `Slice` con paso negativo, `Softplus` se reescribe como `relu(x) + log(1 + exp(-|x|))` y el `ConstantOfShape` de tipo float se sustituye por `Expand`, de modo que cada operacion pesada dispone de kernel WebGPU en onnxruntime-web. La conversion se realizo desde `inworld-voice-isolation==1.0.0`. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni procesos de RLHF/DPO, ya que el modelo no es linguistico.

## Capacidades
- Aislamiento de voz: separa la voz humana del ruido de fondo en audio mono a 48 kHz.
- Supresion de ruido: genera como subproducto la senal de fondo eliminado (`audio - voice`).
- Procesamiento de audio de duracion arbitraria mediante ventanas de 8 s con crossfades lineales de 2 s.
- Entrada dinamica en numero de frames, lo que permite adaptar el tamano de ventana.
- Ejecucion en navegador mediante WebGPU (onnxruntime-web) y en CPU con alta fidelidad numerica.
- Procesamiento offline (no en streaming frame a frame).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues: es un modelo puramente acustico.

## Casos de uso
- Edicion de video y podcast en el navegador: integracion del grafo ONNX en una aplicacion web con WebGPU para limpiar pistas de voz grabadas en entornos ruidosos sin enviar el audio a un servidor.
- Videollamadas y herramientas de comunicacion: supresion de ruido en cliente como etapa de preprocesado del microfono, aprovechando la ventana de 8 s y el procesamiento por ventanas con crossfade.
- Transcripcion automatica (ASR): preprocesado de audio antes de pasarlo a un sistema de reconocimiento de voz, mejorando la relacion senal-ruido y reduciendo errores de transcripcion.
- Doblaje y localizacion: limpieza de pistas de voz originales para su posterior reutilizacion o mezcla con nuevas pistas.
- Archivado y restauracion de grabaciones: mejora de audios historicos o de campo con ruido de fondo constante.
- Aplicaciones moviles o de escritorio offline: al ser un modelo ONNX ejecutable en CPU con fidelidad de 128 dB SNR, puede empaquetarse en herramientas locales sin dependencia de la nube.
- Generacion de datasets de audio limpio: uso del fondo eliminado (`audio - voice`) para construir corpus de ruido o de voz separada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva aportada es la fidelidad de la conversion: en CPU, las salidas coinciden con la exportacion simple del modelo original en torno a 128 dB de SNR.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 1,6 GB en fp32, por lo que el grafo completo requiere del orden de esa cifra de memoria, aunque el consumo efectivo depende del numero de frames procesados.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecucion en navegador; en servidor, GPUs con suficiente memoria para el grafo fp32 (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, en tarjetas con al menos unos pocos GB de memoria libre para el grafo y los buffers de frames; el modelo esta pensado para ejecutarse en cliente.
- Opciones de despliegue: onnxruntime-web con WebGPU (navegador), onnxruntime en CPU/GPU, y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: no disponibles. El procesamiento es por ventanas de 8 s con crossfade de 2 s, lo que anade solapamiento al coste total.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo base es `inworld/voice-isolator` de Inworld AI, del que esta version solo cambia el formato (ONNX frente al formato original). No se dispone de comparaciones con otras alternativas de supresion de ruido (por ejemplo, modelos de la familia DeepFilterNet o RNNoise) en la informacion disponible.

## Limitaciones y advertencias
- Modelo acustico, no linguistico: no procesa texto ni mantiene conversaciones; no aplican sesgos linguisticos, pero si posibles sesgos acusticos del entrenamiento original (no documentados aqui).
- Riesgo de artefactos: la separacion voz/ruido puede introducir artefactos o atenuar componentes de voz en grabaciones muy degradadas; no se han publicado evaluaciones subjetivas (MOS) en la informacion disponible.
- Procesamiento offline por ventanas: no esta disenado para streaming frame a frame; el audio largo requiere ventanas de 8 s con crossfade de 2 s, lo que introduce latencia y solapamiento.
- Dependencia de la frecuencia de muestreo: la entrada debe ser mono a 48 kHz con la STFT exacta especificada (`n_fft=2048`, `hop=480`, Hann periodica, `center=True`); un preprocesado distinto degrada el resultado.
- Compatibilidad WebGPU: aunque se adaptaron las operaciones para onnxruntime-web, la disponibilidad de kernels WebGPU depende de la version del runtime y del navegador; en CPU la fidelidad es alta pero el rendimiento puede ser limitado.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda mantener la atribucion a Inworld AI como autoria del modelo original.
- Repositorio con 0 descargas y creado recientemente: no hay evidencia de uso en produccion ni validacion comunitaria extensa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mrfakename/voice-isolator-onnx
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Demo en navegador (WebGPU): https://huggingface.co/spaces/mrfakename/voice-isolator-webgpu
