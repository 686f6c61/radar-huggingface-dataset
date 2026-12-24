# nayeshdaggula/DinoVaani-VITS

## Resumen

DinoVaani-VITS (variante "Anjali", fase 1) es un modelo de síntesis de voz (text-to-speech) entrenado con la arquitectura VITS, publicado por el usuario nayeshdaggula en Hugging Face. El modelo se orienta a la síntesis de voz en télugu (código de idioma `te`) y se distribuye como un repositorio PyTorch de 158,7 GB, lo que sugiere la inclusión de múltiples checkpoints intermedios y muestras de audio junto a los pesos finales.

La model card documenta un entrenamiento desde inicialización aleatoria hasta el paso 100.000, con métricas de pérdida de mel (0,3853), KL (1,7138) y duración (0,2592) en el punto final, además de una velocidad de entrenamiento de 2,07 pasos por segundo y un coste estimado de 402 créditos de cómputo (8,73 h × 46). El autor señala que la primera comprobación de inteligibilidad se produjo aproximadamente entre los pasos 30.000 y 50.000.

El proyecto se encuentra en fase temprana de desarrollo y no proporciona información sobre arquitectura detallada, licencia ni cuantizaciones; por tanto, su utilidad práctica actual es limitada y debe evaluarse con las precauciones habituales para modelos experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech basado en VAE condicional con modelado de duración) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | télugu (`te`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (repo de 158,7 GB; se asume checkpoints `.pt`/`.pth`, no confirmado) |

## Arquitectura y entrenamiento

El modelo sigue la familia de arquitecturas VITS, un modelo generativo de extremo a extremo para síntesis de voz que combina un codificador de texto, un módulo de predicción de duración y un decodificador basado en flujo normalizador con muestreo adversarial condicional. Las métricas de entrenamiento publicadas (pérdida de mel, KL y duración) son las habituales en este tipo de sistemas.

El entrenamiento parte de inicialización aleatoria y alcanza los 100.000 pasos, con una velocidad de 2,07 pasos por segundo y un registro de pérdidas cada 5 minutos entre los pasos 75.000 y 99.350. La pérdida de mel oscila en torno a 0,36–0,40 en la última fase, y la pérdida KL varía entre 1,51 y 2,06, lo que indica cierta inestabilidad en la regularización latente durante el tramo final. No se detalla el corpus de entrenamiento, el número de tokens ni si se aplicó algún tipo de ajuste posterior.

## Capacidades

- Síntesis de voz (text-to-speech) en télugu.
- Generación de audio a partir de texto, con predicción explícita de duración.
- Muestras de audio de evaluación publicadas para oraciones de entrenamiento, conjuntos reservados y un prompt fijo.
- No consta soporte de control de estilo, emoción ni locutor múltiple.
- No consta soporte multilingüe (solo `te`).
- No consta integración con tool calling, agentes ni otras capacidades conversacionales, por tratarse de un modelo TTS.

## Casos de uso

- Locución sintética en télugu para contenidos divulgativos: el modelo puede generar audio a partir de texto en télugu, útil para vídeos, pódcast o audiolibros de nicho.
- Accesibilidad para invidentes: lectura en voz alta de documentos en télugu, siempre que la calidad de la fase actual se valide en producción.
- Sistemas de asistencia telefónica para comunidades télugu: generación de respuestas pregrabadas dinámicamente a partir de plantillas de texto.
- Prototipado experimental de TTS: sirve como base para investigadores que quieran reproducir o ampliar un pipeline VITS en un idioma de bajos recursos.
- Aplicaciones de aprendizaje de idiomas: generación de material auditivo en télugu para ejercicios de pronunciación.
- Integración en pipelines de audio bajo demanda: al estar en PyTorch, puede envolverse en un servicio de inferencia propio, aunque la ausencia de cuantizaciones documentadas complica el despliegue ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (mel, KL y duración) y una velocidad de entrenamiento de 2,07 pasos por segundo; no hay comparaciones con otros sistemas TTS ni evaluaciones perceptuales (MOS).

## Requisitos de hardware

- No se especifica el tamaño exacto de parámetros en la model card; el repositorio ocupa 158,7 GB por la acumulación de checkpoints y muestras.
- VRAM estimada para inferencia: no disponible (depende del checkpoint concreto seleccionado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; los modelos VITS suelen caber en GPUs de gama media, pero la ausencia de detalle de parámetros impide confirmarlo.
- Opciones de despliegue: no documentadas. Por la arquitectura VITS se podría integrar en servicios TTS personalizados, pero no hay instrucciones de despliegue (vLLM, TGI, Ollama o llama.cpp no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| DinoVaani-VITS | VITS | Télugu | no disponible | Hugging Face (repo 158,7 GB) |
| Coqui TTS | VITS y otras | Multilingüe | MPL 2.0 (según versión) | Hugging Face y GitHub |
| MMS-TTS (Meta) | VITS (variante) | Multilingüe (incluye `tel`) | CC-BY-NC 4.0 | Hugging Face |

La comparación se basa en categorías conocidas de modelos TTS; la información disponible de DinoVaani-VITS no incluye benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo en fase 1 y experimental: las propias notas del autor indican que la inteligibilidad no se comprobó hasta los pasos 30.000–50.000 y que el entrenamiento se detuvo con 0,1 h restante.
- Inestabilidad de la pérdida KL en la fase final (variaciones entre 1,51 y 2,06), lo que puede afectar a la calidad del audio.
- Licencia no especificada: sin licencia explícita no se debe asumir uso comercial permitido; hay riesgo legal en producción.
- Idiomas limitados al télugu; no sirve para otros idiomas sin reentrenamiento.
- Tamaño del repositorio (158,7 GB) desproporcionado por la acumulación de checkpoints y muestras; hay que seleccionar cuidadosamente qué ficheros descargar.
- No hay información sobre sesgos, ni evaluación perceptual objetiva (MOS) ni subjetiva.
- No se dispone de cuantizaciones ni formato GGUF documentado, lo que dificulta el despliegue en entornos ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/nayeshdaggula/DinoVaani-VITS
- Muestras de audio: `samples/step0100000-0.wav` a `samples/step0100000-4.wav` dentro del repositorio
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
