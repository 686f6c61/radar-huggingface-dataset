# KingNish/chotu-v0.1

## Resumen

Chotu TTS v0.1 es un modelo de sintesis de voz (text-to-speech) en ingles desarrollado por KingNish, distribuido como un unico grafo ONNX cuantizado a INT8 de menos de 2 MB. Su proposito es ofrecer sintesis de voz en streaming de baja latencia directamente en el navegador o en dispositivos edge sin conexion, sin llamadas a la nube. Segun la model card, alcanza una latencia mediana de 30 ms hasta el primer audio (TTFA) y un rendimiento de 80 veces tiempo real en un solo hilo de CPU.

El modelo se construye sobre Paradee-8M-v1.0 (arquitectura de backbone) y Kokoro-82M (referencia de calidad de voz y vocabulario), combinando un encoder con ventanas deslizantes de tokens, un decoder causal ConvNeXt y un sintetizador armonico con estado persistente entre pasos. La salida es PCM mono de 16 bits a 24 kHz, emitida por fragmentos de 150 ms.

Es relevante para desarrolladores que necesitan TTS embebido de huella minima: agentes de voz en tiempo real, interfaces web sin backend y dispositivos con recursos muy limitados. El modelo esta publicado con licencia Apache 2.0 y su uso practico esta condicionado a la disponibilidad de la API de inferencia, que la model card marca como "coming soon".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ONNX stateful: encoder con ventanas deslizantes + decoder causal ConvNeXt + sintesis armonica con estado F0/fase |
| Parametros totales | no disponible (huella del grafo INT8: <2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana deslizante de 64 tokens activos con contexto pasado y lookahead |
| Tipos de cuantizacion | INT8 (unico formato publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo unico `chotu_tts_v0_1_int8.onnx`, empaquetado en ZIP) |

## Arquitectura y entrenamiento

Chotu TTS v0.1 se ejecuta como un unico grafo ONNX con estado que procesa ventanas deslizantes de 64 tokens activos, manteniendo contexto pasado y lookahead. Entre pasos conserva cuatro tipos de estado: cache KV del encoder (dos tensores `kv1_cache` y `kv2_cache`), estado del decoder causal ConvNeXt (`conv_cache`, 36 canales), historial de F0 (`f0_prev2`) y fase armonica (`c0`). La interfaz ONNX expone 12 entradas y 7 salidas, incluyendo `num_dec_loops` (bucles de refinamiento del decoder) y `speed` (velocidad de habla), lo que permite ajustar el compromiso entre coste computacional y fidelidad por peticion.

El vocabulario es de 178 tokens segun `config.json`. El modelo deriva de Paradee-8M-v1.0 como backbone y toma referencia de Kokoro-82M, aunque la model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la decodificacion en streaming con estado persistente: en lugar de sintetizar la locucion completa, emite el primer fragmento de 150 ms de audio de inmediato, lo que explica la TTFA mediana declarada de 30 ms. No se documentan tecnicas como decodificacion especulativa ni attention lineal.

## Capacidades

- Sintesis de voz en ingles a 24 kHz, PCM mono de 16 bits, con control de velocidad mediante el parametro `speed`.
- Streaming por fragmentos: emite audio de forma incremental con estado persistente entre pasos, sin esperar a la sintesis completa.
- Control de calidad por peticion: el parametro `num_dec_loops` permite intercambiar computo por fidelidad (la model card usa 4 bucles en sus muestras).
- Prediccion de contorno de F0 (`f0_hz`) y duraciones por token (`dur_frames`) como salidas auxiliares.
- Ejecucion en navegador via `onnxruntime-web` (WASM SIMD) y de forma nativa via ONNX Runtime, sin llamadas a la nube.
- Inferencia en un solo hilo de CPU a 80 veces tiempo real.
- No soporta tool calling, razonamiento multi-paso, vision, audio de entrada ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Agentes de voz en tiempo real en el navegador: con 30 ms de TTFA y streaming por fragmentos, el modelo puede empezar a hablar mientras el LLM aun genera la respuesta, reduciendo la latencia percibida en asistentes conversacionales.
- Lectura por voz en aplicaciones web offline: al ejecutarse via `onnxruntime-web` con WASM SIMD, permite narrar contenido sin backend ni conexion, util para documentacion, articulos o accesibilidad.
- Dispositivos edge con recursos minimos: con menos de 2 MB de huella INT8, cabe en microcontroladores y dispositivos embebidos donde otros TTS no viables, para avisos hablados o interfaces de voz locales.
- Sistemas de navegacion y automocion embebida: la inferencia en un solo hilo de CPU a 80x tiempo real permite generar instrucciones habladas en tiempo real sin GPU ni conectividad.
- Juguetes y dispositivos IoT con voz: el tamano reducido y la licencia Apache 2.0 facilitan la integracion en hardware de bajo coste con sintesis local.
- Prototipado rapido de interfaces de voz: la API de streaming con estado persistente y los parametros ajustables (`speed`, `num_dec_loops`) permiten iterar sobre calidad y latencia sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks (`assets/benchmarks.webp`) sin valores numericos textuales, por lo que no se pueden presentar resultados de calidad (MOS, WER) en tabla. Los unicos datos cuantitativos declarados son de rendimiento:

| Metrica | Valor |
|---|---|
| Huella del modelo | <2 MB (INT8 ONNX) |
| Frecuencia de muestreo | 24000 Hz (PCM mono 16 bits) |
| TTFA mediana | 30 ms |
| Throughput | 80x tiempo real (un hilo de CPU) |
| Vocabulario | 178 tokens |

No se han publicado resultados de benchmarks de calidad de sintesis (MOS, similitud de hablante, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU (menos de 2 MB de pesos INT8).
- GPU recomendadas: no aplica; no se documenta soporte CUDA ni aceleracion por GPU.
- Cabe en cualquier GPU consumer, pero su objetivo son CPU y entornos WASM.
- Despliegue: ONNX Runtime nativo y `onnxruntime-web` (WASM SIMD) en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia: 30 ms de TTFA mediana; throughput de 80x tiempo real en un solo hilo de CPU.
- Fragmentos de audio de 150 ms emitidos de forma incremental.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Enfoque |
|---|---|---|---|---|
| Chotu TTS v0.1 | <2 MB INT8 (parametros no disponibles) | Ventana deslizante de 64 tokens | Apache 2.0 | TTS streaming ONNX en CPU/navegador |
| Kokoro-82M | 82M | no disponible en la informacion | Apache 2.0 (modelo base citado) | TTS de mayor tamano, referencia de calidad |
| Paradee-8M-v1.0 | 8M | no disponible en la informacion | no disponible en la informacion | Backbone base del modelo |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a tamano, licencia y enfoque de despliegue.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La seccion de uso de la model card indica "Coming soon": la API de inferencia y los ejemplos de codigo no estan publicados, lo que dificulta la integracion en produccion.
- No se documentan datos de entrenamiento, composicion del dataset ni procesos de alineacion, por lo que no se pueden evaluar sesgos de voz, acento o genero.
- Riesgo de artefactos y alucinaciones acusticas (pronunciacion incorrecta, prosodia anomala) inherente a modelos TTS de huella tan reducida; no hay metricas de calidad publicadas en texto.
- La ventana de 64 tokens activos limita la coherencia en locuciones muy largas; el estado persistente mitiga pero no elimina este limite.
- El rendimiento de 80x tiempo real y 30 ms de TTFA son cifras declaradas por el autor y dependen del hardware; no se especifica la CPU de referencia.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Paradee-8M-v1.0 y Kokoro-82M conviene verificar las condiciones de los modelos base.
- El repositorio figura con 0.0 GB y solo 128 descargas, lo que sugiere un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KingNish/chotu-v0.1
- Modelo base Paradee-8M-v1.0: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.0
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Muestras de audio: https://huggingface.co/KingNish/Chotu-TTS-v0.1/resolve/main/examples/intro.wav (y `latency.wav`, `edge.wav` en la misma ruta)
