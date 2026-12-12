# Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-2.5bit-Cuda es una cuantizacion agresiva del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) publicado por Alibaba Qwen. La cuantizacion la firma Micrinf (usuario guswns531), que aplica un formato propietario de registros "trellis" para comprimir los pesos de los expertos a unos 2,5 bits por peso, mantiene el resto de capas en INT8 y los embeddings tambien en INT8. El resultado es un paquete de aproximadamente 31,1 GB descargables, frente a los 43,5 GB de la variante de 3,8 bits del mismo autor.

El modelo resuelve un problema muy concreto: ejecutar un MoE de 35B parametros totales en hardware modesto, incluidas GPUs de consumo como la RTX 3080 de 10 GB mediante offload selectivo de expertos, o plataformas integradas como Jetson AGX Thor. Para ello incorpora ademas una tabla n-gram de 6 bits (16 GB, con 1,6 GB residentes en RAM) y una cabeza MTP (multi-token prediction) de 0,46 GB en INT8, que acelera la decodificacion especulativa.

Es relevante ahora porque demuestra que es posible llevar un MoE de gran tamano a entornos de borde y de consumo con una perdida de calidad medible y acotada, aunque a costa de depender de un motor de inferencia propietario (Micrinf v0.2.6 o superior) y de limitar el soporte a coreano e ingles. No es un modelo de proposito general en el ecosistema estandar: es una pieza de infraestructura muy especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | A3B: aproximadamente 3B activos por token (segun nombre del modelo base) |
| Longitud de contexto | 128K verificado en RTX 3080; 128K-256K con VRAM de 24 GB o mas; 256K en Jetson AGX Thor |
| Tipos de cuantizacion | Expertos a ~2,5 bits (formato trellis), resto de capas INT8, embeddings INT8, cabeza MTP INT8, tabla n-gram 6 bits |
| Idiomas soportados | Coreano (ko) e ingles (en); tokens de chino y japones bloqueados en la salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato trellis propietario, legible solo por el motor Micrinf (CUDA) v0.2.6 o superior |
| Tamano del repositorio | 31,1 GB |
| Motor de inferencia | Micrinf (CUDA) v0.2.6+ exclusivamente |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificacion. Sobre esa base, Micrinf no reentrena ni hace ajuste fino: aplica cuantizacion post-entrenamiento con un esquema mixto. Los pesos de los expertos se comprimen a unos 2,5 bits por peso mediante un formato de registros trellis nuevo (10,00 GB para el almacen de expertos), mientras que las capas no expertas y los embeddings se mantienen en INT8. El cuerpo del modelo sin tabla n-gram ni MTP ocupa 12,95 GB.

La innovacion tecnica principal no esta en el entrenamiento sino en el sistema de inferencia. Se anade una tabla n-gram de 6 bits (16,0 GB en disco, 1,6 GB residentes en RAM) que actua como mecanismo de prediccion de siguientes tokens, y una cabeza MTP de 0,46 GB en INT8 que permite decodificacion especulativa con la misma tasa de aceptacion que su equivalente INT8 de mayor tamano. El motor admite dos modos: residente (todo el modelo en VRAM) y offload (solo los expertos mas usados en VRAM, el resto en RAM del sistema). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su construccion.

## Capacidades

- Generacion de texto en coreano e ingles, con bloqueo activo de tokens en chino y japones en la salida.
- Razonamiento y conocimiento general, evaluado en KMMLU-Pro y MMLU-Pro.
- Generacion de codigo, con una divergencia KL frente a BF16 de 0,036, la mas baja de las tres lenguas evaluadas.
- Modo de razonamiento desactivable (thinking off en las evaluaciones publicadas).
- Decodificacion especulativa mediante cabeza MTP integrada en el motor.
- Prediccion asistida por tabla n-gram de 6 bits.
- Ejecucion en modo offload con gestion selectiva de expertos en VRAM.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: con una RTX 3080 de 10 GB y 24-32 GB de RAM del sistema, el modo offload permite conversaciones a 128K de contexto con unos 110-115 tokens por segundo, suficiente para asistentes interactivos locales.
- Inferencia en el borde con Jetson AGX Thor: al caber completamente en los 128 GB de memoria unificada, permite servir el modelo con 256K de contexto en un dispositivo embebido, util para robots o estaciones de campo sin conectividad.
- Asistencia en coreano para desarrolladores: el modelo mantiene 68 puntos en KMMLU-Pro (frente a 71 del BF16), lo que lo hace viable para tareas de comprension y generacion en coreano donde no se requiera precision absoluta.
- Generacion de codigo en local: la baja divergencia en codigo (KL 0,036) y el rendimiento en MMLU-Pro (83) lo hacen adecuado para autocompletado y generacion de fragmentos en entornos con GPU limitada.
- Prototipado e investigacion sobre cuantizacion extrema: sirve como referencia para estudiar el impacto de 2,5 bits en MoE, comparando directamente con la variante de 3,8 bits del mismo autor.
- Servicio de chat con contexto largo en ingles: con 128K-256K de contexto y cero respuestas en coreano ante 100 prompts en ingles, es apto para resumen y analisis de documentos extensos en ingles.
- Evaluacion de motores de inferencia alternativos: util para equipos que quieran medir el rendimiento de Micrinf frente a vLLM o llama.cpp, aunque estos ultimos no pueden abrir estos pesos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las pruebas de tareas usan thinking off, los primeros 100 items de conjuntos de 500 preguntas y el muestreo oficial de Qwen. El margen de error a 95 % es de aproximadamente ±9 puntos.

