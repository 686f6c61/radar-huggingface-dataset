# cyttic/exp42-crnn-real-aug-pinkasadapt-cap400

## Resumen

exp42-crnn-real-aug-pinkasadapt-cap400 es un modelo de reconocimiento de texto manuscrito histórico (lector CTC) desarrollado por cyttic en el marco del proyecto experimental exp42, orientado al dataset Pinkas de manuscritos hebreos antiguos. Se trata de un checkpoint de un run concreto (crnn_real_aug_k18_cap400_s42, semilla 42) entrenado desde cero y ajustado sobre 564 líneas reales de Pinkas, distribuidas en 18 páginas del split adapt, con augmentación de datos activada en tiempo de entrenamiento.

La arquitectura corresponde a una red neuronal convolucional recurrente (CRNN) con cabeza CTC, el esquema clásico para reconocimiento óptico de escritura manuscrita (HTR). Con 5.329.926 parámetros, es un modelo compacto pensado para experimentación académica, no para despliegue comercial. Publicado bajo licencia MIT con pesos en safetensors, su interés radica en documentar una línea de investigación reproducible sobre adaptación a dominio de manuscritos hebreos (Pinkas), incluyendo predicciones de desarrollo y log de entrenamiento.

El rendimiento reportado es muy limitado: CER 0.9880 y WER 1.0000 en 3 páginas de desarrollo (108 líneas) con estiramiento de contraste y decodificación greedy. Estos números indican que el modelo aún no produce transcripciones utilizables y debe interpretarse como un experimento intermedio dentro de la serie exp42, con valor como línea base y trazabilidad del proceso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (convolucional + recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuye safetensors en precisión original no especificada) |
| Idiomas soportados | No disponible (dominio: manuscritos hebreos del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma CRNN para HTR: extracción de rasgos visuales mediante capas convolucionales, modelado de la secuencia con capas recurrentes y decodificación mediante Connectionist Temporal Classification (CTC). Se ha entrenado desde cero ("finetune from scratch") en el run `crnn_real_aug_k18_cap400_s42`, con semilla 42, sobre 564 líneas reales de Pinkas extraídas de 18 páginas del split adapt. El entrenamiento incluye augmentación de datos implementada en `exp42_pinkas/pinkas_augment.py`, probablemente dirigida a influir en variabilidad de escritura, contraste y deformaciones.

El dataset Pinkas, publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0), contiene anotaciones a nivel de línea de manuscritos hebreos históricos con estructura de tasa de natalidad y matrimonios de comunidades judías. La nomenclatura del run (`k18`, `cap400`) sugiere 18 páginas de adaptación y algún tipo de límite de 400 (posiblemente longitud máxima de secuencia o número de pasos), aunque el model card no lo detalla. No se indica explícitamente si se aplicó RLHF, DPO ni otras técnicas de alineación, lo cual es coherente con un modelo de OCR/HTR.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea mediante decodificación CTC.
- Generación de transcripciones secuenciales a partir de imágenes de líneas manuscritas hebreas.
- Capacidad multilingüe: no disponible; el dominio declarado se restringe al dataset Pinkas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión general, audio): no disponibles. La entrada esperada es una imagen de línea de texto manuscrito y la salida una secuencia de caracteres.

## Casos de uso

- Línea base de experimentación en HTR hebreo: reproducir el run `crnn_real_aug_k18_cap400_s42` con la semilla 42 para comparar metodologías de augmentación y entrenamiento frente a otros runs de exp42.
- Análisis de errores sobre el split de desarrollo: usar `dev_predictions.tsv` con las 108 líneas de las 3 páginas de desarrollo para identificar patrones de fallo (confusiones entre caracteres hebreos, problemas con herencia, estirado de contraste).
- Investigación en adaptación a dominio con conjuntos pequeños: estudiar cómo se comporta un CRNN CTC entrenado desde cero con 564 líneas reales y augmentación frente a modelos preentrenados.
- Estudio de sensibility de la decodificación: el model card documenta decodificación greedy sobre páginas con contraste estirado; puede analizarse el impacto de cambiar el preprocesado (contraste, binarización) en CER/WER.
- Docencia en cursos de OCR/HTR: ejemplo didáctico y reproducible de pipeline completo con safetensors, predicciones y log de entrenamiento.
- Investigación sobre augmentación de datos: `pinkas_augment.py` puede evaluarse como componente separado del pipeline, comparando configuraciones de augmentación sobre el mismo corpus.
- Reproducibilidad y trazabilidad de experimentos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sirve como plantilla para registrar experimentos comparables en la serie exp42.

