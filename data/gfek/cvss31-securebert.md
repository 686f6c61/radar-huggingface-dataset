# gfek/cvss31-securebert

## Resumen

cvss31-securebert es un modelo de clasificación de texto desarrollado por George Fekkas que predice el vector base completo de CVSS v3.1 (AV, AC, PR, UI, S, C, I, A) a partir de la descripción de una vulnerabilidad. A partir del vector predicho calcula la puntuación base y la severidad aplicando la fórmula oficial de CVSS 3.1. Está construido sobre SecureBERT, un encoder RoBERTa con preentrenamiento en dominio de seguridad, y se distribuye como pipeline de spaCy 3.8 con ocho cabezas de clasificación de elección única sobre un encoder compartido.

El modelo resuelve un problema concreto de triaje en seguridad: estimar de forma aproximada la severidad de un CVE nuevo o de un aviso sin puntuar, antes o sin el análisis de NVD. Cada métrica del vector viene acompañada de una confianza (la probabilidad del valor elegido), de modo que el analista sabe qué componentes del vector conviene revisar primero. La decodificación incorpora sesgos fijos ajustados para maximizar la exactitud del vector completo manteniendo un recall de severidad Alta/Crítica de al menos 0,94, lo que inclina deliberadamente las predicciones hacia puntuaciones más altas.

