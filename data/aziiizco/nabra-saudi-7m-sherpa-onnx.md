# Aziiizco/nabra-saudi-7m-sherpa-onnx

## Resumen

Nabra-Saudi-7M es un modelo de síntesis de voz (text-to-speech) especializado en árabe con acento saudí, desarrollado originalmente por oddadmix y exportado a ONNX por Aziiizco para su uso con el runtime sherpa-onnx. Se trata de una destilación del modelo Nabra-Saudi-82M, que a su vez deriva de la arquitectura Kokoro-82M (Apache-2.0) y de StyleTTS2 (MIT). El modelo cuenta con 7,48 millones de parámetros, genera audio a 24 kHz y ofrece una única voz femenina.

La relevancia de esta versión concreta reside en su formato de despliegue: el checkpoint original en PyTorch (`nabra_saudi_7m.pth`) se ha exportado a ONNX (opset 17, fp32, 31 MB) para integrarse en el runtime Kokoro de sherpa-onnx, lo que permite inferencia en dispositivo (on-device) sin dependencias de GPU. El modelo mantiene exactamente las mismas entradas y metadatos que la versión de 82M del mismo autor (`input_ids`, `ref_s[1,256]`, `speed` → `audio`), por lo que funciona como sustitución directa en pipelines ya existentes.

El modelo resuelve el problema de la síntesis de voz en árabe dialectal saudí con un coste computacional muy reducido: en un AMD Ryzen AI 9 HX 370 (CPU, 4 hilos, sherpa-onnx 2.0) alcanza aproximadamente 0,025× tiempo real (una frase de 9 segundos en 0,22 s) y carga en 0,3 s, frente a 0,2× y 1,1 s del modelo de 82M. Está pensado para aplicaciones de TTS embebidas, asistentes de voz y sistemas de accesibilidad donde el latencia y el consumo de recursos son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (derivada de StyleTTS2), exportada a ONNX |
| Parametros totales | 7,48 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas, recomendado mantener pasadas bajo ~250 símbolos) |
| Tipos de cuantizacion | fp32 (único formato publicado) |
| Idiomas soportados | árabe (dialecto saudí) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), `model.onnx` de 31 MB; `voices.bin` en float32 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kokoro, una variante de StyleTTS2 orientada a TTS ligero. El export a ONNX utiliza el paquete `kokoro_patched/` incluido en el repositorio original, cuyo `config.json` define los anchos del decodificador (`hidden_channels` / `out_channels`), que en Kokoro upstream están fijados a 1024 / 512. El modelo base Nabra-Saudi-7M es una destilación de Nabra-Saudi-82M, que a su vez parte de Kokoro-82M; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal de esta ficha es el proceso de exportación y validación: se comparó la salida ONNX con la de PyTorch sobre los mismos token ids, obteniendo audio de exactamente la misma longitud (duraciones idénticas) y una distancia log-espectral respecto a PyTorch igual a la distancia run-to-run del propio PyTorch (3,6–4,1 dB en ambos casos; la excitación fuente es aleatoria, por lo que las muestras nunca coinciden exactamente). El modelo incluye `voices.bin` con el style pack `af_msa` de forma `[510, 1, 256]` float32, idéntico al de Nabra-Saudi-82M, y `tokens.txt` con los símbolos de Kokoro más `ʕ` → 7 y `ħ` → 8.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe dialectal saudí con una voz femenina única.
- Generación de audio a 24 kHz a partir de fonemas de entrada.
- Inferencia on-device en CPU sin necesidad de GPU.
- Control de velocidad mediante el parámetro `speed`.
- Integración con el runtime Kokoro de sherpa-onnx mediante entradas `input_ids`, `ref_s[1,256]` y `speed`.
- Sustitución directa (drop-in) respecto a `Aziiizco/nabra-saudi-82m-sherpa-onnx` gracias a compartir entradas y metadatos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede generar respuestas habladas en árabe saudí en dispositivos de bajos recursos gracias a sus 7,48 M de parámetros y su inferencia a ~0,025× tiempo real en CPU.
- Sistemas de accesibilidad: lectura de texto en voz alta para personas con discapacidad visual en aplicaciones móviles o de escritorio, con carga en 0,3 s y sin dependencia de GPU.
- Automatización de atención al cliente: generación de respuestas de voz pregrabadas o dinámicas en dialecto saudí para IVR y chatbots telefónicos, donde el bajo coste computacional permite desplegar muchas instancias concurrentes.
- Audiolibros y contenido bajo demanda: conversión de texto a voz en árabe saudí para publicaciones, noticias o material educativo, con latencia de 0,22 s por frase de 9 segundos.
- Integración en pipelines de sherpa-onnx existentes: sustitución directa del modelo de 82M por el de 7M para reducir latencia y memoria sin cambiar el código de integración, ya que comparten entradas y metadatos.
- Sistemas de navegación y domótica: anuncios de voz en tiempo real en dispositivos empotrados (Raspberry Pi, routers, electrodomésticos) donde el presupuesto de cómputo es muy limitado.
- Prototipado rápido de aplicaciones TTS en árabe: al ser Apache-2.0 y ONNX, permite experimentar sin restricciones de licencia ni infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son medidas de latencia y carga en hardware concreto:

