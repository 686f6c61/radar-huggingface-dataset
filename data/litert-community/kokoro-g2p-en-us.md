# litert-community/Kokoro-G2P-en-US

## Resumen

Kokoro-G2P-en-US es una conversión al formato LiteRT (`.tflite`) del modelo DeepPhonemizer `en_us_cmudict_forward`, un pequeño Transformer forward no autorregresivo que realiza conversión grafema-a-fonema (G2P) para inglés estadounidense. Lo publica la organización `litert-community` como pieza del front-end neural del sistema de síntesis de voz on-device Kokoro-82M, con el objetivo de dotar al pipeline de TTS de un fonemizador de respaldo cuando el diccionario fonemizador no encuentra una palabra (nombres propios, marcas, números).

El artefacto se distribuye en un único fichero de aproximadamente 51 MB en FP32, con entrada de longitud fija `[1, 96]` y ejecución en CPU mediante la API `CompiledModel` de LiteRT. Se etiqueta explícitamente como vista previa ("preview") y está verificado en un Pixel 8a con 12 de 12 coincidencias frente al G2P de referencia y cero palabras descartadas. Su relevancia actual radica en que habilita texto libre arbitrario en TTS completamente en dispositivo, sin dependencias de red, con latencias de pocos milisegundos.

El modelo no genera audio por sí mismo: produce logits de fonemas por posición (convertibles a ARPABET o IPA) que alimentan al modelo acústico y al vocoder. Licencia MIT con atribución a DeepPhonemizer. Tamaño del repositorio: 0,1 GB. Descargas registradas: 74; likes: 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer forward no autorregresivo (DeepPhonemizer `en_us_cmudict_forward`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada fija de 96 caracteres (IDs de caracter) |
| Tipos de cuantizacion | Solo FP32 (la cuantización está en la hoja de ruta) |
| Idiomas soportados | Inglés estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | LiteRT `.tflite` (`dp_g2p_litert.tflite`) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepPhonemizer `en_us_cmudict_forward`, un Transformer forward pequeño y no autorregresivo que aprende exclusivamente la correspondencia entre grafemas y fonemas del inglés. La entrada son IDs de carácter; la salida, logits de fonemas por posición que se convierten a ARPABET o IPA. La conversión a LiteRT se realizó con el conversor oficial `litert_torch` en modo de forma estática `[1, 96]` con máscara de padding dentro del grafo, ya que la exportación de longitud dinámica choca con la limitación del conversor para longitudes simbólicas variable ("Shapes must be 1D sequences of concrete values…"). El grafo resultante es numéricamente correcto y convierte sin problemas.

El modelo se entrenó originalmente sobre el CMU Pronouncing Dictionary (CMUdict), un léxico público de aproximadamente 126.000 palabras comunes en inglés emparejadas con pronunciaciones en ARPABET. Esta conversión de formato no añade datos de entrenamiento nuevos. No se dispone de información sobre fases de RLHF o DPO (no aplica en un modelo de este tipo). La restricción a CPU se debe a que el layout 5-D de QKV fusionado en la atención y las operaciones `EQUAL`/`SELECT_V2` de la máscara impiden el delegate de GPU; descomponer la atención a ≤ 4-D lo habilitaría.

## Capacidades

- Conversión grafema-a-fonema (G2P) para inglés estadounidense, con salida en ARPABET o IPA a partir de logits por posición.
- Procesamiento de texto libre arbitrario: nombres propios, marcas comerciales y números que el diccionario fonemizador no cubre, sin descartar palabras.
- Integración como front-end de pipelines de TTS on-device (Kokoro-82M), alimentando al modelo acústico y al vocoder.
- Ejecución en CPU mediante LiteRT `CompiledModel`; soporte verificado en CPU (XNNPACK) y NPU Hexagon v81; el delegate OpenCL de GPU rechaza el grafo.
- Inferencia de un solo paso por ventana de 96 caracteres, con máscara de padding dentro del grafo.
- No incluye capacidades de generación de audio, visión, tool calling ni razonamiento multi-paso: es una pieza especializada del pipeline.

## Casos de uso

- Síntesis de voz on-device para asistentes de Android: el modelo convierte cualquier texto libre del usuario en fonemas en unos 4,4 ms en CPU, eliminando la necesidad de red y garantizando que nombres y marcas se pronuncien correctamente en un pipeline Kokoro-82M.
- Lectores de pantalla y accesibilidad en dispositivos móviles: al ejecutarse en CPU (o NPU Hexagon a 2,03 ms), sirve de fonemizador de respaldo en tiempo real para contenido dinámico como notificaciones, correos o mensajes con entidades no cubiertas por diccionario.
- Integración en edge/IoT con Raspberry Pi 5: con 22,0 ms de mediana y 138 MB de memoria pico en CPU, es viable en un Raspberry Pi 5 (8 GB) para aplicaciones de TTS embebido en kioscos, domótica por voz o sistemas industriales.
- Navegación por voz en vehículo o dispositivos sin conectividad: la licencia MIT y el formato `.tflite` permiten licenciarlo, modificarlo y desplegarlo en flotas de dispositivos donde no se puede depender de servicios en la nube.
- Pipeline de TTS híbrido diccionario + red neuronal: se usa el diccionario CMUdict para las palabras conocidas y este G2P para las desconocidas, obteniendo cero palabras descartadas con un coste computacional despreciable frente al modelo acústico y al vocoder.
- Experimentación e investigación en G2P: al ser un estándar (DeepPhonemizer sobre CMUdict) empaquetado en LiteRT, sirve como referencia reproducible para medir latencia, memoria y precisión en distintos aceleradores Android (CPU, GPU, NPU).
- Prototipado de aplicaciones con `ai-edge-litert`: la API `CompiledModel` y el fichero único permiten integrar el fonemizador en demos y ejemplos (como la PR `text_to_speech` en `litert-samples #159`) en cuestión de minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican mediciones de rendimiento del artefacto LiteRT en distintos aceleradores:

| Plataforma | Acelerador | Inferencia (mediana) | Primera llamada | Notas |
|---|---|---|---|---|
| Apple M4 Max, XNNPACK 8 hilos | CPU | 4,4 ms | 9,6 ms | Mediana de 15 ejecuciones en caliente, variación <5% |
| Raspberry Pi 5 Model B Rev 1.1 (8 GB) | CPU / XNNPACK 4 hilos | 22,0 ms (rango 21,8–23,2 ms, 150 ejecuciones) | no disponible | Memoria pico 138 MB, sin throttling térmico |
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5) | NPU Hexagon v81 | 2,03 ms (mín. 1,98 ms) | Carga 124 ms | AOT para SM8850 con QAIRT 2.47.0; headroom 0,68 |
| Pixel 8a (Tensor G3, Android 16) | GPU OpenCL | No ejecuta | — | El delegate OpenCL rechaza el grafo |
| Samsung Galaxy S26 | GPU | No disponible | — | `LiteRtException: Failed to compile model` |

