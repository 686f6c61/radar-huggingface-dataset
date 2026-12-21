# AXERA-TECH/Hojo-TTS-Light-V2.AXERA

## Resumen

Hojo-TTS-Light-V2.AXERA es la versión compilada y cuantizada para aceleradores NPU de AXERA del modelo de síntesis de voz HojoAI/Hojo-TTS-Light. Se trata de un sistema de text-to-speech zero-shot con clonación de voz en tiempo real, que acepta texto en chino o inglés junto con una muestra de referencia de hasta 4,8 segundos y genera audio WAV mono a 24 kHz imitando la voz de la referencia. La conversión la firma AXERA-TECH, que publica los pesos en formato propietario `axmodel` junto con un runtime en C++ y un SDK en Python.

El modelo está pensado para despliegue en placa: chips AX650N y AX8850 (M4N-Dock, AI Pyramid, tarjeta aceleradora M.2). El paquete incluye nueve subgrafos `axmodel` y ofrece dos compilaciones, NPU1 (por defecto) y NPU3, con un tiempo real factor (RTF) de 0,41-0,49 y 0,32-0,36 respectivamente en C++ en modo streaming. La latencia al primer audio es de unos 75-84 ms en NPU1 y 47-55 ms en NPU3, lo que lo hace apto para asistentes de voz conversacionales en dispositivos embebidos.

Su relevancia actual radica en que demuestra que una clonación de voz zero-shot de calidad utilizable puede ejecutarse íntegramente en una NPU de bajo consumo, sin GPU, con un runtime C++ sin dependencias de Python y bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Hojo-TTS-Light; el pipeline usa un DiT de difusión con 4 pasos por defecto y admite 1 paso) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos compilados y cuantizados a `axmodel` mediante Pulsar2 8.0; no se detallan los formatos numéricos intermedios |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `axmodel` (formato propietario de AXERA); 9 subgrafos por variante; tamaño de repo 1,8 GB (728 + 733 MB por variante) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Hojo-TTS-Light más allá de que el pipeline de síntesis emplea un módulo DiT (Diffusion Transformer) con 4 pasos de difusión por defecto y opción de 1 paso (`--diffusion-steps 1`). El flujo completo se compila en nueve subgrafos `axmodel` que se ejecutan en la NPU del SoC AX650N/AX8850, con dos variantes de compilación: NPU1 (todos los subgrafos en una NPU) y NPU3 (reparto en tres NPU, con menor latencia).

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a `axmodel` se realizó exportando a ONNX, calibrando con voz real y compilando con Pulsar2 8.0; el repositorio de GitHub incluye los scripts de conversión y el proceso de compilación cruzada en C++.

## Capacidades

