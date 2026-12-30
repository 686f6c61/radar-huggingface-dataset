# AliMa83/FaPunct

## Resumen

FaPunct es un modelo de etiquetado de tokens (token classification) basado en BERT, disponible en Hugging Face como `AliMa83/FaPunct`, desarrollado por AliMa83. Su funcion es la restauracion de puntuacion en persa: inserta signos despues de palabras en texto sin puntuar, prediciendo entre seis etiquetas (NONE, coma, punto, interrogacion, exclamacion, dos puntos y punto y coma). Esta orientado a un problema concreto y frecuente en pipelines de ASR, OCR o texto historico, donde la salida llega sin puntuacion.

El modelo es un fine-tune de sbunlp/fabert (SBU NLP Lab) con 123,85 millones de parametros totales y checkpoint en formato safetensors dentro de la libreria `transformers`. Se entreno sobre el dataset PersianPunc (MohammadJRanjbar/PersianPunc) con los embeddings y la primera capa congelados, y reporta un micro F1 del 87,02 % sobre 1.000 ejemplos de test oficiales considerando las seis clases de puntuacion.

Es relevante para desarrolladores que construyen aplicaciones en persa, porque las alternativas publicas para esta tarea son escasas y FaPunct incluye un wrapper Python con inferencia por ventanas solapadas de 128 tokens, lo que facilita su integracion directa en pipelines de procesamiento de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia FaBERT de SBU NLP Lab), 12 capas |
| Parametros totales | 123.856.135 |
| Parametros activos | no disponible (denso) |
| Longitud de contexto | 128 tokens por ventana, con 16 tokens de solapamiento en el wrapper |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa (fa) |
| Licencia | no disponible (codigo del wrapper en MIT; pesos sin licencia declarada) |
| Formato de pesos | safetensors (checkpoint `transformers`) |

## Arquitectura y entrenamiento

FaPunct reutiliza las doce capas de SBU FaBERT (Masumi et al., 2025) y anade un clasificador de tokens nuevo para cada tamano entrenado. Los embeddings y la primera capa se mantuvieron congelados durante el fine-tune. El modelo etiqueta palabras (clasificacion de token a nivel de palabra) entre NONE, coma, punto, interrogacion, exclamacion, dos puntos y punto y coma.

El entrenamiento se realizo durante una epoca sobre subconjuntos anidados de 792.771 filas retenidas tras normalizar texto, derivar etiquetas a nivel de palabra y eliminar filas vacias y coincidencias exactas o aproximadas con el conjunto de retencion. Se uso semilla 482 y tamano de lote 32, con seleccion de checkpoint sobre datos de desarrollo. El run completo alcanzo un micro F1 del 87,95 % sobre 9.997 ejemplos de validacion, frente al 86,07 % con 50.000 filas y el 87,20 % con 200.000.

## Capacidades

- Restauracion de puntuacion en texto persa sin puntuar, con seis etiquetas de salida.
- Clasificacion de tokens a nivel de palabra mediante forward pass de BERT.
- Preserva la ortografia y los espacios en blanco del texto original.
- Inferencia por ventanas solapadas de 128 tokens con 16 tokens de contexto en el wrapper incluido.
- Ejecucion en CPU o GPU (`device="cuda"`).
- No soporta tool calling, generacion de texto libre, vision ni audio.
- No corrige de forma fiable puntuacion existente ni infiere pausas a partir de audio.

## Casos de uso

- Postprocesado de transcripciones ASR en persa: las salidas de motores de reconocimiento de voz llegan sin signos y FaPunct inserta comas, puntos e interrogaciones para que el texto sea legible antes de mostrarlo al usuario.
- Restauracion de texto OCR: documentos escaneados o fotografias de texto persa suelen perder la puntuacion; FaPunct la reconstruye tras el reconocimiento, mejorando la calidad del corpus resultante.
- Preparacion de corpus para entrenamiento de LLM: textos historicos o digitalizados sin puntuar se pueden puntuar de forma masiva para mejorar la segmentacion de frases antes de la tokenizacion.
- Subtitulacion y transcripcion automatica: la insercion de signos mejora la legibilidad de subtitulos generados desde pistas de audio en aplicaciones de video.
- Limpieza de bases de datos de texto: normalizacion de campos de texto libre (formularios, comentarios, correos) en aplicaciones persas antes de analitica o indexado.
- Sistemas de lectura de pantalla y accesibilidad: agregar puntuacion a contenido sin puntuar mejora la cadencia y comprension de la lectura en voz alta para usuarios con discapacidad visual.
- Procesamiento de chats y mensajes: los mensajes en persa suelen carecer de puntuacion; FaPunct permite reconstruir el texto para busqueda, resumen o clasificacion posterior.

