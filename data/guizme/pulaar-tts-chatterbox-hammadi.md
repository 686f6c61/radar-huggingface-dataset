# guizme/pulaar-tts-chatterbox-hammadi

## Resumen

Pulaar TTS Chatterbox Hammadi es un modelo de síntesis de voz (text-to-speech) especializado en pulaar (también conocido como fula o fulfulde), una lengua nigerocongolesa hablada por más de 40 millones de personas en África Occidental y Central. Lo desarrolla el usuario guizme como un fine-tuning del modelo Chatterbox de ResembleAI, adaptando un sistema TTS originalmente entrenado en inglés a los códigos de idioma `ff` (fula) y `fuc` (pulaar). El modelo se distribuye bajo licencia MIT y con acceso restringido en Hugging Face, lo que exige aceptar las condiciones del repositorio antes de descargarlo.

La relevancia de este modelo radica en la escasez de recursos TTS de calidad para lenguas africanas de bajos recursos. La mayoría de los sistemas de voz comerciales y open source se centran en un puñado de idiomas mayoritarios, dejando desatendidas lenguas con decenas de millones de hablantes. Un fine-tuning sobre Chatterbox aprovecha la arquitectura y el conocimiento acústico del modelo base para transferirlo a pulaar con un volumen de datos comparativamente pequeño.

El repositorio ocupa 1,1 GB, un tamaño coherente con un modelo de voz de tamaño medio más los artefactos necesarios para la inferencia. No se dispone de información publicada sobre el número exacto de parámetros, la longitud de contexto o los datos de entrenamiento empleados en el fine-tuning, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en ResembleAI/chatterbox (no se detalla la arquitectura interna en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | fula (`ff`), pulaar (`fuc`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 1,1 GB; la librería declarada es `chatterbox`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de ResembleAI/chatterbox, un sistema TTS open source de Resemble AI. La información proporcionada no detalla la arquitectura interna del modelo base (si es un transformer autorregresivo, un modelo de difusión acústica o un híbrido), ni el número de tokens o horas de audio empleados en el ajuste. Tampoco se especifica si el entrenamiento incluyó etapas de alineación, control de prosodia o evaluación perceptual con hablantes nativos.

Lo que sí se deduce de los metadatos es que el fine-tuning está orientado a dos códigos ISO 639-3: `ff` (fula, macrolengua) y `fuc` (pulaar). Esto sugiere que el desarrollador recopiló un corpus de audio en pulaar y lo utilizó para adaptar el modelo base. La etiqueta `base_model:finetune:ResembleAI/chatterbox` confirma la relación de derivación. No hay información sobre la composición del dataset, la calidad de las grabaciones, la duración total del audio ni el proceso de limpieza o normalización aplicado.

## Capacidades

- Síntesis de voz a partir de texto en pulaar y fula, con salida de audio natural.
- Adaptación a una lengua de bajos recursos mediante fine-tuning sobre un modelo TTS multilingüe de base.
- Integración con la librería `chatterbox` para la inferencia.
- No se documentan capacidades de clonación de voz, control de emoción, cambio de velocidad ni otras funcionalidades avanzadas en la información disponible.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- Capacidades multilingües limitadas a los códigos declarados (`ff`, `fuc`); no se indica que conserve el inglés u otros idiomas del modelo base.

## Casos de uso

- Accesibilidad para hablantes de pulaar: convertir texto escrito (noticias, documentos, mensajes) en audio para personas con discapacidad visual o baja alfabetización, aprovechando que el modelo está entrenado específicamente en su lengua.
- Locución automatizada de contenidos educativos: generar narraciones en pulaar para materiales escolares, cursos de alfabetización o programas de radio comunitaria, donde la producción de voz humana es costosa y escasa.
- Servicios de información pública: anuncios y avisos sanitarios, agrícolas o meteorológicos en pulaar, con síntesis bajo demanda para su difusión por altavoces, radio o aplicaciones móviles.
- Asistentes de voz para atención al ciudadano: integrar el modelo en un pipeline de IVR o chatbot de voz que responda en pulaar, reduciendo la dependencia de personal bilingüe.
- Preservación y digitalización lingüística: generar corpus de audio sintético en pulaar para investigación lingüística, entrenamiento de otros modelos o creación de recursos didácticos.
- Contenido multimedia local: doblaje o locución de vídeos cortos, podcasts y anuncios dirigidos a comunidades pulaarparlantes, con un coste muy inferior al de contratar locutores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1,1 GB, lo que sugiere que el modelo puede cargarse en GPUs de consumo con al menos 4-8 GB de VRAM, aunque no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible que funcione en GPUs consumer (RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput, pero no hay datos oficiales.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del repositorio, pero no se dispone de confirmación.
- Opciones de despliegue: la librería declarada es `chatterbox`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Licencia | Acceso | Tamaño del repo | Notas |
|---|---|---|---|---|---|
| guizme/pulaar-tts-chatterbox-hammadi | fula, pulaar | MIT | Restringido (gated) | 1,1 GB | Fine-tuning de Chatterbox para pulaar |
| ResembleAI/chatterbox | inglés (principalmente) | no disponible en esta ficha | no disponible | no disponible | Modelo base del que deriva |
| Otros TTS para lenguas africanas | no disponible | no disponible | no disponible | no disponible | No se dispone de información verificada en la búsqueda |

No se dispone de datos de benchmarks ni de otros modelos TTS específicos para pulaar con los que comparar directamente.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Información técnica incompleta: no se publican parámetros, contexto, dataset ni métricas de calidad, lo que dificulta evaluar su robustez antes de usarlo.
- Riesgo de alucinación acústica: como todo modelo generativo de voz, puede producir pronunciaciones incorrectas, artefactos o entonaciones antinaturales, especialmente en palabras poco frecuentes o préstamos.
- Sesgos potenciales: el modelo refleja las características del corpus de entrenamiento (acento, género, registro), que no se documenta; puede no representar la diversidad dialectal del pulaar.
- Cobertura limitada: solo se declaran `ff` y `fuc`; no se garantiza el soporte de otros idiomas del modelo base ni de variantes dialectales.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base ResembleAI/chatterbox, que pueden imponer restricciones adicionales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MOS, WER, similitud de hablante), por lo que se recomienda evaluación con hablantes nativos antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guizme/pulaar-tts-chatterbox-hammadi
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Repositorio de Resemble AI (Chatterbox): no disponible en la información proporcionada.
