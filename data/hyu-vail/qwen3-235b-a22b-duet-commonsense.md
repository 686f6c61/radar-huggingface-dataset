# HYU-VAIL/Qwen3-235B-A22B-DUET-Commonsense

## Resumen

Qwen3-235B-A22B-DUET-Commonsense es una variante con pesos ternarios (−1, 0, +1) del modelo Qwen3-235B-A22B de Alibaba, desarrollada por HYU-VAIL y ajustada mediante el metodo DUET para tareas de preguntas de sentido comun con opciones multiples. El modelo mantiene la arquitectura MoE original (235.000 millones de parametros totales, 22.000 millones activos) pero comprime las capas lineales de atencion y MLP a pesos ternarios con una escala por cada 128 pesos, reduciendo el repositorio a 53,0 GB frente a los 470,2 GB de la version en bf16.

La innovacion principal es que DUET actualiza directamente los pesos ternarios sin mantener copias maestras en precision completa, lo que permite entrenar en un regimen de bit extremadamente bajo. El modelo esta especializado en responder preguntas de sentido comun de opcion multiple y no esta disenado como un chatbot generalista. Su relevancia radica en demostrar que un modelo MoE de gran escala puede ajustarse y servirse con pesos ternarios manteniendo un rendimiento competitivo en benchmarks de sentido comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer con mezcla de expertos) |
| Parametros totales | 235.000 millones |
| Parametros activos | 22.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria empaquetada (−1, 0, +1) con una escala por cada 128 pesos; conversion a bf16 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato ternario empaquetado propio de DUET; conversion a bf16 para transformers |

## Arquitectura y entrenamiento

El modelo parte de la version ternaria CAT-Q de Qwen3-235B-A22B, desarrollada por IntelLabsChina, y se ajusta con DUET sobre el dataset Commonsense170K durante una epoca. DUET actualiza los pesos ternarios de forma discreta y directa, sin mantener pesos maestros en precision completa, lo que elimina la necesidad de almacenar copias bf16 durante el entrenamiento. Los pesos ternarios cubren todas las capas lineales de atencion y MLP, con una escala por cada 128 pesos; las embeddings, las normalizaciones, la cabeza de salida y los routers de expertos permanecen en bf16.

La tarea de ajuste es la seleccion de respuesta en preguntas de sentido comun de opcion multiple. El modelo genera su respuesta mediante busqueda por haces con 4 haces y hasta 32 tokens nuevos.

## Capacidades

- Generacion de texto orientada a responder preguntas de sentido comun de opcion multiple.
- Razonamiento sobre conocimiento cotidiano y sentido comun (evaluado en BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-c, ARC-e y OBQA).
- No es un modelo de chat generalista; la model card indica explicitamente que esta entrenado para elegir una respuesta a una pregunta de sentido comun.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion academica de cuantizacion ternaria: sirve como referencia para investigar el rendimiento de modelos MoE de gran escala con pesos ternarios sin pesos maestros, comparando directamente con la version bf16 de Qwen3-235B-A22B.
- Investigacion en ajuste fino de bajo bit: permite reproducir el metodo DUET sobre un modelo MoE de 235.000 millones de parametros y estudiar la estabilidad del entrenamiento ternario.
- Clasificacion de sentido comun en pipelines de evaluacion: el modelo puede integrarse en baterias de evaluacion automatica de modelos de lenguaje para medir capacidades de razonamiento cotidiano.
- Servicio de inferencia con huella de memoria reducida: al ocupar 53,0 GB en formato ternario frente a 470,2 GB en bf16, permite desplegar un modelo de 235.000 millones de parametros en infraestructura con menos memoria que la requerida por la version completa.
- Generacion de respuestas en tareas de opcion multiple: util en entornos educativos o de evaluacion donde se necesita seleccionar la respuesta correcta entre varias opciones sobre conocimiento general.
- Estudio de trade-offs precision-rendimiento: permite analizar la perdida de precision al pasar de bf16 a ternario en tareas de sentido comun concretas.

## Benchmarks y rendimiento

Precision (%) en los conjuntos de test de sentido comun, con generacion mediante busqueda por haces de 4 haces y hasta 32 tokens nuevos:

| BoolQ | PIQA | SIQA | HellaSwag | WinoGrande | ARC-c | ARC-e | OBQA | Avg |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 73,43 | 92,17 | 83,21 | 95,91 | 91,95 | 92,49 | 97,05 | 95,00 | 90,15 |

No se han publicado en la informacion disponible resultados comparativos frente a la version bf16 de Qwen3-235B-A22B ni frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 53,0 GB en formato ternario empaquetado; aproximadamente 470,2 GB en bf16 tras la conversion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repositorio, la version ternaria requiere GPUs con al menos 64 GB de memoria (por ejemplo, A100 80 GB o H100 80 GB) o configuraciones multi-GPU.
- Cabe en consumer GPU: no en configuracion de una sola GPU de consumo; la version ternaria de 53,0 GB supera la VRAM de las RTX 4090 (24 GB) y similares.
- Opciones de despliegue: carga directa mediante el codigo de DUET (`duet.inference.load`) o conversion a bf16 con `unpack.py` para su uso con `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-235B-A22B-DUET-Commonsense | 235.000 M totales / 22.000 M activos | no disponible | Apache 2.0 | Ternario empaquetado (53,0 GB) | Ajustado con DUET para sentido comun |
| Qwen3-235B-A22B (base) | 235.000 M totales / 22.000 M activos | no disponible | Apache 2.0 | bf16 (470,2 GB) | Modelo base generalista |
| CAT-Q (version ternaria de IntelLabsChina) | 235.000 M totales / 22.000 M activos | no disponible | no disponible | Ternario | Punto de partida del ajuste DUET |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para responder preguntas de sentido comun de opcion multiple; no es un modelo de chat generalista y su uso fuera de esa tarea no esta garantizado.
- Riesgo de alucinacion: no se han publicado analisis especificos en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el punto de partida ternario pueden tener condiciones adicionales que deben verificarse.
- La carga directa requiere el codigo de DUET; la conversion a bf16 necesita 470 GB de disco y se ejecuta en CPU.
- El metodo DUET no mantiene pesos maestros en precision completa, lo que limita la posibilidad de recuperar la version bf16 original a partir de estos pesos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HYU-VAIL/Qwen3-235B-A22B-DUET-Commonsense
- Paper DUET: https://arxiv.org/abs/2612.18371
- Codigo DUET: https://github.com/HYU-VAIL/DUET
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B
- Punto de partida ternario CAT-Q: https://huggingface.co/IntelLabsChina/CAT-Q
