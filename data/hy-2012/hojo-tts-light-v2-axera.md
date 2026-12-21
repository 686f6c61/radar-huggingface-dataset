# HY-2012/Hojo-TTS-Light-V2.AXERA

## Resumen

Hojo-TTS-Light-V2.AXERA es una implementación portada y cuantizada para aceleradores NPU de AXERA (AX650N y AX8850) del modelo de síntesis de voz HojoAI/Hojo-TTS-Light. Se trata de un sistema text-to-speech con clonación de voz zero-shot en chino e inglés, que genera audio de 24 kHz mono a partir de un texto objetivo y una referencia de audio de hasta 4,8 segundos. El modelo no es un transformer autoregresivo de texto, sino una arquitectura de difusión (DiT) con 4 pasos de inferencia por defecto, configurable a 1 paso.

El aporte principal de este repositorio es la conversión completa a formato `axmodel` (9 subgrafos compilados con Pulsar2 8.0) y un runtime en C++ que no depende de Python ni de conda, pensado para despliegue en placa (M4N-Dock, AI Pyramid, M.2 Accelerator Card). Con NPU1 alcanza un RTF de 0,409–0,494 y un TTFA de 0,075–0,084 s en modo streaming; con NPU3 baja a RTF 0,324–0,360 y TTFA 0,047–0,055 s. El repositorio ocupa 1,8 GB e incluye binarios, modelos, SDK de Python y scripts de conversión.

Es relevante porque demuestra inferencia de TTS con clonación de voz en tiempo real sobre hardware de borde de bajo consumo, sin GPU dedicada, con licencia Apache 2.0 y publicación de todo el pipeline de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con 4 pasos de difusion por defecto, configurable a 1 paso; 9 subgrafos axmodel |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; referencia de audio de hasta 4,8 s y troceado de texto con `--split` |
| Tipos de cuantizacion | cuantizacion Pulsar2 8.0 con calibracion sobre audio real; precisiones concretas no disponibles |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | axmodel (9 subgrafos; 728 MB + 733 MB segun variante) |
| Frecuencia de muestreo | 24 kHz, mono |
| Plataformas soportadas | AX650N, AX8850 (M4N-Dock, AI Pyramid, M.2 Accelerator Card) |
| Runtime | C++ nativo (recomendado) y SDK Python opcional con axengine 0.1.3 |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es HojoAI/Hojo-TTS-Light, un sistema de síntesis de voz zero-shot. La variante AXERA mantiene la arquitectura de difusion con un DiT de 4 pasos (o 1 paso mediante `--diffusion-steps 1`) y la divide en 9 subgrafos `axmodel` que se ejecutan sobre la NPU. La entrada es texto objetivo mas audio de referencia (hasta 4,8 s, 24 kHz, con remuestreo automatico si la referencia tiene otra frecuencia) y la salida es un WAV de 24 kHz mono. La referencia se normaliza por defecto a un pico de 0,9 (`--no-normalize-ref` lo desactiva).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a `axmodel` se realiza exportando a ONNX, calibrando con audio real y compilando con Pulsar2 8.0; los scripts completos estan en el directorio `model_convert` del repositorio de GitHub. El modo streaming emite paquetes cada 0,08 s, con soporte de troceado de textos largos mediante `--split`.

## Capacidades

- Sintesis de voz text-to-speech en chino e ingles.
- Clonacion de voz zero-shot a partir de una referencia de audio de hasta 4,8 s.
- Generacion en streaming con intervalos de emision de 0,08 s y baja latencia de primer audio (TTFA de 0,047–0,084 s).
- Control del numero de pasos de difusion (1 o 4) para intercambiar calidad y velocidad.
- Troceado de textos largos (`--split`) para sintetizar parrafos extensos.
- Normalizacion de la referencia de audio configurable.
- Ejecucion en NPU AXERA con dos perfiles de compilacion (NPU1 y NPU3).
- Runtime C++ sin dependencias de Python, y SDK Python opcional.
- No se mencionan capacidades de tool calling, agentes, vision ni audio de entrada distinto de la referencia de voz.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo se ejecuta en placas AX650N/AX8850 sin GPU, con TTFA inferior a 0,1 s, lo que permite respuestas habladas percibidas como inmediatas en altavoces inteligentes o terminales industriales.
- Clonacion de voz personalizada en aplicaciones de accesibilidad: con una referencia de 4,8 s se puede sintetizar la voz del usuario para leer textos en chino o ingles, util en interfaces para personas con discapacidad del habla.
- Generacion de locuciones para contenido en streaming: el modo `--stream` con paquetes cada 0,08 s permite reproducir audio mientras se genera, adecuado para narracion de noticias o respuesta conversacional en tiempo real.
- Sistemas de megafonia y avisos en entornos embebidos: el binario C++ `hojo_tts_ax650` no requiere Python ni conda, lo que simplifica el despliegue en imagenes de sistema reducidas y arranque rapido.
- Prototipado de TTS multilingue zh/en en investigacion: el SDK de Python y los scripts de conversion permiten experimentar con el pipeline ONNX a axmodel y comparar los perfiles NPU1 y NPU3.
- Integracion en kioscos o terminales de atencion: la sintesis de textos largos con `--split` y la salida WAV de 24 kHz mono facilitan la reproduccion en hardware de audio estandar sin postprocesado complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la informacion disponible. Los unicos datos de rendimiento publicados son de velocidad de inferencia en placa:

