# jk-hosting/supertonic-3

## Resumen

Supertonic 3 es un sistema de síntesis de voz (text-to-speech) ligero diseñado para inferencia local mediante ONNX Runtime, sin necesidad de llamadas a la nube durante la síntesis. Lo desarrolla Supertone, aunque la ficha de Hugging Face está publicada bajo la cuenta `jk-hosting`, y se distribuye con pesos abiertos bajo licencia OpenRAIL.

La versión 3 amplía el soporte de idiomas de 5 a 31 respecto a Supertonic 2, mejora la estabilidad de lectura reduciendo fallos de repetición y omisión, e incrementa la similitud del hablante en el conjunto de idiomas compartidos. El paquete pesa aproximadamente 0,4 GB, lo que lo hace adecuado para dispositivos con recursos limitados.

El modelo incluye estilos de voz predefinidos para inferencia local inmediata y admite etiquetas de expresión simples como `<laugh>`, `<breath>` y `<sigh>`. También existe soporte para voces personalizadas zero-shot mediante JSON de estilo de voz generados con herramientas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS ejecutado con ONNX Runtime) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | openrail |
| Formato de pesos | ONNX (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, componentes acústicos o vocoder). El sistema se ejecuta íntegramente en el dispositivo mediante ONNX Runtime, lo que implica que los pesos se distribuyen en formato ONNX y que la síntesis no requiere conexión a servicios externos.

Respecto al entrenamiento, no se han publicado en la información disponible datos sobre número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Sí se documenta que la versión 3 amplía el soporte lingüístico de 5 a 31 idiomas, mejora la estabilidad de lectura (menos repeticiones y omisiones, especialmente en enunciados cortos y largos) y aumenta la similitud del hablante respecto a Supertonic 2.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 31 idiomas.
- Inferencia local on-device con ONNX Runtime, sin llamadas a la nube.
- Estilos de voz predefinidos incluidos en el paquete de pesos abiertos.
- Soporte de voces personalizadas zero-shot mediante JSON de estilo de voz (creados con Supertonic Voice Builder a partir de audio de referencia).
- Etiquetas de expresión simples: `<laugh>`, `<breath>`, `<sigh>`.
- SDK de Python (`pip install supertonic`) con descarga automática de activos desde Hugging Face.
- Mejora de estabilidad de lectura con menos fallos de repetición y omisión.
- No se documentan capacidades de reconocimiento de voz, visión ni tool calling.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en tiempo real en cualquiera de los 31 idiomas soportados, ejecutándose localmente sin depender de APIs externas, lo que reduce la latencia y evita enviar texto del cliente a la nube.
- Audiolibros y narración: la estabilidad de lectura mejorada en enunciados largos y el soporte de etiquetas de expresión (`<breath>`, `<sigh>`) permiten narrar pasajes extensos con pausas y matices más naturales.
- Asistentes de voz en dispositivos edge: al ejecutarse con ONNX Runtime y ocupar aproximadamente 0,4 GB, puede integrarse en dispositivos con recursos limitados que necesiten síntesis local sin conectividad.
- Accesibilidad: generación de voz para lectores de pantalla y aplicaciones de accesibilidad en múltiples idiomas, con inferencia local que protege la privacidad del contenido leído.
- Doblaje y localización de contenidos: la cobertura de 31 idiomas y el soporte de voces personalizadas zero-shot permiten generar versiones dobladas de guiones o vídeos usando un estilo de voz de referencia coherente entre idiomas.
- Sistemas de megafonía y avisos dinámicos: generación de anuncios hablados en tiempo real (transporte, comercio, eventos) con baja latencia y sin coste por llamada a API.
- Prototipado de personajes y videojuegos: las etiquetas de expresión y los estilos de voz personalizados permiten crear voces de personaje con matices expresivos sin entrenar un modelo desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mejoras cualitativas respecto a Supertonic 2 (mayor estabilidad de lectura, menos repeticiones y omisiones, mayor similitud del hablante), pero no incluye cifras numéricas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el paquete de pesos ocupa aproximadamente 0,4 GB, por lo que el consumo de memoria debería ser moderado, pero no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; el diseño on-device con ONNX Runtime sugiere ejecución en CPU y dispositivos de gama baja, pero no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (motor principal), SDK de Python `supertonic` con descarga automática de activos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card no incluye tablas comparativas frente a otras alternativas de TTS open source.

## Limitaciones y advertencias

- Licencia OpenRAIL: aunque permite uso comercial, incluye restricciones de uso responsable que deben revisarse antes de desplegar en producción.
- No se dispone de información sobre sesgos del modelo, como posibles diferencias de calidad entre idiomas o acentos.
- Riesgo de alucinación en TTS: la model card menciona fallos de repetición y omisión, mitigados en la versión 3 pero no eliminados; conviene validar en enunciados cortos y largos.
- Cobertura lingüística desigual: aunque se soportan 31 idiomas, no se documenta la calidad relativa por idioma.
- Voces personalizadas zero-shot: requieren herramientas externas (Supertonic Voice Builder) y, según la model card, algunos estilos comprados incluyen embeddings descargables; no queda claro qué parte es gratuita.
- No se especifican requisitos mínimos de hardware ni latencias, lo que dificulta planificar despliegues en producción.
- El repositorio aparece bajo la cuenta `jk-hosting` con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la procedencia y el mantenimiento del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/jk-hosting/supertonic-3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Supertone/supertonic-3
- Repositorio en GitHub: https://github.com/supertone-inc/supertonic
- SDK de Python en PyPI: https://pypi.org/project/supertonic/
- Demo de muestras de audio: https://supertonic3.github.io/
- Supertonic Voice Builder: https://supertonic.supertone.ai/voice-builder
