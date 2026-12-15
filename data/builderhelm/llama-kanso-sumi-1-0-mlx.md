# BuilderHelm/Llama-Kanso-Sumi-1.0-MLX

## Resumen

Llama Kanso Sumi 1.0 MLX es la conversión a MLX (el framework de Apple para aceleración en GPU de Apple silicon) del modelo Llama Kanso Sumi 1.0, un etiquetador de formato de dictado desarrollado por BuilderHelm para ZenVoice. No es un modelo generativo: es un clasificador por palabra que coloca puntuación, restaura mayúsculas, inserta saltos de frase y párrafo, elimina muletillas y repeticiones, y aplica autocorrecciones habladas sobre la transcripción cruda de voz a texto. Su principio de diseño es que nunca añade palabras nuevas: toda palabra de la salida proviene de la entrada.

El modelo parte de mmBERT-small con cuatro cabezas de clasificación por palabra y cuenta con 141 millones de parámetros, con un vocabulario podado que conserva 129.061 de las 256.000 filas originales. Procesa ventanas de 512 tokens con 64 tokens de solapamiento, lo que permite entradas de longitud arbitraria. El repositorio incluye pesos en 8 bits (99 MB) y en FP16 (185 MB), ambos en safetensors, y está pensado para ejecutarse en local en Macs con Apple silicon.

