# kiel2/KielGen-Codex

## Resumen

Kiel-2-Codex es un ajuste fino (fine-tuning) multimodal de tipo vision-lenguaje desarrollado por el usuario kiel2 sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. Su objetivo es combinar percepción visual con generación de código, traducción de layouts y seguimiento de instrucciones técnicas, orientado a tareas donde la entrada incluye imagenes (capturas de interfaz, diagramas, documentos) y la salida es código o analisis estructural. El repositorio se publica bajo licencia Apache 2.0 e incluye pesos cuantizados a 4 bits, pesos completos en 16 bits y los adaptadores LoRA originales del entrenamiento.

El modelo se distribuye en la libreria PEFT, con un tamano de repositorio de 34,3 GB que agrupa las distintas variantes de pesos. La model card no detalla la longitud de contexto, los idiomas soportados ni datos de entrenamiento (tokens, composicion del dataset o uso de RLHF/DPO), por lo que esos apartados se marcan como no disponibles. Su relevancia actual radica en ser un ejemplo de especializacion ligera (4B de parametros base) para flujos de trabajo de desarrollo asistido por vision, desplegable en GPUs de consumo o en instancias con VRAM limitada gracias a la variante de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer (heredada de Qwen3-VL-4B-Instruct) |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct); recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (directorio `4bit/`) y 16-bit (directorio `16bit/`); adaptadores LoRA en raiz |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA `adapter_model.safetensors`, pesos 4-bit y 16-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de 4.000 millones de parametros con arquitectura transformer multimodal. Sobre esa base se aplico un ajuste fino supervisado mediante LoRA, usando el framework Unsloth junto con Hugging Face TRL y PEFT, segun indica la model card. El foco declarado del entrenamiento es la generacion de codigo multimodal y el analisis de layouts estructurales, es decir, tareas en las que la imagen aporta informacion (diseno de interfaces, diagramas, documentos tecnicos) que debe traducirse a codigo o a una descripcion estructurada.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio proceso de fine-tuning con LoRA. El repositorio conserva los adaptadores originales en la raiz, lo que permite reproducir o continuar el ajuste, y ofrece dos carpetas con pesos ya fusionados y cuantizados para facilitar la inferencia directa con `transformers`.

## Capacidades

- Generacion de texto y conversacion multimodal (entrada de imagen y texto).
- Generacion de codigo a partir de imagenes: capturas de interfaz, diagramas, maquetas o documentos tecnicos.
- Traduccion de layouts: conversion de disenos visuales en estructuras de codigo (HTML/CSS, componentes de interfaz, etc., segun el enfoque declarado).
- Seguimiento de instrucciones tecnicas detalladas.
- Razonamiento multimodal orientado a tareas de desarrollo.
- Capacidad de conversacion multi-turno (etiqueta `conversational` en el repositorio).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Conversion de capturas de interfaz a codigo: el modelo recibe una imagen de una pantalla o maqueta y genera el codigo correspondiente (por ejemplo, HTML/CSS o componentes de framework), aprovechando su especializacion en traduccion de layouts.
- Asistente de desarrollo con entrada visual: un desarrollador adjunta un diagrama de arquitectura o un esquema de base de datos y pide al modelo que genere el codigo de andamiaje o las definiciones de entidades.
- Documentacion tecnica a partir de imagenes: extraer estructura de diagramas, tablas o figuras de documentacion y convertirlas en texto tecnico o en codigo reproducible.
- Revision de interfaces en pipelines de QA visual: analizar capturas de una aplicacion para detectar problemas de layout y proponer correcciones en el codigo de estilos.
- Prototipado rapido en entornos con VRAM limitada: la variante de 4 bits permite ejecutar el modelo en GPUs de consumo o en instancias como una Tesla T4, facilitando demos y prototipos sin infraestructura de gama alta.
- Educacion y soporte tecnico: explicar codigo o disenos a partir de imagenes en conversaciones multi-turno, con la etiqueta `conversational` del repositorio como indicio de soporte para dialogo.
- Integracion en flujos de extraccion de informacion de documentos tecnicos: combinar percepcion visual y generacion de texto para resumir o estructurar contenido de figuras y esquemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el modelo base de 4B y las variantes publicadas, la version de 16 bits requeriria del orden de 8-10 GB de VRAM y la de 4 bits del orden de 3-5 GB, pero estos valores no estan confirmados en la model card.
- GPU recomendadas: la model card menciona explicitamente una Tesla T4 o GPUs de consumo como objetivo de la variante de 4 bits; para la variante de 16 bits se orienta a entornos de mayor VRAM (entrenamiento/inferencia de alta capacidad).
- Cabe en GPU de consumo: si, segun la model card, mediante la variante de 4 bits (por ejemplo, GPUs de consumo con VRAM suficiente para un modelo de 4B cuantizado).
- Opciones de despliegue: carga directa con Hugging Face `transformers` usando `AutoModelForVision2Seq` y `AutoProcessor`, especificando el subdirectorio `4bit` o `16bit`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kiel-2-Codex | 4B (base Qwen3-VL-4B-Instruct) | no disponible | Apache 2.0 | Hugging Face (kiel2/KielGen-Codex) | Fine-tuning LoRA multimodal orientado a codigo y layouts; variantes 4-bit y 16-bit |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible en esta ficha | Apache 2.0 (segun modelo base) | Hugging Face | Modelo base sin especializar; vision-lenguaje generalista |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al heredar el modelo base Qwen3-VL-4B-Instruct, puede arrastrar los sesgos de sus datos de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; especialmente relevante al generar codigo a partir de imagenes ambiguas o de baja calidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar un rendimiento multilingue o contextos largos.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes derivados.
- Caveats para produccion: el recuento de parametros no esta verificado; el modelo tiene un uso muy limitado (106 descargas, 1 like) y no se han publicado benchmarks, por lo que su calidad en tareas reales no esta validada. La model card menciona el identificador `kiel2/kiel-2-codex` en los ejemplos de codigo, distinto del ID del repositorio `kiel2/KielGen-Codex`, lo que puede causar errores de carga si se copia literalmente.
- El tamano del repositorio (34,3 GB) es elevado para un modelo de 4B, debido a la inclusion de multiples variantes de pesos; conviene descargar solo la carpeta necesaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kiel2/KielGen-Codex
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos).