Precisión: verificado en Pixel 8a con 12 de 12 coincidencias frente al G2P de referencia y cero palabras descartadas.

## Requisitos de hardware

- VRAM/RAM estimada: en CPU, memoria pico medida de 138 MB en Raspberry Pi 5; el fichero pesa unos 51 MB en FP32.
- GPU: no soportado por el delegate OpenCL (rechazado en Pixel 8a y Galaxy S26). No hay un delegate GPU operativo para este grafo en la actualidad.
- Aceleradores compatibles: CPU (XNNPACK) en todas las plataformas; NPU Hexagon v81 en Snapdragon 8 Elite Gen 5 (requiere artefactos AOT con QAIRT 2.47.0 o compilación on-device con las diez librerías indicadas en la receta NPU).
- Dispositivos consumer verificados: Pixel 8a (CPU), Samsung Galaxy S26 (NPU Hexagon), Raspberry Pi 5 8 GB (CPU), Apple M4 Max (CPU).
- Despliegue: LiteRT `CompiledModel` API con `ai-edge-litert` 2.1.6 o 2.2.0 y el tool `benchmark_model` (litert-cli-nightly 0.2.0.dev20260805). No aplica vLLM, llama.cpp, Ollama ni TGI al ser un modelo `.tflite`.
- Latencia y throughput: 4,4 ms por llamada (ventana de 96 caracteres) en Apple M4 Max; 22,0 ms en Raspberry Pi 5; 2,03 ms en NPU Hexagon v81. El coste es despreciable frente a los modelos acústico y vocoder del pipeline.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Longitud de entrada | Licencia | Ejecución | Notas |
|---|---|---|---|---|---|---|
| Kokoro-G2P-en-US (este) | G2P en-US vía DeepPhonemizer | LiteRT `.tflite` (FP32) | Fija 96 caracteres | MIT | CPU / NPU Hexagon | Vista previa; sin soporte GPU; ~51 MB |
| DeepPhonemizer `en_us_cmudict_forward` (original) | G2P en-US | PyTorch | Dinámica | MIT | GPU/CPU (PyTorch) | Referencia para comparación; este proyecto es su conversión |
| Kokoro-82M (TTS) | Texto a voz | LiteRT `.tflite` | Depende del pipeline | MIT | CPU / NPU | Consume la salida de este G2P como front-end |
| Diccionario CMUdict puro | Pronunciación por consulta | Diccionario | Palabra a palabra | Dominio público / CMU | Cualquiera | Sin capacidad de generalize a palabras desconocidas |

