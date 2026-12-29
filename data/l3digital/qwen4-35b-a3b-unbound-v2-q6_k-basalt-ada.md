# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada

## Resumen

Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada es un pack de inferencia en formato Basalt, convertido por L3Digital a partir de la version 2.0 del modelo Qwen4-35B-A3B-Unbound de nokeep, un edit sin censura del Qwen4-35B-A3B (modelo de mezcla de expertos de 35.000 millones de parametros totales y 3.000 millones activos, con 40 capas y 256 expertos por capa). El pack integra en un unico archivo de 52,5 GiB (56,4 GB) los pesos cuantizados en Q6_K con algunas capas en Q8_0, el codificador de vision y dos drafters (MTP y DFlash 2).

Su relevancia practica es que permite ejecutar un modelo multimodal de 35B con ventana de contexto de 262.144 tokens en tarjetas NVIDIA RTX 40 de 16 GB, manteniendo en RAM los expertos que no caben en VRAM: las mediciones del autor sobre una RTX 4080 SUPER con 64 GB de RAM registran un maximo de 37,5 GiB de RAM en uso y 586 MiB libres en la GPU. La licencia es Apache 2.0 y el soporte de idiomas declarado es ingles, chino y multilingue.

Es importante senalar que este pack depende de Basalt-Ada, un fork comunitario del motor Basalt desarrollado por KurrynDev13 para la serie RTX 40, no del Basalt original (orientado a Blackwell). La conversion es independiente y no esta respaldada por el equipo de Qwen, nokeep ni los autores de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo transformer, con atencion estandar, atencion lineal, N-gram table (per-layer embeddings), hyper-connections y descodificacion especulativa (drafters MTP y DFlash 2) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens (prompt mas largo probado: 257.858 tokens) |
| Tipos de cuantizacion | Q6_K (expertos enrutados de capas 10-38), Q8_0 (expertos de capas 0-9 y 39, atencion, atencion lineal, proyecciones del experto compartido, head, embeddings, N-gram table, hyper-connections), BF16/FP32 (routers, indexers de atencion dispersa, normas, vectores pequenos), BF16 (codificador de vision y proyector), Q2_0 y Q8_0/BF16 (drafter MTP), NVFP4 y BF16 (drafter DFlash 2) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), un unico archivo de 56.392.246.017 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, una arquitectura de mezcla de expertos que combina atencion estandar con atencion lineal, embeddings por capa (N-gram table) y matrices de hyper-connection; incluye tambien routers e indexers de atencion dispersa, lo que confirma mecanismos de atencion dispersa ademas de la atencion lineal. El pack anade un codificador de vision en BF16 para la tarea image-text-to-text y dos drafters para decodificacion especulativa: el MTP del propio modelo y DFlash 2 (por defecto en el motor).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso RLHF o DPO: los datos no estan disponibles en la informacion proporcionada. Lo que si documenta el autor del pack es su proceso de cuantizacion: parte del GGUF Q6_K-Paired de v2.0 de nokeep, generado con la importance matrix del propio nokeep, y modifica un solo tensor (la proyeccion down de la capa 9, `blk.9.ffn_down_exps.weight`, de 285,2 millones de parametros), para evitar una combinacion Q8_0/Q6_K que, segun su lectura del codigo de Basalt-Ada, desactivaba el fast path de todo el modelo. No se volvio a redondear ningun otro tensor. La concordancia de siguiente token con los pesos BF16 de nokeep se situa entre el 95,1 % y el 98,1 % en tres tipos de texto, y la divergencia KL frente a llama.cpp desde los mismos pesos es de 0,021 de media (frente a 0,010 de esos pesos computados de otra forma).

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas multilingues.
- Razonamiento con modo de pensamiento activable y desactivable (thinking on/off).
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text), con codificador de vision y proyector incluidos en el pack.
- Tool calling / function calling verificado por el autor (93,0 sobre 100 en ToolEval-Bench en tres ejecuciones).
- Capacidad de agente y razonamiento multi-paso mediante el modo thinking y el uso de herramientas.
- Generacion de codigo y matematicas (HumanEval 93,3 % y GSM8K 96,0 % con thinking desactivado en los primeros 200 ejemplos).
- Decodificacion especulativa mediante dos drafters (MTP y DFlash 2) para acelerar la generacion.
- Sin censura (uncensored edit): el modelo reduce los rechazos en peticiones sensibles.
- Video: no probado segun la model card.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, algo inviable en modelos de contexto estandar.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo, por ejemplo auditoria de contratos con anexos graficos.
- Generacion de codigo en produccion: el soporte de tool calling verificado (93,0/100) y el buen rendimiento en HumanEval (93,3 %) lo hacen apto para integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas.
- Agentes autonomos y flujos multi-paso: el modo thinking y tool calling permiten orquestar tareas con llamadas a APIs externas, con la ventaja de que el modelo cabe en infraestructura de consumo (RTX 40 de 16 GB + 64 GB de RAM).
- Investigacion en seguridad y red-teaming: al ser un edit sin censura, es util para estudiar respuestas del modelo sin filtros y evaluar politicas de rechazo, como hacen los propios autores con dos modelos juez.
- Razonamiento cientifico y matematico asistido: el 84,8 % en GPQA Diamond y el 96,0 % en GSM8K lo sitúan como opcion local para resolver problemas de dominio especifico sin enviar datos a la nube.
- Despliegue en entornos con privacidad de datos: al ejecutarse en una estacion de trabajo con RTX 4080 y RAM del sistema, permite usar un modelo de 35B sin salida a Internet, adecuado para datos medicos o legales.

