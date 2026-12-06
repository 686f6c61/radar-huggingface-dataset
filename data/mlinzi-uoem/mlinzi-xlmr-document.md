# mlinzi-uoem/mlinzi-xlmr-document

## Resumen

MLINZI-XLM-R-Document es un clasificador de texto basado en XLM-RoBERTa-base, desarrollado por el grupo de investigación MLINZI-UoEm. Su tarea es etiquetar un texto completo (en inglés, kiswahili o una mezcla de ambos) como contenido de examen, documento interno confidencial o ninguno de los dos. Forma parte de un prototipo de investigación que decide si permitir, censurar o bloquear un texto antes de compartirlo con una herramienta de IA externa, con el objetivo de proteger información sensible de instituciones universitarias.

El modelo es un fine-tuning de FacebookAI/xlm-roberta-base sobre 940 ejemplos sintéticos de entrenamiento del dataset mlinzi-uoem/mlinzi-data v1.0. Tiene 278 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0. Es relevante como referencia comparativa: el sistema MLINZI-UoEm no utiliza este modelo en producción, sino su variante mlinzi-afroxlmr-document, entrenada de la misma forma pero partiendo de AfroXLMR-base.

Este repositorio contiene cinco ejecuciones de entrenamiento (semillas 42 a 46) para evaluar la estabilidad del modelo. La semilla 42 está en la rama `main` y las demás en las ramas `seed-43` a `seed-46`. Se trata de un prototipo de investigación, no de una herramienta lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base), clasificación de secuencia |
| Parámetros totales | 278.045.955 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entrenamiento y puntuación como máximo) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original) |
| Idiomas soportados | Inglés (en), kiswahili (sw), texto mixto en-sw |
| Licencia | Apache 2.0 (modelo base XLM-R-base bajo licencia MIT) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | FacebookAI/xlm-roberta-base |
| Dataset de entrenamiento | mlinzi-uoem/mlinzi-data v1.0 (940 ejemplos sintéticos) |
| Tamaño del repositorio | 6,7 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de XLM-RoBERTa-base, un transformer encoder multilingüe presentado por Facebook AI (Conneau et al., 2020). La cabeza de clasificación produce una etiqueta a nivel de documento completo entre tres clases: contenido de examen, documento interno confidencial o ninguno. El entrenamiento se realizó sobre 940 ejemplos sintéticos del dataset mlinzi-uoem/mlinzi-data v1.0, con los mismos hiperparámetros que el modelo de referencia mlinzi-afroxlmr-document. Se ejecutaron cinco entrenamientos con semillas 42 a 46 para medir la variabilidad entre ejecuciones.

Las etiquetas siguen la guía de etiquetado pública del proyecto. El texto se trunca a un máximo de 256 tokens tanto en entrenamiento como en evaluación, lo que limita la cobertura de documentos largos. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un clasificador encoder. La innovación principal del proyecto no está en la arquitectura, sino en el enfoque de privacidad: clasificar contenido institucional sensible antes de enviarlo a herramientas de IA de terceros.

## Capacidades

- Clasificación de texto completo en tres clases: contenido de examen, documento interno confidencial o ninguno.
- Manejo de texto en inglés, kiswahili y mezclas de ambos idiomas en un mismo documento.
- Clasificación a nivel de documento (whole-text label), no por fragmentos.
- Integración con la librería transformers y con text-embeddings-inference.
- Compatible con endpoints de inferencia estándar (endpoints_compatible).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling ni capacidades de agente.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtrado previo al envío de texto a herramientas de IA externas: el modelo etiqueta un documento universitario como confidencial antes de que el usuario lo comparta con un servicio de terceros, permitiendo bloquearlo o censurarlo.
- Detección de contenido de examen en plataformas educativas: permite identificar enunciados o soluciones de exámenes que no deberían publicarse ni compartirse con asistentes externos.
- Clasificación de documentos internos en repositorios institucionales: etiqueta automáticamente material administrativo sensible para aplicar políticas de retención o acceso.
- Investigación comparativa de modelos base multilingües: sirve como referencia para comparar XLM-R-base con AfroXLMR-base en tareas de clasificación de privacidad en contextos africanos.
- Prototipado de políticas de gobernanza de datos: alimenta un pipeline de decisión (permitir, censurar, bloquear) en un entorno de investigación sobre protección de datos universitarios.
- Evaluación de robustez entre semillas: las cinco ejecuciones publicadas permiten estudiar la varianza de macro F1 en tareas de clasificación con datos sintéticos escasos.

## Benchmarks y rendimiento

Resultados publicados en la model card: media ± desviación estándar muestral de macro F1 entre las cinco ejecuciones, sobre predicciones sin postprocesar.

| Conjunto de evaluación | Macro F1 |
|---|---|
| Test v1.0 (134 ejemplos generados) | 0,845 ± 0,084 |
| Test escrito a mano (120 mensajes escritos por una persona) | 0,762 ± 0,084 |

No se han publicado comparativas numéricas directas con AfroXLMR-base en la información disponible; la model card remite a los documentos results/README.md y model-choice.md del repositorio de GitHub para la comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 M de parámetros) y unos 0,6 GB en fp16; el repositorio ocupa 6,7 GB por incluir las cinco ejecuciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints de inferencia compatibles; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (test v1.0) | Licencia | Uso en el sistema |
|---|---|---|---|---|---|
| mlinzi-xlmr-document (este) | 278 M | 256 tokens | 0,845 ± 0,084 | Apache 2.0 | Referencia comparativa |
| mlinzi-afroxlmr-document | No disponible | 256 tokens | No disponible en esta ficha | Apache 2.0 | Modelo usado por MLINZI-UoEm |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | No aplica (modelo base sin fine-tuning) | MIT | Punto de partida |

La comparación detallada con AfroXLMR-base, incluida la justificación de por qué se eligió ese modelo antes de las pruebas, se encuentra en los documentos del repositorio de GitHub del proyecto.

## Limitaciones y advertencias

- Entrenamiento exclusivamente con datos sintéticos (940 ejemplos), lo que limita la generalización a texto real.
- Conjunto de test escrito a mano muy pequeño (120 mensajes), con alta varianza entre semillas (± 0,084).
- Entrenamiento y puntuación sobre un máximo de 256 tokens por texto, por lo que los documentos largos se truncan.
- No se ha probado con registros universitarios reales.
- Es un prototipo de investigación: no debe usarse para proteger datos reales.
- Riesgo de alucinación y de falsos negativos en la clasificación de contenido sensible.
- Sesgos no documentados en la información disponible.
- Cobertura limitada a inglés y kiswahili; no se ha evaluado en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base XLM-R-base conserva su aviso MIT, que debe mantenerse.
- El sistema MLINZI-UoEm no utiliza este modelo, sino mlinzi-afroxlmr-document.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlinzi-uoem/mlinzi-xlmr-document
- Modelo de referencia usado por el sistema: https://huggingface.co/mlinzi-uoem/mlinzi-afroxlmr-document
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset: https://huggingface.co/datasets/mlinzi-uoem/mlinzi-data
- Repositorio del proyecto: https://github.com/mlinzi-uoem/mlinzi-uoem
- Guía de etiquetado: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/labeling-guide.md
- Resultados comparativos: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/results/README.md
- Justificación del modelo elegido: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/model-choice.md
- Repositorio fairseq (liberación original de XLM-R): https://github.com/facebookresearch/fairseq
