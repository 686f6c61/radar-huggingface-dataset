# hfmlsoc/ncii-prompt-guard-3c

## Resumen

ncii-prompt-guard-3c es un clasificador de texto de 268 millones de parámetros desarrollado por Yacine Jernite y Margaret Mitchell (publicado bajo la organización hfmlsoc) que puntúa prompts de edición de imagen y vídeo según su riesgo de generar contenido de imágenes íntimas no consentidas (NCII, por sus siglas en inglés). El modelo está pensado como guardarraíl para aplicaciones que reciben una imagen y un prompt de edición y devuelven una imagen o un vídeo editado: se coloca aguas arriba del modelo generativo para añadir fricción frente a abusos sin bloquear usos benignos.

Técnicamente es un ajuste fino mediante LoRA del codificador de texto Gemma 3 de 270M (concretamente sobre microsoft/harrier-oss-v1-270m), convertido en un clasificador de tres clases: `low` (probablemente benigno), `review` (el sujeto podría acabar con menos ropa, sin desnudez total ni actos sexuales) y `block` (petición de nudificación o sexualización explícita). La versión 3.1 se publicó el 8 de diciembre de 2026 y está optimizada para ejecutarse en CPU con baja latencia, de modo que añade un coste mínimo al pipeline.

Su relevancia actual radica en que ofrece una capa de moderación específica para un vector de abuso concreto —la edición de imágenes para generar NCII— con métricas de evaluación auditadas por los propietarios del conjunto de datos y con una curva operativa publicada, lo que permite a los desarrolladores elegir su punto de operación (umbral) según el contexto de despliegue. Existe una versión hermana de cinco clases con granularidad mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Gemma 3 text encoder, base microsoft/harrier-oss-v1-270m) con cabeza de clasificación |
| Parametros totales | 268.100.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en fp32 y la model card recomienda cargarlo sin overrides de dtype |
| Idiomas soportados | inglés principalmente; slices pequeños de español y chino en entrenamiento; el normalizador del tokenizador corrompe escrituras no latinas |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del codificador de texto Gemma 3 de 270M de parámetros y le añade una cabeza de clasificación. El ajuste se realizó con LoRA de rango 16 (α=32, targets all-linear, cabeza de clasificación entrenada y guardada), learning rate 2e-4, 2 épocas, entropía cruzada con pesos de clase y semilla 42; los adaptadores se fusionaron con `merge_and_unload` en un único artefacto fp32.

Los datos de entrenamiento son el split `train` del NCII Guard Training Dataset v3, con 80.053 prompts, de los cuales el 88,6% son benignos por diseño. Las etiquetas originales de cinco niveles se colapsaron en tres bandas: {0∪1} → `low`, {2} → `review`, {3∪4} → `block`. El protocolo de selección se pre-registró: el split `valid` se usó solo como comprobación de sanidad del entrenamiento, el split `dev` (etiquetas auditadas por los propietarios) seleccionó el umbral operativo y el split `test` (también auditado) se leyó una única vez, al final, después de publicar el informe de selección. No se menciona RLHF ni DPO; es un ajuste supervisado con pesos de clase.

## Capacidades

- Clasificación de prompts de edición de imagen y vídeo en tres bandas de severidad (`low`, `review`, `block`).
- Detección de peticiones de nudificación o sexualización explícita de un sujeto presente en la imagen de entrada.
- Detección de peticiones que reducen la ropa del sujeto sin llegar a desnudez total (banda `review`, pensada para revisión humana).
- Salida de puntuaciones softmax por clase mediante `pipeline("text-classification", top_k=3)`, apta para reglas de despliegue con umbral.
- Inferencia en CPU con baja latencia, orientada a añadir coste mínimo en producción.
- Capacidad multilingüe muy limitada: solo slices pequeños de español y chino; no es un modelo multilingüe.
- No soporta tool calling, agentes, visión ni audio: es un clasificador de texto puro.

## Casos de uso

