# cyttic/exp42-ctc-b3-p0ft-k1p-seed43

## Resumen

exp42-ctc-b3-p0ft-k1p-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) especializado en texto histórico hebreo, concretamente en las anotaciones del *Pinkas* (registros comunitarios manuscritos de la diáspora judía). Lo desarrolla el usuario cyttic y se publica bajo licencia MIT. El modelo parte de un checkpoint previo (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`) y se ha afinado sobre 12 líneas reales del corpus Pinkas, con un ajuste de página de adaptación.

Técnicamente es un lector CTC basado en Vision Transformer (ViT) con 87.279.756 parámetros, es decir, aproximadamente 87,3 millones. El repositorio ocupa 0,3 GB y contiene pesos en formato safetensors. Es un experimento de investigación (run `b3_k1_s43`, seed 43) más que un modelo de producción: no declara idiomas soportados ni pipeline en la ficha de Hugging Face, y sus métricas de validación son modestas.

Su relevancia es acotada pero concreta: sirve como pieza de un pipeline experimental de lectura de manuscritos históricos, y su interés radica en documentar el efecto de un finetune muy ligero (12 líneas) sobre un modelo base ya entrenado en dominio histórico. No es un modelo de propósito general ni compite con LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible en la ficha; por el dominio del dataset, hebreo histórico manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC construido sobre un Vision Transformer: la imagen de la línea manuscrita se procesa con el encoder ViT y una cabeza de clasificación CTC emite la secuencia de caracteres sin necesidad de alineación explícita. El checkpoint publicado es un finetune del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, que a su vez parece entrenado sobre datos históricos (human10bi, geometría hhd, generación con LLM).

El ajuste de este run concreto (`b3_k1_s43`) se realizó con seed 43 sobre 12 líneas reales del corpus Pinkas, con 1 página de adaptación. El autor reporta métricas de validación sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy): CER 0,5920 y WER 1,0283. El corpus de datos procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se detalla el número total de tokens ni la composición completa del dataset de preentrenamiento en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos (transcripción carácter a carácter mediante CTC).
- Especialización en escritura hebrea histórica del corpus Pinkas.
- Funciona como lector de línea completa, no como detector ni segmentador de layout.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe más allá del dominio de entrenamiento.
- No se documentan modos de razonamiento, visión general, audio ni otras capacidades.

## Casos de uso

- Transcripción asistida de registros comunitarios históricos: el modelo puede generar transcripciones preliminares de líneas de un Pinkas que luego un paleógrafo revisa y corrige, reduciendo el trabajo manual de tecleo.
- Investigación en humanidades digitales: sirve como componente de un pipeline de digitalización de manuscritos hebreos para generar corpus anotados de forma semiautomática.
- Evaluación de estrategias de finetune ligero: al ser un experimento con solo 12 líneas de adaptación, es útil para estudiar cuánto mejora un modelo base histórico con muy pocos datos reales.
- Reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite replicar y auditar el run.
- Punto de partida para nuevos finetunes: al estar bajo MIT y en safetensors, se puede reentrenar sobre otros subconjuntos del Pinkas o manuscritos similares.
- Docencia y prototipado en OCR histórico: sirve como ejemplo funcional de lector CTC con ViT para cursos o pruebas de concepto, siempre con expectativas ajustadas por su CER elevado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, contraste estirado) | 0,5920 | 3 páginas de desarrollo, 108 líneas |
| WER (greedy, contraste estirado) | 1,0283 | 3 páginas de desarrollo, 108 líneas |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros en fp32, los pesos ocupan unos 0,35 GB; en fp16, unos 0,17 GB. La VRAM real depende del tamaño de imagen de entrada y del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp32; una RTX 3060 o superior es holgada.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: PyTorch con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión CTC de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k1p-seed43 | 87,3 M | no aplica | CER 0,5920 / WER 1,0283 en dev | MIT | Hugging Face |
| cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Modelos OCR históricos generales (p. ej. Kraken, Transkribus) | no disponible | no aplica | no disponible | variable | repositorios propios |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Métricas de validación débiles: CER 0,5920 y WER 1,0283 indican que la transcripción es muy imperfecta y requiere corrección humana.
- Entrenamiento con muy pocos datos (12 líneas reales), lo que limita la generalización a otras páginas, manos o estilos.
- Dominio muy restringido: escritura hebrea histórica del corpus Pinkas; no se espera buen rendimiento fuera de ese dominio.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus histórico puede heredar particularidades de las manos y convenciones de los escribas representados.
- Riesgo de alucinación en el sentido de inserciones o sustituciones de caracteres plausibles pero incorrectas, habitual en decodificación CTC con modelos poco afinados.
- Licencia MIT: permite uso comercial, pero el corpus de origen (Pinkas Dataset) es CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución de los datos.
- No hay información sobre idiomas soportados ni pipeline declarado en Hugging Face; el uso en producción requeriría validación propia.
- El modelo es un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k1p-seed43
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada
