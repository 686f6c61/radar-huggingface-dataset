# litert-community/Silent-Face-Anti-Spoofing-LiteRT

## Resumen

Silent-Face-Anti-Spoofing-LiteRT es la conversión a LiteRT/TFLite del modelo MiniFASNetV2 de Minivision, un clasificador CNN de detección de ataques de presentación (liveness) para caras. Evalúa un recorte facial de 80x80 píxeles y determina si corresponde a una cara real o a un engaño (foto impresa o pantalla reproducida ante la cámara). El paquete lo mantiene la comunidad litert-community para su ejecución íntegra en aceleradores GPU y NPU dentro de dispositivos móviles Android, sin fallback a CPU.

Su relevancia práctica radica en su tamaño mínimo (1,85 MB en float32) y su latencia sub-milisegundo en hardware móvil: 0,64 ms en NPU Hexagon de un Snapdragon 8 Elite Gen 5 y 0,74 ms en GPU Adreno, con carga en 98 ms cuando la compilación de LiteRT está en caché. Se convierte así en un componente utilizable de antifraude biométrico en escenarios de e-KYC, inicio de sesión facial y verificación de identidad en dispositivos, sin salida a la nube.

El repo acumula 268.778 descargas, está publicado bajo licencia Apache 2.0 y ofrece un grafo completo compatible con delegados GPU (168 de 168 nodos). Se distribuye como fichero TFLite/float32 directamente ejecutable en NPU Qualcomm sin cuantización int8 adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN MiniFASNetV2 (convoluciones depthwise-separable, PReLU) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificador de imagen, no secuencial) |
| Tipos de cuantización | float32 (sin cuantización int8 para acceder a NPU) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), float32, tamaño 1,85 MB |

## Arquitectura y entrenamiento

MiniFASNetV2 es una red convolucional pura orientada a clasificación de parches faciales. La entrada es un tensor `[1, 3, 80, 80]` en formato NCHW, canales BGR y valores crudos 0-255 sin normalizar. La salida es un vector `[1, 3]` con softmax: la clase 1 corresponde a cara real, mientras que las clases 0 y 2 corresponden a ataques (impresión o replay). En LiteRT, las activaciones PReLU se convierten en operaciones ReLU compatibles con GPU, lo que permite delegar los 168 nodos del grafo en un único particionado sin parches.

Los pesos originales proceden del repositorio `minivision-ai/Silent-Face-Anti-Spoofing`, concretamente el checkpoint `2.7_80x80_MiniFASNetV2`. El repositorio original combina dos MiniFASNet (escalas de recorte 2,7 y 4,0) con un detector facial y un ensemble; este paquete distribuye únicamente el modelo primario de 2,7. No se han publicado detalles sobre dataset de entrenamiento, número de tokens, técnicas de aumento ni refinamiento con RLHF en la información disponible. La conversión a LiteRT se realizó con exactitud numérica equivalente a PyTorch (correlación 1,0).

## Capacidades

- Clasificación binaria de liveness facial (cara real frente a ataque de presentación) en tres clases con softmax.
- Detección de ataques de presentación: fotos impresas y pantallas reproducidas ante la cámara.
- Inferencia on-device mediante LiteRT `CompiledModel` en GPU, CPU/XNNPACK o NPU Qualcomm Hexagon.
- Ejecución íntegra en grafo GPU (168/168 nodos) sin fallback a CPU.
- Distribución como TFLite float32 listo para NPU Hexagon v73/v75/v79/v81 según el SoC (SM8550, SM8650, SM8750, SM8850).
- Ejecución en navegador mediante LiteRT.js con WebGPU (probado en Chromium 151 sobre M4 Max).
- Entrada extremadamente ligera (80×80, 1,85 MB) que permite su uso en móviles de gama media.
- No dispone de generación de texto, tool calling, soporte de agentes, capacidades multilingües textuales ni visión general (solo clasificación del parche facial).

## Casos de uso

