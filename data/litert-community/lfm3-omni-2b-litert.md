# litert-community/LFM3-Omni-2B-LiteRT

## Resumen
LFM3-Omni-2B-LiteRT es la conversión al formato de Google LiteRT (`.litertlm`, grafos `.tflite`) del modelo multimodal LFM3-Omni-2B de LiquidAI, publicada por la comunidad litert-community. El modelo original es "any-to-any": recibe texto, imagen, audio y vídeo, y responde en texto o en voz; esta variante LiteRT cubre la entrada de texto, imagen y audio con salida de texto mediante el runtime LiteRT-LM, y ofrece además grafos LiteRT y un runner en Python para la salida de voz (codec de audio y decodificador de profundidad).

Con 2,17 mil millones de parámetros en BF16 y pesos cuantizados a int8, está pensado para despliegue en el dispositivo (móviles Android, NPU de Qualcomm SM8850 y Google Tensor G6, GPU de móvil y Mac) sin depender de la nube. En una Galaxy S26 con LiteRT-LM 0.18.1, una versión previa del paquete int8 decodificó a 27,0 tokens/s y dio las mismas respuestas que en un Mac en 14 de 14 indicaciones de prueba.

Es relevante ahora porque demuestra que un modelo omni de 2B puede ejecutarse en hardware de consumo con cuantización int8 y soporte de NPU, a través de dos bundles principales de 3,23 GB y 3,24 GB, y con paquetes precompilados AOT para NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en el repositorio (modelo multimodal any-to-any con decodificador, codificadores de visión y audio y codec de voz); familia LiquidAI LFM3 |
| Parametros totales | 2,17 B (BF16 en el modelo base) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (paquetes `.litertlm`); float32 y float16 en grafos de visión y vodec de voz según dispositivo; quantización dinámica int8 en paquetes CPU portables |
| Idiomas soportados | inglés (en) |
| Licencia | LFM 1.0 (lfm1.0, categoría "other") |
| Formato de pesos | LiteRT-LM (`.litertlm`), LiteRT (`.tflite`), `tokenizer.json`, `litertlm_manifest.json`; el base en Hugging Face está en BF16 y GGUF |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo más allá de que es un modelo multimodal any-to-any de LiquidAI (familia LFM3) con 2,17 B de parámetros en BF16, con un decodificador de lenguaje, codificadores de visión y audio, y un codec de voz con decodificador de profundidad que genera 12 códigos por trama de 80 ms. Tampoco se especifican el número de tokens de entrenamiento, la composición del conjunto de datos ni si se empleó RLHF o DPO.

Sí se documenta la conversión y el empaquetado: los pesos provienen de `LiquidAI/LFM3-Omni-2B` en la revisión `ce2458cb` y se convierten a LiteRT con cuantización int8. La salida de voz usa un decodificador de profundidad que, en la variante `depth_frame2`, integra tres pasadas y el muestreo de los 12 códigos dentro del grafo, con temperatura 0,4 y penalización de repetición 1,2 como constantes, y un decodificador de códec de audio que produce 12 tramas (0,96 s) o una trama por llamada. La entrada de vídeo se procesa en el ejemplo Android con un fotograma por segundo acompañado de su audio (los primeros 13 s).

## Capacidades
- Generación de texto con entrada multimodal: texto, imagen y audio (el modelo base también admite vídeo).
- Salida de voz (texto a voz y respuestas habladas) mediante grafos LiteRT y el runner en Python o el ejemplo Android.
- Entrada de vídeo de hasta ~13 s (un fotograma por segundo con audio) en el ejemplo Android `photo_voice_chat`.
- Despliegue en el dispositivo con aceleración por GPU, CPU y NPU precompilado (Qualcomm SM8850, Google Tensor G6).
- Capacidad multilingüe limitada al inglés.
- No se documentan tool calling, function calling, modo de razonamiento explícito ni soporte de agentes en la información disponible.