- Síntesis de voz zero-shot: genera audio a partir de texto y una muestra de referencia de hasta 4,8 segundos, sin necesidad de entrenamiento por hablante.
- Clonación de voz: reproduce el timbre de la referencia; acepta audio de entrada a cualquier frecuencia de muestreo (se remuestrea automáticamente a 24 kHz).
- Streaming: modo `--stream` con entrega incremental de audio cada 0,08 s y latencia al primer audio de 47-84 ms según la variante de NPU.
- Salida de audio: WAV mono a 24 kHz.
- Soporte bilingüe: chino e inglés, incluyendo casos de texto en un idioma con referencia de voz en el otro.
- Segmentación de texto largo: opción `--split` para dividir textos extensos en fragmentos.
- Normalización de la referencia: normalización de pico a 0,9 por defecto, desactivable con `--no-normalize-ref`.
- Ejecución en dos runtimes: C++ nativo (sin Python) y SDK Python opcional (`--python`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la muestra de referencia.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo se ejecuta en NPU AX650N/AX8850 con RTF inferior a 1, por lo que puede generar voz en tiempo real en placas como M4N-Dock o AI Pyramid sin GPU ni conexión a la nube.
- Clonación de voz personalizada para aplicaciones de accesibilidad: con una muestra de 4,8 s el usuario puede generar su propia voz para leer textos, manteniendo el procesamiento local.
- Sistemas de megafonía o avisos dinámicos en comercio y transporte: textos en chino o inglés convertidos a audio con una voz de marca fija a partir de una referencia pregrabada.
- Integración en pipelines de atención al cliente con voz: el streaming con entrega cada 0,08 s permite iniciar la reproducción antes de completar la síntesis, reduciendo la percepción de espera.
- Doblaje y localización de contenido corto: generación de pistas de voz en chino o inglés a partir de guiones, reutilizando la voz del hablante original como referencia.
- Prototipado de interfaces conversacionales en borde: el runtime C++ sin dependencias de Python simplifica el despliegue en imágenes de sistema mínimas de dispositivos Linux embebidos.
- Generación de audiolibros o contenidos narrados: la opción `--split` permite procesar textos largos por fragmentos con una voz consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la información disponible. Sí se publican métricas de rendimiento de inferencia:

| Modo | Implementación | Compilación | TTFT (primer latent) | TTFA (primer audio) | Tiempo total | RTF | Intervalo de entrega |
|---|---|---|---|---|---|---|---|
| Streaming | C++ | NPU1 (por defecto) | 0,065-0,074 s | 0,075-0,084 s | 1,39-4,79 s | 0,409-0,494 | 0,08 s |
| Streaming | C++ | NPU3 | 0,040-0,049 s | 0,047-0,055 s | 1,11-3,50 s | 0,324-0,360 | 0,08 s |

## Requisitos de hardware

- Hardware objetivo: NPU de los SoC AX650N y AX8850 de AXERA; no está pensado para GPU convencional.
- Plataformas verificadas: AX650N DEMO Board (validada por el autor), M4N-Dock (爱芯派 Pro), AI Pyramid y tarjeta aceleradora M.2 LLM-8850.
- VRAM: no aplica; el modelo ocupa 728 + 733 MB en disco entre las dos variantes de compilación (repo de 1,8 GB).
- No cabe en GPU de consumo en su formato actual: los pesos son `axmodel` y requieren el runtime de AXERA. Para GPU habría que usar el modelo base HojoAI/Hojo-TTS-Light.
- Opciones de despliegue: binario C++ `hojo_tts_ax650` con `run_ax650.sh`, o SDK Python con `axengine` 0.1.3 sobre Python 3.10 (conda).
- Latencia y throughput: TTFA de 75-84 ms (NPU1) o 47-55 ms (NPU3); RTF de 0,41-0,49 (NPU1) y 0,32-0,36 (NPU3), es decir, más rápido que tiempo real en ambos casos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (mismos parámetros, misma tarea o mismo hardware) que permitan una comparativa cuantitativa fiable. Como referencia cualitativa, el propio autor enlaza el modelo base HojoAI/Hojo-TTS-Light, del que esta versión es una conversión para NPU; no se han publicado cifras comparativas entre ambos.

## Limitaciones y advertencias

- Solo admite chino e inglés; no hay soporte documentado de otros idiomas.
- La muestra de referencia está limitada a 4,8 segundos; muestras más largas no están soportadas según la documentación.
- Los pesos están en formato `axmodel`, ligados al hardware AX650N/AX8850 y al runtime de AXERA; no son portables a GPU u otras NPU sin reconvertir desde el modelo base.
- No se han publicado evaluaciones de calidad (MOS, similitud de hablante, robustez ante ruido en la referencia), por lo que el rendimiento perceptual no está cuantificado.
- La clonación de voz conlleva riesgos de suplantación de identidad y de uso indebido; aunque la licencia es Apache 2.0, el despliegue en producción debería incorporar consentimiento de la voz de referencia y controles de uso.
- El repositorio tiene pocas descargas (51) y ningún like en el momento de la consulta, lo que indica una validación comunitaria limitada.
- El modelo base es de terceros (HojoAI); las condiciones finales de uso dependen también de la licencia y documentación de ese modelo.
- No se documentan sesgos lingüísticos ni de hablante concretos; al ser un modelo entrenado presumiblemente con datos de chino e inglés, es esperable un sesgo hacia esas variedades.

## Enlaces

- Hugging Face (AXERA-TECH): https://huggingface.co/AXERA-TECH/Hojo-TTS-Light-V2.AXERA
- Hugging Face (espejo citado en la model card): https://huggingface.co/HY-2012/Hojo-TTS-Light-V2.AXERA
- GitHub (código, scripts de conversión y C++): https://github.com/ZY-2012/Hojo-TTS-Light-V2.AXERA
- Modelo base: https://huggingface.co/HojoAI/Hojo-TTS-Light
- Scripts de conversión: https://github.com/ZY-2012/Hojo-TTS-Light-V2.AXERA/tree/main/model_convert
- AXERA Platform: https://github.com/AXERA-TECH
- Documentación de Pulsar2: https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- Releases de pyaxengine: https://github.com/AXERA-TECH/pyaxengine/releases/latest
- M4N-Dock (爱芯派 Pro): https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- AI Pyramid: https://docs.m5stack.com/zh_CN/ai_hardware/AI_Pyramid-Pro
- Tarjeta aceleradora M.2 LLM-8850: https://docs.m5stack.com/en/ai_hardware/LLM-8850_Card
