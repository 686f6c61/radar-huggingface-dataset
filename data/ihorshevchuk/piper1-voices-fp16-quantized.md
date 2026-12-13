# IhorShevchuk/piper1-voices-fp16-quantized

## Resumen

`piper1-voices-fp16-quantized` es una recopilación de voces en formato ONNX para el sistema de síntesis de voz Piper (proyecto OHF-Voice / piper1-gpl), publicada por el usuario IhorShevchuk. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un catálogo de modelos acústicos de TTS ligeros, cuantizados a FP16, que cubren 35 idiomas y permiten generar habla a partir de texto en local y sin dependencias de servicios en la nube. El repositorio ocupa 24,8 GB y agrupa tanto las voces originales del catálogo upstream `rhasspy/piper-voices` como voces adicionales de terceros.

La relevancia de esta ficha radica en que Piper es una de las opciones de TTS open source más utilizadas para despliegue en dispositivos de bajos recursos (Raspberry Pi, CPU sin GPU, asistentes de voz domésticos). Esta variante FP16 reduce el peso de los modelos respecto a los pesos originales, manteniendo la arquitectura VITS propia de Piper. El catálogo mezcla licencias muy distintas: la mayor parte es MIT o CC-BY, pero 40 voces incorporan términos no comerciales (CC-BY-NC-SA, CC-BY-NC o licencias personalizadas), lo que obliga a revisar cada entrada antes de redistribuir o usar comercialmente.

El modelo no publica pipeline declarado en Hugging Face, no tiene descargas registradas en el momento de la consulta y cuenta con un único like. La información técnica disponible se limita a la model card y a los metadatos del repositorio; no hay benchmarks, papers ni resultados de evaluación asociados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (modelo acústico de TTS de Piper, exportado a ONNX); no disponible el detalle exacto de capas por voz |
| Parámetros totales | no disponible (depende de cada voz del catálogo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; no disponible el límite por segmento) |
| Tipos de cuantización | FP16 (quantized) |
| Idiomas soportados | ar, ca, cs, cy, da, de, el, en, es, fa, fi, fr, hu, is, it, ka, kk, lb, lv, ne, nl, no, pl, pt, ro, ru, sk, sl, sr, sv, sw, tr, uk, ur, vi, zh (35 idiomas) |
| Licencia | other (catálogo mixto: MIT, CC0-1.0, Apache-2.0, CC-BY-SA-4.0, CC-BY-NC-SA-4.0 y términos personalizados por voz) |
| Formato de pesos | ONNX (FP16) |

## Arquitectura y entrenamiento

Cada voz del catálogo es un modelo acústico Piper basado en la arquitectura VITS, exportado a ONNX para inferencia ligera. Piper combina un encoder de texto, un predictor de duraciones y un decoder generativo que produce audio a partir de fonemas; el resultado se sintetiza con un vocoder integrado en el propio modelo ONNX. Esta variante concreta aplica cuantización FP16 sobre los pesos, lo que reduce el tamaño en disco y el uso de memoria respecto a los pesos en FP32, a costa de una posible pérdida mínima de calidad que la model card no cuantifica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de alineamiento como RLHF. La model card indica que las voces adicionales (familia Dii/Miro) se entrenaron con datasets sintéticos de TigreGotico (`TigreGotico/tts-train-synthetic-{dii,miro}_<lang>`), y que los checkpoints para entrenar voces propias están en `rhasspy/piper-checkpoints`. Las voces originales provienen del catálogo upstream `rhasspy/piper-voices`, con licencia MIT según ese catálogo.

## Capacidades

