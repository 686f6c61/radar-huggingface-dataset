# LightTone/LightTone-TTS-v3.2-Nano

## Resumen

LightTone TTS v3.2 Nano es un modelo de síntesis de voz (text-to-speech) de 47,35 millones de parámetros desarrollado por LightTone, distribuido en formato ONNX y orientado a inferencia TTS de alto volumen en coreano, inglés y japonés. Genera audio a 44,1 kHz en tan solo cuatro pasos de muestreo, lo que lo sitúa en la categoría de modelos de destilación rápida para producción.

Su relevancia actual radica en la combinación de tamaño reducido (repo de 0,4 GB), velocidad declarada de 574,52 peticiones por segundo (RPS) sobre una RTX 4000 Ada y una calidad subjetiva de 4,261 UTMOS. El entrenamiento y la destilación completos requirieron aproximadamente 8,9 horas en una única NVIDIA GeForce RTX 5090, lo que indica un coste de desarrollo muy bajo y facilita su evaluación y reproducción por parte de la comunidad.

El modelo se publica bajo licencia BigScience OpenRAIL-M para los pesos (con código de inferencia bajo MIT) e incluye seis voces de demostración predefinidas en formato `.ltv`, además de un preset adicional de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion/flow-matching de cuatro pasos segun la descripcion de generacion en cuatro pasos; arquitectura interna no detallada) |
| Parametros totales | 47,35 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja) |
| Licencia | BigScience OpenRAIL-M (pesos); MIT (codigo de inferencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Los datos disponibles indican que se trata de un sistema TTS de 47,35 M de parámetros que sintetiza audio a 44,1 kHz en cuatro pasos, lo que sugiere un esquema de generación destilado (probablemente basado en flow matching o difusión acelerada) optimizado para reducir el número de evaluaciones de red por utterance. El pipeline declarado en Hugging Face es `text-to-speech`.

El proceso de entrenamiento y destilación consumió aproximadamente 8,9 horas en una única NVIDIA GeForce RTX 5090. No se especifican en la información disponible el número de tokens o de horas de audio empleadas, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la generación en cuatro pasos y el empaquetado en ONNX.

## Capacidades

- Síntesis de voz (text-to-speech) en coreano, inglés y japonés.
- Generación de audio a 44,1 kHz en cuatro pasos de muestreo.
- Soporte de voces predefinidas mediante ficheros de preset `.ltv` (seis voces de demostración: ko-f, ko-m, en-f, en-m, ja-f, ja-m, más el preset de evaluación Stuart Bell).
- Ejecución mediante runtime ONNX, lo que facilita el despliegue en entornos con distintas aceleraciones.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras modalidades (visión, audio de entrada).
- No se documentan capacidades de clonación de voz zero-shot más allá del uso de los presets proporcionados.

## Casos de uso

- Narración de contenidos en coreano, inglés y japonés: el modelo sintetiza texto a 44,1 kHz con voces preset, adecuado para audiolibros, boletines y podcasts generados automáticamente donde se prioriza el coste por minuto.
- Atención al cliente con respuestas de voz: con 574,52 RPS declarados sobre una RTX 4000 Ada, puede servir respuestas TTS en tiempo real a gran volumen dentro de un flujo de IVR o chatbot.
- Generación de avisos y locuciones para aplicaciones móviles: el empaquetado ONNX permite integrar el modelo en backends o dispositivos con runtime ONNX, produciendo audio de calidad de emisión.
- Accesibilidad y lectura de pantalla: la ventana de latencia de cuatro pasos favorece la lectura de texto en tiempo casi real para usuarios con discapacidad visual.
- Localización de contenidos en tres mercados (Corea, Japón y anglófono): un único modelo cubre los tres idiomas con voces masculinas y femeninas, simplificando pipelines de doblaje automatizado.
- Prototipado de interfaces de voz: los seis presets y el preset de evaluación permiten comparar timbres y calidad (UTMOS 4,261) antes de comprometerse con un proveedor comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| UTMOS | 4,261 | Calidad subjetiva predicha por el evaluador UTMOS |
| Throughput | 574,52 RPS | Sobre NVIDIA RTX 4000 Ada |
| Frecuencia de muestreo | 44,1 kHz | Audio de salida |
| Pasos de generacion | 4 | Muestreo |

No se han publicado en la información disponible resultados comparativos con otros modelos TTS (por ejemplo, MOS de evaluaciones humanas, WER de ASR sobre el audio sintetizado ni comparaciones frente a modelos de referencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 47,35 M de parámetros en ONNX, la huella de pesos es de decenas de MB y el cuello de botella real es el coste de cómputo de los cuatro pasos, no la memoria.
- GPU de referencia declarada: NVIDIA RTX 4000 Ada, con 574,52 RPS medidos.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (47,35 M) es compatible con cualquier GPU consumer moderna (por ejemplo, RTX 30/40/50); no hay mediciones publicadas específicas en esas tarjetas.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) sobre CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: 574,52 RPS sobre RTX 4000 Ada; latencia por utterance no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos TTS comparables (parámetros, contexto, rendimiento, licencia y disponibilidad) que permitan elaborar una comparativa rigurosa. Los datos de referencia del propio modelo son 47,35 M de parámetros, 44,1 kHz, 574,52 RPS en RTX 4000 Ada, UTMOS 4,261 y licencia BigScience OpenRAIL-M; cualquier comparación con terceros queda pendiente de evaluación independiente.

## Limitaciones y advertencias

- La licencia OpenRAIL-M impone restricciones de uso: la model card indica que el uso del modelo y sus derivados está sujeto al párrafo 5 y al Anexo A de la licencia; es necesario revisarlos antes de un despliegue comercial.
- Obligación de divulgación: la model card exige declarar que la voz es generada por IA al compartir el audio sintetizado.
- Riesgo de uso indebido (suplantación de voz, deepfakes): al ser un modelo TTS ligero y rápido, la barrera para generar audio sintético a gran escala es baja.
- Cobertura lingüística limitada a coreano, inglés y japonés; el comportamiento con otros idiomas no está documentado.
- No se documentan sesgos específicos de las voces ni evaluación de robustez frente a texto adversario o caracteres fuera de dominio.
- No se documenta el dataset de entrenamiento, por lo que no es posible evaluar la procedencia de las voces ni el consentimiento de los hablantes originales.
- Alucinaciones en TTS se manifiestan como pronunciaciones erróneas, prosodia inadecuada o artefactos; no se han publicado métricas de WER o MOS humano en la información disponible.
- El modelo se ha publicado recientemente (creado el 2026-12-28) y cuenta con 0 descargas y 4 likes, por lo que la evidencia comunitaria de uso en producción es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano
- Sitio web del proyecto: https://lighttone-tts.pages.dev/
- Demo (vídeo de 28 segundos): https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/resolve/main/media/intro.mp4
- Licencia de pesos (OpenRAIL-M): https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/blob/main/LICENSE
- Licencia de código (MIT): https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/blob/main/LICENSE-CODE
- Avisos de terceros: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/blob/main/THIRD_PARTY_NOTICES.md
- Créditos de voces: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/blob/main/VOICES.md
- Directorio de voces: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/tree/main/voices
