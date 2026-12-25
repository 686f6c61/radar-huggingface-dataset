# mobilint/MeloTTS-Korean-aries-rb

## Resumen

MeloTTS Korean para Mobilint aries-rb es una compilación del modelo de síntesis de voz MeloTTS-Korean (desarrollado originalmente por MyShell.ai) preparada por Mobilint para ejecutarse en su acelerador NPU aries-rb. No se trata de un modelo nuevo entrenado desde cero, sino de una release de despliegue que empaqueta los grafos de síntesis compilados para el NPU junto con los ficheros que carga su runtime (`melotts-mblt`).

El modelo resuelve el problema de ejecutar TTS neuronal de calidad en hardware específico de Mobilint, con cuantización de 8 bits en pesos y activaciones mixtas de 8 y 16 bits según la proyección. Incluye un encoder BERT coreano (derivado de LM-kor) compilado como MXQ que contiene solo las capas necesarias para la síntesis, y los componentes de red neuronal `trn0` y `trn1` del propio MeloTTS.

Es relevante porque demuestra un flujo de despliegue reproducible y auditado sobre NPU: la model card documenta hashes SHA-256 de cada fichero, bits de pesos y activaciones por proyección, overrides por capa y una evaluación de retención frente al modelo en coma flotante (CER 0.0556 en NPU frente a 0.0554 en float, retención del 99,58% sobre 270 muestras de FLEURS TTS en coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MeloTTS (TTS neuronal) + encoder BERT coreano (LM-kor); grafos compilados para NPU aries-rb |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Peso 8 bits (W8) con activaciones 8/16 bits; MXQ (formato propietario de Mobilint); overrides `activation16Bits` (8 capas en trn0; 908 en trn1), `weight16Bits` (199 capas en trn1), `weight8Bits` (5 capas en trn1) |
| Idiomas soportados | Coreano (KR) |
| Licencia | MIT (MeloTTS); componente BERT bajo Apache 2.0 (LM-kor) |
| Formato de pesos | MXQ (`bert.mxq`, `trn0.mxq`, `trn1.mxq`), safetensors (`bert/model.safetensors`), checkpoint PyTorch (`checkpoint.pth`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a MeloTTS-Korean de MyShell.ai, un sistema de text-to-speech que combina un encoder de texto basado en BERT coreano con módulos de síntesis neuronal. En esta release para Mobilint, los grafos de síntesis (`trn0`, `trn1`) y el encoder BERT (`bert`) están compilados en formato MXQ para el NPU aries-rb, con un núcleo objetivo configurado como `0:0`. El BERT incluido en `bert.mxq` contiene únicamente las capas del encoder empleadas en la síntesis, con un tamaño de 76.222.457 bytes.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que esta release no reentrena el modelo base. La cuantización se aplica de forma diferenciada: `bert` y `trn0` usan esquema de inferencia `all` y `single` respectivamente con pesos a 8 bits, mientras que `trn1` aplica 908 overrides de activación a 16 bits, 199 de peso a 16 bits y 5 de peso a 8 bits, señal de que ciertas capas son sensibles a la precisión reducida. El modelo checkpoint de referencia es `myshell-ai/MeloTTS-Korean@0207e5adfc90129a51b6b03d89be6d84360ed323` y la tooling de evaluación es `melotts-mblt` versión `0.1.1`.

## Capacidades

- Síntesis de voz (text-to-speech) en coreano a partir de texto.
- Salida a fichero WAV mediante la API `tts_to_file` de `melotts-mblt`.
- Ejecución en NPU aries-rb con pesos cuantizados a 8 bits.
- Encoder BERT coreano (LM-kor) integrado para la representación del texto de entrada.
- Incluye `checkpoint.pth` para referencia o uso en flujo PyTorch.
- Sin soporte documentado de tool calling, agentes, visión, audio de entrada ni capacidades multimodales adicionales.
- Sin datos publicados sobre control de prosodia, emoción o clonación de voz en esta release.

## Casos de uso

- Integración de TTS coreano en dispositivos embebidos con NPU aries-rb: el modelo está compilado y cuantizado específicamente para ese acelerador, lo que permite inferencia local sin depender de GPU.
- Asistentes de voz en coreano en kioscos o dispositivos IoT: la API `tts_to_file` permite generar avisos y respuestas habladas a partir de texto en un flujo sencillo.
- Locución automática de contenido en coreano (noticias, avisos, audiolibros breves): el modelo genera habla desde texto plano y puede encadenarse a pipelines de generación de contenido.
- Evaluación y benchmarking de retención de precisión en NPU: esta release incluye métrica CER comparada entre NPU y float (99,58% de retención), útil para validar despliegues cuantizados.
- Prototipado de aplicaciones de accesibilidad en coreano: conversión de texto a voz para lectura de avisos o contenidos en dispositivos de bajo consumo.
- Integración en pipelines de automatización con `melotts-mblt`: descarga del bundle con `huggingface_hub.snapshot_download` y generación de audio offline con `local_files_only=True`.
- Servicios de atención al cliente en coreano con mensajes pregrabados dinámicamente: el modelo permite sintetizar respuestas a texto generadas por otro sistema LLM.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| fleurs_tts_cer | fleurs_tts_cer/fleurs-tts-whisper-korean-cer@1 | fleurs_tts/test/ko_kr-sentences-270 | 270 | CER | 0.0556 | 0.0554 | 99.58% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (núcleo configurado `0:0`). No está pensado para GPU convencional en esta release.
- Tamaño del repositorio: 1,6 GB; el fichero más pesado es `trn1.mxq` (796.681.056 bytes), seguido de `bert/model.safetensors` (~130,6 MB) y `bert.mxq` (~76,2 MB).
- No se dispone de estimación de VRAM para GPU estándar, ya que los pesos están en formato MXQ propietario para NPU.
- Opciones de despliegue: paquete `melotts-mblt` (instalación vía `pip install melotts-mblt` y descarga con `melotts-mblt download`).
- No se han publicado datos de latencia ni throughput en la información disponible.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mobilint/MeloTTS-Korean-aries-rb | TTS coreano compilado para NPU aries-rb | Coreano | MXQ + safetensors | MIT (Apache 2.0 en BERT) | Cuantizado W8 con retención CER 99,58% sobre FLEURS |
| myshell-ai/MeloTTS-Korean | TTS coreano (modelo base upstream) | Coreano | PyTorch | MIT | Modelo original sin compilación para NPU |
| LM-kor / kykim/bert-kor-base | Encoder BERT coreano | Coreano | PyTorch/safetensors | Apache 2.0 (según source repo) | Componente de representación de texto usado por esta release |

No se dispone de otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano (KR); no se ha documentado ningún otro idioma.
- La licencia MIT de MeloTTS cubre el modelo base, pero el componente BERT (LM-kor) declara Apache 2.0 en su repositorio fuente; el Hub `kykim/bert-kor-base` no declara licencia explícita, lo que conviene revisar para uso comercial y para la redistribución del bundle.
- El repositorio conserva la licencia y atribución upstream y no concede derechos adicionales.
- Al ser una compilación cuantizada a 8 bits, existe pérdida residual de precisión frente al modelo en coma flotante (CER 0,0556 frente a 0,0554 en la evaluación base).
- La dependencia de `melotts-mblt` y del formato MXQ limita la portabilidad a hardware aries-rb; no hay ruta documentada de ejecución en GPU.
- Riesgo de alucinación o artefactos de pronunciación en texto coreano fuera de dominio: no se han publicado estudios al respecto en esta release.
- Sin datos de sesgos, clonación de voz, control de emoción o longitud máxima de texto de entrada.
- El paquete `melotts-mblt` aparece referenciado en versión `0.1.1`; conviene fijar esa versión en producción dado que el bundle MXQ depende del runtime.
- `trust_remote_code=False` se usa en el ejemplo oficial; no ejecutar código remoto del repositorio sin revisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/MeloTTS-Korean-aries-rb
- Modelo base upstream: https://huggingface.co/myshell-ai/MeloTTS-Korean
- Commit del checkpoint upstream: https://huggingface.co/myshell-ai/MeloTTS-Korean/tree/0207e5adfc90129a51b6b03d89be6d84360ed323
- Licencia MeloTTS: https://github.com/myshell-ai/MeloTTS/blob/209145371cff8fc3bd60d7be902ea69cbdb7965a/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/fleurs_tts-train-ko_kr-sentences-1346_CalibrationDataset/tree/f96d3ecb63b400f0accf6957208b433dac545f57
- Repositorio LM-kor (componente BERT): https://github.com/kiyoungkim1/LM-kor/blob/a0212cd0841e03579c6dbfbb55dd1aead457db20/README.md
- Licencia LM-kor: https://github.com/kiyoungkim1/LM-kor/blob/a0212cd0841e03579c6dbfbb55dd1aead457db20/LICENSE