| Metrica | Nabra-Saudi-7M | Nabra-Saudi-82M |
|---|---|---|
| Velocidad de inferencia (Ryzen AI 9 HX 370, CPU, 4 hilos, sherpa-onnx 2.0) | ~0,025× tiempo real (frase de 9 s en 0,22 s) | ~0,2× tiempo real |
| Tiempo de carga | 0,3 s | 1,1 s |
| Distancia log-espectral vs PyTorch | 3,6–4,1 dB (igual al run-to-run de PyTorch) | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo ONNX ocupa 31 MB en disco y puede ejecutarse íntegramente en memoria RAM.
- GPU recomendadas: no son necesarias; el modelo está diseñado para CPU. Cualquier GPU compatible con ONNX Runtime puede ejecutarlo, pero no se han publicado datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo y en dispositivos empotrados; no requiere GPU dedicada.
- Opciones de despliegue: sherpa-onnx (runtime Kokoro), ONNX Runtime. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: ~0,025× tiempo real en AMD Ryzen AI 9 HX 370 (CPU, 4 hilos); carga en 0,3 s. No se han publicado datos de throughput para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nabra-Saudi-7M (esta ficha) | 7,48 M | fonemas, ~250 símbolos por pasada | ~0,025× tiempo real en CPU | Apache-2.0 | Hugging Face (ONNX) |
| Nabra-Saudi-82M | 82 M | fonemas, ~250 símbolos por pasada | ~0,2× tiempo real en CPU | Apache-2.0 | Hugging Face |
| Kokoro-82M | 82 M | fonemas | no disponible en esta información | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia mencionados en la información disponible; no se dispone de datos de benchmarks frente a otros sistemas TTS en árabe.

## Limitaciones y advertencias

- Una única voz femenina; no permite seleccionar hablante ni género.
- Solo soporta árabe dialectal saudí; no es multilingüe.
- Entrada basada en fonemas: requiere un frontend de conversión texto→fonemas (espeak-ng 1.52 con voz árabe, sin tashkeel, con normalización de `،؟؛` a `,?;`, `dʒ` como `ʤ`, puntos silábicos intra-palabra, eliminación de `◌̪`, `ˤ` y corchetes).
- Recomendado mantener pasadas bajo ~250 símbolos; textos más largos deben fragmentarse.
- Riesgo de alucinación acústica y artefactos en fonemas fuera del vocabulario o en entradas mal normalizadas.
- Solo se publica en fp32; no hay versiones cuantizadas (int8, fp16) en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las licencias de las dependencias (Kokoro-82M Apache-2.0, StyleTTS2 MIT).
- El modelo es una destilación de 82M a 7M; puede presentar pérdida de naturalidad o prosodia frente al modelo mayor, aunque no se han publicado métricas subjetivas (MOS) que lo cuantifiquen.
- No se han publicado evaluaciones de sesgos; al ser un modelo de voz, puede reflejar sesgos del corpus de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aziiizco/nabra-saudi-7m-sherpa-onnx
- Modelo base: https://huggingface.co/oddadmix/Nabra-Saudi-7M
- Modelo de 82M del mismo autor: https://huggingface.co/oddadmix/Nabra-Saudi-82M
- Versión sherpa-onnx de 82M: https://huggingface.co/Aziiizco/nabra-saudi-82m-sherpa-onnx
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
