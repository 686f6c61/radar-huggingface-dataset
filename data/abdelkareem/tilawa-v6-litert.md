# Abdelkareem/tilawa-v6-litert

## Resumen
Tilawa v6 LiteRT es un port nativo a LiteRT (`.tflite`) con XNNPACK de Tilawa v6, un sistema de reconocimiento automático de voz disenado especificamente para recitacion del Coran (tilawa) en arabe. El modelo original, desarrollado por yazinsai sobre la arquitectura Zipformer2 de k2-fsa/icefall, se ha convertido desde los checkpoints FP32 de PyTorch a grafos TensorFlow 2 cuantizados en INT8 por canal, sin pasar por ONNX. La ficha corresponde al repositorio `Abdelkareem/tilawa-v6-litert`, publicado el 26 de diciembre de 2026, que empaqueta el modelo acustico en streaming (`stream_int8.tflite`, 25,25 MB) y un verificador de palabras/palabras Conformer (`verifier_multi_int8.tflite`, 13,75 MB), con un bundle total de 39,0 MB.

El objetivo es la inferencia en dispositivo (Android, iOS, Flutter y Web con `@litertjs/core`) con arranques e inferencia mas rapidos que ONNX Runtime y sin perdida apreciable de precision. En un OnePlus Pad 3 (Snapdragon 8 Elite) el modelo acustico en streaming de 320 ms alcanza 3,27 ms de mediana por fragmento (97,8x tiempo real) con un solo hilo, y en Chrome WASM SIMD la inicializacion de LiteRT.js es entre 10 y 14 veces mas rapida que `onnxruntime-web`.

La relevancia inmediata radica en que el ecosistema de aplicaciones de recitacion coranica en movil necesita modelos compactos, en streaming y en cuantizacion, con una latencia baja suficiente para retroalimentacion en tiempo real al recitar. Este repositorio ofrece una alternativa sin dependencia de ONNX, con cuantizacion INT8 por canal (`QC8W` + XNNPACK `QP8`) y verificacion de paridad numerica frente a los checkpoints FP32.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 en streaming (modelo acustico, `c16_l128_r0`, 320 ms por fragmento) + Conformer verifier (dos firmas: `verify_100` ≤1,0 s y `verify_200` ≤2,0 s) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming; ventana de 320 ms por fragmento en el modelo acustico, hasta 2,0 s en el verificador) |
| Tipos de cuantizacion | INT8 por canal simetrica `QC8W` + XNNPACK `QP8`; checkpoints FP32 de origen en PyTorch |
| Idiomas soportados | arabe |
| Licencia | MIT |
| Formato de pesos | LiteRT (`.tflite`) + XNNPACK; manifiestos JSON de tensores y vocabulario |

## Arquitectura y entrenamiento
El sistema consta de dos componentes: un modelo acustico **Zipformer2** en streaming (variante `c16_l128_r0`, con fragmentos de 320 ms, 4 cabezas y 80 estados) y un **Conformer verifier** con dos firmas que comparten pesos (`verify_100` para palabras individuales de hasta 1,0 s y `verify_200` para frases de hasta 2,0 s). El modelo acustico opera sobre un vocabulario de 45 fonemas, definido en `stream_manifest.json`. El verificador se utiliza para validar hipotesis de palabra y reducir falsos positivos.

El port realiza varias transformaciones sin perdida sobre el grafo original: (1) reemplazo de la activacion Swoosh de Zipformer (`log(1 + exp(z))`) por una aproximacion con `sigmoid(-|z|)` y un polinomio de Chebyshev de grado 5 (error maximo 3e-5), plegando los desplazamientos y la pendiente 0,92 en los biases y pesos de convoluciones y lineales adyacentes; (2) recorte de taps muertos en `chunkwise_conv` (`ds=2: 31→15`, `ds=4: 15→7`, `ds=8: 15→3`) para que XNNPACK use kernels depthwise rapidos; (3) fusion de proyecciones compartidas (`self_attn_weights.in_proj + feed_forward1.in_proj`) y estados en NHWC nativo, con BatchNorm plegado en Conv; y (4) exportacion del verificador en doble bucket. Todo ello elimina las 331 particiones XNNPACK que generaba una conversion ingenua via `onnx2tf` y reduce el grafo del modelo acustico a una sola particion.

Sobre el entrenamiento original no se aportan detalles en la informacion disponible (numero de tokens, composicion del dataset, si hubo RLHF/DPO). La model card indica que el modelo proviene de los checkpoints FP32 de `yazinsai/tilawa` sobre el backbone Zipformer2 de `k2-fsa/icefall`. El repo incluye scripts reproducibles de conversion PyTorch → TensorFlow 2 → LiteRT.