No hay un conjunto amplio de modelos G2P comparables publicados en LiteRT en la información disponible.

## Limitaciones y advertencias

- Etiqueta "preview": es una vista previa y no un artefacto de producción consolidado; variable-length, cuantización y GPU están en la hoja de ruta.
- Longitud de entrada fija `[1, 96]`: textos más largos deben trocearse o gestionarse con padding, lo que puede afectar a la segmentación de palabras si no se hace con cuidado.
- Solo inglés estadounidense: no soporta otros idiomas ni otros dialectos sin un modelo G2P diferente.
- Rendimiento GPU nulo: el grafo no carga en OpenCL; hay que ejecutar en CPU o migrar a NPU Hexagon con configuración específica (SM8850, QAIRT 2.47.0 o compilación on-device con librerías extra).
- Riesgo de alucinación fonética en nombres propios, marcas o siglas no cubiertos por CMUdict: el modelo aprende correspondencias del diccionario y puede producir pronunciaciones incorrectas en casos poco frecuentes.
- Sesgos heredados de CMUdict: el léxico está sesgado hacia palabras comunes del inglés estadounidense, lo que puede infrarepresentar variedades dialectales o palabras técnicas recientes.
- Licencia MIT: permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright y atribución a DeepPhonemizer y al checkpoint `en_us_cmudict_forward`.
- Para producción conviene medir latencia, memoria y precisión en el dispositivo objetivo: los resultados publicados provienen de un número limitado de dispositivos (Pixel 8a, Galaxy S26, Raspberry Pi 5, M4 Max).
- No se han documentado evaluaciones formales de WER fonético ni comparaciones con otros G2P más allá del 12/12 en Pixel 8a.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Kokoro-G2P-en-US
- LiteRT (Google AI Edge): https://ai.google.dev/edge/litert
- Kokoro-82M (LiteRT): https://huggingface.co/litert-community/Kokoro-82M
- PR `text_to_speech` en litert-samples: https://github.com/google-ai-edge/litert-samples/pull/159
- Receta NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Receta GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Herramienta de medición LiteRT: https://ai.google.dev/edge/litert/models/measurement
