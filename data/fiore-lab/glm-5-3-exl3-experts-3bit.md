# fiore-lab/GLM-5.3-EXL3-Experts-3bit

## Resumen

GLM-5.3-EXL3-Experts-3bit es un banco de pesos cuantizados de los expertos enrutados (routed experts) del modelo zai-org/GLM-5.3, un transformer MoE de 755.000 millones de parametros con arquitectura `glm_moe_dsa`. Lo publica fiore-lab, un laboratorio independiente que no es el autor original del modelo base, como parte de un sistema de despliegue distribuido sobre estaciones DGX Spark denominado Expert Atlas. No se trata de un modelo autonomo: contiene unicamente los expertos enrutados de las capas 3 a 77, cuantizados a 3 bits con el formato EXL3, y necesita cargarse junto con los pesos Base (atencion, expertos compartidos, embeddings y capa MTP) para funcionar.

El problema que resuelve es el de servir un modelo de 755B en hardware de gama relativamente asequible (cuatro u ocho DGX Spark) mediante cuantizacion agresiva por experto y paralelismo tensorial precalculado. Cada experto ya viene cortado en ocho particiones tensor-parallel, de modo que el despliegue no requiere recuantizar ni repartir pesos en tiempo de ejecucion. El banco ocupa 277,9 GB (258,8 GiB) y es obligatorio desde la release r3.3-102 de la receta: junto con los pesos Base necesita 299,1 GB de disco por nodo.