## Capacidades
- Reconocimiento automatico de voz en arabe especializado en recitacion del Coran (texto leido y fonemas).
- Inferencia en streaming por fragmentos de 320 ms, apta para retroalimentacion en tiempo real.
- Verificacion de palabras y frases mediante el Conformer verifier (`verify_100` y `verify_200`).
- Salida de transcripcion a nivel de fonema (vocabulario de 45 fonemas) y probabilidad de actividad de voz (VAD) por fotograma.
- Ejecucion en dispositivo (on-device) con XNNPACK: Android (`android_aarch64_benchmark_model`), iOS, Flutter y Web (`@litertjs/core`).
- Soporte de subprocesos (1T, 2T, 4T) y ejecucion WASM SIMD en navegador; con 4T en Web requiere `SharedArrayBuffer` (COOP/COEP).
- No dispone de tool calling, agentes, vision ni audio generativo.

## Casos de uso
- **Aplicacion movil de seguimiento de recitacion**: integrar `stream_int8.tflite` y `verifier_multi_int8.tflite` en una app Android, iOS o Flutter para alinear la recitacion del usuario con el texto esperado y marcar errores en tiempo real; el bundle de 39,0 MB y las latencias de ~3 ms por fragmento permiten el procesamiento local sin red.
- **Verificacion de palabras y frases en tiempo real**: usar el verificador (firmas `verify_100` y `verify_200`) para confirmar si una palabra o frase pronunciada coincide con la esperada; sus 3,54–12,70 ms por ventana segun tamano e hilos encajan en un bucle de retroalimentacion de baja latencia.
- **Aplicacion web de aprendizaje del Coran sin servidor**: con `@litertjs/core` en Chrome (WASM SIMD), el modelo acustico se inicializa en ~124–157 ms y procesa fragmentos en 9,21–14,61 ms, habilitando aplicaciones educativas en navegador sin infraestructura backend.
- **Deteccion de actividad de voz (VAD) en recitacion**: el modelo reporta VAD por fotograma con 99,97% de coincidencia frente a PyTorch FP32, util para activar o pausar la captura solo cuando el usuario recita.
- **Evaluacion de calidad de recitacion en dispositivos economicos**: con 1 hilo basta para alcanzar 97,8x tiempo real en un movil de gama alta, por lo que el modelo puede ejecutarse en dispositivos de gama media sin GPU dedicada.
- **Pipeline de transcripcion offline para investigadores**: exportar transcripciones foneticas por fragmentos con los scripts de conversion incluidos, para construir datasets o sistemas de evaluacion de recitadores en entornos de investigacion.
- **Modulo embebido en aplicaciones de audio con requisitos de arranque bajo**: con 53,2 ms de inicializacion en frio (1T) para el modelo acustico y 24–25 ms para el verificador, es adecuado para apps que abren el microfono de forma intermitente.

## Benchmarks y rendimiento

### Movil: OnePlus Pad 3 (Snapdragon 8 Elite, Android, XNNPACK)

| Modelo | Hilos | Init en frio | Latencia mediana | Velocidad |
|---|---:|---:|---:|---:|
| `stream_int8.tflite` (320 ms) | 1T (Prime) | 53,2 ms | 3,27 ms | 97,8x RT |
| `stream_int8.tflite` (320 ms) | 2T (Prime) | 53,1 ms | 3,38 ms | 94,6x RT |
| `verifier_multi_int8.tflite` (`verify_100`, 1,0 s) | 1T / 2T | 25,2 ms | 6,23 / 3,54 ms | 160x / 282x RT |
| `verifier_multi_int8.tflite` (`verify_200`, 2,0 s) | 1T / 2T | 24,0 ms | 12,70 / 7,12 ms | 157x / 281x RT |
| Conversion ingenua `onnx2tf` (streaming, 331 particiones) | 1T / 4T | — | 6,88 / 17,38 ms | — |

### Web: Google Chrome (WASM SIMD, contexto nuevo por numero de hilos)

| Modelo | Hilos | `onnxruntime-web` (init / med) | LiteRT.js XNNPACK (init / med) | Ganancia (init / inf) |
|---|---:|---:|---:|---:|
| Stream (320 ms) | 1T | 1.724,6 ms / 26,42 ms | 123,8 ms / 14,61 ms | 13,9x / 1,81x |
| Stream (320 ms) | 4T | 1.639,4 ms / 14,56 ms | 157,1 ms / 9,21 ms | 10,4x / 1,58x |
| Verifier (2,0 s) | 1T | 173,1 ms / 102,48 ms | 32,7 ms / 79,45 ms | 5,3x / 1,29x |
| Verifier (2,0 s) | 4T | 215,6 ms / 30,32 ms | 33,6 ms / 23,98 ms | 6,4x / 1,26x |

### Fidelidad numerica frente a PyTorch FP32

| Prueba | Resultado |
|---|---|
| Paridad FP32 antes de INT8 (stream, 4 cabezas y 80 estados; `processed = 0, 64, 256`) | Diferencia absoluta maxima ≤ 5,1e-4 |
| Paridad FP32 antes de INT8 (verify_100 y verify_200) | Diferencia absoluta maxima ≤ 4,6e-5 |
| `stream_int8.tflite`, 20 clips `qdat_bench` | 0,54% PER (4/747 ediciones), 99,44% argmax por fotograma, 99,97% coincidencia VAD; ONNX INT8 emitido: 1,07% (8/747) |
| `verifier_200_int8.tflite`, 20 clips `qdat_bench` | 1,29% PER (3/233 ediciones), 99,75% argmax por fotograma, cos = 0,999980; ONNX INT8 emitido: 0,86% (2/233) |
| `qdat_bench` completo (159 clips, recitacion libre con `@tilawa/core`) | 159/159 bloqueados, 1/159 falsas alarmas, 0/120 en mujeres, 0/11 en ninos ≤12; coincidencia exacta con ONNX INT8 emitido |