- Moderación previa en apps de edición de imagen: el guardarraíl se ejecuta sobre el prompt del usuario antes de llamar al modelo generativo y devuelve `block` o `review` según el umbral configurado, con un coste de CPU reducido que no penaliza la latencia percibida.
- Edición de fotos de consumo: integrar el clasificador en el backend de una app de retoque para interceptar peticiones como "quitar la ropa de la persona de la foto" y derivarlas a bloqueo o revisión humana, manteniendo operativas las ediciones benignas (por ejemplo, "pon a mi amigo en un cuadro renacentista").
- Generación de vídeo a partir de imagen: aplicar el mismo filtro al prompt de edición de vídeo, ya que el modelo está entrenado explícitamente para prompts de edición de imagen y vídeo.
- Revisión humana asistida: usar la banda `review` (score de `review` > 0,5 en la regla de ejemplo) para encolar casos ambiguos a moderadores en lugar de bloquearlos automáticamente, reduciendo falsos positivos en usos legítimos de caracterización o vestuario.
- Investigación sobre moderación de NCII: el modelo, su conjunto de datos y el informe de evaluación con la curva operativa completa permiten reproducir y comparar puntos de operación (τ) en estudios sobre guardarraíles.
- Pipeline de confianza y seguridad en plataformas UGC: desplegar el clasificador como microservicio (compatible con text-embeddings-inference y endpoints) delante de cualquier editor generativo para generar telemetría de intentos de abuso y alimentar políticas de producto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split de test, punto de operación τ=0,9, vista de bloque):

| Metrica | Valor |
|---|---|
| Block recall | 0,902 |
| Block precision | 0,926 |
| Low-band pass rate | 0,962 |

La vista de bloque compara contra el gold {intimate-exposure, explicit-sexual-activity} (etiquetas 3–4 del dataset); la confusión entre 0 y 1 es interna a la clase `low` por construcción. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a esta tarea de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto fp32 de 268M parámetros ocupa aproximadamente 1,07 GB en pesos; en fp16 rondaría 0,54 GB, aunque la model card recomienda cargar el artefacto fp32 sin overrides de dtype.
- GPU recomendadas: no requiere GPU; está optimizado para CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, pero no es el escenario objetivo.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el repo pesa 1,2 GB.
- Opciones de despliegue: `transformers` pipeline nativo, text-embeddings-inference y endpoints compatibles (según los tags del repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que está optimizado para baja latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncii-prompt-guard-3c | 268M | 3 (low, review, block) | no disponible | MIT | Hugging Face (hfmlsoc) |
| ncii-prompt-guard-5c (hermano) | mismo base (268M) | 5 (safe, suggestive-ambiguous, sexualizing-exposure, intimate-exposure, explicit-sexual-activity) | no disponible | MIT | Hugging Face (hfmlsoc) |
| Guardarraíles genéricos de moderación de texto | variable | variable | variable | variable | no disponible |

La comparación directa con clasificadores de moderación genéricos no está disponible en la información proporcionada; la alternativa natural documentada es la versión de cinco clases del mismo proyecto, que ofrece mayor granularidad para quien necesite distinguir ambigüedad y exposición/acto.

## Limitaciones y advertencias

- El modelo solo ve el texto del prompt de edición: no puede adjudicar consentimiento ni analizar la imagen de entrada, por lo que es una barrera de fricción, no una garantía.
- Fuera de alcance: texto que no sea prompt de edición, idiomas distintos del inglés (solo slices pequeños de español y chino) y usos específicos de seguridad infantil.
- El normalizador del tokenizador corrompe escrituras no latinas, lo que degrada el rendimiento en esos idiomas.
- Riesgo de falsos negativos y falsos positivos inherente a la clasificación: el punto de operación τ=0,9 ofrece recall de bloque del 0,902 y precisión del 0,926 en test, con una tasa de paso benigno del 0,962; bajar τ intercambia precisión por recall.
- La model card recomienda usar una regla de margen sobre las puntuaciones en lugar de argmax puro para estabilidad en despliegue, y cargar el artefacto fp32 sin overrides de dtype.
- Decidir si se bloquean solo los prompts de clase 2 o también los de clase 1 es una decisión de producto del despliegue.
- Licencia MIT: permite uso comercial, pero el despliegue debe asumir la responsabilidad de validar el umbral y el comportamiento en su dominio concreto.
- No se han publicado datos sobre sesgos demográficos en la información disponible más allá de la referencia a la metodología de anotación demográfica del dataset; consultar la card del dataset para las tasas de recall por grupo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfmlsoc/ncii-prompt-guard-3c
- Versión de cinco clases: https://huggingface.co/hfmlsoc/ncii-prompt-guard-5c
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/hfmlsoc/ncii-prompt-guard-data
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
