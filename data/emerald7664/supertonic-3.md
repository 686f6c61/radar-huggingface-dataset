# Emerald7664/supertonic-3

## Resumen

Supertonic 3 es un sistema de síntesis de voz (text-to-speech) de pesos abiertos desarrollado por Supertone, diseñado para inferencia local mediante ONNX Runtime sin dependencia de servicios en la nube. Esta tercera iteración amplía la cobertura lingüística de las 5 lenguas de Supertonic 2 hasta 31 idiomas, incluyendo castellano, e introduce mejoras en la estabilidad de lectura (menos fallos de repetición y omisión, especialmente en enunciados cortos y largos) y en la similitud del hablante respecto a la versión anterior.

El modelo se distribuye como un paquete compacto de aproximadamente 0,4 GB en formato ONNX, lo que lo sitúa en la categoría de TTS on-device: puede ejecutarse en CPU o GPU de consumo sin infraestructura dedicada. La librería asociada, `supertonic`, expone un SDK en Python que descarga automáticamente los pesos desde Hugging Face en la primera ejecución y permite sintetizar audio con estilos de voz predefinidos.

La relevancia actual del modelo radica en su combinación de cobertura multilingüe amplia (31 idiomas), licencia OpenRAIL permisiva para uso comercial y ejecución totalmente local, lo que lo hace adecuado para aplicaciones de privacidad estricta, entornos sin conectividad o despliegues en dispositivos de borde. No se dispone de información sobre la arquitectura interna, el número de parámetros ni los datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS basado en ONNX Runtime) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | OpenRAIL |
| Formato de pesos | ONNX |
| Tamaño del repositorio | ~0,4 GB |
| Pipeline | text-to-speech |
| Librería | supertonic (SDK Python) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. La model card describe un sistema de síntesis de voz ligero orientado a inferencia local que se ejecuta íntegramente con ONNX Runtime en el dispositivo del usuario, sin llamadas a la nube para la síntesis. El paquete de pesos abiertos incluye estilos de voz predefinidos fijos para inferencia local inmediata.

Respecto a los datos de entrenamiento, número de tokens, composición del dataset y uso de técnicas como RLHF o DPO, la información proporcionada no incluye detalles. La model card menciona mejoras cualitativas respecto a Supertonic 2: mayor estabilidad de lectura con menos fallos de repetición y omisión, y mayor similitud del hablante en el conjunto de lenguas compartidas. También se documenta soporte para etiquetas de expresión simples como `<laugh>`, `<breath>` y `<sigh>`, y la posibilidad de crear estilos de voz personalizados zero-shot mediante la herramienta Supertonic Voice Builder, que genera ficheros JSON de estilo de voz a partir de audio de referencia.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas, incluyendo castellano, inglés, coreano, japonés, árabe, hindi y la mayoría de lenguas europeas.
- Ejecución totalmente local mediante ONNX Runtime, sin necesidad de conexión a la nube para la síntesis.
- Estilos de voz predefinidos incluidos en el paquete de pesos abiertos (por ejemplo, `M1` en el ejemplo del SDK).
- Soporte de estilos de voz personalizados zero-shot a través de Supertonic Voice Builder, que produce embeddings JSON descargables para Supertonic 2 y Supertonic 3.
- Etiquetas de expresión simples para controlar risas, respiraciones y suspiros en el audio generado.
- SDK en Python (`pip install supertonic`) con descarga automática de pesos y API de síntesis que devuelve la forma de onda y la duración.
- Mejora en estabilidad de lectura: reducción de fallos de repetición y omisión en enunciados cortos y largos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un sistema TTS).

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas de voz naturales en múltiples idiomas para sistemas IVR o asistentes telefónicos, ejecutándose localmente en el servidor de la organización para evitar enviar texto del cliente a servicios de terceros.
- Audiolibros y narración de contenido largo: la mejora en estabilidad de lectura reduce repeticiones y omisiones en pasajes extensos, y las etiquetas de expresión permiten introducir suspiros o respiraciones en narraciones literarias.
- Lectura de noticias y boletines: el ejemplo de la model card muestra su uso para locución de titulares; su ejecución on-device permite integrarlo en aplicaciones de agregación de noticias sin coste por llamada a API.
- Accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de asistencia a personas con discapacidad visual, con soporte de 31 idiomas y funcionamiento sin conectividad.
- Doblaje y localización de contenido: generación de pistas de voz en distintos idiomas a partir de un mismo guion, usando estilos de voz personalizados creados con Voice Builder a partir de muestras de referencia.
- Videojuegos y personajes interactivos: síntesis de diálogos de personajes con voces personalizadas zero-shot y etiquetas de expresión (risas, suspiros) para enriquecer la interpretación, con latencia local adecuada para respuestas en tiempo real.
- Asistentes de voz embebidos y dispositivos de borde: al ocupar ~0,4 GB y ejecutarse con ONNX Runtime, puede desplegarse en dispositivos con recursos limitados sin depender de la nube.
- Privacidad en entornos sanitarios o legales: síntesis de documentos confidenciales sin salida de datos a servicios externos, gracias a la inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona de forma cualitativa mejoras en estabilidad de lectura y similitud del hablante respecto a Supertonic 2, pero no incluye métricas numéricas (MOS, WER, similitud de hablante, latencia) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete de pesos ocupa ~0,4 GB, por lo que la huella de memoria es reducida, pero no se documentan requisitos exactos.
- GPU recomendadas: no disponible; al ejecutarse con ONNX Runtime, puede usar aceleración por GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML), pero la model card no especifica modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño compacto del paquete (~0,4 GB) y el enfoque on-device, aunque no se confirma en la documentación.
- Opciones de despliegue: SDK Python `supertonic` con ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un sistema TTS ONNX).
- Latencia y throughput: no disponibles; la model card se limita a describir el sistema como "lightning fast" sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables (como Piper, Kokoro, XTTS o Bark) que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un sistema TTS, los riesgos de sesgo se relacionan con la representación de voces y acentos en los estilos predefinidos, pero no hay información al respecto.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero pueden producirse errores de pronunciación o inestabilidades en textos complejos; la model card indica que se han reducido los fallos de repetición y omisión, no que se hayan eliminado.
- Cobertura lingüística amplia (31 idiomas), pero no se documenta la calidad relativa por idioma; el castellano está incluido, aunque no hay métricas específicas.
- Licencia OpenRAIL: permite uso comercial con restricciones de uso responsable; conviene revisar los términos completos antes de un despliegue en producción.
- Los estilos de voz personalizados zero-shot requieren la herramienta Voice Builder; los estilos comprados incluyen embeddings descargables, lo que implica una dependencia de un servicio externo para esa función concreta.
- No se dispone de información sobre latencia, throughput ni requisitos exactos de hardware, lo que dificulta planificar un despliegue en producción sin pruebas propias.
- El modelo tiene 22 descargas y 0 likes en el momento de la ficha, lo que sugiere una adopción aún muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emerald7664/supertonic-3
- Modelo original en Hugging Face (Supertone): https://huggingface.co/Supertone/supertonic-3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Supertone/supertonic-3
- Repositorio en GitHub: https://github.com/supertone-inc/supertonic
- SDK Python en PyPI: https://pypi.org/project/supertonic/
- Demo de muestras de audio: https://supertonic3.github.io/
- Supertonic Voice Builder: https://supertonic.supertone.ai/voice-builder