## Requisitos de hardware
- **Tamano de modelo**: 25,25 MB (`stream_int8.tflite`) + 13,75 MB (`verifier_multi_int8.tflite`), total 39,0 MB; el repo ocupa 0,1 GB. Al ser modelos INT8 y tan pequenos, la memoria en tiempo de ejecucion es del orden de decenas de MB, no requieren VRAM dedicada.
- **GPU recomendadas**: no aplica; el modelo esta pensado para CPU con XNNPACK. En movil se ha medido en Snapdragon 8 Elite (nucleos Prime); cualquier SoC ARM moderno con soporte XNNPACK es candidato.
- **Ejecucion en GPU de consumo**: si, y tambien en CPU de escritorio, telefonos y navegador. No se necesitan A100 ni H100.
- **Opciones de despliegue**: LiteRT (`android_aarch64_benchmark_model --use_xnnpack=true`, `benchmark_model`), LiteRT.js / `@litertjs/core@2.6.0`, Android, iOS, Flutter y Web (WASM SIMD con `SharedArrayBuffer` y COOP/COEP para 4 hilos). Tambien es posible usar ONNX Runtime con los modelos ONNX originales de Tilawa, pero las mediciones muestran que LiteRT es mas rapido en arranque e inferencia.
- **Latencia y throughput**: segun las tablas anteriores; 97,8x tiempo real en movil con 1 hilo (stream) y 157x–282x en el verificador; en Web, 1,58x–1,81x de mejora sobre `onnxruntime-web` en inferencia y 10x–14x en inicializacion.

## Comparativa con modelos similares
| Modelo | Tamano | Contexto / ventana | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tilawa v6 LiteRT (este repo) | 39,0 MB (INT8, bundle) | Fragmentos de 320 ms; verifier hasta 2,0 s | Stream 3,27 ms/frag (98x RT) en Snapdragon 8 Elite; init Web 124–157 ms | MIT | Hugging Face (`Abdelkareem/tilawa-v6-litert`) y scripts de conversion |
| Tilawa v6 ONNX INT8 (yazinsai/tilawa) | 39,4 MB | Igual que el anterior | Stream Web 1T: init 1.724,6 ms / 26,42 ms; PER 1,07% en stream | MIT (modelo y repo original) | GitHub `yazinsai/tilawa` |
| Whisper pequeño / mediano (ASR generico arabe) | Decenas a cientos de MB | Ventana fija de 30 s, no en streaming | No medido contra este endpoint; no disponible | MIT / Apache-2.0 segun variante | Hugging Face, numerosas variantes |

No se dispone de comparativas publicadas frente a otros ASR coranicos en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta especializado en arabe y en recitacion coranica; su uso fuera de este dominio (habla general en arabe u otros idiomas) no esta evaluado y probablemente sea pobre.
- No se dispone de datos de entrenamiento, sesgos ni evaluacion de equidad; las mediciones disponibles cubren 20 clips para paridad y 159 clips para deteccion, una muestra pequena.
- El rendimiento reportado proviene de un dispositivo concreto (Snapdragon 8 Elite) y de Chrome con WASM SIMD; en otros SoCs y navegadores la latencia puede diferir.
- El modo 4T en Web requiere COOP/COEP y `SharedArrayBuffer`; sin esas cabeceras se limitaria a 1T.
- Las cifras de PER son frente a PyTorch FP32, no frente a transcripcion humana, por lo que no miden error absoluto de reconocimiento.
- Licencia MIT del port y del modelo original; el backbone Zipformer2 es Apache-2.0, lo que debe respetarse en redistribucion.
- Los modelos son INT8; la cuantizacion puede introducir diferencias numericas frente a FP32, aunque medida en 0,54%–1,29% PER en los clips evaluados.
- Al tratarse de un repo con 0 descargas y 0 likes en el momento de la ficha, puede tener poco mantenimiento comunitario; conviene fijar versiones y validar el grafo en el propio dispositivo de destino.

## Enlaces
- [Repositorio en Hugging Face: Abdelkareem/tilawa-v6-litert](https://huggingface.co/Abdelkareem/tilawa-v6-litert)
- [Modelo original y codigo de Tilawa (yazinsai/tilawa)](https://github.com/yazinsai/tilawa)
- [Backbone Zipformer2 de k2-fsa/icefall](https://github.com/k2-fsa/icefall) (referencia citada en la model card; no se incluye URL directa en la informacion disponible)
- Scripts de conversion: carpeta `scripts/` dentro del repositorio de Hugging Face
- Manifiestos de vocabulario y tensores: `stream_manifest.json` y `verifier_manifest.json` en el repositorio