## Benchmarks y rendimiento

Resultados publicados por el autor del pack (una ejecucion salvo indicacion; comparados con Strata sobre la misma maquina):

| Benchmark | Este pack (Basalt-Ada) | Strata (misma maquina) | Notas |
|---|---|---|---|
| GPQA Diamond | 84,8 % | 86,9 % | Sin diferencia medible segun el autor |
| ToolEval-Bench (tool calling) | 93,0 / 100 | 93,7 / 100 | Media de tres ejecuciones |
| GSM8K (primeros 200) | 96,0 % | 96,0 % | Thinking desactivado |
| HumanEval | 93,3 % | 92,1 % | Thinking desactivado |
| Concordancia de siguiente token vs BF16 | 95,1-98,1 % | no aplica | Tres tipos de texto |
| Divergencia KL vs llama.cpp | 0,021 (media) | 0,010 | Mismos pesos, computo distinto |

Evaluacion de rechazos con dos modelos juez sobre 100 peticiones:

| Modo | Strata | Basalt-Ada |
|---|---|---|
| Thinking activado | 2 y 2 rechazos | 3 y 0 rechazos |
| Thinking desactivado | 12 y 11 | 13 y 11 |

El autor concluye que no hay diferencia medible entre los dos motores.

## Requisitos de hardware

- VRAM: el pack esta disenado para tarjetas de 16 GB (probado en RTX 4080 SUPER); los expertos que no caben en VRAM se mantienen en RAM del sistema.
- RAM del sistema: 64 GB medidos; el uso maximo observado fue de 37,5 GiB.
- GPU objetivo: NVIDIA RTX 40 (serie Ada). El Basalt original solo funciona en Blackwell (RTX 50, RTX PRO); este pack necesita Basalt-Ada v0.10.0-ada.2 o v0.11.0-ada.4.
- Para tarjetas Blackwell existen packs alternativos: MXFP8 y NVFP4 de nokeep, y un pack Q8_0 de L3Digital.
- Opciones de despliegue: motor Basalt-Ada (requerido para este archivo). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada; llama.cpp solo aparece como referencia para el calculo de divergencia KL.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada (la model card menciona una seccion de velocidad sin datos extraidos).

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v2 Q6_K Basalt-Ada (este) | 35B / 3B | 262.144 | GPQA 84,8 %, GSM8K 96,0 %, HumanEval 93,3 % | Apache 2.0 | Pack unico Basalt para RTX 40 |
| Qwen4-35B-A3B-Unbound v2 BF16 (nokeep) | 35B / 3B | no disponible | Referencia de calidad (concordancia 95,1-98,1 % con este pack) | Apache 2.0 | GGUF Q6_K-Paired y otros |
| Qwen4-35B-A3B-Unbound Basalt MXFP8 / NVFP4 (nokeep) | 35B / 3B | no disponible | no disponible | Apache 2.0 | Packs Basalt para Blackwell |
| Qwen4-35B-A3B-Unbound Q8_0 Basalt (L3Digital) | 35B / 3B | no disponible | no disponible | Apache 2.0 | Pack Basalt para Blackwell |

No se dispone de datos de benchmarks de los packs alternativos ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Basalt-Ada, fork comunitario de KurrynDev13 que el autor del pack no ha revisado completamente; el Basalt original no sirve para RTX 40.
- Solo probado en RTX 4080 SUPER con Basalt-Ada v0.10.0-ada.2 (y dos pruebas en v0.11.0-ada.4); no hay pruebas en otras GPU ni en otros motores.
- Es un modelo sin censura: puede generar contenido sensible o inapropiado; los rechazos bajan a 0-3 de cada 100 peticiones con thinking activado y a 11-13 con thinking desactivado.
- Riesgo de alucinacion propio de los modelos de lenguaje cuantizados; la concordancia del 95,1-98,1 % con BF16 implica que un 2-5 % de tokens puede diferir.
- La cuantizacion Q6_K/Q8_0/NVFP4/Q2_0 introduce degradacion frente a BF16, no medida en tareas de vision ni en video (no probado).
- Contexto declarado de 262.144 tokens, pero el prompt maximo probado fue de 257.858; no se documenta comportamiento mas alla de ese limite.
- Idiomas declarados: ingles, chino y multilingue; no hay datos de calidad por idioma ni cobertura del castellano.
- Licencia Apache 2.0 del modelo base, pero el pack no esta respaldado por el equipo de Qwen, nokeep ni los autores de los motores; la responsabilidad de uso recae en el desplegador.
- Video no probado explicitamente.
- El archivo de 56,4 GB debe residir en disco local o red de alta velocidad; la latencia dependera del ancho de banda entre VRAM y RAM.

## Enlaces

- Hugging Face del pack: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Packs Basalt de nokeep (Blackwell): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Pack Q8_0 de L3Digital: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Repositorio de Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Release Basalt-Ada v0.10.0-ada.2: https://github.com/KurrynDev13/Basalt-Ada/releases/tag/v0.10.0-ada.2
- Release Basalt-Ada v0.11.0-ada.4: https://github.com/KurrynDev13/Basalt-Ada/releases/tag/v0.11.0-ada.4
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de packs pequenos para Qwen4-35B-A3B: https://github.com/KurrynDev13/Basalt-Ada/blob/v0.10.0-ada.2/docs/models/qwen4-35b-a3b.md