- Inicio de sesión facial en aplicaciones Android: el modelo recibe un recorte facial 80×80 y rechaza intentos de suplantación mediante foto o pantalla de terceros; su latencia sub-milisegundo permite autenticación interactiva sin percepción de espera.
- e-KYC y verificación de identidad remota: integrado en el flujo de captura de selfies, filtra ataques de presentación antes de enviar la imagen al backend, reduciendo intentos fraudulentos y costes de verificación.
- Desbloqueo de aplicaciones bancarias: se puede combinar con un detector facial externo para extraer el recorte y pasar el parche al MiniFASNetV2, manteniendo todo el pipeline en el dispositivo.
- Control de acceso embebido en quioscos o terminales: el modelo cabe en Raspberry Pi 5 (2,13 ms p50 en CPU/XNNPACK con 4 hilos) y puede habilitar un flujo de verificación liveness en hardware de bajo coste.
- Autenticación de baja latencia en navegador: mediante LiteRT.js + WebGPU se puede ejecutar liveness en el cliente (1,39 ms p50 en M4 Max), útil para portales web que quieran evitar enviar vídeo continuo al servidor.
- Antifraude en plataformas de onboarding: el modelo actúa como primera barrera antes de la verificación biométrica dura, filtrando ataques baratos y reduciendo falsos positivos en revisión manual.
- Módulo de seguridad en aplicaciones de identidad digital soberana: su licencia Apache 2.0 y tamaño mínimo lo hacen apto para su empaquetado en SDK móviles distribuibles a terceros.
- Evaluación y benchmarking de pipelines LiteRT/NPU: sirve como referencia ligera para medir throughput y latencia de aceleradores móviles (Hexagon, Adreno, XNNPACK) en entornos de ingeniería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, etc.) en la información disponible; se trata de un clasificador de imagen, no de un modelo de lenguaje. Las mediciones oficiales se centran en latencia y velocidad de carga:

| Escenario | Hardware / Runtime | Resultado |
|---|---|---|
| Inferencia p50 | Raspberry Pi 5, CPU/XNNPACK, 4 hilos, LiteRT 2.2.0.dev20260804 | 2,13 ms |
| Inferencia p50 | Chromium 151, M4 Max, LiteRT.js 2.5.3, WebGPU | 1,39 ms |
| Inferencia NPU (primera ejecución) | Samsung Galaxy S26, Hexagon v81, LiteRT CompiledModel 2.2.0 | 0,61 ms (mediana y mínimo); carga 514 ms |
| Inferencia NPU (caché) | Samsung Galaxy S26, Hexagon v81 | 0,64 ms mediana; carga 98 ms |
| Inferencia GPU Adreno | Samsung Galaxy S26 | 0,74 ms mediana; carga 581 ms |
| Cobertura del grafo en GPU | Pixel 8a, LiteRT CompiledModel GPU y TFLite GpuDelegateV2 | 168/168 nodos |
| Paridad numérica | LiteRT vs PyTorch | Correlación 1,0 |
| Aceleración NPU frente a GPU | Snapdragon 8 Elite Gen 5 | 1,2× en inferencia; 5,9× en carga en caché |

En la misma medición sobre Galaxy S26, la NPU reduce la carga en caché de 581 ms (GPU) a 98 ms, y la primera compilación on-device añade un pago único de 514 ms antes de almacenarse en caché.

## Requisitos de hardware

