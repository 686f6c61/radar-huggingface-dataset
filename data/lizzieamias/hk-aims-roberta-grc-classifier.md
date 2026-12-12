# lizzieamias/hk-aims-roberta-grc-classifier

## Resumen

El HK-AIMS RoBERTa GRC Classifier es un modelo de clasificación de texto en inglés desarrollado por lizzieamias como parte del proyecto de curso ISOM5160 Group 10 de la Universidad de Ciencia y Tecnología de Hong Kong (HKUST). Se trata de un fine-tuning de `FacebookAI/roberta-base` (124,6 millones de parámetros) que clasifica descripciones de vulnerabilidades en cuatro dominios de control GRC (governance, risk y compliance) simulados para un caso de uso bancario.

El modelo resuelve un problema concreto: automatizar el triaje de vulnerabilidades hacia controles ISO 27001 del anexo A.8, en el marco de una demostración inspirada en los requisitos del HKMA C-RAF (Cyber Resilience Assessment Framework) de Hong Kong. Clasifica cada descripción en una de cuatro etiquetas: riesgo de terceros, gestión de vulnerabilidades, protección de datos y logging/monitorización.

Es relevante como ejemplo compacto y reproducible de aplicación de modelos encoder pequeños a tareas de cumplimiento normativo, con métricas publicadas (85,08% de accuracy y 85,14% de macro-F1 en test) y una latencia de inferencia en CPU de 0,0694 segundos por descripción. No es un modelo de propósito general ni un producto comercial: es una demostración académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | 124.648.708 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder de 12 capas y 124,6 millones de parámetros, y se fine-tunea como clasificador de secuencias con cuatro etiquetas de salida. La longitud máxima de secuencia es de 256 tokens, suficiente para descripciones de vulnerabilidades CVE/CWE. El entrenamiento se realizó durante 3 épocas con learning rate de 2e-5, batch size de 8 y selección del checkpoint con mayor macro-F1 en validación.

Los datos de entrenamiento derivan de `xamxte/cve-to-cwe`, mapeando identificadores CWE explícitos a las cuatro etiquetas HK-AIMS. El conjunto mapeado contiene 1.496 ejemplos balanceados: 1.000 de entrenamiento, 248 de validación y 248 de test, preservando los splits del dataset original. Las etiquetas del conjunto fuente fueron reetiquetadas con asistencia de IA, y los ejemplos de validación y test se filtraron por acuerdo entre anotadores. La etiqueta de logging/monitorización agrupa casos de logging insuficiente, omisión de información relevante, inyección de logs e inserción de información sensible en logs (incluido CWE-532).

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de control GRC: `A.8_THIRD_PARTY_RISK`, `A.8_VULNERABILITY_MGMT`, `A.8_DATA_PROTECTION` y `A.8_LOGGING_MONITORING`.
- Mapeo de descripciones de vulnerabilidades (CVE/CWE) a dominios de control ISO 27001 del anexo A.8.
- Inferencia rápida en CPU (0,0694 s por descripción de media), apta para procesamiento por lotes.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Triaje automatizado de vulnerabilidades en un SOC: el modelo asigna cada descripción CVE a un dominio de control, permitiendo enrutar los tickets al equipo de GRC correspondiente y priorizar la revisión manual.
- Preclasificación en pipelines de gestión de vulnerabilidades: integrado como paso previo a la revisión humana, reduce el volumen de tickets que llegan sin categoría y acelera la asignación de responsables.
- Mapeo de hallazgos de escáneres a controles ISO 27001: las descripciones de vulnerabilidades se traducen a controles A.8, facilitando la evidencia de cumplimiento en auditorías.
- Enriquecimiento de bases de datos de vulnerabilidades: se puede ejecutar por lotes sobre catálogos CVE para añadir una etiqueta de dominio de control y construir informes agregados por área.
- Demostración y docencia en GRC y ciberseguridad: sirve como ejemplo reproducible de fine-tuning de un encoder pequeño para tareas de cumplimiento, con métricas y protocolo documentados.
- Filtrado de señales en alertas de logging: identifica descripciones relacionadas con logging insuficiente o fuga de información sensible en logs, útil para priorizar revisiones de monitorización.
- Prototipado rápido en entornos con recursos limitados: al ejecutarse en CPU en menos de 0,1 s por ejemplo, permite validar un flujo de clasificación GRC sin infraestructura GPU.

## Benchmarks y rendimiento

Conjunto de test retenido: 248 ejemplos, 62 por clase.

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| Baseline con encoder congelado | 76,61% | 76,22% |
| HK-AIMS RoBERTa (fine-tuned) | 85,08% | 85,14% |
| DistilBERT (mismo protocolo) | no disponible | 84,38% |
| BERT (mismo protocolo) | no disponible | 82,28% |

Latencia media de inferencia en CPU local: 0,0694 segundos por descripción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (124,6 M de parámetros), menos de 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4090 y similares; también funciona en CPU.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), TorchServe, ONNX Runtime, así como cuantización y exportación con herramientas externas (por ejemplo, llama.cpp no aplica a este formato, pero sí ONNX o cuantización dinámica de PyTorch).
- Throughput estimado: aproximadamente 14 descripciones por segundo en CPU de un solo núcleo según la latencia publicada; considerablemente mayor en GPU y con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HK-AIMS RoBERTa GRC Classifier | 124,6 M | 256 tokens | 85,14% | cc-by-4.0 | Hugging Face |
| DistilBERT (mismo protocolo) | no disponible | no disponible | 84,38% | no disponible | no disponible |
| BERT base (mismo protocolo) | no disponible | no disponible | 82,28% | no disponible | no disponible |
| FacebookAI/roberta-base (base) | 124,6 M | 512 tokens | no aplica (no clasificador) | MIT | Hugging Face |

Los dos comparadores (DistilBERT y BERT) se entrenaron bajo el mismo protocolo según la model card, pero no se detallan sus parámetros ni su licencia en la información disponible.

## Limitaciones y advertencias

- Es una demostración de proyecto de curso, no un producto validado para producción; no fue encargada por Standard Chartered ni entrenada con datos internos del banco.
- El mapeo de CWE a dominios GRC es una simplificación: algunas vulnerabilidades pueden pertenecer a más de un dominio de control.
- Las predicciones con confianza inferior al 80% deberían pasar por revisión manual de GRC, según el propio autor.
- No debe usarse como única base para decisiones de seguridad en producción.
- Las etiquetas del conjunto fuente fueron reetiquetadas con asistencia de IA, lo que puede introducir sesgos o errores sistemáticos.
- Solo admite inglés; no cubre otros idiomas.
- Ventana de contexto limitada a 256 tokens: descripciones largas se truncan.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo no está diseñado ni validado para ese fin.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en descripciones ambiguas o fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lizzieamias/hk-aims-roberta-grc-classifier
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset de origen: https://huggingface.co/datasets/xamxte/cve-to-cwe
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
- Repositorio de Transformers: https://github.com/huggingface/transformers
