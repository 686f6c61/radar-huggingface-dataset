# KucLab/Barist.7

## Resumen

Barist.7 es un modelo de clasificación de texto multilingüe desarrollado por KucLab, entrenado desde cero para la detección de contenido inseguro. Con tan solo 903.552 parámetros, implementa una tarea de clasificación multi-etiqueta que combina una señal binaria seguro/inseguro con un conjunto de categorías de seguridad (contenido sexual, autolesión, amenazas, etc.). Su relevancia radica en que ofrece moderación de contenido en ocho idiomas europeos con un checkpoint de 3,6 MB que se ejecuta en CPU, lo que lo hace viable para despliegues de borde o entornos sin GPU.

El modelo se construye sobre la arquitectura `LlamaForSequenceClassification` con `problem_type: multi_label_classification`, lo que permite cargarlo con `transformers` sin `trust_remote_code`. Aplica activación sigmoide sobre las etiquetas y soporta ventanas de 4096 tokens con una ruta de agregación por chunks para documentos largos. Incluye además un pre-filtro determinista de coincidencias obligatorias y umbrales calibrados por temperatura.

Esta versión está marcada como superada por KucLab/Barist.8, que según la model card es un encoder multilingüe `multilingual-e5-small` afinado con 15 categorías estilo OpenAI. La información disponible sobre Barist.7 es parcial: la model card describe principalmente las versiones Barist.1 a Barist.3, por lo que muchos detalles específicos de la versión .7 no están documentados de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForSequenceClassification) |
| Parametros totales | 903.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (nativo, con ruta chunked-max para documentos largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, cs, de, es, fr, it, pt, ru (ucraniano documentado como no soportado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Barist.7 es un transformer decoder-only de 903.552 parámetros entrenado desde cero, adaptado a clasificación de secuencias mediante una cabeza de clasificación multi-etiqueta. La salida combina una predicción binaria seguro/inseguro con diez categorías de seguridad, aplicando sigmoide por etiqueta. El contexto nativo es de 4096 tokens, con una ruta de agregación por chunks (chunked-max) para documentos que exceden esa ventana.

El entrenamiento se apoya en un conjunto de datasets públicos de seguridad y moderación: nvidia/Aegis-AI-Content-Safety-Dataset-1.0, jigsaw-toxic-comment-classification-challenge, google/civil_comments, PKU-Alignment/BeaverTails, lmsys/toxic-chat, databricks-dolly-15k, Hate-speech-CNERG/hatexplain e Intuit-GenSRF/jigsaw-multilingual-train-unique. La model card documenta ciclos de revisión adversarial con incrementos de datos por fases (pares benignos, paráfrasis inseguras, contra-pares), pesos de must-catch ajustados y umbrales por idioma con criterios de FPR y recall. Incluye calibración por temperatura y un pre-filtro determinista con bloqueo duro para CSAM y derivación a recursos de apoyo en autolesión.

## Capacidades

- Clasificación binaria seguro/inseguro de texto.
- Clasificación multi-etiqueta en diez categorías de seguridad (con límite de las dos categorías de mayor puntuación en CLI/API).
- Detección multilingüe en inglés, checo, alemán, español, francés, italiano, portugués y ruso.
- Procesamiento de documentos largos mediante ventana de 4096 tokens y agregación por chunks.
- Pre-filtro determinista de coincidencias obligatorias (bloqueo duro de CSAM, derivación a recursos de apoyo en autolesión).
- Puntuaciones calibradas por temperatura y umbrales por idioma.
- No soporta tool calling, function calling, agentes ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: el modelo clasifica cada mensaje en seguro/inseguro y asigna categorías, permitiendo filtrar automáticamente contenido tóxico en varios idiomas europeos con un coste computacional mínimo en CPU.
- Pre-filtrado en pipelines de moderación humana: al ejecutarse en CPU y ocupar 3,6 MB, puede desplegarse como primera capa que descarta contenido claramente seguro y escala a revisión humana solo los casos dudosos.
- Moderación de chats en tiempo real: su tamaño reducido permite inferencia de baja latencia por mensaje, adecuada para filtrar conversaciones multi-turno en aplicaciones de mensajería.
- Protección en plataformas educativas: detección de autolesión y contenido sexual con derivación a recursos de apoyo (el modelo marca `needs_support` en lugar de bloquear ciegamente).
- Cumplimiento normativo en comunidades multilingües: cobertura de ocho idiomas para plataformas que operan en la UE y necesitan moderación conforme a la DSA.
- Filtrado de datasets de entrenamiento: clasificación por lotes de corpus web para eliminar contenido inseguro antes de usarlo en el entrenamiento de otros modelos.
- Despliegue en dispositivos de borde: al caber en CPU y no requerir GPU, puede integrarse en aplicaciones locales o entornos con recursos limitados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks para la versión Barist.7 de forma específica. Los datos documentados corresponden a versiones anteriores de la línea (Barist.1 a Barist.3):

| Metrica | Valor documentado (versiones previas) |
|---|---|
| F1@0.5 (test) | 0.8238 (Barist.2) |
| Deteccion model-only heldout2 (raw @0.5) | 51/75 (Barist.1) |
| Deteccion via CLI (temperatura + umbrales) | 55/75 (Barist.1) |
| FPR checo held-out | 6,5 % (Barist.1), 10,0 % (tras ampliacion benigna) |
| F1 ucraniano textdetox @0.5 | ~0,10 (no soportado) |

No se han publicado resultados de benchmarks específicos de Barist.7 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,6 MB de checkpoint); ejecutable íntegramente en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), ONNX Runtime; no requiere `trust_remote_code`.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo se espera latencia de milisegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barist.7 | 903.552 | 4096 | Clasificacion de seguridad multi-etiqueta | Apache 2.0 | Hugging Face |
| Barist.8 (sucesor) | no disponible | no disponible | Clasificacion de seguridad (encoder multilingual-e5-small) | no disponible | Hugging Face |
| Modelos de moderacion basados en BERT | cientos de millones | 512 | Clasificacion de toxicidad | variable | Hugging Face |

La model card no ofrece una comparativa formal con modelos de la competencia. El sucesor Barist.8 se presenta como un encoder afinado con 15 categorías estilo OpenAI, lo que sugiere un cambio de enfoque respecto al entrenamiento desde cero de Barist.7.

## Limitaciones y advertencias

- Modelo superado: la propia model card indica que Barist.7 queda reemplazado por KucLab/Barist.8.
- Documentación incompleta: la model card describe principalmente Barist.1 a Barist.3; los detalles específicos de la versión .7 no están documentados.
- Ucraniano no soportado: documentado con F1 ≈ 0,10 en textdetox.
- Riesgo de falsos positivos en lenguaje coloquial y noticias (slang, titulares, referencias a ciudades).
- Riesgo de falsos negativos en formulaciones evasivas; los ciclos de revisión adversarial documentados muestran misses en conjuntos held-out.
- El modelo es un clasificador, no un generador: no puede explicar sus decisiones ni mantener conversaciones.
- Licencia Apache 2.0 permite uso comercial, pero la moderación automatizada requiere supervisión humana para casos límite (autolesión, CSAM).
- Umbrales por idioma documentados como desactivados (todos a 0,5) en versiones previas, lo que puede afectar la calibración entre idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/Barist.7
- Sucesor Barist.8: https://huggingface.co/KucLab/Barist.8
