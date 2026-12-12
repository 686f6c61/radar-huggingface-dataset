# HY-2012/paraformer-zh.AXERA

## Resumen

Paraformer-zh.AXERA es una conversión optimizada del modelo de reconocimiento automático del habla (ASR) Paraformer-zh de FunASR, adaptada para ejecutarse sobre las NPU de los chips AX650N y AX8860 de AXERA. El modelo original, desarrollado por el equipo de FunASR (Alibaba DAMO Academy), es un transformer no autorregresivo con predictor de longitud variable que resuelve la transcripción de voz a texto en chino y inglés con baja latencia. Esta versión portada por HY-2012 compila el modelo a formato axmodel para inferencia en hardware embebido con NPU dedicada.

La relevancia de esta ficha radica en que permite desplegar ASR de calidad producción en dispositivos de borde (edge) sin GPU, con tasas de tiempo real (RTF) de 0,023 en modo no fluido y 0,066 en modo fluido con bloques de 600 ms. El modelo tiene aproximadamente 0,22 mil millones de parámetros y ofrece dos modos de inferencia: no fluido (hasta 18 segundos por segmento) y fluido (streaming por bloques de 600 ms).

La conversión incluye binarios C++ y SDK Python, scripts de conversión ONNX a axmodel mediante Pulsar2, y artefactos de calibración con voz real. Está publicada bajo licencia Apache 2.0 y el repositorio ocupa 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo (Paraformer) con predictor de longitud; exportado a axmodel para NPU AXERA |
| Parametros totales | ~0,22B (220 millones, segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, no de texto; segmentos no fluidos de hasta 18 s, streaming por bloques de 600 ms) |
| Tipos de cuantizacion | No disponible (compilado a axmodel para NPU; calibracion con voz real) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | axmodel (artefactos para NPU AX650N / AX8860); modelos ONNX de origen para conversion |

## Arquitectura y entrenamiento

El modelo base es Paraformer-zh de FunASR, un transformer no autorregregresivo para ASR que emplea un predictor de longitud variable para estimar la duracion de cada token y un mecanismo de decodificacion paralela que evita la generacion secuencial token a token. Esta version AXERA no reentrena el modelo: parte de los pesos de `funasr/paraformer-zh` (no fluido) y `funasr/paraformer-zh-streaming` (fluido), los exporta a ONNX y los compila a axmodel mediante Pulsar2 para las NPU AX650N (tres nucleos NPU3) y AX8860 (cuatro nucleos NPU4).

La innovacion tecnica principal es la adaptacion a hardware embebido con calibracion de cuantizacion usando voz real, manteniendo una similitud de coseno del encoder de 0,9896 (AX650N) y 0,9892 (AX8860) respecto al modelo FP32, con SNR entre 16,6 y 30,7 dB. El pipeline no fluido usa tres grafos y el fluido cinco subgrafos de encoder mas un decoder. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO en la model card proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino e ingles.
- Modo no fluido: transcripcion de segmentos de audio de hasta 18 segundos.
- Modo fluido (streaming): procesamiento por bloques de 600 ms con primer token calculado en 0,06 s.
- Inferencia en NPU AX650N (NPU3) y AX8860 (NPU4).
- SDK Python (`asr_ax` + `run_asr.py` / `run_stream.py`) y binarios C++ (`paraformer_ax650` / `paraformer_ax8860`).
- Modelo de puntuacion (标点模型) referenciado en la model card para post-procesado de texto.
- No soporta tool calling, function calling, agentes ni vision: es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones en dispositivos de borde: el modo no fluido permite transcribir segmentos de hasta 18 s en una NPU AX650N con RTF de 0,023, adecuado para grabar y procesar audio localmente sin enviar datos a la nube.
- Subtitulado en tiempo real: el modo fluido con bloques de 600 ms y primer token en 0,06 s permite generar subtitulos con latencia baja en dispositivos como M4N-Dock o AI Pyramid.
- Asistentes de voz embebidos: la integracion C++/Python y el bajo consumo de la NPU permiten incorporar ASR en dispositivos IoT o industriales con restricciones termicas y energeticas.
- Transcripcion de llamadas de atencion al cliente: el modelo procesa audio chino/ingles con CER de 2,34 % (no fluido) en test50, util para generar registros automaticos en centros de contacto.
- Accesibilidad para personas con discapacidad auditiva: el streaming de baja latencia facilita subtitulos en vivo en entornos presenciales sin infraestructura cloud.
- Procesamiento por lotes en el borde: los scripts `run_ax650.sh` y `run_ax8860.sh` permiten evaluar directorios completos de audio (`--eval --eval-dir samples`), util para pipelines de transcripcion masiva en campo.
- Kioscos y terminales de voz: el binario C++ y la NPU dedicada permiten desplegar reconocimiento de comandos y dictado en terminales sin GPU.

## Benchmarks y rendimiento