## Benchmarks y rendimiento

Resultados sobre los 1.000 ejemplos del test oficial de PersianPunc, segun la model card:

| Metrica | Valor |
|---|---:|
| Micro F1 (seis marcas) | 87,02 % |
| Micro F1 de puntuacion (cuatro marcas) | 87,95 % |
| Precision (cuatro marcas) | 88,43 % |
| Recall (cuatro marcas) | 87,47 % |
| Macro F1 de puntuacion (cuatro marcas) | 90,20 % |
| Coincidencia exacta de frase | 61,20 % |
| Precision por palabra incluyendo NONE | 97,31 % |

La evaluacion de cuatro marcas cuenta coma, punto, interrogacion y dos puntos, mapeando exclamacion y punto y coma a NONE. El punto y coma es la clase mas dificil, con solo 33 ocurrencias de referencia en el test. En validacion, el run de entrenamiento completo reporta 87,95 % de micro F1 sobre 9.997 ejemplos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,5 GB de pesos (123,86 M de parametros), mas activaciones, lo que en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En fp16/bf16 el checkpoint ronda los 0,25 GB, por lo que cabe en GPU consumer muy basicas (GTX 1050 Ti, RTX 3060, RTX 4090) y en CPU.
- GPU recomendadas: cualquier A100, H100, RTX 4090, RTX 3080 o incluso una CPU moderna para lotes pequenos; el modelo es pequeno y la latencia vendra dominada por el preprocesado por ventanas.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` (recomendado junto al wrapper `fapunct`), endpoint de inferencia de Hugging Face (compatible con `endpoints_compatible`), y en general cualquier stack que cargue BERT (ONNX Runtime, TorchServe).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Por categoria, FaPunct se situa junto a otros modelos de restauracion de puntuacion basados en BERT multilingue o en modelos encoders para persa, pero no hay datos verificables de sus parametros, contexto o resultados en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Resultados |
|---|---|---|---|---|
| FaPunct (AliMa83) | 123,86 M | 128 tokens/ventana | no disponible | 87,02 % micro F1 (6 marcas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada para los pesos: el checkpoint fine-tunea sbunlp/fabert y la model card indica que el repositorio upstream no especifica una licencia independiente de pesos ni de tokenizador; solo el wrapper Python tiene licencia MIT (LICENSE-CODE). No hay afirmacion de derechos de redistribucion fuera del Hub.
- El dataset PersianPunc se publica bajo CC BY 4.0, con atribucion a Ranjbar Kalahroodi, Faili y Shakery.
- Riesgo de alucinacion: el modelo no infiere pausas desde audio ni corrige puntuacion existente de forma fiable; puede insertar signos incorrectos en generos atipicos.
- Resultados dependientes del genero textual, las decisiones de anotacion y la segmentacion; la coincidencia exacta de frase es del 61,20 %, lo que limita aplicaciones que requieran puntuacion muy fiel.
- Clases raras (punto y coma, exclamacion) tienen poca evidencia en el test (33 ocurrencias de punto y coma), por lo que su rendimiento es menos fiable.
- El test no mide rendimiento en ASR en vivo, y la superposicion del entrenamiento upstream es desconocida.
- La longitud de contexto de 128 tokens obliga a trocear textos largos con ventanas solapadas, lo que puede introducir discontinuidades en las fronteras de ventana.
- Un pipeline generico de token-classification puede producir etiquetas distintas de las del wrapper incluido.
- El modelo es exclusivamente persa; no se evalua transferencia a otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AliMa83/FaPunct
- Modelo base FaBERT: https://huggingface.co/sbunlp/fabert
- Repositorio upstream de FaBERT (revision concreta): https://huggingface.co/sbunlp/fabert/tree/4cad2850ab81452041924fad29010ec0361322b6
- Dataset PersianPunc: https://huggingface.co/datasets/MohammadJRanjbar/PersianPunc
- Articulo de Masumi et al., 2025: https://aclanthology.org/2025.wnut-1.10/
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Terminos de servicio de Hugging Face: https://huggingface.co/terms-of-service
