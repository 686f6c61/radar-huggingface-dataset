# LingLambda/arcana-world-tts-burn

## Resumen

Arcana World TTS Burn es un conjunto de modelos de sintetizacion de voz (text-to-speech) experimentales portados a Rust y al framework Burn 0.22, publicados por el usuario LingLambda. No es un modelo unico, sino un repositorio que agrupa tres grafos de inferencia convertidos desde pesos ONNX preentrenados de terceros: MeloTTS (MyShell), Kokoro v1.1-zh (hexgrad) y Piper LJSpeech medium. El objetivo es ejecutar TTS neuronal en Rust sin depender de ONNX Runtime, cargando pesos en formato `.bpk` mediante `Model::from_file`.

La relevancia es de nicho: ofrece una via para integrar sintesis de voz en aplicaciones Rust nativas (escritorio, embebido, servidores) usando el backend de Burn, con soporte verificado para Flex, Metal y WGPU en Apple M2 Pro en frases cortas. El repositorio ocupa 0,7 GB y cubre chino e ingles, sin cifras publicadas de parametros, contexto ni benchmarks. No es un reemplazo directo del cargador ONNX actual de Arcana World y exige que el llamante aporte fonemas ya normalizados, no texto crudo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de sintesis de voz (grafo dinamico en Burn 0.22) convertidas desde ONNX: MeloTTS, Kokoro v1.1-zh y Piper LJSpeech medium (VITS) |
| Parametros totales | no disponible (Kokoro v1.1-zh: 82M segun el nombre del modelo origen; MeloTTS y Piper: no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; Kokoro espera una secuencia unica sin relleno) |
| Tipos de cuantizacion | no disponible (pesos `.bpk`; las verificaciones se hicieron en Flex, Metal y WGPU) |
| Idiomas soportados | zh, en (Piper LJSpeech: en-US) |
| Licencia | per-model-and-component-licenses (licencia por componente; ver LICENSE) |
| Formato de pesos | `.bpk` (Burn) + `assets.tar.gz` verificados con SHA256 en `manifest.json`; origen ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: convierte grafos ONNX preentrenados de tres familias TTS a definiciones de red compatibles con Burn 0.22 para Rust. MeloTTS aporta chino e ingles con 1 altavoz a 44.100 Hz; Kokoro v1.1-zh aporta 103 altavoces a 24.000 Hz; Piper LJSpeech medium aporta una voz en-US a 22.050 Hz. Las adaptaciones se centraron en operaciones dinamicas y en la extraccion de pesos a `.bpk`.

El flujo de uso implica descargar el `.bpk` y `assets.tar.gz`, comprobar SHA256 contra `manifest.json`, descomprimir junto a los pesos, compilar el grafo correspondiente de `source/`, configurar I64 como tipo entero por defecto y cargar con `Model::from_file`. El llamante debe realizar la normalizacion de texto y la conversion a fonemas. Kokoro requiere una entrada de secuencia unica sin relleno.

## Capacidades

- Sintesis de voz neuronal en Rust mediante Burn 0.22, sin ONNX Runtime.
- Soporte multilingue zh/en con MeloTTS y Kokoro; ingles en-US con Piper LJSpeech.
- Multi-altavoz en Kokoro v1.1-zh (103 altavoces).
- Backends de ejecucion verificados: Flex, Metal y WGPU (pruebas en Apple M2 Pro con frases cortas).
- Control de integridad de artefactos mediante SHA256 en `manifest.json`.
- Requiere entrada fonemica; no acepta texto crudo directamente.
- No incluye tool calling, agentes, vision ni audio-input: es exclusivamente TTS.

## Casos de uso