Su relevancia radica en que resuelve un problema muy concreto de los flujos de dictado en dispositivo: convertir texto ASR sin formato en texto legible sin recurrir a un LLM generativo, con menor coste computacional y sin riesgo de reescritura semántica. Aunque el nombre incluye "Llama" por requisitos de la licencia Llama 3.1 (parte del texto de entrenamiento se generó con Llama 3.1), el modelo no contiene pesos ni código de Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small con cuatro cabezas de clasificación por palabra (token-classification) |
| Parametros totales | 141M (vocabulario podado a 129.061 de 256.000 filas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con 64 tokens de solapamiento; entrada de longitud arbitraria |
| Tipos de cuantizacion | 8 bits affine (group size 64) y FP16; normas, sesgos y cabezas en FP16 |
| Idiomas soportados | Inglés (medido); entrenado con datos sintéticos en español, alemán, francés, portugués, italiano y neerlandés |
| Licencia | MIT (con avisos y licencia Llama 3.1 incluidos) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se construye sobre mmBERT-small, un encoder tipo BERT multilingüe, al que se añaden cuatro cabezas de clasificación por palabra: una para puntuación, una para mayúsculas, una para saltos de frase y párrafo, y una para eliminación de tokens (muletillas, repeticiones y autocorrecciones). Cada palabra se tokeniza de forma independiente sin tokens especiales, con un máximo de 16 subpalabras, y la secuencia se forma como token de inicio más palabras más token de fin (ids 2 y 1). Las ventanas de 512 tokens comparten 64 tokens de solapamiento, y cuando una palabra aparece en dos ventanas se toma aquella en la que queda más lejos del borde.

El entrenamiento emplea los datasets HuggingFaceTB/smoltalk, HuggingFaceFW/fineweb-2 y facebook/voxpopuli, con datos sintéticos para los idiomas distintos del inglés. Parte del texto de entrenamiento fue generado por Llama 3.1, lo que obliga a incluir la licencia de Llama 3.1 en el repositorio. Las decisiones de etiquetado se aplican con umbrales configurables en `thresholds.json` (0,3 para puntuación, mayúsculas, saltos y eliminación) y las eliminaciones pasan siempre por una función de validación (`labels.validated_deletions`) que impide borrar texto protegido como números, URL, rutas de fichero o negaciones salvo que el hablante lo sustituya por otro del mismo tipo.

## Capacidades

- Puntuación: inserta comas, puntos, interrogaciones, exclamaciones, dos puntos y punto y coma tras las palabras, y une palabras con guion.
- Restauración de mayúsculas: inicios de frase, nombres propios y acrónimos.
- Segmentación: divide dictados continuos en frases y párrafos.
- Eliminación de muletillas y repeticiones: quita "um", "you know" y palabras repetidas como "the the".
- Autocorrecciones habladas: aplica expresiones como "monday sorry i meant tuesday" y las convierte en "Tuesday".
- Texto protegido: solo revierte números, URL, rutas o negaciones cuando el hablante los sustituye por otro del mismo tipo.
- Clasificación por palabra (pipeline token-classification) con métricas declaradas de WER y F1.
- Multilingüe en entrenamiento (en, es, de, fr, pt, it, nl), aunque solo el inglés está medido.
- No es un modelo de chat ni de reescritura: no genera palabras nuevas ni mantiene conversaciones.

## Casos de uso

- Dictado en dispositivo en Mac: integrado en una app de dictado como ZenVoice, el modelo formatea la salida cruda del ASR en tiempo real sin enviar audio ni texto a la nube, gracias a que los pesos en 8 bits ocupan 99 MB y corren en la GPU de Apple silicon.
- Corrección de transcripciones de reuniones: aplicado por lotes sobre transcripciones de VoxPopuli o de reuniones internas, restaura puntuación y mayúsculas y elimina muletillas antes de archivar el texto.
- Limpieza de subtítulos y notas de voz: convierte dictados sin puntuar en frases legibles para actas o resúmenes, con segmentación en párrafos que facilita el post-procesado.
- Normalización de comandos de voz: al aplicar autocorrecciones habladas ("send it on monday sorry i meant tuesday"), el texto resultante es apto para alimentar un parser de intenciones o un asistente.
- Preservación de entidades sensibles: al validar eliminaciones, protege números, URL, rutas de fichero y negaciones, lo que lo hace adecuado para dictado de direcciones, importes o rutas de sistema.
- Edición asistida de texto dictado: como paso previo a un editor, aplica puntuación y mayúsculas sin reescribir el contenido, manteniendo la fidelidad literal del hablante.
- Evaluación de calidad ASR: al medir WER y F1 sobre la salida formateada, sirve como componente de referencia en pipelines de evaluación de sistemas de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara métricas de WER y F1 en los metadatos, pero no incluye valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: 99 MB para los pesos en 8 bits y 185 MB en FP16, más el tokenizador (34 MB) y los ficheros de configuración; el consumo total de memoria es muy reducido.
- GPU recomendadas: GPU de Apple silicon (MLX); no se indica soporte para CUDA ni ROCm en esta conversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple silicon; el repositorio indica explícitamente que necesita un Mac con Apple silicon.
- Opciones de despliegue: MLX con los scripts incluidos (`format_mlx.py`, `kanso_mlx.py`, `labels.py`); la versión original Llama Kanso Sumi 1.0 ofrece pesos ONNX y PyTorch para otros entornos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama Kanso Sumi 1.0 MLX | 141M | 512 tokens por ventana, entrada arbitraria | Formateo de dictado (token-classification) | MIT | MLX, safetensors |
| Llama Kanso Sumi 1.0 | 141M | 512 tokens por ventana, entrada arbitraria | Formateo de dictado (token-classification) | MIT | ONNX y PyTorch |
| Llama Kanso Fude 1.0 MLX | no disponible | no disponible | no disponible (modelo hermano) | no disponible | MLX |
| mmBERT-small | no disponible | no disponible | Encoder multilingüe base | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo el inglés está medido; el resto de idiomas (español, alemán, francés, portugués, italiano, neerlandés) se entrenaron con datos sintéticos y su calidad real no está verificada.
- No es un modelo generativo ni de chat: no reescribe, no resume y no añade palabras; usarlo fuera de la tarea de formateo de dictado no es adecuado.
- Riesgo de alucinación bajo en el sentido de inserción de contenido, pero posible en la clasificación: los umbrales de decisión (0,3 por defecto) pueden producir puntuación o mayúsculas incorrectas en entradas ambiguas.
- Las eliminaciones deben aplicarse siempre mediante `labels.validated_deletions`; saltarse esa validación puede borrar números, URL, rutas o negaciones.
- Restricción de plataforma: esta conversión requiere MLX y, por tanto, un Mac con Apple silicon; para otros entornos hay que usar la versión original en ONNX o PyTorch.
- Aviso legal: aunque la licencia es MIT, el repositorio incluye la licencia Llama 3.1 y avisos de atribución por el uso de texto generado con Llama 3.1 en el entrenamiento; deben conservarse en cualquier redistribución.
- El nombre "Llama" puede inducir a confusión: el modelo no contiene pesos ni código de Llama.
- No hay datos publicados de latencia, throughput ni benchmarks numéricos, lo que dificulta estimar su rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Llama-Kanso-Sumi-1.0-MLX
- Modelo original: https://huggingface.co/BuilderHelm/Llama-Kanso-Sumi-1.0
- Modelo hermano: https://huggingface.co/BuilderHelm/Llama-Kanso-Fude-1.0-MLX
- Perfil del autor: https://huggingface.co/BuilderHelm
- ZenVoice: https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- MLX: https://github.com/ml-explore/mlx
- mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
