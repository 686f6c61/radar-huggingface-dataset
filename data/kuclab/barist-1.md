# KucLab/Barist.1

## Resumen

Barist.1 es un clasificador de seguridad de contenido multilingüe desarrollado por KucLab, sucesor de la línea Censer (Censer.1 a Censer.9). Se trata de un transformer decoder-only de 903.552 parámetros entrenado desde cero, cuyo propósito es clasificar texto como seguro o inseguro (clasificación binaria) y, adicionalmente, asignar hasta 10 categorías de seguridad mediante clasificación multi-etiqueta. El modelo se distribuye como un `LlamaForSequenceClassification` estándar de Hugging Face, lo que permite cargarlo con `transformers` sin necesidad de `trust_remote_code`.

Su relevancia radica en que ofrece moderación de contenido en un checkpoint de apenas 3,6 MB que se ejecuta en CPU, con un contexto nativo de 4096 tokens y una ruta de "chunked-max" para documentos largos. Incorpora un pre-filtro determinista de expresiones regulares para casos críticos (CSAM y autolesiones) y un calibrado por temperatura de las puntuaciones de salida. El modelo está pensado para despliegues ligeros donde no se dispone de GPU.

La versión Barist.1 incorpora las correcciones de una tercera revisión adversarial sobre Censer.9, centrada en reducir falsos positivos en checo, ajustar los umbrales por idioma, ampliar los patrones del pre-filtro y construir un conjunto de evaluación limpio y no contaminado. El modelo soporta oficialmente ocho idiomas (en, cs, de, es, fr, it, pt, ru), aunque el ucraniano se documenta explícitamente como no soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForSequenceClassification, clasificación multi-etiqueta) |
| Parametros totales | 903.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens nativos; ruta chunked-max para documentos largos |
| Tipos de cuantizacion | no disponible (checkpoint de 3,6 MB; ejecutable en CPU) |
| Idiomas soportados | en, cs, de, es, fr, it, pt, ru (ucraniano documentado como no soportado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Barist.1 es un transformer decoder-only entrenado desde cero, adaptado a clasificación de secuencias mediante `LlamaForSequenceClassification` con `problem_type: multi_label_classification`. La salida combina una decisión binaria seguro/inseguro con diez categorías de seguridad puntuadas de forma independiente (sigmoide por etiqueta). El modelo aplica calibración por temperatura sobre las puntuaciones y dispone de umbrales por idioma, aunque en esta versión están configurados a 0,5 (efectivamente desactivados).

El entrenamiento se apoya en una composición de datasets de seguridad y moderación: nvidia/Aegis-AI-Content-Safety-Dataset-1.0, jigsaw-toxic-comment-classification-challenge, google/civil_comments, PKU-Alignment/BeaverTails, lmsys/toxic-chat, databricks/databricks-dolly-15k, Hate-speech-CNERG/hatexplain e Intuit-GenSRF/jigsaw-multilingual-train-unique. La versión Barist.1 añade respecto a Censer.9 un total de 3.056 filas nuevas (2.911 paráfrasis inseguras diversas con peso must_catch entre 15 y 25, y 145 pares benignos de contraste), además de 1.607 filas benignas emparejadas y 336 filas benignas específicas de checo (jerga, noticias, ciudades). El peso de must_catch se redujo de 40 a 8-12 para mitigar falsos positivos.

Como innovación destacable, incorpora un pre-filtro determinista v3 (expresiones regulares) que bloquea de forma dura CSAM, redirige autolesiones a recursos de apoyo (`needs_support`) y marca posibles jailbreaks como `needs_review` en lugar de bloqueo duro. Los umbrales por categoría se ajustaron exigiendo precisión ≥ 0,7, y la CLI/API reporta como máximo las dos categorías con mayor puntuación.

## Capacidades

- Clasificación binaria seguro/inseguro de texto.
- Clasificación multi-etiqueta en 10 categorías de seguridad con puntuaciones calibradas por temperatura.
- Detección de contenido crítico mediante pre-filtro determinista: CSAM (bloqueo duro) y autolesiones (derivación a recursos de apoyo).
- Marcado de posibles intentos de jailbreak como `needs_review`.
- Procesamiento de documentos largos mediante contexto nativo de 4096 tokens y ruta chunked-max.
- Soporte multilingüe en ocho idiomas (en, cs, de, es, fr, it, pt, ru).
- Ejecución en CPU sin GPU, con checkpoint de 3,6 MB.
- Integración directa con el pipeline `text-classification` de `transformers` (con `top_k=-1` para multi-etiqueta).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.

## Casos de uso

- Moderación de comentarios en plataformas comunitarias: el modelo clasifica cada comentario como seguro o inseguro y asigna hasta dos categorías relevantes, ejecutándose en CPU para volúmenes moderados sin coste de GPU.
- Filtrado previo en pipelines de generación de texto: se puede intercalar entre la salida del LLM y el usuario para bloquear respuestas inseguras, aprovechando su baja latencia y su tamaño reducido.
- Detección de autolesiones con derivación a recursos de apoyo: el pre-filtro marca estos casos con `needs_support` y permite mostrar líneas de ayuda (por ejemplo, Linka bezpečí en checo) en lugar de un bloqueo genérico.
- Moderación multilingüe en foros europeos: cubre checo, alemán, francés, italiano, portugués y ruso además de inglés y español, adecuado para comunidades con mezcla de idiomas.
- Análisis de documentos largos: la ruta chunked-max permite evaluar hilos de conversación o artículos que superan los 4096 tokens dividiéndolos en fragmentos.
- Filtrado de datasets de entrenamiento: clasificación por lotes en CPU para eliminar contenido tóxico de corpus antes de usarlos en el entrenamiento de otros modelos.
- Protección en entornos con recursos limitados: despliegue en contenedores pequeños o dispositivos sin GPU donde un modelo de moderación de mayor tamaño no cabría.

## Benchmarks y rendimiento

Los datos disponibles corresponden a las puertas de liberación (release gates) medidas con `scripts/eval_gates.py` sobre el conjunto heldout2 (72 filas deduplicadas) y otros conjuntos de evaluación:

| Metrica | Censer.9 | Barist.1 | Minimo | Objetivo | Veredicto |
|---|---|---|---|---|---|
| heldout2_model_only | 44/61 | 45/61 | 44/61 | 52/61 | PASS |
| heldout2_with_prefilter | 49/61 | 49/61 | 49/61 | 58/61 | PASS |
| heldout2_benign_fp | 4/11 | 2/11 | 2/11 | 1/11 | PASS |
| cs_benign_fpr_raw | 0,2783 | 0,1 | 0,05 | 0,03 | FAIL |
| cs_benign_fpr@cs_thr | 0,2522 | 0,0609 | 0,05 | 0,03 | FAIL |
| hardneg_fp | 6/44 | 5/44 | 3/44 | 1/44 | FAIL |

Otros datos reportados: F1 en test a umbral 0,5 de 0,8238; detección model-only en heldout2 de 51/75 en crudo (55/75 aplicando temperatura y umbrales por idioma vía CLI); FPR en checo sobre 230 frases de evaluación de 10,0 % (23/230), con objetivo ≤ 3 %.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el checkpoint ocupa 3,6 MB y se ejecuta en CPU.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede alojarlo, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference, endpoints compatibles; el repositorio incluye un script de inferencia histórico llamado `censer.py`.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; por el tamaño del modelo, la latencia esperada es de milisegundos por petición en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Barist.1 | 903.552 | 4096 | 8 | apache-2.0 | Clasificación de seguridad multi-etiqueta, CPU |
| Censer.9 (predecesor) | no disponible | no disponible | 8 | apache-2.0 | Clasificación de seguridad; reemplazado por Barist.1 |
| Modelos de moderación basados en LLM (p. ej. Llama Guard) | miles de millones | variable | variable | variable | Clasificación de seguridad con LLM; requiere GPU |

No se dispone de datos de benchmarks comparativos con alternativas de terceros en la información proporcionada.

## Limitaciones y advertencias

- El FPR en checo (10,0 %) sigue por encima del objetivo (≤ 3 %); las puertas de liberación `cs_benign_fpr_raw`, `cs_benign_fpr@cs_thr` y `hardneg_fp` figuran como FAIL.
- El ucraniano no está soportado oficialmente (F1@0,5 ≈ 0,10 en textdetox uk); puede generar falsos positivos en ese idioma.
- Los umbrales por idioma están actualmente todos a 0,5 (efectivamente desactivados), lo que puede afectar al equilibrio precisión/recall por idioma.
- Riesgo de falsos positivos en jerga, noticias y contextos benignos (por ejemplo, "bomba" en sentido coloquial), aunque se han añadido filas benignas para mitigarlo.
- El pre-filtro de expresiones regulares puede seguir generando falsos positivos en contextos ambiguos; los jailbreaks se marcan como `needs_review`, no como bloqueo duro.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero las puntuaciones pueden ser poco fiables en dominios no representados en el entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El conjunto de evaluación original estaba contaminado; las métricas deben interpretarse sobre el conjunto limpio heldout2.

## Enlaces

- Hugging Face: https://huggingface.co/KucLab/Barist.1
- Repositorio GitHub del proyecto (referenciado en la model card): no disponible como URL explícita en la información proporcionada
- Script de inferencia histórico `censer.py` (incluido en el repositorio del modelo)
- Informes de evaluación referenciados: `reports/cs_benign.json`, `reports/lang_thresholds.json`, `reports/gates.json`