- Sintesis de voz en aplicaciones Rust de escritorio: integrando el grafo Burn y fonemizacion previa, se evita empaquetar ONNX Runtime y se usa WGPU o Metal segun plataforma.
- Asistentes locales en macOS con Metal: Kokoro v1.1-zh con 103 voces permite seleccionar locutor en tiempo de ejecucion desde una app nativa en Apple Silicon.
- Lectura de contenido chino e ingles con multiples voces: MeloTTS a 44.100 Hz y Kokoro a 24.000 Hz cubren narracion bilingue con calidad variable segun el modelo elegido.
- Servidores de sintesis en Rust con WGPU: el backend WGPU permite desplegar TTS en entornos con GPU sin stack Python.
- Prototipado de front-ends fonemico TTS: al exigir fonemas, sirve para validar pipelines de normalizacion textual y fonemizacion en Rust.
- Voz unica en ingles (en-US) con Piper LJSpeech medium a 22.050 Hz para avisos y locuciones breves de bajo coste.
- Validacion de artefactos en CI: el chequeo SHA256 de `manifest.json` permite integrar verificacion de pesos en pipelines de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 0,7 GB en disco, lo que acota el pico de memoria de los tres grafos en conjunto.
- GPU verificadas: Apple M2 Pro (Flex, Metal, WGPU) para frases cortas.
- GPU recomendadas: no disponibles; al ser modelos pequenos (Kokoro 82M), es razonable esperar ejecucion en GPUs consumer, pero no hay datos publicados.
- Cabe en GPU consumer: si, dado el tamano (Kokoro 82M y Piper medium); no hay medidas de VRAM concretas.
- Despliegue: biblioteca Rust con Burn 0.22; no consta soporte para vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponible; solo consta validacion con frases cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Voces | Muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Arcana World TTS Burn | no disponible (Kokoro 82M) | zh, en | 1 a 103 segun componente | 22.050 a 44.100 Hz | per-model-and-component-licenses | Burn 0.22 + `.bpk` |
| Kokoro v1.1-zh (hexgrad) | 82M | zh, en | 103 | 24.000 Hz | no disponible en esta ficha | ONNX / HF |
| MeloTTS (MyShell) | no disponible | zh, en | 1 | 44.100 Hz | no disponible en esta ficha | ONNX / GitHub |
| Piper LJSpeech medium | no disponible | en-US | 1 | 22.050 Hz | ver MODEL_CARD del componente | ONNX / Piper |

## Limitaciones y advertencias

- No es un reemplazo directo del cargador ONNX de Arcana World; el flujo Rust + Burn es obligatorio.
- Requiere texto normalizado y fonemas aportados por el llamante; no hay normalizacion integrada.
- Kokoro espera una entrada sin relleno (secuencia unica), lo que restringe el batching.
- Solo se han validado frases cortas en Apple M2 Pro; no hay datos de latencia ni de calidad en frases largas.
- Licencia por componente (`per-model-and-component-licenses`): hay que revisar `LICENSE` y el `MODEL_CARD` de cada origen antes de uso comercial; condiciones concretas no disponibles aqui.
- Sin benchmarks publicados, sin cifras de parametros para MeloTTS ni Piper y sin evaluacion de sesgos o alucinacion.
- Repositorio experimental con 0 descargas y 0 likes; sin evidencia de mantenimiento ni de uso en produccion.
- Cover zhi, en y en-US unicamente; sin soporte declarado para castellano.
- La salida TTS puede heredar sesgos y artefactos acusticos de los modelos ONNX de origen.

## Enlaces

- Hugging Face: https://huggingface.co/LingLambda/arcana-world-tts-burn
- MeloTTS (MyShell): https://github.com/myshell-ai/MeloTTS
- Kokoro v1.1-zh: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- ONNX Kokoro multi-lang v1.1: https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_1.tar.bz2
- ONNX Piper en_US-ljspeech-medium: https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-en_US-ljspeech-medium.tar.bz2
- ONNX MeloTTS (archivo): https://dl.hdslb.com/bili/bililive/win/sherpa-onnx-shared-resources/27d5522a87dd49aa7f34f01fd5d9f9ee.zip
- Model card de Piper LJSpeech: piper/MODEL_CARD (dentro del repositorio)
- Licencia del repositorio: LICENSE (dentro del repositorio)