## Casos de uso
- Asistentes de voz en móvil: el paquete int8 y el runner de voz permiten conversaciones habladas con respuesta de audio generada localmente, adecuado para privacidad y despliegue sin conexión en Galaxy S26 o Pixel 11 Pro.
- Descripción de imágenes bajo demanda: con el codificador de visión integrado en el `.litertlm`, el modelo responde a preguntas sobre una fotografía en el dispositivo, útil en apps de accesibilidad o catalogación.
- Comprensión de audio y transcripción con contexto: al aceptar audio como entrada y texto como salida, sirve para asistentes que resumen notas de voz o conversaciones grabadas.
- Análisis breve de vídeo: en el patrón de un fotograma por segundo con audio, es aplicable a resúmenes de clips cortos (hasta 13 s) en apps de cámara o mensajería.
- Inferencia en NPU para dispositivos de gama alta: los paquetes AOT para SM8850 y Tensor G6 permiten integrar el modelo en apps Android con aceleración específica y menor consumo.
- Prototipado multiplataforma: el runtime LiteRT-LM en Mac y Android, junto con el ejemplo CLI `examples/run_omni.py`, facilita validar respuestas y flujos multimodales antes de empaquetar.
- Verificación de respuestas: los `fixtures/` y sus respuestas grabadas permiten comprobar que la inferencia local reproduce las salidas de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son operativos: 27,0 tokens/s de decodificación en una Galaxy S26 con GPU y LiteRT-LM 0.18.1 (versión previa del archivo int8), y 11,0 s (media de cuatro mediciones) para dejar listo un vídeo de 12 s en la S26 en el ejemplo Android.

## Requisitos de hardware
- GPU de Mac o móvil para respuestas en texto: `LFM3-Omni-2B_int8_gpu.litertlm` (3,24 GB, LiteRT-LM 0.21.0 o posterior).
- CPU o respuestas en voz: `LFM3-Omni-2B_int8.litertlm` (3,23 GB).
- La salida de voz añade grafos adicionales: decodificador de profundidad (435 MB), embedding de trama (198 MB) y decodificador del códec (152 MB por variante).
- Dispositivos medidos: Galaxy S26 (GPU y CPU), Pixel 8a (GPU), Pixel 11 Pro (vídeo y voz). Almacenamiento total del repositorio: 43,5 GB por los múltiples paquetes.
- Opciones de despliegue: LiteRT-LM 0.18.1/0.21.0, runner Python, ejemplo Android `photo_voice_chat`, paquetes AOT de NPU; el proveedor también publica GGUF para uso alternativo.
- Recomendaciones de GPU de escritorio: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-LiteRT | 2,17 B | no disponible | `.litertlm`, `.tflite` | LFM 1.0 | Cuantizado int8, foco en dispositivo y NPU |
| LiquidAI/LFM3-Omni-2B | 2,17 B | no disponible | BF16 (Hugging Face) | LFM 1.0 | Modelo base any-to-any, también vídeo |
| LiquidAI/LFM3-Omni-2B-GGUF | 2,17 B | no disponible | GGUF | LFM 1.0 | Publicado por LiquidAI para runtimes GGUF |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Soporte idiomático restringido al inglés: las respuestas en otros idiomas no están garantizadas.
- Licencia LFM 1.0 con condiciones "other": es necesario revisar el archivo LICENSE antes de uso comercial.
- El paquete `LFM3-Omni-2B_int8.litertlm` fue reemplazado el 9 de diciembre de 2026; descargas parciales anteriores deben rehacerse y verificarse por SHA-256.
- El paquete int8 original no admite NPU; para NPU se requieren los paquetes AOT específicos.
- La entrada de vídeo se limita a los primeros 13 s (un fotograma por segundo) en el ejemplo Android; el modelo base sí admite vídeo, pero esta variante LiteRT documentada cubre texto, imagen y audio.
- La latencia de voz y vídeo depende del dispositivo; en la S26, un vídeo de 12 s requirió 11,0 s de preparación.
- No se documentan modos de razonamiento, tool calling ni capacidades de agentes.
- Riesgo de alucinación y sesgos: no disponible información específica en la model card.

## Enlaces
- Repositorio LiteRT: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Versión GGUF del base: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Licencia: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT/blob/main/LICENSE
- Archivo GPU: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT/blob/main/LFM3-Omni-2B_int8_gpu.litertlm
- Archivo CPU/voz: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT/blob/main/LFM3-Omni-2B_int8.litertlm
- Ejemplo Android: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/photo_voice_chat
