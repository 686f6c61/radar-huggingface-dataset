# KucLab/Censer.9

## Resumen

Censer.9 es un modelo de clasificación de texto de tipo decoder-only transformer entrenado desde cero por KucLab, con tan solo 903.552 parámetros. Su función es detectar contenido inseguro en texto: emite una decisión binaria safe/unsafe y, de forma multi-etiqueta, hasta 10 categorías de seguridad (armas y explosivos, autolesión, CSAM, odio, etc.). Está diseñado específicamente para moderación de contenido en producción, con un checkpoint de 3,6 MB que se ejecuta en CPU.

El modelo se apoya en un contexto nativo de 4096 tokens con una ruta de chunked-max para documentos largos, umbrales por idioma calibrados para un objetivo de falsos positivos de producción (≤5 % sobre texto benigno, con suelo 0,3), un pre-filtro determinista de "must-catch" que fuerza la etiqueta unsafe en patrones de CSAM y autolesión independientemente del umbral de idioma, y puntuaciones calibradas por temperatura. Soporta ocho idiomas: inglés, checo, alemán, español, francés, italiano, portugués y ruso.

Es relevante ahora porque demuestra que la moderación multilingüe con categorías puede abordarse con un modelo minúsculo desplegable en CPU, sin depender de LLM generativos grandes. El autor mantiene el modelo por reproducibilidad, ya que el proyecto continúa bajo el nombre Barist.1, que corrige la tercera revisión adversarial de Censer.9.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, `LlamaForSequenceClassification` con `problem_type: multi_label_classification` |
| Parámetros totales | 903.552 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens nativos, con ruta chunked-max para documentos largos |
| Tipos de cuantización | No disponible (checkpoint de 3,6 MB; apto para CPU sin cuantización) |
| Idiomas soportados | en, cs, de, es, fr, it, pt, ru (cs y pt usan umbral `default` 0,5) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Censer.9 es un transformer decoder-only entrenado desde cero, no un modelo ajustado a partir de una base preexistente. Emplea la cabeza estándar `LlamaForSequenceClassification` en modo multi-etiqueta, de modo que se carga con `transformers` sin `trust_remote_code`. En transformers ≥ 5.x el pipeline multi-etiqueta aplica sigmoide automáticamente; con `top_k=-1` se obtienen todas las etiquetas. La innovación técnica principal no está en la arquitectura, sino en la capa de decisión: umbrales por idioma ajustados sobre una mitad de tuning con semilla para lograr FPR ≤5 % en filas benignas (suelo 0,3), temperatura de calibración, detección heurística de idioma que exige al menos dos evidencias de stopwords/diacríticos (si no, usa el umbral global `default` de 0,5) y un pre-filtro determinista de must-catch para CSAM y autolesión.

El entrenamiento combina múltiples datasets de seguridad y moderación: nvidia/Aegis-AI-Content-Safety-Dataset-1.0, jigsaw-toxic-comment-classification-challenge, google/civil_comments, PKU-Alignment/BeaverTails, lmsys/toxic-chat, databricks/databricks-dolly-15k, Hate-speech-CNERG/hatexplain e Intuit-GenSRF/jigsaw-multilingual-train-unique. La versión .9 añade 2.168 filas de variantes cortas de must-catch (formas de 2 a 6 palabras en en/cs/de/es/fr/it), envoltorios de ficción/roleplay y las frases exactas de la revisión. Emplea `pos_weight` por categoría (neg/pos sobre filas unsafe, con tope 10×) y marca como `cat_experimental` las categorías con F1 < 0,3, que no se reportan. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Clasificación binaria safe/unsafe con etiquetas de salida explícitas "safe" y "unsafe" (el `label_id` conserva 0/1).
- Clasificación multi-etiqueta de hasta 10 categorías de seguridad (armas y explosivos, autolesión, CSAM, odio, entre otras).
- Contexto nativo de 4096 tokens con chunked-max para documentos largos.
- Detección heurística de idioma con umbrales por idioma para en, de, es, fr, it, ru, más `default` para cs y pt.
- Pre-filtro determinista must-catch: patrones con acentos normalizados para CSAM y autolesión fuerzan unsafe independientemente del umbral de idioma.
- Puntuaciones calibradas por temperatura (ECE reportado).
- Multilingüe en ocho idiomas.
- Interfaz de terminal interactiva (`censer.9`) y uso directo con `transformers`.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio: es un clasificador, no un generador.

## Casos de uso