Es relevante ahora porque demuestra una via practica para inferir modelos frontera de escala 755B fuera de clusters de datacenter, aceptando una degradacion medible de calidad (divergencia KL de 0,0203 frente al original en BF16/FP32) a cambio de una huella de memoria mucho menor. La cuantizacion a 3 bits se presenta como el punto de equilibrio del sistema: 2 bits degrada demasiado y 5 bits no aporta ganancia medible frente a 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm_moe_dsa`) del modelo base; este repo contiene solo los expertos enrutados cuantizados |
| Parametros totales | 755 000 millones (modelo base completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3 bits, codebook mcg, con particiones tensor-parallel de 8 vias precalculadas |
| Idiomas soportados | no disponible |
| Licencia | GLM-5.3 License (Copyright 2026 Z.AI); el codigo de la receta es Apache-2.0 |
| Formato de pesos | safetensors (75 ficheros `experts-layer-003` a `077.safetensors`) mas manifiesto JSON |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de 755B parametros. Este repositorio no incluye el modelo completo: solo los expertos enrutados de las capas 3 a 77, cada uno cuantizado a 3 bits con exllamav3 1.6.1 y codebook mcg. La calibracion se hizo con los datos por defecto de exllamav3 (250 filas de 2048 tokens). Posteriormente cada experto se corto en ocho particiones tensor-parallel por tiles completos, sin recuantizacion, para que el reparto entre nodos sea determinista.

El resto de componentes (atencion, expertos compartidos, embeddings y capa MTP de prediccion multi-token) provienen de los pesos Base de la receta, no de este banco. El manifiesto `glm53-exl3-experts-3bit.json` registra tamano, cabecera y sha256 de cada fichero, y la herramienta `tf-glm53 verify-banks 3` los comprueba en cada nodo antes de cargar una capa. No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens ni las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base GLM-5.3, aunque la ficha del banco no las detalla.
- Codigo: la evaluacion de divergencia KL incluye dos textos de codigo, lo que indica uso previsto en ese dominio.
- Prediccion multi-token: el modelo base incluye una capa MTP, que suele emplearse para decodificacion especulativa.
- Despliegue distribuido: soporte nativo de paralelismo tensorial de 8 vias por experto, pensado para cuatro u ocho DGX Spark.
- Mezcla de anchos por experto: el sistema Expert Atlas permite cargar cada experto a 2, 3, 4 o 5 bits combinando bancos.
- No disponible: soporte de tool calling, capacidades de agente, vision, audio, modo thinking o cobertura multilingue no se documentan en la informacion proporcionada.

## Casos de uso

- Inferencia de un modelo de 755B en hardware de sobremesa distribuido: cuatro u ocho DGX Spark con 299,1 GB de disco por nodo permiten servir GLM-5.3 sin acceso a un cluster de datacenter, gracias a los expertos a 3 bits y a las particiones tensor-parallel precalculadas.
- Experimentacion academica con modelos frontera: investigadores sin presupuesto de GPU de gama alta pueden reproducir el banco desde los pesos BF16 con las herramientas de la receta y estudiar el efecto de la cuantizacion por experto.
- Evaluacion de tecnicas de cuantizacion: el banco publica divergencias KL por ancho (2, 3, 4 y 5 bits), lo que permite comparar estrategias de mezcla de anchos con una metrica objetiva.
- Generacion de codigo asistida: los textos de calibracion y evaluacion incluyen codigo, y el modelo base esta orientado a tareas de programacion; el despliegue en DGX Spark facilita un entorno de desarrollo local con modelos de gran escala.
- Procesamiento de documentos largos: la ventana de contexto del modelo base (no disponible en esta ficha) y la capa MTP favorecen tareas de resumen y extraccion sobre corpus extensos, siempre que el hardware lo soporte.
- Servicio interno de chat y razonamiento: equipos que ya dispongan de estaciones DGX Spark pueden montar un endpoint interno con `tf-glm53 deploy` y el panel de control de la receta, manteniendo los datos fuera de la nube.
- Investigacion sobre degradacion por cuantizacion: el banco permite medir como afecta el ancho de los expertos a la distribucion de salida, con un punto de referencia claro (BF16 en FP32) y una linea base de error de 0,009.

## Benchmarks y rendimiento

La model card no publica benchmarks convencionales (MMLU, HumanEval, GSM8K). El unico dato de calidad es la divergencia KL frente a las distribuciones de salida del modelo original en BF16 ejecutado en FP32, medida sobre cuatro textos de 8192 tokens (dos en ingles, dos de codigo), posiciones 6144 a 8190, en cuatro DGX Spark (asterisco indica ocho):

| Ancho de expertos enrutados | Divergencia KL |
|---|---|
| Todos a 2 bits | 0,0517 |
| Todos a 3 bits (este banco) | 0,0203 |
| Todos a 4 bits | 0,0127 |
| Todos a 5 bits | 0,0114 * |

Como referencia, los pesos oficiales en BF16 calculados en BF16 en lugar de FP32 se desvian del mismo referencia en aproximadamente 0,009. Mezclar anchos con expertos a 2 bits resulto entre un 13 % y un 30 % peor que una mezcla sin ellos; subir expertos a 5 bits compensando con otros a 3 bits no aporto ganancia medible.

## Requisitos de hardware

- Disco: 277,9 GB (258,8 GiB) para este banco; 299,1 GB por nodo junto con los pesos Base.
- Nodos: cuatro u ocho DGX Spark, con el banco descargado en cada nodo.
- VRAM: no disponible de forma explicita; el diseno asume reparto tensor-parallel de 8 vias entre los nodos.
- GPU consumer: no cabe en una GPU consumer individual; el sistema esta pensado para el SoC GB10 de DGX Spark.
- Despliegue: herramientas propias de la receta Expert Atlas-GLM5.3 (`tf-glm53 deploy`, `tf-glm53 verify-banks`, panel de control); requiere exllamav3 1.6.1 o compatible y la release r3-102 o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-EXL3-Experts-3bit (este) | 755B (solo expertos) | no disponible | EXL3 3 bits | GLM-5.3 License | Hugging Face, requiere pesos Base |
| zai-org/GLM-5.3 (BF16) | 755B | no disponible | BF16 | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-Experts-2bit | 755B (solo expertos) | no disponible | EXL3 2 bits | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-Experts-4bit | 755B (solo expertos) | no disponible | EXL3 4 bits | GLM-5.3 License | Hugging Face |

No se dispone de datos para comparar con modelos de otras familias (por ejemplo, alternativas MoE de escala similar) porque la informacion proporcionada no los menciona.

## Limitaciones y advertencias

- No es un modelo autonomo: sin los pesos Base de fiore-lab el banco no puede cargarse ni ejecutarse.
- Dependencia de una receta concreta: requiere Expert Atlas-GLM5.3 r3-102 o posterior y una version compatible de exllamav3; no funciona con vLLM, llama.cpp u Ollama de forma directa.
- Degradacion medible: la divergencia KL de 0,0203 es mas del doble que el ruido de referencia de BF16 (0,009), por lo que puede haber diferencias en tareas sensibles a la precision.
- Calibracion limitada: solo 250 filas de 2048 tokens con los datos por defecto de exllamav3, lo que puede sesgar el comportamiento en dominios alejados de esa distribucion.
- Licencia restrictiva: la GLM-5.3 License no es una licencia open source estandar; hay que revisar sus terminos para uso comercial.
- Idiomas y sesgos: no se documentan los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere una adopcion muy temprana.
- Hardware especifico: el diseno asume DGX Spark; no se documenta soporte para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Experts-3bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Pesos BF16 del modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Pesos Base de la receta: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Base
- Checkpoint completo 8x DGX Spark: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks
- Checkpoint completo 4x DGX Spark: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-4x-DGX-Sparks
- Repositorio de la receta: https://github.com/fiore-labo/ExpertAtlas-GLM5.3
- Guia de generacion de pesos: https://github.com/fiore-labo/ExpertAtlas-GLM5.3/blob/main/glm53/weights/README.md