- Síntesis de voz (text-to-speech) en 35 idiomas, incluyendo español, catalán, inglés, alemán, francés, portugués, ruso, árabe, chino, hindi-adyacentes como urdu y nepalí, entre otros.
- Generación de audio en local mediante ONNX Runtime, sin dependencia de APIs externas.
- Voces masculinas y femeninas en varios idiomas (por ejemplo, la familia Dii femenina y Miro masculina en de, en, es, fr, it, nl, pt y ar).
- Inferencia en CPU: los modelos ONNX de Piper están diseñados para ejecutarse sin GPU.
- Soporte de múltiples voces por idioma, seleccionables mediante el archivo `voices.json` del catálogo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión: es exclusivamente un sistema de TTS.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Asistentes de voz domésticos en local: el modelo puede sintetizar respuestas en español, catalán o inglés directamente en una Raspberry Pi o mini-PC con CPU, sin enviar texto a la nube, lo que encaja con requisitos de privacidad.
- Lectura de artículos y accesibilidad: integración en lectores de pantalla o pipelines de conversión de texto a audio para personas con discapacidad visual, usando las voces en español y catalán del catálogo.
- Generación de audiolibros y pódcast automatizados: el catálogo permite elegir voces masculinas o femeninas por idioma y procesar lotes de texto largos por segmentos de frase.
- Sistemas de megafonía y avisos en transporte o industria: síntesis de anuncios dinámicos en varios idiomas con latencia baja en CPU, adecuada para entornos embebidos.
- Doblaje y localización de contenido: combinación de voces en los 35 idiomas para generar pistas de audio preliminares en flujos de localización, revisadas posteriormente por un humano.
- Prototipado de interfaces conversacionales: integración con frameworks de agentes de voz (por ejemplo, pipelines de STT + LLM + TTS) donde Piper actúa como capa de salida de audio en entornos de desarrollo sin GPU.
- Investigación en TTS y evaluación de voces: uso de los checkpoints de `rhasspy/piper-checkpoints` y del catálogo para comparar calidad entre voces y cuantizaciones FP16 frente a FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso general; Piper está pensado para CPU. En GPU, cada voz ONNX ocupa del orden de decenas a pocos cientos de MB en FP16, aunque el tamaño exacto por voz no está disponible.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU de consumo: sí, con amplio margen; también en CPU de bajo consumo y en dispositivos tipo Raspberry Pi.
- Opciones de despliegue: ONNX Runtime, el binario `piper` del proyecto OHF-Voice/piper1-gpl y los wrappers habituales de la comunidad Piper. No se documenta soporte nativo de vLLM, TGI, llama.cpp ni Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piper1-voices-fp16-quantized | TTS VITS (ONNX FP16) | 35 | ONNX | Mixta (MIT, CC0, Apache-2.0, CC-BY, CC-BY-NC) | Hugging Face |
| rhasspy/piper-voices (upstream) | TTS VITS (ONNX) | Amplio catálogo | ONNX | MIT según catálogo upstream | Hugging Face |
| Coqui TTS (XTTS) | TTS neuronal | Multilingüe | PyTorch | MPL-2.0 / Coqui Public Model License | GitHub / Hugging Face |

La comparación con Coqui XTTS se ofrece como referencia de categoría (TTS open source multilingüe); no se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada. No se han identificado otros catálogos FP16 de Piper directamente comparables.

## Limitaciones y advertencias

- Catálogo con licencias heterogéneas: 40 voces tienen términos no comerciales (CC-BY-NC-SA, CC-BY-NC o personalizados); la voz ka_GE-natia es solo para uso personal según la licencia de RHVoice. Es obligatorio revisar la entrada de cada voz en `voices.json` antes de redistribuirla o usarla comercialmente.
- La licencia global del repositorio figura como "other", no como MIT, aunque muchas voces individuales sí lo sean.
- Las voces Dii y Miro son grabaciones de dos personas reales; su identidad vocal pertenece a TigreGotico / OpenVoiceOS, lo que puede limitar usos de clonación o imitación.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de pronunciación incorrecta, entonación artificial o errores en palabras fuera del dominio de entrenamiento.
- Calidad variable entre voces: al ser un catálogo agregado de fuentes distintas, la naturalidad y la cobertura fonética no son homogéneas.
- La cuantización FP16 puede introducir degradación de calidad respecto a los pesos originales; no se documenta la magnitud de esa pérdida.
- No hay información sobre sesgos demográficos o acústicos por voz.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones complejas.
- El repositorio no registra descargas ni pipeline declarado, lo que dificulta verificar su mantenimiento y uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IhorShevchuk/piper1-voices-fp16-quantized
- Proyecto Piper (OHF-Voice/piper1-gpl): https://github.com/OHF-Voice/piper1-gpl
- Catálogo de voces originales: https://huggingface.co/rhasspy/piper-voices
- Checkpoints para entrenar voces: https://huggingface.co/datasets/rhasspy/piper-checkpoints/tree/main
- Documentación de entrenamiento de Piper: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/TRAINING.md
- TigreGotico (titular de las identidades Dii/Miro): https://huggingface.co/TigreGotico
