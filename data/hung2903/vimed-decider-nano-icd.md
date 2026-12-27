# hung2903/vimed-decider-nano-icd

## Resumen

ViMed-Decider-Nano-ICD es un modelo de clasificación de texto en vietnamita que verifica si un código ICD-10 registrado concuerda con un diagnóstico escrito en vietnamita. Lo desarrolla el usuario hung2903 como un ajuste fino (finetune) del modelo multilingüe Laya de Convai Innovations, cuyo encoder es mmBERT-base (JHU CLSP). El modelo devuelve tres posibles etiquetas: "khớp" (concuerda), "không khớp" (no concuerda) o "chưa chắc" (incierto, requiere revisión humana), junto con una probabilidad calibrada de que el código sea adecuado.

Su relevancia radica en que se distribuye como un único archivo ONNX de 202 MiB con pesos en 8 bits, pensado para ejecutarse en la CPU de un portátil sin enviar datos a servicios externos, lo que resulta útil en entornos sanitarios con requisitos de privacidad. No obstante, el propio autor lo posiciona como una ayuda de investigación y de oficina, no como dispositivo médico, y advierte que no debe emplearse para aceptar códigos sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base) ajustado mediante Laya; empaquetado como modelo ONNX |
| Parametros totales | No disponible (archivo ONNX de 202 MiB en 8 bits) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (los textos demasiado largos reciben siempre "chưa chắc") |
| Tipos de cuantizacion | Pesos de matrices y embeddings en 8 bits (ONNX) |
| Idiomas soportados | Vietnamita (vocabulario reducido a tokens vistos en vietnamita e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre la carpeta `multilingual` de convaiinnovations/laya (revisión `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`), cuyo encoder es mmBERT-base (MIT). El autor aplica un ajuste fino con la pérdida RLCD del paquete `laya` durante dos épocas, ejecutando seis entrenamientos con semillas 0 a 5 y promediando los pesos resultantes en un único modelo. Posteriormente, los pesos de las matrices y los embeddings se comprimen a 8 bits en formato ONNX; según el autor, en 1.908 preguntas de desarrollo la versión comprimida rinde a la par que el modelo completo.

El conjunto de entrenamiento consta de 14.298 preguntas: 10.440 construidas a partir de los términos de inclusión del catálogo vietnamita ICD-10 de 2026 y 3.858 a partir de nombres de uso cotidiano de En-ViMedNER (CC BY 4.0) y Wikidata (CC0 1.0), emparejados con códigos con ayuda de Disease Ontology (CC0 1.0). Los emparejamientos se realizaron de forma automática y se eliminaron los pares descartados tras su revisión. La mitad de las preguntas piden elegir un código entre cuatro y la otra mitad preguntan si un código encaja. Los nombres de la lista de 2020 no se emplearon en entrenamiento.

## Capacidades

- Clasificación binaria ternaria: decidir si un código ICD-10 dado concuerda con un diagnóstico en vietnamita ("khớp", "không khớp", "chưa chắc").
- Salida de probabilidad calibrada (`xac_suat_khop`) junto con la conclusión (`ket_luan`).
- Abstención controlada: los textos demasiado largos reciben siempre "chưa chắc"; los umbrales buscan conservar la respuesta correcta en al menos el 90 % de los casos en preguntas similares al catálogo de 2026.
- Soporte para modelos de decisión con predicción conforme, orientado a derivar los casos inciertos a revisión humana.
- Ejecución local mediante `onnxruntime`, `tokenizers` y `numpy`, con un script incluido (`check_icd.py`) para procesar CSV de entrada y salida.
- No verifica si el código puede ser diagnóstico principal, ni reglas de sexo, edad o facturación.
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto libre.
- Multilingüe limitado: el vocabulario se restringió a tokens de vietnamita e inglés, por lo que otros idiomas funcionan mal.

## Casos de uso

- Auditoría previa de codificación hospitalaria: procesar un CSV con diagnósticos y códigos ICD-10 propuestos y recuperar los marcados como "không khớp" o "chưa chắc" para revisión por un codificador humano, gracias a su salida probabilística y a su capacidad de abstenerse.
- Asistente de oficina para codificadores junior: comprobar automáticamente las propuestas de código en un formulario antes de confirmarlas, con revisión humana obligatoria de cualquier código que el modelo no marque como válido.
- Control de calidad en exportaciones de datos: detectar discrepancias entre diagnósticos en vietnamita y códigos en registros migrados de sistemas antiguos antes de enviarlos a análisis agregados.
- Procesos con requisitos de privacidad estricta: al ejecutarse en ONNX de forma local y no enviar datos a servicios externos, encaja en flujos sanitarios con restricciones de soberanía de datos.
- Enriquecimiento de conjuntos de datos de investigación: etiquetar o filtrar pares diagnóstico-código procedentes de fuentes públicas como En-ViMedNER o Wikidata antes de su uso en estudios.
- Integración en pipelines de preprocesamiento en Python sin GPU: requiere solo `onnxruntime`, `tokenizers` y `numpy`, y funciona en CPU de portátil con un único fichero de 202 MiB.
- Formación y prototipado de sistemas con predicción conforme: como ejemplo de modelo de decisión con abstención y umbrales calibrados para conservar la cobertura de la respuesta correcta.

## Benchmarks y rendimiento

Las cifras provienen del propio autor, con intervalos de confianza bootstrap del 95 % sobre categorías (los tres primeros caracteres del código), excluidas del entrenamiento. La línea base TF-IDF aprendió únicamente de las preguntas del catálogo.

| Conjunto de preguntas | Número | TF-IDF | Este archivo | Diferencia |
|---|---|---|---|---|
| Test: nombres cotidianos de En-ViMedNER y Wikidata | 57 | 0,772 | 0,860 (0,750 a 0,962) | +0,088 (0,000 a +0,196) |
| Test: nombres de la lista vietnamita de 2020 | 303 | 0,693 | 0,812 (0,765 a 0,857) | +0,119 (+0,064 a +0,175) |
| Desarrollo: términos de inclusión del catálogo de 2026 | 722 | 0,681 | 0,715 | +0,033 (-0,005 a +0,068) |

Comportamiento cuando los casos inciertos pasan a revisión humana:

| Conjunto de preguntas | Derivados a persona | Precisión del resto | Códigos erróneos respondidos "khớp" | Códigos correctos respondidos "không khớp" |
|---|---|---|---|---|
| Test: nombres cotidianos | 47 % | 0,933 | 2 de 35 | 0 de 22 |
| Test: nombres de 2020 | 26 % | 0,857 | 31 de 132 | 1 de 171 |

Notas adicionales del autor: en el mismo conjunto de preguntas, el modelo completo a precisión total y su predecesor (Laya promediado con una cabeza sobre EmbeddingGemma 2) obtuvieron 0,819 y 0,777, sin que se demostrase diferencia entre ambos; este archivo comprimido se evaluó después sobre esas mismas preguntas. En el primer test los pares nombre-código se generaron automáticamente y no fueron leídos por una persona. En desarrollo, 527 de las 722 preguntas también fijaron los umbrales.

## Requisitos de hardware

- VRAM o RAM estimada: el paquete pesa 202 MiB en 8 bits, por lo que la inferencia puede ejecutarse íntegramente en CPU con una huella de memoria del orden de unos cientos de MiB, según el autor.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU de portátil mediante `onnxruntime`. No consta optimización específica para A100, H100 o RTX 4090.
- GPU de consumo: no hay datos publicados sobre ejecución en GPU; el diseño apunta a CPU.
- Opciones de despliegue: `onnxruntime` (versión 1.32.0 indicada), `tokenizers` (0.23.3) y `numpy`, con el script `check_icd.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViMed-Decider-Nano-ICD | No disponible (ONNX 8 bits de 202 MiB) | No disponible | 0,860 y 0,812 de exactitud en los tests del autor | Apache 2.0 | Hugging Face (ONNX) |
| Predecesor: Laya promediado con cabeza sobre EmbeddingGemma 2 | No disponible | No disponible | 0,777 en el mismo test | No disponible | No disponible |
| Laya multilingüe (modelo base) | No disponible de la versión base | No disponible | 0,819 en el mismo test | Apache 2.0 | Hugging Face (convaiinnovations/laya) |
| TF-IDF sobre preguntas del catálogo | N/A | N/A | 0,693 y 0,772 en los tests del autor | No aplica | Línea base implementada ad hoc |

No hay otros modelos evaluados disponibles en la información proporcionada para comparar directamente la tarea de verificación de códigos ICD-10 en vietnamita.

## Limitaciones y advertencias

- "Khớp" no significa que el código sea correcto: en los nombres de 2020, 31 de 132 códigos erróneos (23 %) fueron clasificados como concordantes. No debe aceptarse ningún código sin revisión humana.
- No se ha evaluado con diagnósticos escritos por médicos: todas las preguntas proceden de catálogos y listas públicas de nombres; no se probaron abreviaturas, faltas de ortografía ni texto libre extenso.
- Los umbrales apuntan a conservar la respuesta correcta en al menos el 90 % de los casos para códigos correctos e incorrectos por separado en preguntas similares al catálogo de 2026; en textos distintos ese objetivo no se cumple (76,5 % en códigos erróneos de los nombres de 2020).
- Solo juzga la concordancia entre texto y código; no comprueba reglas de diagnóstico principal, de sexo, de edad ni de facturación.
- Solo vietnamita: el vocabulario se redujo a tokens de vietnamita e inglés, por lo que otros idiomas rinden mal.
- Herramienta de investigación y de oficina; no es un dispositivo médico y no se debe usar para diagnóstico ni tratamiento.
- Entre el 26 % y el 47 % de las preguntas de test se derivan a revisión humana, lo que limita la automatización efectiva.
- La primera prueba de test es muy pequeña (57 preguntas) y su diferencia respecto a TF-IDF apenas se separa de cero; los pares nombre-código de esa prueba no fueron leídos por una persona.
- Parte de la mejora frente a TF-IDF puede deberse a los datos con los que se entrenó la línea base, no solo al modelo.
- El catálogo oficial de códigos y nombres no forma parte del repositorio; el usuario debe aportar su propia copia del nombre vietnamita oficial del código.
- Aunque la licencia del modelo es Apache 2.0, el uso en producción sanitaria debe considerarse con las restricciones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hung2903/vimed-decider-nano-icd
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Encoder mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Conjunto de datos En-ViMedNER (referenciado en la model card): https://huggingface.co/datasets/nhuvo/En-ViMedNER
