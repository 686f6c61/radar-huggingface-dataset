# Beer-Gut-Boomer/Hunky-Dory-Dory2.0-4B-Pascal-sm61-GGUF

## Resumen

Hunky-Dory-Dory2.0-4B-Pascal-sm61-GGUF es un paquete de cuantizacion en formato GGUF, publicado en Hugging Face por el usuario Beer-Gut-Boomer, que empaqueta el modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (4.116.202.816 parametros segun los metadatos del Hub) junto con cabezas de borrador EAGLE-3 para decodificacion especulativa. Ademas del modelo base, el repositorio incluye dos variantes de drafter EAGLE-3 de la etapa 1 (entrenadas con 16.715.776 tokens), lo que permite acelerar la generacion en GPUs antiguas de arquitectura Pascal con compute capability 6.1, como la GTX 1050 Ti o la Quadro P2200.

El paquete esta pensado para ejecutarse con el motor Hunky Dory (repositorio GitHub Hypo30285/Hunky-Dory, licencia AGPL-3.0-or-later), que expone presets de configuracion por GPU y una interfaz web local. Es una publicacion preliminar (v0.1.0-preview) con cero descargas y cero likes en el momento de la consulta, orientada a despliegues de inferencia con ventanas de contexto de entre 4K y 32K sobre hardware de 4 a 48 GB de VRAM.

La relevancia actual radica en el enfoque: mostrar que un modelo de 4B con decodificacion especulativa calibrada (tau_7 = 2.084 en la evaluacion del drafter) puede operar en GPUs consumer con 4 GB de VRAM mediante cuantizacion Q4_K y KV cache en Q8_0, un nicho poco cubierto por los despliegues habituales orientados a hardware Ampere o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base NVIDIA Nemotron-Labs Dory 2.0 4B); detalle especifico de capas y atencion no disponible en la informacion proporcionada |
| Parametros totales | 4.116.202.816 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como dato oficial del modelo; el autor publica estimaciones de capacidad para ventanas de 4K, 8K, 16K y 32K en distintas GPUs |
| Tipos de cuantizacion | Q4_K-Pure (lineales K-quants de ancho par: F32=464, Q4_K=255, Q8_0=47, Q6_K=8; sin IQ*, Q3_K, Q5_K, F16 ni BF16); drafters EAGLE-3 en Q4_K y Q8_0; KV cache en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (licencia de pesos); el codigo del motor Hunky Dory es AGPL-3.0-or-later |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

Archivos incluidos en el paquete Core Preview (aproximadamente 3.1 GiB):

| Archivo | Tamano | Tensores | Rol |
|---|---:|---|---|
| nemotron-dory2.0-4b-PF-FP64Master-DORA-Q4_K-Pure.gguf | 2.70 GiB | 774 (F32=464, Q4_K=255, Q8_0=47, Q6_K=8) | Modelo base cuantizado |
| nemotron-dory2.0-4b-PF-Eagle3-Q4_K.gguf | 133.5 MiB | 16 (F32=8, Q4_K=7, I32=1) | Drafter EAGLE-3 etapa 1 (cos_sim=0.9970) |
| nemotron-dory2.0-4b-PF-Eagle3-Q8_0.gguf | 252.0 MiB | 16 (F32=8, Q8_0=7, I32=1) | Drafter EAGLE-3 etapa 1 de alta precision (cos_sim=0.999986) |
| nemotron-dory2.0-4b-PF-FP64Master-DORA-Q4_K-Pure.gguf.audit.json | < 1 KB | - | Auditoria de tipos de tensor del modelo base |
| eagle3_train_report_stage1_16.7m.json | ~25 KB | - | Informe de entrenamiento del drafter EAGLE-3 etapa 1 |
| SHA256SUMS.txt | < 1 KB | - | Sumas de verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs Dory 2.0 4B en BF16, del que este repositorio ofrece una cuantizacion "FP64-master" denominada Q4_K-Pure: una mezcla de tensores en F32 (464 tensores), Q4_K (255), Q8_0 (47) y Q6_K (8), con la restriccion declarada de emplear solo K-quants lineales de ancho de bit par y evitar tipos IQ, Q3_K, Q5_K, F16 y BF16. La auditoria incluida indica bad_count=0. El detalle arquitectonico del transformer (numero de capas, cabezas, tipo de atencion) no esta disponible en la informacion proporcionada.

