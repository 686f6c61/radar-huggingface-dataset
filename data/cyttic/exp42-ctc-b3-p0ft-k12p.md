# cyttic/exp42-ctc-b3-p0ft-k12p

## Resumen

exp42-ctc-b3-p0ft-k12p es un modelo de reconocimiento óptico de escritura manuscrita histórica desarrollado por cyttic, publicado en Hugging Face bajo licencia MIT. Se trata de un lector CTC basado en Vision Transformer (ViT) afinado a partir del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado sobre 326 líneas reales del dataset Pinkas (manuscritos hebreos históricos) correspondientes a 12 páginas adaptadas.

El modelo resuelve la transcripción de líneas de texto manuscrito en documentos históricos, un problema relevante para proyectos de digitalización de archivos y humanidades digitales. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a inferencia sobre imágenes de línea de texto.

Los resultados publicados en la model card son modestos: sobre las 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) alcanza un CER de 0,3618 y un WER de 0,8700. Esto lo sitúa como un piloto experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada por imagen de línea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de lector CTC (Connectionist Temporal Classification) con codificador Vision Transformer. La decodificación es greedy sobre la salida CTC, sin modelo de lenguaje externo en esta variante. El checkpoint parte de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y se afina con semilla 42 sobre 326 líneas reales del dataset Pinkas, distribuidas en 12 páginas adaptadas.

Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos hebreos históricos. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos más allá del estiramiento de contraste mencionado en la evaluación. No se reporta uso de RLHF ni DPO, lo cual es coherente con un modelo de reconocimiento de texto y no de generación.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de documentos históricos.
- Transcripción de manuscritos hebreos del corpus Pinkas.
- Salida de secuencia de caracteres mediante decodificación CTC greedy.
- Procesamiento de imágenes con preprocesado de contraste (el pipeline de evaluación aplica contraste estirado).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- Capacidad multilingüe: no documentada; el entrenamiento se limita al dominio del corpus Pinkas.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas de manuscritos del estilo Pinkas, útil para proyectos de preservación documental que necesiten un primer borrador automático de transcripción.
- Investigación en humanidades digitales: permite generar transcripciones preliminares sobre las que un investigador humano revise y corrija, dado el CER de 0,36 reportado.
- Generación de datos de entrenamiento: las predicciones del modelo pueden servir como pseudoetiquetas para ampliar corpus anotados en pipelines de aprendizaje semi-supervisado.
- Evaluación comparativa de lectores CTC: sirve como línea base reproducible (semilla 42, checkpoint público) para comparar nuevas arquitecturas HTR.
- Búsqueda y recuperación documental: una transcripción aproximada permite indexar documentos históricos y habilitar búsqueda por texto sobre colecciones no digitalizadas.
- Prototipado de pipelines OCR/HTR: al ser un modelo compacto de 87 M de parámetros y 0,3 GB, se puede desplegar en entornos con recursos limitados para validar flujos de preprocesado de imagen y decodificación.
- Estudio de robustez frente a preprocesado: la model card documenta el efecto del estiramiento de contraste, lo que permite usarlo para analizar la sensibilidad del reconocimiento a transformaciones de imagen.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3618 |
| WER (Word Error Rate) | 0,8700 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para 87 M de parámetros; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o A100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: inferencia con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k12p | 87,3 M | no disponible | HTR línea (hebreo histórico) | MIT | Hugging Face |
| cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | HTR línea (checkpoint base) | no disponible | Hugging Face |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | HTR genérico | MIT | Hugging Face |

La comparación con TrOCR es orientativa por categoría (HTR basado en transformer), pero no se dispone de resultados de benchmarks comparables entre ambos en la información proporcionada. No se han identificado otras alternativas específicas para manuscritos hebreos del corpus Pinkas en la información disponible.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3618 y WER de 0,8700 sobre solo 108 líneas de desarrollo indican una calidad de transcripción baja para uso directo en producción.
- Conjunto de evaluación muy reducido (3 páginas), por lo que las métricas tienen alta varianza y no son representativas de un uso generalizado.
- Entrenado sobre un dominio muy estrecho (326 líneas del corpus Pinkas); probablemente no generaliza a otros manuscritos, escritores o idiomas.
- Dependencia del preprocesado: los resultados reportados usan contraste estirado; sin ese preprocesado el rendimiento puede degradarse.
- Riesgo de alucinación de caracteres inherente a la decodificación CTC greedy, sin modelo de lenguaje que corrija secuencias improbables.
- Idiomas soportados no documentados; no se garantiza funcionamiento fuera del hebreo histórico.
- Licencia MIT permite uso comercial, pero el dataset de origen (Pinkas, CC-BY-4.0) impone obligaciones de atribución que conviene verificar antes de redistribuir derivados.
- No hay información sobre sesgos específicos ni sobre evaluación ética del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k12p
- Checkpoint base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; el enlace directo a Zenodo no está disponible en la información proporcionada.
