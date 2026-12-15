# jssaluja/sravaani-sggs-kirtan-kl-stems-43246-epochs-8-dev-400-heads-base-first-fused-real50

## Resumen

SraVaani SGGS Kirtan KL Stems es un modelo de reconocimiento automático del habla (ASR) especializado en *kirtan* y *paath* del Sri Guru Granth Sahib (SGGS), desarrollado por el usuario jssaluja. Se trata de un fine-tuning del modelo base `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first` mediante destilación de conocimiento (KL) con una copia congelada de sí mismo como profesor, diseñado para ser robusto frente a las condiciones acústicas de una sala de gurdwara (reverberación, instrumentos musicales, volumen variable).

El modelo parte de una arquitectura FastConformer con cabecera CTC y aproximadamente 433 millones de parámetros entrenables. Su principal innovación es que el estudiante aprende la separación de fuentes de forma implícita: en el 50% de los clips de kirtan escucha la grabación real (sin separador previo en inferencia), y en el resto una versión con reverberación de sala y mayor ganancia instrumental. Está orientado exclusivamente al panyabí (código `pa`) y a transcripción de contenido religioso sij.

Es relevante porque aborda un problema práctico poco cubierto: la transcripción de audio grabado en templos, con música y reverberación, manteniendo además un rendimiento muy alto en *paath* recitado en estudio (WER de 1,09% en validación). El repositorio ocupa 52,5 GB y no presenta descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera CTC (destilación KL) |
| Parametros totales | no disponible (parámetros entrenables: 433.489.503) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | panyabí (`pa`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`); exportación ONNX y Core ML documentada |
| Modelo base | jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first |
| Tamaño del repositorio | 52,5 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer (variante eficiente de Conformer para ASR) con salida CTC. El entrenamiento se realizó por destilación de conocimiento: un profesor congelado (el modelo base) procesa la versión limpia del audio (vocales separadas con BS-RoFormer más 0,25 del instrumental, en seco), mientras el estudiante recibe en el 50% de los clips de kirtan la grabación real y en el resto una versión con reverberación de sala y mayor ganancia instrumental. La función de pérdida combina KL con el profesor, L1 sobre el encoder, pérdida CTC y pesos auxiliares para las cabeceras `base_head` y `first_head` (0,3 cada una), con pesos `kl=0.5`, `ctc=1`, `enc=1`.

Los datos de entrenamiento incluyen 2.637 clips de kirtan core y 40.609 clips de Sukhpal no-raag, mezclados 50/50 por lote. Se aplican aumentos de datos específicos: ganancia instrumental uniforme 1,1–1,4, vocales no más de 5 dB por debajo del instrumental, cambios de velocidad 0,9/1,0, transposición de +2 semitonos (solo estudiante), reverberación de sala mediana y grande, filtrado telefónico, volumen ±6 dB y compresión Opus. Se añade *replay* de 3.000 clips de paath hablado limpio (25%) y 311 clips de música (2,5%). Los clips se descartan si el NCER del profesor supera el 10% en su versión limpia o el 80% en la del estudiante. El optimizador es AdamW con `lr=1e-05`, calentamiento más coseno, 8 épocas, 500 pasos por época y tamaño de lote 8. La mejor época fue la 7, seleccionada por NCER medio de validación (real y sala).

## Capacidades

- Reconocimiento automático del habla en panyabí para contenido religioso sij (kirtan y paath).
- Transcripción robusta en condiciones de sala de gurdwara (reverberación simulada y real, música de fondo).
- Separación implícita de fuentes: el modelo aprende a aislar la voz sin ejecutar un separador externo en inferencia.
- Mantenimiento del rendimiento en habla limpia de estudio (paath) gracias a la guarda de paath y al *replay*.
- Inferencia compatible con exportación a ONNX y Core ML.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de grabaciones de kirtan en gurdwaras: el modelo está entrenado específicamente para audio con música, reverberación y volumen variable, y en la versión de sala fija reduce el NCER del 23,91% (profesor) al 21,77% (estudiante) en el conjunto oficial de kirtan.
- Generación de subtítulos para vídeos de kirtan: con WER de 3,29% y nCER de 0,75% en el conjunto de desarrollo de kirtan (400 clips de vídeos nunca vistos), es adecuado para subtitulado automático de contenido devocional.
- Digitalización de archivos de paath: el rendimiento en paath de estudio (WER 1,09%, nCER 0,12% en validación de 200 clips) permite transcribir recitaciones grabadas en condiciones controladas con alta fidelidad.
- Aplicaciones móviles o embebidas: la exportación a ONNX y Core ML documentada facilita el despliegue en dispositivos con recursos limitados para transcripción offline de contenido sij.
- Búsqueda y indexación de contenido religioso: la transcripción de kirtan y paath permite construir índices de texto buscable sobre archivos de audio de templos.
- Evaluación de calidad acústica de grabaciones: la diferencia de rendimiento entre la versión real y la de sala fija (nCER 0,75% frente a 10,56% en desarrollo de kirtan) puede usarse para diagnosticar condiciones de grabación.
- Investigación en ASR robusto: el esquema de destilación con profesor limpio y estudiante con audio degradado sirve como referencia metodológica para otros dominios con música y reverberación.

## Benchmarks y rendimiento

Resultados de test (evaluados una vez tras el entrenamiento; profesor = modelo base, estudiante = época 7):

| Conjunto | Clips | Profesor WER / CER / nCER | Estudiante WER / CER / nCER |
|---|---:|---|---|
| Kirtan (oficial) | 677 | 18,43% / 7,77% / 6,53% | 20,00% / 8,68% / 7,45% |
| Kirtan (oficial), versión sala fija | 677 | 48,58% / 25,55% / 23,91% | 44,51% / 23,18% / 21,77% |
| Paath (oficial) | 1.569 | 12,15% / 3,59% / 1,86% | 12,80% / 3,89% / 2,13% |
| Paath (oficial), versión sala fija | 1.569 | 53,11% / 25,31% / 22,69% | 39,49% / 16,74% / 14,45% |
| Música retenida (salidas no vacías) | 81 | 0 | 0 |

Mejor época (7) en desarrollo:

| Conjunto | WER | nCER |
|---|---:|---:|
| Kirtan dev (400 clips) | 3,29% | 0,75% |
| Kirtan dev, versión sala fija | 24,10% | 10,56% |
| Paath val (200 clips) | 1,09% | 0,12% |
| Paath val, versión sala fija | no disponible | 1,35% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 433 millones de parámetros entrenables, la inferencia en precisión completa requeriría del orden de 2–4 GB, pero no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exportación a ONNX y Core ML documentada; compatibilidad con `final/gurbani_512.model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia interna es el modelo base `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`, que actúa como profesor y cuyos resultados se incluyen en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idioma único: solo panyabí (`pa`); no hay soporte multilingüe documentado.
- Riesgo de alucinación en ASR: el modelo puede generar salidas no vacías en audio musical; en el conjunto de música retenida se reportan 0/81 salidas no vacías, pero no se garantiza en otros dominios.
- Degradación en condiciones de sala: el nCER en kirtan con sala fija sube al 10,56% en desarrollo (frente al 0,75% en condiciones reales), lo que indica sensibilidad a la reverberación.
- El conjunto de sala fija es simulado, no grabado en una sala real; los resultados pueden no reflejar condiciones reales de gurdwara.
- El modelo está especializado en contenido religioso sij; su rendimiento en habla general en panyabí no está documentado.
- Tamaño del repositorio de 52,5 GB, lo que puede dificultar el despliegue en entornos con almacenamiento limitado.
- Sin descargas ni interacciones registradas: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-43246-epochs-8-dev-400-heads-base-first-fused-real50
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Plan de entrenamiento y herramientas: repositorio `jsaluja/gurbani-asr-tools` (referenciado en la model card; no se proporciona URL directa).
