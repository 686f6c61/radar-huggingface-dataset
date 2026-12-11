# AtharvIITB/meow-decoder

## Resumen

meow-decoder es un conjunto de cabezas clasificadoras de regresión logística multinomial que convierten el embedding acústico de un maullido en la situación más probable del gato: esperar comida, disfrutar de atención o estar estresado en un lugar nuevo. Lo desarrolla AtharvIITB (IIT Bombay) y se publica como complemento del paquete de código `meow-decoder`, que descarga automáticamente los pesos. No es un modelo de lenguaje ni un transformer generativo: son matrices NumPy de pequeño tamaño (440 embeddings de entrenamiento) que operan sobre la salida de un codificador de audio congelado.

Su relevancia es acotada y muy específica: demuestra un flujo de clasificación bioacústica de bajo coste computacional sobre el dataset CatMeows, con evaluación honesta mediante validación cruzada de 5 folds agrupada por gato. La model card documenta de forma explícita que el rendimiento cae drásticamente fuera del dominio de entrenamiento (14% de acierto en grabaciones reales de internet), lo que lo convierte en un caso de estudio sobre generalización y calibración más que en una herramienta lista para producción.

El modelo no soporta texto, visión ni tool calling. Su ámbito es exclusivamente la clasificación de audio de maullidos en tres clases, con licencias mixtas que condicionan el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial (softmax) sobre embeddings de audio congelados; dos variantes de encoder (BEATs y AST) |
| Parametros totales | No disponible (cabezas lineales sobre vectores de embedding; el repo ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de audio de un solo maullido; audio de entrenamiento a 8 kHz) |
| Tipos de cuantizacion | No disponible (pesos en NumPy float, sin cuantización publicada) |
| Idiomas soportados | No disponible (clasificación de audio, no lingüística) |
| Licencia | Mixta: `beats.npz` bajo CC BY-NC-SA 4.0 (hereda del encoder Earth Species Project); `ast.npz` bajo CC BY 4.0 (hereda del dataset CatMeows) |
| Formato de pesos | Arrays NumPy en `.npz` sin pickle (`classes`, `mean`, `scale`, `coef`, `intercept`, `X`, `y`, `cats`, `train_only`) |

## Arquitectura y entrenamiento

Cada cabeza es una regresión logística multinomial que estandariza el embedding de entrada (media y escala guardadas en el propio `.npz`) y aplica una transformación softmax sobre tres clases. La variante `beats.npz` usa el encoder `esp_aves2_sl_beats_all` de Earth Species Project; la variante `ast.npz` usa un Audio Spectrogram Transformer de MIT afinado sobre AudioSet. El encoder permanece congelado y solo se entrena la capa lineal final.

Los datos de entrenamiento provienen del dataset CatMeows (Ludovico et al., 2020): 440 maullidos de 21 gatos de raza Maine Coon y European Shorthair, bajo licencia CC BY 4.0. El audio está muestreado a 8 kHz, por lo que no contiene información por encima de 4 kHz. La evaluación se realiza con validación cruzada de 5 folds agrupada por gato completo (`splits.json`), de modo que ningún maullido de test proviene de un gato visto en entrenamiento. No se documenta uso de RLHF, DPO ni aumentación de datos activa en esta release (`train_only` no marca copias aumentadas).

## Capacidades

- Clasificación de maullidos en tres situaciones: espera de comida, disfrute de atención y estrés en entorno nuevo.
- Predicción con probabilidades calibradas (error de calibración de 2.2% en `beats.npz` y 4.7% en `ast.npz`).
- Reajuste con los maullidos propios de un gato concreto: los arrays `X`, `y` y `cats` se incluyen para permitir refit local.
- Ejecución de benchmark reproducible sin audio ni modelos de audio: `meow benchmark --from-weights`.
- API Python simple: `Decoder("beats").predict("meow.wav")["results"]`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión ni audio general.

## Casos de uso

