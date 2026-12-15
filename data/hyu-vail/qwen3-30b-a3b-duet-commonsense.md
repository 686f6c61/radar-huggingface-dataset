# HYU-VAIL/Qwen3-30B-A3B-DUET-Commonsense

## Resumen

Qwen3-30B-A3B-DUET-Commonsense es una variante de Qwen3-30B-A3B (modelo MoE de Qwen) con pesos ternarios (−1, 0, +1) en las capas lineales de atención y MLP, afinada mediante el método DUET (Discrete Weight Updates for Extreme Low-Bit Training without Master Weights) sobre el conjunto Commonsense170K. Lo publica HYU-VAIL, grupo de investigación de la Universidad de Hanyang, y su objetivo es demostrar que es posible entrenar modelos ternarios sin mantener pesos maestros en precisión completa.

El modelo ocupa 7,7 GB en formato empaquetado ternario frente a los 61,1 GB de la versión bf16, lo que supone una reducción de aproximadamente 8x en almacenamiento. No es un modelo de chat general: está entrenado específicamente para responder preguntas de sentido común en formato de opción múltiple, generando la respuesta con búsqueda por haz (beam search de 4 haces, hasta 32 tokens nuevos).

Es relevante porque valida empíricamente el enfoque DUET sobre un MoE de 30B parámetros totales, mostrando que la actualización directa de pesos ternarios sin copia maestra mantiene un rendimiento competitivo (86,03 % de media en ocho benchmarks de sentido común). Los pesos se distribuyen en formato ternario empaquetado y requieren el código de DUET para carga directa, o bien un script de desempaquetado a bf16 para usar con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3 MoE) con pesos ternarios en capas lineales de atención y MLP |
| Parametros totales | 30B (heredados de Qwen3-30B-A3B; parámetros activos no disponibles) |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero la model card no detalla el número activo tras la ternarización) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (−1, 0, +1) con una escala por cada 128 pesos; embeddings, norms, output head y routers de expertos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ternario empaquetado (formato propio de DUET); conversión a bf16 mediante `unpack.py` |

## Arquitectura y entrenamiento

El modelo parte de la versión ternaria CAT-Q de Qwen3-30B-A3B, que a su vez es una cuantización ternaria del MoE Qwen3-30B-A3B. Sobre esa base, se aplica el método DUET, que actualiza directamente los pesos ternarios sin mantener pesos maestros en precisión completa. Las capas lineales de atención y MLP se representan con valores en {−1, 0, +1} y una escala compartida por cada bloque de 128 pesos; el resto de componentes (embeddings, capas de normalización, cabeza de salida y routers de los expertos) permanecen en bf16.

El entrenamiento se realizó durante una época sobre Commonsense170K, un dataset de preguntas de sentido común en formato de opción múltiple. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación. La innovación técnica principal es la eliminación de los pesos maestros en el entrenamiento de precisión extremadamente baja, lo que reduce el coste de memoria durante el ajuste fino.

## Capacidades

- Generación de texto orientada a responder preguntas de sentido común en formato de opción múltiple.
- Selección de respuesta mediante generación con beam search (4 haces, hasta 32 tokens nuevos).
- No es un modelo de chat general ni está diseñado para conversación abierta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Evaluación de métodos de cuantización extrema: el modelo sirve como referencia reproducible para comparar el rendimiento de técnicas ternarias sin pesos maestros frente a cuantizaciones post-entrenamiento o entrenamientos con maestros en precisión completa, usando los ocho benchmarks de sentido común publicados.
- Investigación en entrenamiento de baja precisión: permite estudiar cómo afecta la ternarización a un MoE de 30B y validar la hipótesis de DUET sobre arquitecturas grandes, dado que el repo incluye el código de carga y desempaquetado.
- Clasificación de respuestas en pipelines de evaluación de sentido común: puede integrarse en un harness de evaluación tipo lm-evaluation-harness para generar la opción correcta en tareas BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC y OBQA.
- Despliegue con restricciones de memoria: al ocupar 7,7 GB empaquetado frente a 61,1 GB en bf16, es adecuado para entornos donde el almacenamiento o la memoria son limitados y solo se necesita la tarea de opción múltiple de sentido común.
- Base para experimentos de ajuste fino ternario: al no requerir pesos maestros, puede servir como punto de partida para nuevos ciclos de entrenamiento DUET sobre otros datasets de opción múltiple sin duplicar el coste de memoria.
- Estudio de la interacción entre routers MoE en bf16 y capas lineales ternarias: el modelo mantiene los routers en bf16 mientras ternariza atención y MLP, lo que permite analizar el efecto de esa combinación en el enrutamiento de expertos.

## Benchmarks y rendimiento

Precisión (%) en los conjuntos de test de sentido común. El modelo genera su respuesta con beam search de 4 haces y hasta 32 tokens nuevos.

| Benchmark | Precisión (%) |
|---|---:|
| BoolQ | 70,95 |
| PIQA | 87,54 |
| SIQA | 81,68 |
| HellaSwag | 93,00 |
| WinoGrande | 86,35 |
| ARC-c | 85,58 |
| ARC-e | 94,95 |
| OBQA | 88,20 |
| Media | 86,03 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 7,7 GB en formato ternario empaquetado; la conversión a bf16 requiere 61 GB de disco y, presumiblemente, VRAM equivalente para cargar el modelo en bf16 en GPU.
- GPU recomendadas: no disponibles. Para la carga directa con el código de DUET, el requisito de VRAM no está especificado en la model card.
- Cabe en consumer GPU: no disponible. El tamaño empaquetado de 7,7 GB sugiere que podría caber en GPUs de 16-24 GB, pero no se confirma en la información proporcionada.
- Opciones de despliegue: carga directa con el código de DUET (`duet.inference.load`) o conversión a bf16 con `unpack.py` para usar con `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-DUET-Commonsense | 30B (MoE) | no disponible | 86,03 % media en 8 benchmarks de sentido común | Apache 2.0 | Hugging Face (HYU-VAIL) |
| Qwen/Qwen3-30B-A3B (base) | 30B (MoE) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |
| IntelLabsChina/CAT-Q (versión ternaria de partida) | 30B (MoE, ternario) | no disponible | no disponible en esta ficha | no disponible | Hugging Face (IntelLabsChina) |

La comparativa se limita a los modelos citados en la información proporcionada; no hay datos de rendimiento de las alternativas para contrastar directamente.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para responder preguntas de sentido común en formato de opción múltiple; no es un modelo de chat general y su uso fuera de esa tarea no está validado.
- Los pesos están en formato ternario empaquetado propio de DUET; no se cargan directamente con `transformers` sin ejecutar antes `unpack.py`, que requiere 61 GB de disco.
- No se especifican los idiomas soportados, por lo que no hay garantía de comportamiento multilingüe.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la versión CAT-Q de partida pueden tener condiciones adicionales que no se detallan en la información disponible.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No hay datos de latencia, throughput ni requisitos de VRAM confirmados para producción.

## Enlaces

- Hugging Face: https://huggingface.co/HYU-VAIL/Qwen3-30B-A3B-DUET-Commonsense
- Paper DUET: https://arxiv.org/abs/2612.18371
- Código DUET: https://github.com/HYU-VAIL/DUET
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Versión ternaria de partida (CAT-Q): https://huggingface.co/IntelLabsChina/CAT-Q
