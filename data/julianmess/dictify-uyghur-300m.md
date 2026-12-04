# JulianMess/dictify-uyghur-300m

## Resumen

Dictify Uyghur (300M) es un paquete de ejecución para el motor de reconocimiento de voz en uigur de la aplicación Dictify (identificador interno `omniUyghur`). No es un modelo entrenado desde cero por su autor, sino una conversión a CoreML en fp16 del modelo `OmniASR-CTC-300M-Uyghur-UAS` de ElgekAI, redistribuida junto con los artefactos auxiliares necesarios para la decodificación en dispositivo. El objetivo es permitir la transcripción de voz a texto en uigur sin enviar audio a ningún servidor: todo el proceso ocurre localmente en el dispositivo.

El modelo sigue una arquitectura CTC con una ventana de entrada fija de 30 segundos a 16 kHz y una salida de logits de forma `[1, 1499, 10288]`, es decir, 10.288 piezas de carácter en escritura árabe uigur. El paquete incluye además un léxico de 345.728 palabras y un modelo de lenguaje KenLM de 5-gramas, que se emplean en una búsqueda de haz CTC restringida por léxico. El conjunto de pesos del modelo acústico ronda los 622 MiB y el modelo de lenguaje unos 132 MiB.

La relevancia de este paquete es acotada pero concreta: cubre un idioma de bajos recursos (uigur) en un contexto de despliegue móvil real, con licencia Apache-2.0 y verificación de integridad mediante SHA-256. Está pensado para ser consumido por las aplicaciones iOS y macOS de Dictify a través de su gestor de modelos interno, no como un modelo de propósito general para servidores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC (reconocimiento de voz) convertida a CoreML fp16 |
| Parámetros totales | no disponible (nombre comercial "300M"; pesos del modelo acústico ≈ 622 MiB / 652 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio fija de 30 s a 16 kHz |
| Tipos de cuantización | fp16 (CoreML) |
| Idiomas soportados | uigur (ug) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (`OmniASR.mlmodelc`), más `tokens.json`, `tokens.txt`, `lexicon.txt`, `uyghur_5gram.binary` (KenLM), `checksums.sha256.json` |

## Arquitectura y entrenamiento

El modelo acústico es un CTC convertido a CoreML en fp16, con entrada fija de 30 segundos a 16 kHz y salida de logits `[1, 1499, 10288]`. Procede de `ElgekAI OmniASR-CTC-300M-Uyghur-UAS`, también bajo Apache-2.0; la información sobre la procedencia de los datos de entrenamiento remite a la model card del modelo original, que no se incluye en la información disponible. Este repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF, DPO u otra técnica.

La innovación práctica del paquete está en el pipeline de decodificación: una búsqueda de haz CTC restringida por léxico (flashlight-text) sobre un modelo KenLM de 5-gramas, con haz 100, haz de tokens 64, umbral 50, `lmWeight` 2.4 y `wordScore` −3. La forma de onda se normaliza z-score por ventana y se rellena con los 100 ms más silenciosos de la grabación (los ceros truncan las colas de las frases). Si los recursos del modelo de lenguaje no están disponibles, se recurre a decodificación voraz como respaldo.

## Capacidades

- Reconocimiento automático de voz en uigur, con salida en escritura árabe uigur (10.288 piezas de carácter).
- Transcripción por ventanas fijas de 30 segundos a 16 kHz.
- Decodificación restringida por léxico de 345.728 palabras mediante KenLM de 5-gramas, que mejora la coherencia léxica frente a la decodificación voraz.
- Funcionamiento totalmente en dispositivo, sin envío de audio a servidores.
- Verificación de integridad de los archivos descargados mediante SHA-256, con re-descarga de archivos corruptos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de dictado en la aplicación Dictify: el paquete está diseñado específicamente para el gestor de modelos de las apps iOS y macOS, que lo descargan en `Application Support/DictifyMac/Models/omniasr-uyghur/` y lo ejecutan localmente.
- Notas de voz y actas en uigur: grabaciones de hasta 30 segundos por ventana que se transcriben con el léxico y el modelo de 5-gramas para reducir errores en palabras poco frecuentes.
- Accesibilidad para hablantes de uigur: entrada de texto por voz en dispositivos Apple sin conexión, útil en entornos con conectividad limitada.
- Documentación de campo: entrevistas o registros breves transcritos en el dispositivo, sin exponer el audio a servicios externos.
- Aplicaciones de aprendizaje de idiomas: transcripción de pronunciación en uigur con un vocabulario controlado por el léxico de 345.728 palabras.
- Integración en flujos de trabajo sin servidor: procesamiento por lotes de clips de 30 segundos en macOS mediante CoreML, con verificación previa de checksums.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta en CoreML sobre Apple Silicon o GPU/ANE de Apple. Los pesos del modelo acústico ocupan ≈ 622 MiB y el KenLM ≈ 132 MiB, por lo que el paquete completo requiere del orden de 0,8 GB de almacenamiento.
- GPU recomendadas: hardware Apple compatible con CoreML (Apple Silicon o GPU integrada de Apple); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en dispositivos Apple con CoreML; no se especifican modelos concretos.
- Opciones de despliegue: CoreML con decodificación flashlight-text y KenLM; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dictify Uyghur (300M) | nombre comercial 300M; pesos ≈ 622 MiB | ventana fija de 30 s / 16 kHz | Apache-2.0 | Hugging Face (CoreML) |
| ElgekAI OmniASR-CTC-300M-Uyghur-UAS | 300M (según nombre) | no disponible | Apache-2.0 | modelo base upstream |
| Otras alternativas ASR en uigur | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete de ejecución derivado, no un modelo original: las limitaciones de datos y sesgos del modelo base `OmniASR-CTC-300M-Uyghur-UAS` se heredan, pero no se detallan en la información disponible.
- Ventana de audio fija de 30 segundos: las grabaciones más largas deben segmentarse; el relleno con los 100 ms más silenciosos puede truncar las colas de las frases.
- Solo uigur: no hay soporte multilingüe documentado.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR; la decodificación voraz de respaldo es menos precisa que la búsqueda con KenLM.
- Dependencia de los artefactos del modelo de lenguaje: sin ellos, la calidad cae al usar decodificación voraz.
- Uso comercial permitido por Apache-2.0, pero el archivo NOTICE debe conservar la atribución a ElgekAI exigida por la licencia del modelo base.
- Diseñado para el ecosistema Apple (CoreML); no es directamente portable a otros runtimes sin conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Hugging Face: https://huggingface.co/JulianMess/dictify-uyghur-300m
- Modelo base: ElgekAI `OmniASR-CTC-300M-Uyghur-UAS` (referenciado en la model card; enlace directo no disponible en la información proporcionada)
- Repositorio de decodificación: flashlight-text (referenciado; enlace no disponible)
- KenLM (referenciado; enlace no disponible)
