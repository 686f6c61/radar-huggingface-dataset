# cyttic/exp42-ctc-b1-pinkasreal-k1p

## Resumen

exp42-ctc-b1-pinkasreal-k1p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en un Vision Transformer (ViT) con cabecera CTC, desarrollado por cyttic como parte de un experimento piloto (exp42, run `b1_k1_s42`). El modelo se ha afinado desde cero sobre 12 líneas reales del Pinkas Dataset, un corpus de manuscritos hebreos históricos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019).

Se trata de un modelo de nicho, orientado exclusivamente al reconocimiento de texto manuscrito en documentos históricos, y no a tareas de generación de lenguaje. Su relevancia es experimental: documenta un pipeline de lectura CTC sobre un conjunto de datos muy reducido y con resultados de error elevados (CER 0.7658, WER 1.0276 en el conjunto de desarrollo), lo que lo sitúa en una fase temprana de investigación más que en un estado listo para producción.

Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto que cabe en hardware modesto. La licencia MIT permite uso comercial, aunque la calidad actual del reconocimiento limita seriamente su aplicabilidad práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset de entrenamiento es de manuscritos hebreos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un Vision Transformer (ViT) como extractor de características visuales con una cabecera de Connectionist Temporal Classification (CTC) para la decodificación de secuencias de texto. Este esquema es habitual en OCR de manuscritos, ya que CTC permite alinear secuencias de imagen y texto sin necesidad de segmentación explícita a nivel de carácter.

El entrenamiento se realizó desde cero (finetune from scratch) con semilla 42, sobre 12 líneas reales del Pinkas Dataset correspondientes a 1 página adaptada. El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy. No se dispone de información sobre el número total de tokens de imagen, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización más allá del ajuste de contraste mencionado.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de documentos históricos (líneas de texto).
- Decodificación CTC greedy sobre secuencias de caracteres.
- Procesamiento de páginas con contraste estirado como preprocesado.
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el entrenamiento se limita a manuscritos hebreos del Pinkas Dataset.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en OCR de manuscritos históricos: el modelo sirve como línea base reproducible (semilla 42, run documentado) para experimentos de lectura CTC sobre corpus hebreos, permitiendo comparar variantes de preprocesado y arquitectura.
- Digitalización asistida de archivos Pinkas: puede emplearse como primer paso de transcripción automática de registros comunitarios históricos, siempre con revisión humana dada la tasa de error actual.
- Evaluación de pipelines de preprocesado: al incluir `results.json` y `dev_predictions.tsv`, permite reproducir y comparar el efecto del estiramiento de contraste en la precisión del reconocimiento.
- Docencia y experimentación con CTC: su tamaño compacto (87 M parámetros) y licencia MIT lo hacen adecuado para prácticas sobre alineamiento CTC y ViT en visión por computador.
- Prototipado de lectores de líneas manuscritas: puede integrarse en un pipeline de segmentación de líneas previo para probar la viabilidad de un lector CTC antes de escalar a un corpus mayor.
- Benchmarking de modelos OCR en dominios de bajos recursos: con solo 12 líneas de entrenamiento, es un caso extremo útil para estudiar el comportamiento de ViT+CTC en régimen de datos escasos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.7658 |
| WER (Word Error Rate) | 1.0276 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87 M parámetros en safetensors, repositorio de 0,3 GB); no se dispone de estimaciones para cuantización.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas con al menos 1-2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, etc.).
- Opciones de despliegue: no disponible en la información proporcionada; al ser un modelo ViT+CTC en safetensors, requeriría un script de inferencia propio con PyTorch o Transformers, no siendo directamente compatible con vLLM, llama.cpp u Ollama (orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un experimento piloto de nicho sin benchmarks públicos que permitan una comparación rigurosa con alternativas de OCR de manuscritos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k1p | 87,3 M | no disponible | CER 0.7658 / WER 1.0276 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0.7658 y WER de 1.0276 indican que más de tres cuartas partes de los caracteres se reconocen incorrectamente; no es apto para producción sin revisión humana intensiva.
- Entrenamiento extremadamente limitado: solo 12 líneas de una página, lo que provoca un sobreajuste severo y una generalización prácticamente nula a otras páginas o documentos.
- Sesgo de dominio: entrenado exclusivamente sobre manuscritos hebreos del Pinkas Dataset; no se espera un funcionamiento correcto en otros idiomas, escrituras o estilos caligráficos.
- Riesgo de alucinación de caracteres: la decodificación CTC greedy puede producir secuencias plausibles pero incorrectas, especialmente en zonas de bajo contraste.
- Dependencia del preprocesado: los resultados reportados asumen contraste estirado; sin ese preprocesado el rendimiento puede degradarse aún más.
- Licencia MIT: permite uso comercial, pero la calidad actual hace inviable su explotación comercial directa.
- Caveat para producción: no debe desplegarse como único sistema de transcripción; su uso razonable es experimental o como componente de un pipeline con verificación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k1p
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se dispone de URL directa en la información proporcionada; referencia bibliográfica citada en la model card.