Es relevante por su enfoque operativo: no pretende sustituir al analista ni al score de NVD, sino priorizar revisiones y estimaciones masivas. El modelo solo soporta inglés, únicamente métricas base (no temporales ni ambientales, ni CVSS v4.0) y hereda la licencia BigScience OpenRAIL-M de SecureBERT, con sus restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SecureBERT (RoBERTa con preentrenamiento en dominio de seguridad) con 8 cabezas de clasificación de elección única sobre encoder compartido; pipeline spaCy 3.8 + spacy-transformers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas solapadas de 128 tokens con stride 96 (cubre textos largos por fragmentación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | bigscience-openrail-m (heredada de SecureBERT; se aplican sus restricciones de uso) |
| Formato de pesos | Paquete spaCy (Python package `en_cvss31_securebert`); tamaño del repo 0.5 GB |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de SecureBERT (RoBERTa preentrenado en corpus de seguridad) y añade ocho cabezas de clasificación que predicen, respectivamente, los valores de las métricas base de CVSS v3.1: AV (N/A/L/P), AC (L/H), PR (N/L/H), UI (N/R), S (U/C) y C, I y A (cada una N/L/H). El texto se procesa en ventanas solapadas de 128 tokens con stride 96 para cubrir descripciones largas. La decodificación aplica un sesgo fijo a la log-probabilidad de cada valor antes del argmax; esos sesgos se ajustaron sobre una partición de calibración reservada para maximizar la exactitud del vector completo sujeto a mantener un recall de Alta/Crítica de al menos 0,94. Los sesgos se incluyen en el `meta.json` del modelo bajo `cvss_decoding_biases`.

El entrenamiento usa registros CVE de NVD recuperados en noviembre de 2026: 165.161 CVE únicos (146.868 puntuados por NVD y 18.293 puntuados por el CNA), con fechas de publicación entre 1999-09-29 y 2026-11-13 (el 99 % posteriores a 2016). Las etiquetas son el vector del analista de NVD (`nvd@nist.gov`) cuando existe y, en su defecto, el vector v3.1 del CNA (11 % de los ejemplos). Se deduplicaron CVE con descripción idéntica tras normalizar (enmascarando IDs y números de versión). La evaluación publicada corresponde a la misma receta entrenada sin los 18.240 CVE más recientes, reservados como partición de calibración (3.000 CVE) y conjunto de test; el modelo liberado vio aproximadamente un 12 % más de datos. El transformer se entrenó localmente con spaCy en una GPU Apple M4 Max. El proceso de desarrollo, evaluación y control de calidad de etiquetas se gestionó con la plataforma Ellf.

## Capacidades

- Predicción del vector base completo de CVSS v3.1 (AV, AC, PR, UI, S, C, I, A) a partir de una descripción de vulnerabilidad en inglés.
- Cálculo de la puntuación base y la severidad mediante la fórmula oficial de CVSS 3.1.
- Confianza por métrica: probabilidad del valor elegido, con confianza global definida como la mínima de las métricas.
- Procesamiento de textos largos mediante ventanas solapadas de 128 tokens (stride 96).
- Clasificación de texto de dominio de seguridad (CVE, avisos, descripciones de vulnerabilidades).
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de CVE recién publicados: obtener una primera estimación del vector CVSS v3.1 antes de que NVD publique su análisis, para priorizar qué vulnerabilidades revisar primero.
- Estimación masiva de severidad: puntuar aproximadamente un lote de avisos sin score para ordenar la cola de trabajo de un equipo de seguridad.
- Revisión guiada por confianza: usar la confianza por métrica para identificar qué componentes del vector (por ejemplo, PR o UI) requieren verificación manual antes de aceptar la puntuación.
- Enriquecimiento de bases de datos internas de vulnerabilidades: añadir un vector y una severidad estimados a registros que carecen de puntuación formal.
- Comparación con etiquetas de CNA: contrastar la predicción del modelo con el vector publicado por el fabricante para detectar discrepancias que merezcan revisión.
- Filtrado previo en pipelines de gestión de parches: clasificar avisos entrantes por severidad estimada para enrutar los casos de Alta/Crítica a revisión prioritaria.
- Apoyo a la formación y auditoría de analistas: mostrar el vector predicho con sus confianzas como punto de partida documentado en un proceso de puntuación.

## Benchmarks y rendimiento

La información disponible menciona métricas de evaluación (exactitud del vector completo, MAE de la puntuación, severidad, recall de Alta/Crítica y puntuaciones por métrica) y un objetivo de recall de Alta/Crítica de al menos 0,94 en la partición de calibración, pero no incluye los valores numéricos de los resultados.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,5 GB; el modelo base es un encoder tipo RoBERTa, por lo que la inferencia es ligera en comparación con modelos generativos.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del encoder, debería caber en GPUs de consumo con varios GB de VRAM, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una GPU Apple M4 Max.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del encoder, pero no confirmado en la información disponible.
- Opciones de despliegue: paquete spaCy (`en_cvss31_securebert`) con spaCy 3.8 y spacy-transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numérico ni de comparaciones publicadas con otros modelos de predicción de CVSS en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cvss31-securebert | no disponible | ventanas de 128 tokens (stride 96) | no disponible | bigscience-openrail-m | Hugging Face (spaCy) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No sustituye la puntuación de un analista ni la de NVD: el modelo no conoce la configuración del sistema afectado, los detalles de explotación ni nada que no esté en el texto.
- Solo produce métricas base de CVSS v3.1; no genera puntuaciones temporales, ambientales ni CVSS v4.0.
- No debe usarse para decisiones totalmente automáticas: no cerrar ni despriorizar vulnerabilidades sin revisión humana.
- La decodificación está sesgada deliberadamente hacia puntuaciones más altas para mantener el recall de Alta/Crítica, lo que puede inflar severidades en casos ambiguos.
- Solo soporta inglés; las descripciones en otros idiomas no están cubiertas.
- Riesgo de alucinación o etiquetas incorrectas inherente a la clasificación; la confianza por métrica ayuda a detectarlo, pero no lo elimina.
- Las etiquetas de entrenamiento proceden de NVD y CNA; una revisión experta mostró una concordancia de aproximadamente el 91 % en la métrica PR entre NVD y el criterio del experto, lo que indica ruido de etiquetado.
- Licencia bigscience-openrail-m heredada de SecureBERT: sus restricciones de uso se aplican al modelo y a cualquier derivado, incluido el uso comercial.
- El modelo liberado se entrenó con datos hasta 2025-09-23 (más los CVE posteriores de la partición de calibración), por lo que puede no reflejar patrones de vulnerabilidades muy recientes.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/gfek/cvss31-securebert)
- [Foro de discusión del modelo](https://huggingface.co/gfek/cvss31-securebert/discussions)
- [SecureBERT (modelo base)](https://huggingface.co/ehsanaghaei/SecureBERT)
- [Licencia BigScience OpenRAIL-M](https://huggingface.co/spaces/bigscience/license)
- [Ellf](https://ellf.ai)