| Metrica | AX650N NPU3 | AX8860 NPU4 |
|---|---:|---:|
| CER no fluido (test50) | 2,34 % | 2,47 % |
| CER fluido C++ (test50) | 3,35 % | 3,58 % |
| CER fluido Python SDK | 3,50 % | 3,72 % |
| RTF no fluido | 0,023 | 0,014 |
| RTF fluido | 0,066 | 0,054 |
| Primer token fluido (calculo) | 0,06 s | 0,06 s |
| Similitud coseno encoder (9 audios) | 0,9896 | 0,9892 |
| SNR encoder (9 audios) | 16,8–30,4 dB | 16,6–30,7 dB |
| Texto identico a FP32 (no fluido) | 48/50 | 47/50 |

Comparativa de implementaciones en modo fluido (CER test50, primer token, RTF):

| Implementacion | CER | Primer token | RTF |
|---|---:|---:|---:|
| C++ (AX650N / AX8860) | 3,35 % / 3,58 % | 0,06 s | 0,066 / 0,054 |
| Python SDK | 3,50 % / 3,72 % | 0,31 / 0,13 s | 0,257 / 0,094 |
| PyTorch FP32 | 3,39 % | — | — |

## Requisitos de hardware

- NPU requerida: AX650N (NPU3, tres nucleos) o AX8860 (NPU4, cuatro nucleos). No se ejecuta en GPU convencional sin reconversion.
- Plataformas soportadas: M4N-Dock (爱芯派 Pro), AI Pyramid, M.2 Accelerator Card y placa DEMO AX8860.
- VRAM estimada: no aplica; el modelo usa memoria unificada de la NPU del SoC. Tamano del repo: 1,0 GB (incluye modelos, binarios, muestras y runtime).
- No cabe en GPU consumer porque no es un formato GPU; requiere el hardware AXERA indicado.
- Despliegue: binarios C++ (`bin/paraformer_ax650`, `bin/paraformer_ax8860`) o SDK Python con `axengine` (AX650 lo incluye de fabrica; AX8860 requiere `bash setup.sh` para instalar `runtime/ax8860/`).
- Conversion: scripts en `model_convert/` con exportacion ONNX, calibracion con voz real y configuracion Pulsar2.
- Latencia y throughput: RTF no fluido 0,023/0,014 y fluido 0,066/0,054; primer token fluido 0,06 s (calculo) en C++.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Idiomas | Licencia | Hardware |
|---|---|---|---|---|---|
| Paraformer-zh.AXERA | ~0,22B | No fluido (≤18 s) + fluido 600 ms | zh, en | Apache 2.0 | NPU AX650N / AX8860 |
| funasr/paraformer-zh (original) | ~0,22B | No fluido | zh, en | Apache 2.0 (segun upstream) | GPU/CPU PyTorch |
| funasr/paraformer-zh-streaming (original) | ~0,22B | Fluido | zh, en | Apache 2.0 (segun upstream) | GPU/CPU PyTorch |
| Whisper (referencia general) | Variable (tiny a large) | No fluido | Multilingue | MIT | GPU/CPU |

La comparativa se limita a los modelos upstream citados en la model card; no se dispone de datos de benchmarks de terceros en la informacion proporcionada para comparar CER con Whisper u otros ASR.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se ha validado para otros idiomas.
- El modo no fluido limita cada segmento a 18 segundos; el fluido usa bloques de 600 ms y puede acumular errores en audio muy largo.
- El CER fluido (3,35–3,72 %) es superior al no fluido (2,34–2,47 %); para maxima precision debe usarse el modo no fluido.
- Dependencia de hardware AXERA: no es portable a GPU sin reconversion a traves de Pulsar2.
- La cuantizacion a axmodel introduce divergencias menores: 48/50 y 47/50 textos identicos a FP32 en no fluido.
- No se han publicado datos sobre sesgos, alucinacion o robustez ante ruido en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los modelos upstream (`funasr/paraformer-zh`) y de las dependencias de runtime (`axengine`).
- El repositorio tiene pocas descargas (21) y 0 likes; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/paraformer-zh.AXERA
- GitHub (codigo, scripts de conversion, C++): https://github.com/ZY-2012/paraformer-zh.AXERA
- Modelo upstream no fluido: https://huggingface.co/funasr/paraformer-zh
- Modelo upstream fluido: https://huggingface.co/funasr/paraformer-zh-streaming
- AXERA Platform: https://github.com/AXERA-TECH
- Pulsar2 (conversion ONNX a axmodel): https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- axengine (pyaxengine releases): https://github.com/AXERA-TECH/pyaxengine/releases/latest
- M4N-Dock: https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- AI Pyramid: https://docs.m5stack.com/zh_CN/ai_hardware/AI_Pyramid-Pro
- M.2 Accelerator Card: https://docs.m5stack.com/zh_CN/ai_hardware/LLM-8850_Card