- VRAM estimada: inferior a 5 MB para pesos e inferencia en float32 (1,85 MB de fichero). Cabe en cualquier dispositivo con más de 16-32 MB de memoria gráfica o NPU reservada al proceso.
- GPU recomendadas: cualquier GPU móvil compatible con LiteRT (Adreno, Mali, PowerVR) mediante OpenCL o `LitertCompiledModel`; en escritorio, WebGPU con LiteRT.js; en Raspberry Pi 5 funciona sobre CPU XNNPACK con 2,13 ms por inferencia.
- Sobremesa con GPU consumer: cabe sin problema en RTX 4090, RTX 3080, RTX 4070 y similares; sin embargo, al tratarse de un modelo orientado a móvil no se recomienda su despliegue en GPU de escritorio salvo pruebas de integración.
- Aceleradores NPU: Qualcomm Hexagon v73 (SM8550), v75 (SM8650), v79 (SM8750) y v81 (SM8850) según la generación; requiere las librerías `libLiteRtDispatch_Qualcomm.so`, `libLiteRtCompilerPlugin_Qualcomm.so` y las de Qualcomm QAIRT (`libQnnHtp.so`, `libQnnSystem.so`, `libQnnHtpV81Stub.so`, `libQnnHtpV81Skel.so`, `libQnnHtpPrepare.so`, `libQnnIr.so`, `libQnnSaver.so`).
- Opciones de despliegue: LiteRT `CompiledModel` (Android, Kotlin), LiteRT / `ai_edge_litert` en Python con `Interpreter`, TFLite `benchmark_model` con `TfLiteGpuDelegateV2` para mediciones, LiteRT.js con WebGPU en navegador. No está pensado para vLLM, llama.cpp, Ollama ni TGI: no es un modelo de lenguaje.
- Latencia y throughput: 0,61-0,64 ms en NPU Hexagon v81, 0,74 ms en GPU Adreno, 1,39 ms en WebGPU sobre M4 Max y 2,13 ms en Raspberry Pi 5 CPU/XNNPACK. El throughput estimado por proceso es de 1.500-1.600 inferencias por segundo en NPU, aunque la entrada no es un flujo continuo sino una captura por evento.
- Cabe en cualquier GPU consumer de escritorio y en móviles Android desde gama media; no requiere memoria dedicada apreciable.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamaño | Ventana/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silent-Face-Anti-Spoofing-LiteRT (este modelo) | MiniFASNetV2 TFLite para liveness, GPU/NPU móvil | 1,85 MB | 80×80 RGB/BGR | Apache 2.0 | Hugging Face litert-community |
| Silent-Face-Anti-Spoofing (Minivision, original) | Ensemble de dos MiniFASNet (escalas 2,7 y 4,0) + detector | no disponible | 80×80 | Apache 2.0 | GitHub minivision-ai |
| Modelos de liveness comerciales (SDK cerrados, p. ej. proveedores biométricos) | Propietario | no disponible | variable | Comercial | Bajo acuerdo |
| Modelos OpenCV de detección de ataques faciales (p. ej. basados en textura) | Heurísticos/clásicos | muy pequeños | variable | variable | Repositorios abiertos |

El original de Minivision ofrece mayor precisión por ensemble pero no está optimizado para LiteRT/NPU y no incluye delegado GPU completo. Este paquete prioriza inferencia mínima con grafo 168/168 en GPU y NPU sin necesidad de cuantización int8.

## Limitaciones y advertencias

- Solo distribuye el modelo primario (`MiniFASNetV2`, escala 2,7) sin el segundo modelo del ensemble ni el detector facial; la precisión real dependerá del pipeline de detección y recorte elegido por el usuario (debe replicar `CropImage` de Minivision con factor 2,7 y reglas de recorte).
- No se han publicado métricas de precisión, recall, FPR ni comparativas con el modelo original; no es posible garantizar tasas de error en producción sin ese dato.
- Sensible a ataques de presentación más sofisticados (máscaras 3D, deepfakes, iluminación adversa, ataques de inyección virtual de cámara) no documentados en la información disponible.
- La conversión a float32 sin cuantización int8 añade tamaño frente a variantes cuantizadas; el repo no ofrece una versión int8, por lo que en SoCs sin NPU solo se dispone de GPU/CPU.
- En GPU Adreno, la carga en caché del shader (581 ms) puede penalizar aplicaciones que instancian el modelo repetidamente; en NPU Hexagon la carga en caché baja a 98 ms.
- Requiere incluir manualmente las librerías de Qualcomm en `jniLibs/arm64-v8a` para NPU; no se distribuyen en el repo.
- Licencia Apache 2.0: uso comercial permitido, con obligación de mantener avisos de copyright y licencia; verificar compatibilidad con la procedencia de los pesos originales de Minivision.
- No se especifican sesgos conocidos por género, etnia o tono de piel de la población de entrenamiento; en una aplicación biométrica es imprescindible auditar las tasas de error por demografía antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Silent-Face-Anti-Spoofing-LiteRT
- Repo original Minivision: https://github.com/minivision-ai/Silent-Face-Anti-Spoofing
- Ficha de resultados edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/silent-face-anti-spoofing/CARD.md
- Herramienta `benchmark_model` de TFLite: https://ai.google.dev/edge/litert/models/measurement
- Runtime LiteRT de Google (assets para NPU Qualcomm): https://github.com/google-ai-edge/LiteRT/releases
