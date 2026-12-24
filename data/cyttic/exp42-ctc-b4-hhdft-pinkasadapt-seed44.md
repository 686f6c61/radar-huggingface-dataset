# cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed44

## Resumen
exp42-ctc-b4-hhdft-pinkasadapt-seed44 es un modelo especializado en reconocimiento de texto manuscrito (OCR/HWR) sobre documentos hebreos históricos del corpus Pinkas, entrenado por el usuario cyttic. Se trata de un ajuste fino (finetune) del modelo `cyttic/optionb-hhdonly-ctc-s42` con semilla 44, orientado a la lectura de líneas mediante un cabezal CTC ("vit CTC reader"). El entrenamiento utiliza 564 líneas reales del corpus Pinkas correspondientes a 18 páginas de adaptación.

El modelo tiene 87.279.756 parámetros y un repositorio de 0,3 GB en formato safetensors. Su relevancia es acotada: es un experimento de investigación reproducible sobre adaptación de dominio en OCR histórico, no un modelo de propósito general. La model card reporta métricas de validación sobre 3 páginas (108 líneas, con contraste estirado y decodificación greedy): CER 0,3639 y WER 0,8907.

No se dispone de información sobre arquitectura interna detallada, datos de preentrenamiento ni capacidades más allá de la transcripción de líneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT con cabezal CTC (según model card: "vit CTC reader"); detalles internos no disponibles |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (corpus Pinkas en hebreo histórico, no declarado en metadatos) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La model card describe el modelo como un "vit CTC reader", es decir, un Vision Transformer acoplado a un cabezal de Connectionist Temporal Classification para transcripción de secuencias de texto a partir de imágenes de líneas. El modelo parte de `cyttic/optionb-hhdonly-ctc-s42` y se ajusta con 564 líneas reales del corpus Pinkas procedentes de 18 páginas de adaptación, con semilla 44 (run `b4_k18_s44`).

No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni el uso de técnicas de alineamiento como RLHF o DPO, que no aplican a un modelo CTC de reconocimiento. La innovación destacable es el propio esquema de adaptación de dominio sobre líneas reales de un corpus histórico concreto, con evaluación en 3 páginas de desarrollo (108 líneas) usando estiramiento de contraste y decodificación greedy.

## Capacidades
- Reconocimiento de texto manuscrito (HWR) a nivel de línea sobre imágenes de documentos históricos del corpus Pinkas.
- Transcripción con decodificación CTC greedy.
- Ajuste específico a un dominio documental: 18 páginas de adaptación del corpus Pinkas.
- No se declaran capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso
- Digitalización de registros históricos judíos (Pinkas): el modelo transcribe líneas manuscritas de páginas escaneadas del corpus Pinkas, facilitando la indexación y búsqueda de contenido en archivos comunitarios.
- Investigación en OCR histórico: sirve como punto de partida reproducible (semilla y configuración documentadas) para experimentos de adaptación de dominio en reconocimiento de escritura manuscrita.
- Evaluación comparativa de estrategias de adaptación: al derivar de `optionb-hhdonly-ctc-s42`, permite medir el efecto de ajustar con 564 líneas reales frente al modelo base.
- Pipeline de transcripción asistida para archiveros: combinado con un detector de líneas previo, puede generar transcripciones preliminares que un humano revisa, dado el CER de 0,36.
- Generación de datos etiquetados: las predicciones (`dev_predictions.tsv`) pueden usarse para analizar errores sistemáticos y priorizar correcciones en el corpus.
- Prototipos de lectura de documentos con contraste degradado: el modelo se evaluó con estiramiento de contraste, por lo que es adecuado para escaneos de baja calidad que requieran preprocesado de contraste.
- Línea base en proyectos de humanidades digitales: referencia cuantitativa (CER/WER) para comparar modelos CTC sobre el mismo conjunto de desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,3639 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,8907 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y estos no resultan aplicables a un modelo CTC de OCR.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros en safetensors (0,3 GB de repo), la inferencia en fp32 ocuparía aproximadamente 350 MB de pesos, más activaciones de las imágenes de entrada.
- GPU recomendadas: no disponibles; por tamaño, cabe en GPUs de consumo (por ejemplo, RTX 3060, RTX 4090) y en GPUs de servidor (A100, H100) sin problema de memoria.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (87,3 M de parámetros).
- Opciones de despliegue: no se documentan; al estar en safetensors y ser un modelo propio de ViT+CTC, requeriría cargarlo con la librería de entrenamiento del autor (no especificada). No hay GGUF ni integración declarada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b4-hhdft-pinkasadapt-seed44 | 87,3 M | no disponible | CER 0,3639 / WER 0,8907 (dev, 108 líneas) | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| cyttic/optionb-hhdonly-ctc-s42 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HWR sobre Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir igual; no apta para productos comerciales sin autorización.
- Rendimiento moderado: CER 0,3639 y WER 0,8907 sobre 108 líneas de desarrollo indican una tasa de error alta; las transcripciones requieren revisión humana.
- Evaluación muy reducida: solo 3 páginas de desarrollo, lo que limita la fiabilidad estadística de las métricas.
- Dominio muy estrecho: entrenado con 564 líneas de 18 páginas del corpus Pinkas; probable degradación fuera de ese estilo de escritura o de otros documentos.
- Dependencia de preprocesado: la evaluación se realizó con contraste estirado; sin ese preprocesado el rendimiento puede variar.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe.
- No hay información sobre el formato de entrada exacto (resolución, normalización) ni sobre la tokenización de salida, lo que dificulta la reproducción.
- Riesgo de alucinación en el sentido de inserciones o sustituciones de caracteres propia de los modelos CTC, no de generación libre.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed44
- Modelo base: https://huggingface.co/cyttic/optionb-hhdonly-ctc-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