## Benchmarks y rendimiento

Datos de desarrollo reportados en el model card (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.9880 |
| WER (Word Error Rate) | 1.0000 |

No se han publicado resultados comparativos con modelos como Kraken, HTRMoo, TrOCR o similares en la información disponible. El WER de 1.0000 indica que prácticamente ninguna palabra se transcribe correctamente en el split de desarrollo, y el CER cercano a 1 sugiere errores a nivel de carácter en casi todos los casos. La coincidencia con la tasa esperable para un modelo que aún no ha aprendido la alineación sugiere inestabilidad de entrenamiento o datos insuficientes.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 5,33 M parámetros, la huella en VRAM es mínima, del orden de decenas de MB en fp32 (aproximadamente 21 MB para pesos) y menos de 10 MB en cuantización de 16 bits. El tamaño del repo figura como 0.0 GB, consistente con un modelo muy pequeño.
- GPU recomendadas: cualquier GPU consumer (GTX 10xx o superior, RTX 30xx/40xx), así como NVIDIA A100, H100 o T4, sin necesidad de memoria alta.
- Cabe en GPU consumer y también en CPU para inferencia, aunque la longitud de las secuencias CTC y el tamaño de las imágenes condicionan la latencia real.
- Opciones de despliegue: PyTorch o frameworks con soporte safetensors. vLLM, llama.cpp, Ollama y TGI no son aplicables a un modelo CRNN CTC de visión; el despliegue estándar sería un servidor propio con el código del proyectos exp42.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-pinkasadapt-cap400 | CRNN CTC HTR | 5,33 M | No aplica | MIT | Checkpoint experimental, 0 descargas |
| TrOCR (Microsoft) | Transformer vision-encoder + decoder | ~62 M (small) / ~334 M (base) | No aplica (secuencia de texto) | MIT | Ampliamente disponible |
| Kraken / HTRMoo (Riksarkivet) | Pipeline y modelos HTR para escritura histórica | No disponible | No disponible | MIT (Kraken) | Disponible en repositorios |
| Modelos de referencia para Pinkas | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa debe matizarse: los modelos de TrOCR y Kraken atienden scripts latinos o una amplia variedad de manuscritos históricos, mientras que el checkpoint aquí descrito se centra en el corpus Pinkas en hebreo y su rendimiento reportado (CER 0.9880) es muy inferior al de cualquiera de esas alternativas en sus respectivos dominios.

## Limitaciones y advertencias

- Rendimiento insuficiente para producción: CER 0.9880 y WER 1.0000 indican que el modelo no produce transcripciones útiles; solo debe usarse como referencia de experimento.
- Evaluación muy limitada: los resultados provienen de 3 páginas y 108 líneas de desarrollo; cualquier generalización fuera de ese conjunto es especulativa.
- Preprocesado sensible: la métrica se ha medido con estiramiento de contraste y decodificación greedy; cambios en preprocesado pueden alterar de forma drástica el CER.
- Sesgo de dominio y script: entrenado y ajustado exclusivamente con datos Pinkas (hebreo manuscrito), sin capacidades declaradas para otros idiomas o scripts.
- Riesgo de alucinación visual: como todo decodificador CTC sin restricciones léxicas, puede emitir caracteres plausibles en lugar de marcar rechazo, especialmente en regiones de bajo contraste.
- Licencia MIT del modelo, con la advertencia de que el dataset Pinkas es CC-BY-4.0; cualquier reutilización o redistribución debe cumplir ambas licencias y citar el dataset (Rabaev, Kurar Barakat, El-Sana, 2019).
- Sin evaluación de cuantización ni soporte documentado en runtimes de inferencia de alto nivel (vLLM, TGI): la integración requiere código propio.
- No se especifica la arquitectura exacta (número de capas, dimensiones) ni la precisión de los pesos, lo que dificulta la reproducibilidad sin consultar el repositorio del proyecto exp42.
- Cero descargas y cero likes en el momento de creación de la ficha: modelo sin validación externa ni uso comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt-cap400
- Dataset Pinkas (Zenodo, 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/records/3235507 (CC-BY-4.0)
- Repositorio de referencia para HTR (opcional, contexto): no disponible en la información proporcionada.