Sobre ese modelo base se anaden cabezas de borrador EAGLE-3 entrenadas en la etapa 1 con 16.715.776 tokens (4081 pasos, ttt_steps=6). Las cabezas consumen tres taps de estados ocultos en tiempo de ejecucion mas los embeddings del modelo base y funcionan con cualquiera de las dos precisiones de drafter (Q4_K o Q8_0). Tasas de aceptacion escalonadas alphas[0..6]: [0.7031, 0.4219, 0.2344, 0.1875, 0.1094, 0.1406, 0.0938], con longitud aceptada esperada tau_7 = 2.084. La fidelidad de cuantizacion del drafter es de 0.997024 de similitud coseno en Q4_K y 0.999986 en Q8_0. El roadmap del autor menciona etapas futuras (drafter EAGLE-3 de 100M+ tokens, pulido on-policy con 6.000 trazas que contienen etiquetas think, y barridos de precision con N=200 en GTX 1050 Ti, P2200, GTX 1070, GTX 1080 Ti, P6000 y Dual P6000). No se declara en la informacion disponible si el modelo base fue entrenado con RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational, endpoints_compatible).
- Decodificacion especulativa integrada mediante cabezas EAGLE-3 de etapa 1, con dos niveles de precision (Q4_K y Q8_0) intercambiables.
- Ejecucion optimizada para GPUs Pascal con compute capability 6.1 (sm_61) mediante el motor Hunky Dory.
- Gestion de KV cache en Q8_0 con pesos base compartidos entre sesiones (modelo de "worker bees" en caliente).
- Capacidad estimada de multiples sesiones concurrentes segun la VRAM disponible (hasta 192 bees en un preset dual-P6000 con ventana de 4K).
- Interfaz web local (http://127.0.0.1:8090/ui) proporcionada por el motor.
- No se documentan capacidades de vision, audio, matematica avanzada, codigo, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en estaciones con GPU antigua: el paquete completo pesa entre 2.83 GiB (Q4_K-Pure + EAGLE-3 Q4_K) y 2.95 GiB (Q4_K-Pure + EAGLE-3 Q8_0), de modo que cabe en una GTX 1050 Ti de 4 GB con un margen de 400 MiB reservado para el escritorio. Es adecuado para entornos con hardware Pascal que no pueden ejecutar modelos mas grandes.
- Servicio de chat local multiusuario ligero: con el preset p2200 (5 GB de VRAM) el autor estima 6 sesiones concurrentes a 4K de contexto; con gtx1080ti (11 GB), hasta 36 sesiones a 4K o 20 a 8K. Se usaria como backend de un asistente de texto en ingles en una oficina o laboratorio pequeno.
- Aceleracion de inferencia mediante decodificacion especulativa: el drafter EAGLE-3 acepta de media 2.084 tokens por paso (tau_7), por lo que se usaria en escenarios de baja latencia donde el coste de generar token a token en hardware Pascal resulta limitante.
- Pruebas de reproduccion y auditoria de cuantizaciones: el repositorio incluye auditoria de tipos de tensor, informe de entrenamiento y SHA256SUMS, util para validar pipelines de cuantizacion en un entorno de investigacion.
- Prototipado de tecnicas de decodificacion especulativa: los drafter Q4_K y Q8_0 son intercambiables con el mismo modelo base, lo que permite experimentalmente comparar fidelidad (0.9970 frente a 0.999986 de similitud coseno) y tasa de aceptacion.
- Ejecucion headless en servidores con multiples GPU: el preset dual-p6000 (48 GB) permite un batch activo de 32 (16 por GPU) y hasta 192 sesiones a 4K, adecuado para tareas batch de generacion de texto en ingles.
- Generacion de texto en entornos aislados sin acceso a modelos mayores: la interfaz web local del motor ofrece un punto de acceso sin dependencias de terceros para pruebas de generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los unicos datos numericos publicados corresponden a la evaluacion de las cabezas EAGLE-3 y al dimensionado de recursos del motor:

| Metrica | Valor |
|---|---|
| Tokens de entrenamiento del drafter EAGLE-3 etapa 1 | 16.715.776 (4081 pasos, ttt_steps=6) |
| Aceptacion escalonada alphas[0..6] | [0.7031, 0.4219, 0.2344, 0.1875, 0.1094, 0.1406, 0.0938] |
| Longitud aceptada esperada tau_7 | 2.084 |
| Fidelidad Q4_K del drafter | 0.997024 (similitud coseno) |
| Fidelidad Q8_0 del drafter | 0.999986 (similitud coseno) |

Estimaciones de capacidad del motor (KV cache en Q8_0, pesos base compartidos):

| Preset GPU | VRAM | Guarda de escritorio | Bees en caliente (4K / 8K / 16K / 32K) | Batch activo maximo B |
|---|---:|---:|---|---:|
| gtx1050ti | 4 GB | 400 MiB | 2 / 1 / 0 / 0 | 2 |
| p2200 | 5 GB | 500 MiB | 6 / 3 / 1 / 0 | 4 |
| gtx1060 | 6 GB | 600 MiB | 10 / 6 / 3 / 1 | 6 |
| gtx1070 | 8 GB | 800 MiB | 20 / 11 / 6 / 3 | 8 |
| gtx1080 | 8 GB | 800 MiB | 20 / 11 / 6 / 3 | 8 |
| gtx1080ti | 11 GB | 800 MiB | 36 / 20 / 11 / 5 | 12 |
| titanxp | 12 GB | 800 MiB | 42 / 24 / 12 / 6 | 12 |
| p6000 | 24 GB | 2.048 MiB | 96 / 48 / 28 / 15 | 16 |
| dual-p6000 | 48 GB | 2.048 MiB | 192 / 96 / 56 / 30 | 32 (16 por GPU) |

## Requisitos de hardware

- VRAM estimada: 2.83 GiB de pesos con drafter Q4_K o 2.95 GiB con drafter Q8_0, mas la KV cache en Q8_0 y la reserva de escritorio configurada (400-2.048 MiB segun preset).
- GPU recomendadas y compatibilidad: GTX 1050 Ti (4 GB), Quadro P2200 (5 GB), GTX 1060 (6 GB), GTX 1070 / GTX 1080 (8 GB), GTX 1080 Ti (11 GB), Titan Xp (12 GB), Quadro P6000 (24 GB) y configuracion dual P6000 (48 GB). El paquete esta orientado explicitamente a Pascal sm_61.
- Cabe en GPU consumer: si, en tarjetas Pascal de 4 GB o mas; segun la tabla del autor, con GTX 1050 Ti solo son viables 2 sesiones a 4K y ninguna a partir de 16K; con GTX 1080 Ti se alcanzan 36 sesiones a 4K o 5 a 32K.
- Opciones de despliegue: motor Hunky Dory (compilacion con CMake y Ninja, preset por GPU y UI web en el puerto 8090) y descarga via huggingface-cli. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se han publicado medidas de latencia ni de tokens por segundo; el unico indicador de aceleracion es la longitud aceptada esperada del drafter EAGLE-3 (tau_7 = 2.084).

## Comparativa con modelos similares

No disponible con datos verificables: la informacion proporcionada no incluye resultados de otros modelos de 4B con los que comparar parametros, contexto, rendimiento y licencia. Los unicos modelos citados son el propio modelo base (nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) y las dos variantes de drafter del mismo repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hunky-Dory-Dory2.0-4B-Pascal-sm61-GGUF (este) | 4.116.202.816 | No disponible (estimaciones 4K-32K segun GPU) | No disponible (solo metricas del drafter EAGLE-3) | OpenMDW-1.1 (pesos) / AGPL-3.0-or-later (motor) | GGUF en Hugging Face, preview v0.1.0 |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | BF16 en Hugging Face (modelo base) |
| Otros modelos de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una publicacion preliminar v0.1.0-preview con 0 descargas y 0 likes en el momento de la consulta; el propio autor anuncia etapas pendientes (drafter de 100M+ tokens, pulido on-policy y barridos de precision N=200), lo que implica que las cifras actuales son provisionales.
- Solo soporta ingles; no se declara cobertura multilingue.
- No se han publicado evaluaciones de calidad de generacion (perplejidad, MMLU, HumanEval, GSM8K ni similares); el rendimiento del modelo base en tareas reales no esta verificado en la informacion disponible.
- Las estimaciones de "bees" concurrentes son capacidades del motor calculadas para KV cache en Q8_0 y no equivalen a throughput medido; a partir de 16K o 32K la capacidad cae a 0 sesiones en tarjetas de 4-5 GB.
- Riesgo de alucinacion no evaluado; al no haber benchmark ni trazas de evaluacion publicadas, el comportamiento fuera de dominio es desconocido.
- Restricciones de licencia: los pesos se distribuyen bajo OpenMDW-1.1, una licencia "other" que conviene revisar antes de uso comercial; el codigo del motor Hunky Dory es AGPL-3.0-or-later, con obligaciones de copyleft para obras derivadas y servicio en red.
- El paquete solo esta validado, segun la documentacion, para GPUs Pascal sm_61; el comportamiento en arquitecturas posteriores (Ampere, Ada, Hopper) no se documenta.
- La cuantizacion Q4_K-Pure excluye deliberadamente formatos IQ y de ancho impar, lo que puede limitar la comparabilidad con cuantizaciones convencionales como Q4_K_M o IQ4_XS.
- La fuente de la busqueda web recuperada (una receta de macarrones con queso) no guarda relacion con el modelo y no aporta informacion tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Hunky-Dory-Dory2.0-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio del motor Hunky Dory: https://github.com/Hypo30285/Hunky-Dory
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Interfaz web local del motor (en ejecucion): http://127.0.0.1:8090/ui
