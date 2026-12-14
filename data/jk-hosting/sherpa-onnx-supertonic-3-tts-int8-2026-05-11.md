# jk-hosting/sherpa-onnx-supertonic-3-tts-int8-2026-05-11

## Resumen

Supertonic 3 es un sistema de síntesis de voz (text-to-speech, TTS) orientado a inferencia local en dispositivo, desarrollado por Supertone. Se distribuye como un conjunto de activos ONNX optimizados que se ejecutan íntegramente en el dispositivo mediante ONNX Runtime, sin llamadas a la nube ni dependencia de API externas. La versión 3, publicada el 29 de abril de 2026, amplía el soporte a 31 idiomas, mejora la precisión de lectura y reduce los fallos de repetición y omisión respecto a la versión 2.

El repositorio que nos ocupa, `jk-hosting/sherpa-onnx-supertonic-3-tts-int8-2026-05-11`, es una redistribución de terceros (cuenta `jk-hosting`) de los activos de Supertonic 3 cuantizados a int8 para su uso con sherpa-onnx, un runtime de inferencia de voz sobre ONNX. No es el repositorio oficial del modelo, sino un empaquetado derivado de aproximadamente 0,1 GB que contiene los pesos en formato ONNX int8.

La relevancia del modelo reside en su planteamiento de TTS de bajos requisitos: un sistema compacto pensado para ejecutarse en CPU y en dispositivos de borde, con soporte de decodificación por lotes y salida en WAV de 16 bits. La información pública disponible sobre esta redistribución concreta es escasa; los datos de arquitectura interna, número de parámetros y licencia no se detallan en la model card consultada, que corresponde al proyecto original de Supertone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS neuronal; pesos en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (según el identificador del repositorio) |
| Idiomas soportados | 31 idiomas según la model card de Supertonic 3; lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (runtime: ONNX Runtime / sherpa-onnx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención o esquema de vocoder). Lo que sí se documenta es el entorno de ejecución: los activos se distribuyen como grafos ONNX optimizados con OnnxSlim y se ejecutan mediante ONNX Runtime en múltiples plataformas, incluyendo onnxruntime-web para inferencia en navegador. El sistema soporta inferencia por lotes para mejorar el rendimiento y produce audio WAV de 16 bits.

Respecto al entrenamiento, la model card no especifica el volumen de datos, la composición del corpus ni si se emplearon técnicas de ajuste como RLHF o DPO. La versión 3 se presenta como una mejora sobre la 2 en precisión de lectura y estabilidad (menos fallos de repetición y omisión), pero no se aportan detalles sobre el proceso de entrenamiento que sustenta esas mejoras. El repositorio incluye referencias a tres artículos en arXiv (2503.23108, 2509.11084 y 2509.19091) que probablemente documentan aspectos técnicos del sistema, aunque su contenido no se ha proporcionado.

## Capacidades

- Síntesis de voz a partir de texto con salida en WAV de 16 bits.
- Soporte multilingüe: 31 idiomas en la versión 3 (la lista completa no está disponible en la información proporcionada).
- Estilos de voz predefinidos: la documentación del proyecto menciona voces preajustadas (M1, M3, M4, M5, F3, F4, F5, entre otras) y una herramienta Voice Builder para crear voces propias.
- Inferencia local sin conexión: no requiere nube ni API externa.
- Inferencia por lotes para mejorar el rendimiento en procesamiento masivo.
- Ejecución multiplataforma: Python, Node.js, navegador (onnxruntime-web), Java, C++, C#, Go, Swift, Rust e iOS.
- Integración con sherpa-onnx mediante el empaquetado int8 de este repositorio.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de visión o audio de entrada.

## Casos de uso