| Benchmark | BF16 (base) | 3.8bit | 2.5bit |
|---|---|---|---|
| KMMLU-Pro | 71 | 62 | 68 |
| MMLU-Pro | 89 | 86 | 83 |
| KL vs BF16 (coreano) | - | 0,048 | 0,102 |
| KL vs BF16 (ingles) | - | 0,028 | 0,072 |
| KL vs BF16 (codigo) | - | 0,012 | 0,036 |
| KL vs BF16 (WikiText-2) | - | 0,044 | 0,100 |
| Perplexity WikiText-2 | 7,176 | 7,212 | 7,353 |

El autor senala que, dado el margen de ±9 puntos en 100 items, la variante de 2,5 bits no se distingue estadisticamente de la de 3,8 bits en estas pruebas. En la comprobacion de 6 prompts no aparecen caracteres hanja ni kana, y 0 de 100 prompts en ingles se respondieron en coreano.

## Requisitos de hardware

- RTX 3080 de 10 GB (verificado): modo offload con los expertos mas usados en VRAM, MTP activado, contexto de 128K, unos 110-115 tok/s en conversacion; requiere 24-32 GB de RAM del sistema.
- GPU con 24 GB o mas de VRAM (estimacion del autor): modo residente con todo el modelo en VRAM, contexto de 128K a 256K, 16 GB de RAM del sistema.
- Jetson AGX Thor de 128 GB: todo residente, contexto de 256K.
- Despliegue exclusivamente mediante el motor Micrinf (CUDA) v0.2.6 o superior; vLLM, llama.cpp, Ollama y TGI no pueden abrir este formato.
- Descarga total de aproximadamente 31,1 GB; el cuerpo del modelo sin tabla n-gram ni MTP ocupa 12,95 GB, el almacen de expertos 10,00 GB, la cabeza MTP 0,46 GB y la tabla n-gram 16,0 GB.
- No se dispone de datos de latencia ni throughput para configuraciones distintas de la RTX 3080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-2.5bit-Cuda | 35B totales, ~3B activos | 128K-256K | KMMLU-Pro 68, MMLU-Pro 83 | Apache 2.0 | Solo motor Micrinf |
| Qwen4-35B-A3B-Trellis-3.8bit-Cuda (mismo autor) | 35B totales, ~3B activos | 128K-256K | KMMLU-Pro 62, MMLU-Pro 86 | Apache 2.0 | Solo motor Micrinf |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | no disponible | KMMLU-Pro 71, MMLU-Pro 89 | Apache 2.0 | Ecosistema estandar |

La variante de 3,8 bits ocupa unos 43,5 GB y ofrece menor divergencia KL (0,048 en coreano frente a 0,102), pero 12,4 GB mas de descarga. El modelo BF16 original es la referencia de calidad, pero no cabe en GPUs de consumo. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor Micrinf v0.2.6 o superior: no funciona en vLLM, llama.cpp, Ollama, TGI ni en versiones anteriores del propio motor.
- Perdida de calidad medible: la divergencia KL frente a BF16 se duplica aproximadamente respecto a la variante de 3,8 bits, y el autor advierte de mas errores facticos en preguntas de conocimiento.
- Solo coreano e ingles: los tokens de chino y japones estan bloqueados en la salida, lo que impide su uso en esos idiomas.
- Modelo exclusivamente de texto: sin vision, audio ni soporte multimodal documentado.
- No hay informacion publicada sobre tool calling, function calling ni uso en agentes.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion a 2,5 bits en los expertos.
- Benchmarks medidos sobre solo 100 items con ±9 puntos de margen, por lo que las diferencias entre variantes no son concluyentes.
- La tabla n-gram anade 16 GB de descarga y 1,6 GB de RAM residente, ademas de complejidad operativa.
- Licencia Apache 2.0 permite uso comercial, pero la practica depende de un motor propietario cuyo soporte y condiciones no se detallan en la informacion disponible.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 3,8 bits: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Repositorio GitHub: https://github.com/Micrinf/micrinf
- Perfil del autor: https://github.com/guswns531
