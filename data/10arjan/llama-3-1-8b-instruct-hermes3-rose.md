# 10arjan/Llama-3.1-8B-Instruct-Hermes3-ROSE

## Resumen

Llama-3.1-8B-Instruct-Hermes3-ROSE es un modelo de lenguaje de 8.030 millones de parámetros publicado por el usuario 10arjan en Hugging Face el 22 de diciembre de 2026. Se trata de una fusión de pesos (weight merge) entre Meta Llama 3.1 8B Instruct y Nous Research Hermes 3 Llama 3.1 8B, generada con el método ROSE (Row-space Oriented Shrinkage Estimator) en la herramienta KinetixisMM, tomando como referencia el modelo base meta-llama/Llama-3.1-8B.

El objetivo del merge es combinar las capacidades de instrucción y seguridad ajustadas de Llama 3.1 8B Instruct con el ajuste conversacional y de formato ChatML de Hermes 3, añadiendo la diferencia combinada de ambos modelos respecto al base sin tener que ajustar densidades ni tasas de descarte. La relevancia es limitada: el repositorio tiene 0 descargas y 1 like, no incluye evaluación propia y el propio autor advierte de que el comportamiento de seguridad de los modelos originales puede no conservarse.

Arquitectura transformer decoder-only con 8.030.261.248 parámetros totales, pesos en bfloat16 (repositorio de 16,1 GB en safetensors), tokenizador y plantilla de chat heredados de Hermes 3 (ChatML). La ventana de contexto no está documentada en la información disponible, aunque los modelos base de Llama 3.1 soportan 128 000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), fusión de pesos por el método ROSE |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del repositorio (los modelos base Llama 3.1 declaran 128 000 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se listan repositorios GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (librería transformers, bfloat16) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una combinación de pesos (task-vector merge) entre meta-llama/Llama-3.1-8B-Instruct y NousResearch/Hermes-3-Llama-3.1-8B, con meta-llama/Llama-3.1-8B como base de referencia. ROSE calcula, por cada matriz de pesos, una pequeña regresión ridge usando las direcciones de entrada en las que cada experto se apoya (leídas de su task vector); las habilidades que no se solapan se suman y las que compiten se promedian. Los ajustes usados son los valores por defecto: energía 0,95, ridge 0,1, rango máximo 512, ponderación igual de ambos modelos y salida en bfloat16. La suma de la diferencia combinada se reincorpora al modelo base.

No se publican datos de entrenamiento propios: no hay tokens de preentrenamiento, composición de dataset ni etapas de RLHF/DPO específicas de este merge. El tokenizador y el formato de chat provienen de Hermes 3 (ChatML). El autor incluye en la model card una comparativa del método ROSE frente a otros métodos de fusión (RegMean, WUDI, TSV-M, Task Arithmetic, DELLA, DARE-TIES, TIES, SLERP) con puntuaciones de precisión media entre 0,23 y 0,75; esa tabla evalúa el método de merge, no este modelo concreto.

## Capacidades

- Generación de texto conversacional en formato ChatML (roles system/user/assistant).
- Instrucciones generales y ajuste conversacional combinando la orientación a instrucciones de Llama 3.1 8B Instruct con el ajuste de Hermes 3.
- Razonamiento y matemáticas heredados de los modelos base (sin datos de evaluación específicos del merge).
- Generación de código heredada de los modelos base, sin benchmarks publicados para este merge.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Razonamiento multi-paso y comportamiento agéntico: no documentado en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.
- Capacidad especial de "thinking mode", visión o audio: no disponible.

## Casos de uso

- Asistente conversacional en local: el modelo usa ChatML y cabe en una GPU de 24 GB en bfloat16, por lo que es adecuado para prototipos de chatbot multi-turno ejecutados en una RTX 4090 con transformers y device_map="auto".
- Servicio de generación de texto detrás de una API compatible con TGI: los tags del repositorio incluyen text-generation-inference y endpoints_compatible, lo que permite desplegarlo como endpoint de chat sin adaptar el tokenizador.
- Base para nuevas fusiones o ajustes: al estar publicado como merge reproducible con ajustes por defecto, sirve como punto de partida para experimentos de task arithmetic o DPO posteriores sobre un modelo con tokenizador ChatML.
- Evaluación comparativa de métodos de fusión: útil como caso práctico en estudios que comparen regresiones ridge y task vectors frente a SLERP o TIES sobre una misma familia de 8B.
- Prototipado de instrucciones generales en investigación: el modelo combina dos ajustes distintos de 8B, lo que permite medir la deriva de comportamientos de instrucción tras un merge antes de invertir en ajuste propio.
- Generación de texto en entornos con requisitos de licencia Llama 3.1: al heredar la Llama 3.1 Community License, se integra en flujos que ya cumplen la Acceptable Use Policy de Meta y permite reutilizar el stack de herramientas existente (Ollama, llama.cpp si se convierte a GGUF, vLLM).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no ha sido evaluado ("This model has not been benchmarked"). La tabla de puntuaciones de la model card corresponde a la comparativa del método ROSE y no a este modelo:

| Metodo | Muestras por experto | Puntuacion |
|---|---|---|
| ROSE | 32 | 0,75 |
| RegMean | 32 | 0,69 |
| WUDI (forma cerrada) | Ninguna | 0,51 |
| ROSE | Ninguna (sin datos) | 0,50 |
| TSV-M | Ninguna | 0,42 |
| Task Arithmetic | Ninguna | 0,36 |
| DELLA | Ninguna | 0,33 |
| DARE-TIES | Ninguna | 0,32 |
| TIES | Ninguna | 0,31 |
| SLERP | Ninguna | 0,23 |

Referencia del autor: el modelo base puntúa 0,18 y los expertos individuales 0,96 en ese mismo test de métodos de fusión.

## Requisitos de hardware

- En bfloat16 (formato publicado), 8,03 mil millones de parámetros ocupan aproximadamente 16,1 GB de pesos, más la caché KV; se necesita algo más de 18 GB de VRAM para inferencia con contexto moderado.
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB, L40S 48 GB; también funciona con una RTX 4090 24 GB o una RTX 3090 24 GB en bfloat16 con contexto corto.
- En consumer GPU: sí, en tarjetas de 24 GB (RTX 3090, 4090) con bfloat16 y contexto limitado; para 12-16 GB sería necesaria una cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: transformers con `device_map="auto"` (procedimiento documentado en la model card), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; llama.cpp u Ollama requerirían convertir el modelo a GGUF, no incluido.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Hermes3-ROSE | 8,03 B | No disponible en la ficha (base 128 000 tokens) | No evaluado | Llama 3.1 Community License | Hugging Face, 0 descargas, 1 like |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128 000 tokens | Benchmarks oficiales publicados por Meta | Llama 3.1 Community License | Hugging Face (modelo oficial) |
| NousResearch/Hermes-3-Llama-3.1-8B | 8,03 B | 128 000 tokens | Evaluado por Nous Research | Llama 3.1 Community License | Hugging Face |
| meta-llama/Llama-3.1-8B (base) | 8,03 B | 128 000 tokens | Puntuacion 0,18 en el test de ROSE | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- El autor indica que el modelo puede producir texto incorrecto, sesgado o dañino.
- El comportamiento de seguridad de Llama 3.1 8B Instruct puede no conservarse tras la fusión; hay que añadir salvaguardas propias en aplicaciones de cara al usuario.
- Riesgo de alucinación no caracterizado: no hay evaluaciones de fidelidad ni benchmarks publicados para este merge.
- No se documentan idiomas soportados ni la longitud de contexto efectiva tras la fusión; solo se conoce la del modelo base.
- No se ha publicado tokenizador alternativo ni cuantizaciones; el uso en hardware de menos de 24 GB requiere conversión manual.
- Licencia llama3.1: el uso comercial está permitido bajo la Llama 3.1 Community License, condicionado a cumplir la Acceptable Use Policy de Meta y a mantener la atribución "Built with Llama".
- Repositorio con 0 descargas y 1 like: no hay usuarios que hayan validado su calidad en producción; el autor recomienda evaluarlo en tareas propias antes de confiar en él.
- La tabla de benchmarks de la model card evalúa el método ROSE frente a otros métodos de fusión, no las capacidades de generación de este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/10arjan/Llama-3.1-8B-Instruct-Hermes3-ROSE
- Modelo base (fusión): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base (fusión): https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Modelo base de referencia: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1 Community: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- Política de uso aceptable de Meta: https://llama.meta.com/llama3_1/use-policy