| Modo | Implementacion | Compilacion | TTFT (primer latent) | TTFA (primer audio) | Tiempo total | RTF | Intervalo de paquete |
|---|---|---|---|---|---|---|---|
| Streaming | C++ | NPU1 (por defecto) | 0,065–0,074 s | 0,075–0,084 s | 1,39–4,79 s | 0,409–0,494 | 0,08 s |
| Streaming | C++ | NPU3 | 0,040–0,049 s | 0,047–0,055 s | 1,11–3,50 s | 0,324–0,360 | 0,08 s |

## Requisitos de hardware

- No requiere GPU: la inferencia se ejecuta en la NPU integrada de los SoC AX650N y AX8850.
- Plataformas verificadas: AX650N DEMO Board, M4N-Dock (爱芯派 Pro), AI Pyramid, M.2 Accelerator Card.
- Los pesos compilados ocupan 728 MB + 733 MB (`axmodel`), con dos conjuntos de 9 subgrafos (`models/` para NPU1 y `models_npu3/` para NPU3); el repositorio completo ocupa 1,8 GB.
- Despliegue recomendado con el binario C++ `bin/hojo_tts_ax650` y el script `run_ax650.sh`; no necesita Python ni conda.
- SDK Python opcional: Python 3.10, `axengine-0.1.3-py3-none-any.whl` y `requirements.txt`.
- No hay datos de VRAM ni de ejecucion en GPU consumer (RTX 4090, etc.) porque el modelo esta compilado exclusivamente para NPU AXERA.
- Throughput estimado: RTF inferior a 0,5 en NPU1 y en torno a 0,34 en NPU3, es decir, sintesis mas rapida que tiempo real en ambos perfiles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base HojoAI/Hojo-TTS-Light es el punto de comparacion natural (mismo modelo sin cuantizar para NPU), y las alternativas de TTS zero-shot en chino/ingles (por ejemplo, modelos de clonacion de voz de la familia CosyVoice o XTTS) no aparecen en la informacion disponible con datos verificables.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay datos sobre otros idiomas.
- La clonacion de voz zero-shot plantea riesgos de uso indebido (suplantacion de identidad, deepfakes de audio); la licencia Apache 2.0 no impone restricciones de uso etico, por lo que la responsabilidad recae en el integrador.
- La calidad de la voz clonada depende de la referencia: se limita a 4,8 s y se normaliza a 0,9 por defecto, lo que puede alterar el timbre original.
- El modelo esta compilado exclusivamente para NPU AXERA (AX650N/AX8850); no es ejecutable en GPU ni en CPU sin recompilar o volver al modelo base.
- No se han publicado metricas de calidad (MOS, WER, similitud de hablante), por lo que no se puede evaluar objetivamente la fidelidad de la clonacion.
- El modo de 1 paso de difusion reduce la latencia pero puede degradar la calidad; no hay datos publicados sobre esa degradacion.
- No hay informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento.
- El repositorio tiene pocas descargas (51) y ningun "like", lo que indica un nivel de validacion comunitario bajo.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/Hojo-TTS-Light-V2.AXERA
- GitHub (codigo fuente, scripts de conversion y C++): https://github.com/ZY-2012/Hojo-TTS-Light-V2.AXERA
- Modelo base: https://huggingface.co/HojoAI/Hojo-TTS-Light
- AXERA Platform: https://github.com/AXERA-TECH
- Documentacion de Pulsar2: https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- M4N-Dock (爱芯派 Pro): https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- AI Pyramid: https://docs.m5stack.com/zh_CN/ai_hardware/AI_Pyramid-Pro
- M.2 Accelerator Card: https://docs.m5stack.com/en/ai_hardware/LLM-8850_Card
- Releases de pyaxengine: https://github.com/AXERA-TECH/pyaxengine/releases/latest
