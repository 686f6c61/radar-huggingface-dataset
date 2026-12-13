# fiore-lab/GLM-5.3-EXL3-Experts-4bit

## Resumen

GLM-5.3-EXL3-Experts-4bit es un banco de pesos cuantizados publicado por fiore-lab que contiene exclusivamente los expertos enrutados (routed experts) del modelo zai-org/GLM-5.3, un transformer MoE de 755B parametros con arquitectura `glm_moe_dsa` desarrollado por Z.AI. El banco incluye las 75 capas de expertos (de la 3 a la 77) cuantizadas a 4 bits con el formato EXL3 y codebook mcg, generadas con exllamav3 1.6.1 a partir de los pesos BF16 oficiales en la revision 9d2398f.

No se trata de un modelo autonomo: es una pieza de un sistema de despliegue distribuido denominado Expert Atlas, disenado para ejecutar GLM-5.3 sobre clusters de 4 u 8 NVIDIA DGX Spark. El banco se combina con los pesos Base (atencion, expertos compartidos, embeddings y capa MTP) publicados por separado en fiore-lab/GLM-5.3-EXL3-Base, o con el checkpoint completo fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks / 4x-DGX-Sparks.

Su relevancia radica en que permite servir un MoE de 755B en hardware de escritorio de gama alta mediante cuantizacion selectiva de expertos y paralelismo tensorial pre-calculado, con una divergencia KL de 0.0127 respecto al modelo original, un valor cercano al ruido de la propia evaluacion en BF16 (0.009). El repositorio ocupa 368.5 GB (343.2 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`glm_moe_dsa`) con expertos enrutados cuantizados EXL3 |
| Parametros totales | 755B (modelo base GLM-5.3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4 bits, codebook mcg (bancos hermanos de 2, 3 y 5 bits publicados por separado) |
| Idiomas soportados | no disponible |
| Licencia | GLM-5.3 License (Copyright 2026 Z.AI); el codigo de la receta es Apache-2.0 |
| Formato de pesos | safetensors (75 ficheros `experts-layer-003` … `077.safetensors`) + manifiesto JSON |
| Tamano del repositorio | 368.5 GB (343.2 GiB) |
| Calibracion | Datos por defecto de exllamav3 (250 filas de 2.048 tokens) |
| Particionado | 8 shards de tensor-parallel por experto, cortados por tiles completos sin recuantizar |

## Arquitectura y entrenamiento

El modelo subyacente, GLM-5.3, es un transformer de tipo mixture-of-experts con la variante arquitectonica `glm_moe_dsa` de Z.AI, con 755B parametros totales. El banco aqui descrito no contiene atencion, expertos compartidos, embeddings ni la capa MTP: solo los expertos enrutados de las capas 3 a 77, cada uno ya dividido en ocho participaciones de tensor-parallel para su distribucion entre 4 u 8 nodos DGX Spark.

La cuantizacion se realizo con exllamav3 1.6.1 aplicando EXL3 a 4 bits con codebook mcg, calibrada con 250 filas de 2.048 tokens. Posteriormente los tensores se cortaron por tiles completos sin recuantizacion, de modo que los ficheros de este banco son byte a byte identicos a los expertos del checkpoint fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks. El proceso es reproducible desde los pesos BF16 oficiales con las herramientas del repositorio ExpertAtlas-GLM5.3, aunque los ficheros resultantes no seran identicos bit a bit porque la cuantizacion se ejecuta en GPU. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del GLM-5.3 original al conservar atencion, expertos compartidos y embeddings intactos.
- Generacion de codigo: la evaluacion de fidelidad incluye dos textos de codigo entre las cuatro muestras de calibracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada; la model card esta traducida a ingles, japones y chino simplificado.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Seleccion dinamica de precision por experto: el sistema Expert Atlas permite cargar cada experto a 2, 3, 4 o 5 bits segun el presupuesto de memoria disponible en cada nodo.

## Casos de uso

- Despliegue on-premise de un MoE de 755B en cluster de DGX Spark: el banco esta disenado para distribuirse en 4 u 8 nodos mediante `tf-glm53 deploy`, permitiendo servir el modelo sin infraestructura de centro de datos tradicional.
- Investigacion en cuantizacion de MoE: sirve como referencia reproducible para estudiar el impacto de la precision por experto, con curvas de divergencia KL publicadas para 2, 3, 4 y 5 bits.
- Ajuste fino del presupuesto de memoria: combinando bancos de distinta anchura se puede reducir la huella total a costa de un aumento medible de la divergencia (13-30% adicional cuando se introducen expertos a 2 bits).
- Evaluacion de fidelidad de tecnicas EXL3: el banco permite comparar directamente la salida cuantizada frente al BF16 oficial en FP32, con protocolo documentado sobre textos de 8.192 tokens.
- Servicio de inferencia con verificacion de integridad: el manifiesto JSON con sha256 por fichero y el comando `tf-glm53 verify-banks 4` facilitan pipelines de despliegue con comprobacion criptografica previa al arranque.
- Replica de experimentos de cuantizacion: el repositorio glm53/weights documenta pasos, hardware y tiempos para regenerar el banco desde los pesos BF16, util para validar resultados en otro hardware.
- Docencia y formacion en sistemas distribuidos de inferencia: la separacion entre banco de expertos y pesos Base ilustra el patron de carga selectiva por capa en arquitecturas MoE.

## Benchmarks y rendimiento

La model card publica unicamente divergencia KL respecto a las distribuciones de salida del modelo original (BF16 oficial ejecutado con transformers en FP32), medida sobre cuatro textos de 8.192 tokens (dos en ingles, dos de codigo), en posiciones 6.144 a 8.190.

| Configuracion de expertos enrutados | Divergencia KL |
|---|---|
| Todos a 2 bits | 0.0517 |
| Todos a 3 bits | 0.0203 |
| Todos a 4 bits | 0.0127 |
| Todos a 5 bits (8 DGX Sparks) | 0.0114 |
| Referencia BF16 en BF16 (escala) | ~0.009 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el banco completo ocupa 368.5 GB en disco y debe descargarse en cada nodo del cluster.
- Hardware objetivo: 4 u 8 NVIDIA DGX Spark; cada experto esta pre-dividido en ocho shards de tensor-parallel.
- GPU consumer: no es viable en una unica GPU consumer; requiere el cluster multi-nodo descrito.
- Despliegue: herramienta propietaria `tf-glm53` (deploy, verify-banks) del proyecto ExpertAtlas-GLM5.3, release r3-102 o posterior; el panel de control exige ademas el banco de 3 bits desde la release r3.3-102.
- Dependencias de cuantizacion: exllamav3 1.6.1 para regenerar el banco.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Verificacion: `tf-glm53 verify-banks 4` recorre todos los ficheros contra el manifiesto en cada nodo, con duracion de minutos a baja prioridad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fiore-lab/GLM-5.3-EXL3-Experts-4bit | 755B (solo expertos) | no disponible | EXL3 4 bits | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-Experts-3bit | 755B (solo expertos) | no disponible | EXL3 3 bits | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-Experts-2bit | 755B (solo expertos) | no disponible | EXL3 2 bits | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks | 755B (checkpoint completo) | no disponible | EXL3 mixto | GLM-5.3 License | Hugging Face |
| zai-org/GLM-5.3-BF16 | 755B | no disponible | BF16 | GLM-5.3 License | Hugging Face |

Comparativa con modelos de otros fabricantes: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin los pesos Base (atencion, expertos compartidos, embeddings, capa MTP) no puede ejecutarse; cargarlo aislado no produce inferencia valida.
- Dependencia de herramienta propietaria: el despliegue requiere `tf-glm53` y el ecosistema ExpertAtlas-GLM5.3, no compatible con vLLM, llama.cpp, Ollama o TGI.
- Divergencia acumulada: a 4 bits la KL es 0.0127, superior a la del BF16 en BF16 (~0.009); en tareas de alta sensibilidad puede ser insuficiente.
- Mezcla de anchuras penaliza: introducir expertos a 2 bits incrementa la divergencia un 13-30%; subir selectivamente a 5 bits no aporta mejora medible si se compensa bajando otros a 3 bits.
- Licencia restrictiva: GLM-5.3 License de Z.AI, no es una licencia de codigo abierto estandar; revisar terminos para uso comercial. El codigo de la receta es Apache-2.0 pero se licencia por separado.
- Idiomas y contexto: no documentados en esta ficha; consultar la model card del modelo base.
- Sesgos y alucinacion: no documentados especificamente para este banco; heredados del modelo base.
- Reproducibilidad: regenerar el banco produce ficheros funcionalmente equivalentes pero no identicos bit a bit, lo que complica la verificacion cruzada de hashes.
- Cambio de requisitos entre releases: desde r3.3-102 el arranque exige tambien el banco de 3 bits, lo que anade dependencias no presentes en versiones anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Experts-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Pesos BF16 oficiales: https://huggingface.co/zai-org/GLM-5.3-BF16
- Pesos Base de la receta: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Base
- Checkpoint completo 8x DGX Sparks: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks
- Checkpoint completo 4x DGX Sparks: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-4x-DGX-Sparks
- Banco de expertos 3 bits: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Experts-3bit
- Repositorio ExpertAtlas-GLM5.3: https://github.com/fiore-labo/ExpertAtlas-GLM5.3
- Guia de generacion de pesos: https://github.com/fiore-labo/ExpertAtlas-GLM5.3/blob/main/glm53/weights/README.md
