# cyttic/exp42-ctc-b1-pinkasreal-k3p-seed44

## Resumen

`exp42-ctc-b1-pinkasreal-k3p-seed44` es un modelo de reconocimiento de texto manuscrito (lector CTC) entrenado por el usuario `cyttic` como parte del experimento 42 ("Pinkas pilot"), en la run `b1_k3_s44`. Está afinado desde cero (sin inicialización desde un modelo preentrenado) sobre 83 líneas reales del dataset Pinkas, correspondientes a 3 páginas de adaptación. El objetivo es la transcripción de manuscritos históricos en hebreo que forman parte del corpus Pinkas.

El modelo se distribuye en formato `safetensors` con 87.279.756 parámetros según los metadatos del Hub y un tamaño de repositorio de 0,3 GB. La model card reporta una evaluación en 3 páginas de desarrollo (108 líneas, con estiramiento de contraste y decodificación greedy) con CER de 0,5886 y WER de 1,0421, cifras que indican un modelo en fase experimental y muy lejos de calidad de producción.

Su relevancia es limitada fuera del contexto de investigación: se trata de un checkpoint de una ablación concreta (semilla 44, 3 páginas de adaptación) y la licencia CC-BY-NC-SA-4.0 restringe el uso comercial. Aun así, resulta útil como referencia reproducible para comparar estrategias de adaptación sobre el corpus Pinkas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector CTC (arquitectura base no especificada en la información disponible) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (datos de entrenamiento en hebreo del dataset Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC (Connectionist Temporal Classification), un esquema de reconocimiento de secuencias que evita la necesidad de alineamiento carácter a carácter entre la imagen de la línea manuscrita y la transcripción. La model card no detalla el backbone (tipo de red, capas, dimensión oculta ni si usa atención), por lo que la arquitectura interna concreta no está disponible en la información proporcionada.

El entrenamiento se describe como "finetune from scratch" con la semilla 44, sobre 83 líneas reales del dataset Pinkas extraídas de 3 páginas de adaptación. No se indica el número total de tokens ni la composición completa del dataset de entrenamiento. La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con estiramiento de contraste previo y decodificación greedy, obteniendo CER 0,5886 y WER 1,0421. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HTR) a nivel de línea mediante decodificación CTC.
- Transcripción de manuscritos hebreos del corpus Pinkas (dataset de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).
- Salida de transcripciones evaluables con métricas CER y WER.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general ni tool calling.
- No se documenta soporte multilingüe ni modo de razonamiento explícito.

## Casos de uso

- Investigación en HTR histórico: el modelo sirve como punto de partida reproducible (semilla y configuración documentadas) para estudiar el efecto de adaptar un lector CTC con pocas páginas del corpus Pinkas.
- Ablación de hiperparámetros: al proceder de una run concreta (`b1_k3_s44`), puede compararse frente a otras semillas y configuraciones del mismo experimento 42 para medir varianza de entrenamiento.
- Línea base de bajo coste: con 87,3 M de parámetros y 0,3 GB de pesos, permite ejecutar experimentos de transcripción en una única GPU de consumo sin infraestructura dedicada.
- Evaluación de preprocesado: la model card indica estiramiento de contraste en las páginas de desarrollo, por lo que el modelo es útil para estudiar la sensibilidad del reconocimiento a técnicas de mejora de imagen en manuscritos.
- Docencia y prototipado: sirve para ilustrar el pipeline completo de un lector CTC (entrenamiento, decodificación greedy y cálculo de CER/WER) con datos públicos bajo CC-BY-4.0.
- Filtrado o priorización de líneas en digitalización archivística: aunque su precisión es baja, puede usarse como primer paso para señalar líneas candidatas antes de una revisión humana o de un modelo más grande.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de desarrollo (3 páginas, 108 líneas, estiramiento de contraste, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,5886 | Dev (3 páginas, 108 líneas) |
| WER | 1,0421 | Dev (3 páginas, 108 líneas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,35 GB en FP32 (87,3 M de parámetros a 4 bytes) más el coste de las imágenes de entrada; el repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe con holgura en GPU de consumo (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser un lector CTC específico, no se documenta compatibilidad con vLLM, TGI, Ollama o llama.cpp; el despliegue habitual sería cargar `model.safetensors` con PyTorch en un script propio de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de categoría, el propio experimento 42 incluye otras runs y semillas (por ejemplo, la propia run `b1_k3_s44` frente a otras variantes del mismo autor), pero no se han facilitado sus métricas, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k3p-seed44 | 87,3 M | no disponible | CER 0,5886 (dev) | CC-BY-NC-SA-4.0 |
| Otras runs del experimento 42 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad muy baja: CER de 0,5886 y WER de 1,0421 en desarrollo implican que más de la mitad de los caracteres se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Entrenamiento mínimo: solo 83 líneas reales de 3 páginas de adaptación, lo que favorece un sobreajuste severo y una generalización pobre a otras páginas o estilos de escritura.
- Dependencia del preprocesado: la evaluación usa estiramiento de contraste; sin ese tratamiento el rendimiento puede degradarse aún más.
- Sesgos y dominio: el modelo está circunscrito al corpus Pinkas (manuscritos hebreos históricos); no hay evidencia de funcionamiento fuera de ese dominio ni en otros idiomas.
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- Caveat de datos: el dataset Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que conviene verificar la compatibilidad de licencias en caso de redistribución.
- Ausencia de documentación: no se especifican arquitectura interna, contexto, cuantizaciones ni idiomas soportados, lo que dificulta la reproducibilidad más allá del checkpoint publicado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k3p-seed44
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- Ficheros del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log.