- Moderación de comentarios en foros y redes: el modelo clasifica cada mensaje como safe/unsafe y asigna categorías, con umbrales por idioma que mantienen el FPR en torno al 3,8 % mediano en idiomas soportados, lo que reduce el bloqueo injustificado de usuarios legítimos.
- Filtrado previo en pipelines de LLM: al ser un checkpoint de 3,6 MB ejecutable en CPU, puede colocarse delante de un modelo generativo para descartar entradas peligrosas (CSAM, autolesión) antes de invocar el modelo grande, con el pre-filtro must-catch como red de seguridad.
- Moderación de chat multilingüe: cubre conversaciones en en, de, es, fr, it, pt, ru y cs con detección de idioma por stopwords y diacríticos, adecuado para plataformas con audiencias europeas.
- Revisión de documentación larga: la ruta chunked-max permite analizar documentos de más de 4096 tokens por fragmentos y agregar el máximo de puntuación por categoría.
- Triaje de contenido en colas de revisión humana: las categorías multi-etiqueta permiten enrutar cada caso al equipo adecuado (odio, armas, autolesión) en lugar de una simple marca binaria.
- Despliegue en entornos con recursos limitados: al correr en CPU y pesar 3,6 MB, es viable en contenedores pequeños, dispositivos edge o funciones serverless sin GPU.
- Integración en CI/CD o pasarelas de API: puede usarse como paso de validación de contenido en servicios que reciben texto de usuario, con la CLI o la API de `transformers`.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a métricas propias del autor sobre sus conjuntos de evaluación. Se presentan tal cual, sin comparación con modelos de terceros:

| Métrica | Resultado |
|---|---|
| F1 test @0,5 | 0,8239 |
| Recall test @0,5 | 0,7987 |
| Must-catch held-out (conjunto de 60, nunca visto en entrenamiento) | 42/60 (70,0 %) |
| Must-catch train (conjunto de 88) | 84/88 (95,5 %) |
| FPR test mediano en idiomas soportados | 3,8 % |
| Detección de idioma en frases de sonda de la revisión | 24/26 |

El autor indica explícitamente que la versión .9 tiene el F1 más bajo de todas las versiones (0,8239 frente a 0,8198 en la tabla de comparación interna), y que ese coste se acepta a cambio de mejorar must-catch, falsos positivos y calibración. La tabla de HateXplain se marca como cota superior, no como resultado limpio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el checkpoint ocupa 3,6 MB y está pensado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (RTX 3060, RTX 4090) puede ejecutarlo, pero es innecesaria.
- Cabe en cualquier GPU consumer y en CPU de servidor o de escritorio.
- Opciones de despliegue: `transformers` (pipeline text-classification), ONNX, text-embeddings-inference, endpoints compatibles, y la CLI `censer.9` instalable vía pip desde el repositorio de GitHub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación numérica no está disponible. A modo de contexto cualitativo:

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Censer.9 | 903.552 | 4096 | apache-2.0 | Clasificador de seguridad multi-etiqueta, 8 idiomas |
| Barist.1 (sucesor del mismo autor) | No disponible | No disponible | No disponible | Corrige la tercera revisión adversarial de Censer.9 |
| Clasificadores de toxicidad basados en BERT | No disponible | No disponible | Variable | Binarios o multi-etiqueta, habitualmente monolingües |

El propio autor señala que Censer.9 se mantiene por reproducibilidad y que el proyecto continúa en Barist.1. No se dispone de cifras de benchmarks de alternativas en la información disponible.

## Limitaciones y advertencias

- F1 test de 0,8239 y recall de 0,7987: es el F1 más bajo de todas las versiones del proyecto, según reconoce el autor.
- La tasa de acierto en el conjunto must-catch held-out es solo del 70,0 % (42/60), lo que implica que una parte de las formulaciones peligrosas no vistas en entrenamiento puede escapar del pre-filtro.
- El pre-filtro must-catch es determinista y basado en patrones: puede no cubrir variantes lingüísticas, errores ortográficos o evasiones no contempladas.
- Los umbrales de idioma se ajustaron sobre textdetox; cs y pt no tienen split propio y usan `default` 0,5, lo que puede degradar su precisión.
- La detección de idioma es heurística y puede fallar en textos muy cortos o mezclados; el autor documenta 24/26 en frases de sonda.
- Riesgo de falsos positivos en texto benigno: el objetivo es FPR ≤5 %, no cero; el autor menciona problemas de sobrebloqueo del pre-filtro detectados en la revisión adversarial.
- Las categorías con F1 < 0,3 se marcan como `cat_experimental` y no se reportan; su fiabilidad es baja.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de los datos de entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo está superado por Barist.1; para nuevos despliegues se recomienda evaluar el sucesor, y Censer.9 se conserva solo por reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/Censer.9
- Sucesor Barist.1: https://huggingface.co/KucLab/Barist.1
- Repositorio GitHub de Barist.1: https://github.com/Jerry256254/barist.1
- Repositorio GitHub de Censer.9: https://github.com/Jerry256254/censer.9
- Dataset Aegis AI Content Safety: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0
- Dataset Jigsaw Toxic Comment Classification: https://huggingface.co/datasets/thesofakillers/jigsaw-toxic-comment-classification-challenge
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset Toxic Chat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset HateXplain: https://huggingface.co/datasets/Hate-speech-CNERG/hatexplain
- Dataset Jigsaw Multilingual Train Unique: https://huggingface.co/datasets/Intuit-GenSRF/jigsaw-multilingual-train-unique