- Lectura de textos en aplicaciones de accesibilidad: el modelo puede convertir artículos o documentos en audio localmente en el dispositivo, sin enviar contenido a servidores externos, lo que resulta adecuado para usuarios con requisitos de privacidad o conectividad limitada.
- Asistentes de voz embebidos: integrado mediante ONNX Runtime en aplicaciones móviles o de escritorio, permite generar respuestas habladas en tiempo de ejecución sin latencia de red, usando los estilos de voz predefinidos.
- Recordatorios y alarmas con voz: aplicaciones de salud o productividad (por ejemplo, recordatorios de medicación) pueden sintetizar avisos hablados en el propio dispositivo, aprovechando el tamaño reducido del paquete int8 (~0,1 GB).
- Generación de audiolibros o contenido narrado por lotes: la inferencia por lotes documentada permite procesar grandes volúmenes de texto de forma desatendida en un servidor local o estación de trabajo.
- Sistemas de navegación o kioscos interactivos: el soporte multilingüe de 31 idiomas facilita la localización de anuncios hablados en entornos con usuarios de distintos idiomas.
- Prototipado e investigación en TTS: al ejecutarse en navegador con onnxruntime-web y en múltiples lenguajes, sirve como base para experimentos de síntesis de voz sin infraestructura de GPU.
- Integración en pipelines de sherpa-onnx: el formato int8 de este repositorio está pensado para su uso directo en aplicaciones que ya emplean sherpa-onnx para reconocimiento o síntesis de voz.

## Benchmarks y rendimiento

La model card menciona gráficas comparativas de precisión de lectura (WER) frente a rangos medidos de otros modelos y frente a VoxCPM2, pero los valores numéricos no se incluyen en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de un paquete int8 de ~0,1 GB, es plausible su ejecución en CPU, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. El diseño está orientado a inferencia local en dispositivo, no a GPU de centro de datos.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el enfoque del proyecto es la ejecución en CPU y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (Python, Node.js, Java, C++, C#, Go, Swift, Rust), onnxruntime-web (navegador), sherpa-onnx (este repositorio), y el paquete PyPI `supertonic`.
- Latencia y throughput: no disponibles. La model card describe el sistema como "lightning-fast" y con soporte de inferencia por lotes, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic 3 (este repositorio, int8) | TTS neuronal on-device | 31 (según model card) | ONNX int8 | no disponible | Hugging Face (redistribución de terceros) |
| Supertonic 2 | TTS neuronal on-device | 5 | ONNX | no disponible | Hugging Face / GitHub (rama release/supertonic-2) |
| VoxCPM2 | TTS neuronal | no disponible | no disponible | no disponible | mencionado en la model card como referencia comparativa |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría. La única referencia comparativa explícita en la documentación es VoxCPM2, sin cifras disponibles.

## Limitaciones y advertencias

- La información sobre arquitectura, número de parámetros y licencia no está disponible; antes de un uso comercial debe verificarse la licencia del proyecto original de Supertone y de esta redistribución de terceros.
- Este repositorio es una redistribución no oficial (`jk-hosting`) de los activos de Supertonic 3; no hay garantía de que coincida exactamente con los pesos oficiales ni de que reciba actualizaciones.
- El repositorio no registra descargas ni interacciones (0 descargas, 0 likes) en el momento de la consulta, lo que limita la evidencia de uso en producción.
- La model card no detalla sesgos conocidos, riesgo de alucinación ni limitaciones específicas de idioma; en TTS, los fallos típicos son errores de pronunciación y artefactos en textos no vistos, que la versión 3 afirma reducir pero sin cifras públicas.
- No se documentan mecanismos de control de contenido ni filtros de seguridad.
- La lista completa de los 31 idiomas no está disponible, por lo que no puede confirmarse el soporte de una lengua concreta sin consultar la documentación oficial.
- El tamaño del repositorio (0,1 GB) corresponde a los pesos int8; el uso de otras precisiones requeriría los activos oficiales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jk-hosting/sherpa-onnx-supertonic-3-tts-int8-2026-05-11
- Modelos oficiales de Supertonic 3: https://huggingface.co/Supertone/supertonic-3
- Demo oficial de Supertonic 3: https://huggingface.co/spaces/Supertone/supertonic-3
- Repositorio GitHub del proyecto: https://github.com/supertone-inc/supertonic
- Rama de la versión 2: https://github.com/supertone-inc/supertonic/tree/release/supertonic-2
- Documentación del paquete Python: https://supertone-inc.github.io/supertonic-py
- Voces disponibles: https://supertone-inc.github.io/supertonic-py/voices/
- Voice Builder: https://supertonic.supertone.ai/voice_builder
- OnnxSlim (herramienta de optimización): https://github.com/inisis/OnnxSlim
- Artículos referenciados en los tags: arXiv 2503.23108, arXiv 2509.11084, arXiv 2509.19091
