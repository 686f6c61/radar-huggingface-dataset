# HYU-VAIL/Qwen3-32B-DUET-Commonsense

## Resumen

Qwen3-32B-DUET-Commonsense es una variante de Qwen3-32B con pesos ternarios (−1, 0, +1) en las capas lineales de atencion y MLP, afinada sobre preguntas de opcion multiple de sentido comun mediante el metodo DUET (Discrete Weight Updates for Extreme Low-Bit Training without Master Weights). Lo desarrolla el grupo HYU-VAIL y se publica bajo licencia Apache 2.0. El modelo base es Qwen3-32B y el punto de partida del ajuste es la version ternaria CAT-Q de IntelLabsChina.

El interes practico reside en el metodo: DUET actualiza directamente los pesos ternarios sin mantener copias maestras en precision completa, lo que reduce drasticamente la huella de almacenamiento (9,8 GB frente a 65,5 GB en bf16) y simplifica el entrenamiento de modelos de muy bajo bit. El modelo resultante no es un asistente conversacional general, sino un clasificador de respuestas para tareas de sentido comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-32B), pesos ternarios en capas lineales de atencion y MLP |
| Parametros totales | ~32 000 millones (base Qwen3-32B); almacenados en formato ternario empaquetado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ternaria (−1, 0, +1) con una escala por cada 128 pesos; embeddings, normas y cabeza de salida en bf16; conversion a bf16 disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Ternario empaquetado (carga via DUET); conversion a bf16 para transformers |

## Arquitectura y entrenamiento

El modelo parte de la version ternaria CAT-Q de Qwen3-32B. Las capas lineales de atencion y MLP se representan con pesos en {−1, 0, +1} y una escala por cada bloque de 128 pesos; los embeddings, las capas de normalizacion y la cabeza de salida permanecen en bf16. El ajuste se realiza con DUET, que actualiza directamente los pesos ternarios sin mantener pesos maestros en precision completa.

El entrenamiento usa el conjunto Commonsense170K durante una epoca. El modelo se entrena para seleccionar la respuesta correcta en preguntas de opcion multiple de sentido comun, no para generacion abierta ni conversacion general.

## Capacidades

- Clasificacion de respuestas en preguntas de opcion multiple de sentido comun (BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-c, ARC-e, OBQA).
- Generacion de la respuesta mediante beam search (4 beams, hasta 32 tokens nuevos).
- No esta disenado como modelo de chat general ni como asistente conversacional.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de sentido comun en investigacion: el modelo sirve como referencia para medir el impacto de pesos ternarios en tareas de razonamiento cotidiano, comparando su precision media del 89,92 % frente a versiones en precision completa.
- Clasificacion de respuestas en pipelines de QA de opcion multiple: se puede integrar como componente que puntua o selecciona candidatos en bancos de preguntas de sentido comun.
- Experimentos de entrenamiento de muy bajo bit: el modelo es un caso reproducible del metodo DUET, util para investigar actualizacion de pesos ternarios sin pesos maestros.
- Despliegue con restricciones severas de memoria: al ocupar 9,8 GB en formato ternario, permite ejecutar un modelo de 32B en entornos donde bf16 (65,5 GB) no es viable.
- Base para afinado posterior en tareas de clasificacion: al mantener embeddings y cabeza en bf16, se puede reentrenar la cabeza de salida para nuevas tareas de opcion multiple.
- Estudio de degradacion por cuantizacion extrema: permite comparar precisiones por tarea (PIQA 91,13 % frente a ARC-e 97,31 %) para analizar que tipos de razonamiento sufren mas con pesos ternarios.

## Benchmarks y rendimiento

Precision (%) en los conjuntos de test de sentido comun, con generacion de respuesta mediante beam search (4 beams, hasta 32 tokens nuevos):

| BoolQ | PIQA | SIQA | HellaSwag | WinoGrande | ARC-c | ARC-e | OBQA | Avg |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 74,98 | 91,13 | 83,47 | 95,63 | 91,24 | 91,98 | 97,31 | 93,60 | 89,92 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en esta misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB en formato ternario empaquetado (9,8 GB de pesos); en bf16 convertido, alrededor de 66 GB.
- GPU recomendadas: para el formato ternario, GPU consumer de gama alta con 12-16 GB (por ejemplo RTX 4080/4090) pueden alojar los pesos; para bf16, se requiere A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en consumer GPU: si, en formato ternario empaquetado con al menos 12 GB de VRAM; en bf16 no cabe en consumer GPU.
- Opciones de despliegue: carga directa con el codigo DUET (`duet.inference.load`); conversion a bf16 para `transformers` (requiere 66 GB de disco y ejecucion en CPU de la conversion). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sentido comun | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-DUET-Commonsense | ~32B (ternario) | No disponible | Avg 89,92 % en 8 tareas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-32B (bf16) | ~32B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| IntelLabsChina/CAT-Q (ternario, base del ajuste) | ~32B (ternario) | No disponible | No disponible en la informacion | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un chat general: esta entrenado exclusivamente para responder preguntas de opcion multiple de sentido comun; usarlo como asistente conversacional producira resultados pobres.
- Riesgo de alucinacion en generacion abierta: fuera de la tarea de seleccion de respuesta, el comportamiento no esta garantizado.
- La carga de los pesos requiere el codigo DUET o una conversion previa a bf16; no es compatible directamente con `transformers` sin ese paso.
- La conversion a bf16 necesita 66 GB de disco y se ejecuta en CPU.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el conjunto de entrenamiento (Commonsense170K) es en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-32B y la version CAT-Q de partida pueden tener condiciones adicionales que deben verificarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HYU-VAIL/Qwen3-32B-DUET-Commonsense
- Paper DUET: https://arxiv.org/abs/2612.18371
- Codigo DUET: https://github.com/HYU-VAIL/DUET
- Modelo base ternario CAT-Q: https://huggingface.co/IntelLabsChina/CAT-Q
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
