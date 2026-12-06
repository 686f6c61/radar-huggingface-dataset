# eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-LoRA

## Resumen

Qwen3-1.7B-ContractNLI-CLINC-SIB-LoRA es un adaptador LoRA publicado por el usuario eduardoworrel sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el equipo Qwen de Alibaba Cloud. No es un modelo generativo de proposito general, sino un especialista multitarea de clasificacion de texto que anade una cabeza tipo pointer (pointer head) por tarea sobre las representaciones internas del transformer. Resuelve tres tareas concretas: la deteccion de implicacion, contradiccion o ausencia de mencion en contratos de confidencialidad (ContractNLI), la clasificacion binaria dentro/fuera de alcance de consultas de dominio (CLINC150) y la clasificacion tematica multilingue en ingles y portugues (SIB-200).

La propuesta tecnica es un patron "System 1": cada decision se toma en un unico forward pass, devolviendo una probabilidad y un margen de confianza, en lugar de generar texto libre. Este diseno reduce latencia y hace las decisiones auditables, algo relevante para pipelines de moderacion, enrutado de consultas o revision documental automatizada. El adaptador ocupa aproximadamente 0,1 GB e incluye pesos en safetensors y cabezas separadas por tarea.

El modelo es relevante para quienes necesitan clasificadores ligeros y deterministas sobre una base moderna de 1.700 millones de parametros, con la posibilidad de ejecutarse en navegador mediante una variante ONNX int4 publicada en un repositorio hermano. Su licencia CC BY-SA 4.0, derivada de los datos de entrenamiento de SIB-200, condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA y una pointer head por tarea |
| Parametros totales | 1.700 millones en el modelo base; el adaptador LoRA y las cabezas anaden un volumen no especificado (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens para ContractNLI (limite declarado por el autor); no disponible para el resto de tareas |
| Tipos de cuantizacion | bf16 para el adaptador; variante ONNX int4 publicada en repositorio hermano |
| Idiomas soportados | en, pt |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (adaptador PEFT) y cabezas en safetensors; ONNX int4 en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros, sobre el que se aplica un adaptador LoRA entrenado con la libreria PEFT. Sobre las representaciones del modelo se anaden cabezas pointer independientes (cnli, clinc, sib_en, sib_pt) que calculan la probabilidad de cada opcion mediante un producto escalar entre la representacion del token de decision y la representacion del final de cada opcion, escalado por un factor de 16 y normalizado con softmax. Cada tarea dispone de su propio manifiesto con el diseno de prompt y las etiquetas permitidas.

El entrenamiento se realizo en una sola epoca con una unica semilla (seed 1) en precision bf16. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque las fuentes son ContractNLI (Koreeda y Manning, 2021), CLINC150 (Larson et al., 2019) y SIB-200 (Adelani et al., 2024). La innovacion principal es el patron System 1: decision tipada con probabilidad y margen en un solo forward pass, con la posibilidad de invocar un "System 2" bajo demanda segun una politica de margen, segun la idea original de CT0 de Alias Robotics. La receta de la pointer head procede del proyecto Kev.

## Capacidades

- Clasificacion de implicacion contractual: determina si un fragmento de NDA implica, contradice o no menciona una hipotesis dada.
- Deteccion de consultas fuera de alcance: clasificacion binaria si/no para consultas de dominio en CLINC150.
- Clasificacion tematica multilingue: siete categorias (ciencia/tecnologia, viaje, politica, deportes, salud, entretenimiento, geografia) en ingles y portugues.
- Decision tipada con probabilidad y margen de confianza por tarea, apta para umbrales y enrutado.
- Salida determinista en un unico forward pass, sin generacion autoregresiva de texto.
- Soporte de ejecucion en navegador mediante la variante ONNX int4 y la libreria s1s2 (WebGPU).
- No soporta tool calling, function calling ni razonamiento multi-paso generativo; no es un modelo de agentes.
- No dispone de vision ni audio.

## Casos de uso

- Revision automatizada de NDAs: el modelo clasifica si una clausula implica, contradice o no menciona una hipotesis contractual, con un limite de 2.048 tokens por documento, adecuado para clausulas individuales en flujos de revision legal.
- Enrutado de consultas en atencion al cliente: CLINC150 permite decidir si una consulta entra en el dominio cubierto por el bot o debe escalarse a un humano, usando el margen como criterio de derivacion.
- Moderacion y filtrado de contenido por tematica: SIB-200 en ingles y portugues clasifica textos cortos en siete categorias para etiquetado editorial o filtrado de feeds.
- Clasificacion en el navegador sin backend: la variante ONNX int4 con WebGPU permite ejecutar el modelo en cliente para prefiltrar formularios o textos antes de enviarlos al servidor.
- Preetiquetado para anotacion humana: las probabilidades y margenes sirven para priorizar casos ambiguos en colas de revision manual de contratos o consultas.
- Control de calidad en pipelines documentales: verificacion automatica de que las clausulas de un contrato cumplen plantillas predefinidas antes de la firma.
- Deteccion de deriva en clasificadores de produccion: el margen por decision permite monitorizar casos de baja confianza y disparar revision o reentrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las particiones de test oficiales, en bf16, una epoca y semilla 1. La metrica es balanced accuracy de la cabeza de cada tarea.

| Conjunto de test | Balanced accuracy (%) | Azar (%) | n |
|---|---|---|---|
| CLINC150 fuera de alcance | 89,9 | 50 | 2.000 |
| ContractNLI | 69,1 | 33,3 | 1.190 |
| SIB-200 ingles | 89,9 | 14,3 | 204 |
| SIB-200 portugues | 88,4 | 14,3 | 204 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 requiere aproximadamente 3,4 GB de pesos mas overhead de activaciones y cabezas; en int4 la variante ONNX ronda 1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para bf16; A100 o H100 no son necesarias por el tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; la variante int4 puede ejecutarse en navegador con WebGPU.
- Opciones de despliegue: transformers con PEFT, vLLM o TGI para el modelo base con el adaptador, llama.cpp u Ollama si se convierte a GGUF (no publicado), y ONNX Runtime Web para la variante de navegador.
- Latencia y throughput: no disponibles de forma medida; al tratarse de un unico forward pass sobre 1.700 millones de parametros, la latencia es inferior a la de un modelo generativo equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-ContractNLI-CLINC-SIB-LoRA | 1.700 M (base) + LoRA | 2.048 (ContractNLI) | Clasificacion multitarea | CC BY-SA 4.0 | Hugging Face, ONNX int4 |
| Qwen/Qwen3-1.7B (base) | 1.700 M | no disponible | Generacion de proposito general | Apache-2.0 | Hugging Face |
| alias3-web (Alias Robotics) | no disponible | no disponible | Clasificacion web | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- ContractNLI solo admite NDAs de hasta 2.048 tokens; documentos mas largos deben fragmentarse.
- CLINC150 se plantea como clasificacion binaria dentro/fuera de alcance, no como clasificacion de las 150 intenciones originales.
- Las etiquetas de SIB-200 en portugues son proyecciones desde el ingles, lo que puede introducir sesgos de traduccion.
- Las cabezas solo funcionan con las palabras de opcion exactas con las que se entrenaron; cambiar la formulacion del prompt invalida las predicciones.
- Entrenamiento con una sola semilla y una sola epoca: no hay estimacion de varianza ni validacion en otros dominios.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de calibracion: las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento.
- Licencia CC BY-SA 4.0 con clausula ShareAlike: los trabajos derivados deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial cerrado.
- No se han medido sesgos demograficos ni de dominio; el uso en produccion requiere evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-LoRA
- Variante ONNX int4: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Pointer head y receta de entrenamiento (Kev): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