- Clasificación de estado de ánimo felino en aplicaciones de consumo: integrar el paquete `meow-decoder` en una app móvil o web para etiquetar maullidos grabados por el usuario en una de las tres categorías, aceptando la tasa de acierto del 65.9% en gatos no vistos.
- Reajuste personalizado por mascota: usar los arrays `X`, `y` y `cats` incluidos para reentrenar la cabeza con grabaciones del gato del usuario, aprovechando que el modelo está pensado para refit local una vez el gato está "enseñado".
- Investigación en bioacústica comparada: emplear las cabezas como línea base reproducible sobre CatMeows para comparar nuevos encoders de audio en una tarea de clasificación de emociones animales con evaluación agrupada por individuo.
- Docencia y demostración de calibración: usar el error de calibración documentado (2.2% y 4.7%) y la caída de rendimiento fuera de dominio (14% en grabaciones de internet) como caso práctico de evaluación honesta y sesgo de dataset.
- Prototipado de pipelines de audio de bajo coste: desplegar la inferencia en CPU sin GPU, ya que las cabezas son lineales y el encoder puede ejecutarse en hardware modesto.
- Análisis de grabaciones de refugios o colonias felinas: clasificar de forma preliminar llamadas de solicitud de comida o estrés, siempre con supervisión humana y sin uso diagnóstico.

## Benchmarks y rendimiento

Resultados de la model card (validación cruzada de 5 folds agrupada por gato; intervalo del 95% por remuestreo de gatos):

| Metrica | `beats.npz` | `ast.npz` | Baseline (clase mayoritaria) |
|---|---|---|---|
| Primer acierto (gatos no vistos) | 65.9% (57–74%) | 61.8% (52–72%) | 50.2% |
| Top dos | 89.1% | 84.1% | No disponible |
| Macro recall | 58.1% | 53.2% | 33% |
| Error de calibración | 2.2% | 4.7% | No disponible |

En 58 maullidos reales de Wikimedia Commons y Freesound (45 subidores), `beats.npz` acertó el primer intento el 14% de las veces y clasificó como "comida" solo 2 de 48 maullidos de solicitud de comida. La heurística basada en el contorno de tono (`pitch.npz`, incluida en el paquete desde v0.5.0) alcanzó el 45% en 55 maullidos reales.

## Requisitos de hardware

- VRAM para las cabezas: despreciable (arrays NumPy de pocos kilobytes); el coste real está en el encoder de audio.
- VRAM para el encoder BEATs o AST: no especificada en la información disponible; típicamente requiere GPU para inferencia por lotes, aunque puede ejecutarse en CPU con latencia mayor.
- GPU recomendadas: no disponibles en la documentación; el paquete está diseñado para ejecutarse sin modelos de audio en el modo `--from-weights`.
- Cabe en GPU de consumo: sí para las cabezas; el encoder depende de su tamaño, no documentado aquí.
- Opciones de despliegue: paquete Python `meow-decoder` (PyPI/GitHub); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| meow-decoder (`beats.npz`) | Clasificación de maullidos (3 clases) | Cabezas lineales | No aplica | 65.9% primer acierto en CV por gato | CC BY-NC-SA 4.0 | Hugging Face + GitHub |
| meow-decoder (`ast.npz`) | Clasificación de maullidos (3 clases) | Cabezas lineales | No aplica | 61.8% primer acierto en CV por gato | CC BY 4.0 | Hugging Face + GitHub |
| Heurística `pitch.npz` (mismo paquete) | Clasificación por contorno de tono | Reglas | No aplica | 45% en 55 maullidos reales | Incluida en el paquete | Dentro de `meow-decoder` v0.5.0+ |

No se dispone de información sobre otros modelos públicos comparables de clasificación de maullidos en la documentación proporcionada.

## Limitaciones y advertencias

- Solo distingue tres situaciones; no detecta dolor ni enfermedad.
- Entrenado con gatos de un único dataset (Maine Coon y European Shorthair); otras razas o gatos callejeros pueden sonar distinto.
- El rendimiento cae drásticamente fuera de dominio: 14% de acierto en grabaciones reales de internet frente al 65.9% en validación cruzada.
- Benchmark pequeño: solo 21 gatos, con intervalos de confianza amplios (57–74%).
- Audio de entrenamiento a 8 kHz: no se captura información por encima de 4 kHz.
- Licencia mixta: `beats.npz` es CC BY-NC-SA 4.0, lo que restringe el uso comercial; `ast.npz` es CC BY 4.0. Verificar la licencia del encoder subyacente antes de cualquier despliegue.
- No apto para diagnóstico veterinario ni para decisiones automatizadas sobre el bienestar animal sin supervisión humana.
- Riesgo de falsos positivos y negativos en clases minoritarias (macro recall del 58.1% en el mejor caso).

## Enlaces

- Hugging Face: https://huggingface.co/AtharvIITB/meow-decoder
- Repositorio de código: https://github.com/ATHARV-IIT-BOMBAY/meow-decoder
- Dataset CatMeows (Ludovico et al., 2020): https://zenodo.org/records/4008297
