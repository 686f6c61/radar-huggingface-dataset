# nathaninline/Inkling-2-Mini-NVFP4-Basalt

## Resumen

Inkling 2 Mini NVFP4 Basalt es un empaquetado cuantizado del modelo Inkling 2 Mini de Thinking Machines Lab, un transformer de mezcla de expertos (MoE) de 26.000 millones de parametros, preparado por nathaninline para el motor de inferencia Basalt. El pack comprime los expertos del modelo base en formato NVFP4 (FP4 con escala por bloque) y aplica un parche al motor que permite ejecutar el modelo completo en una unica GPU de 16 GB, algo que el pack oficial de Basalt no consigue.

La relevancia de esta ficha esta en el detalle con el que el autor documenta el compromiso entre calidad y velocidad: frente a los GGUF de Unsloth, este pack logra una divergencia KL media de 0,0059 respecto a BF16 (mejor que UD-Q3_K_XL y UD-Q4_K_M), mantiene el 96,6 % de tokens top identicos al modelo de referencia y decodifica a 90,1 tok/s en una RTX 5060 Ti, entre 1,8 y 2,1 veces mas rapido que las alternativas GGUF medidas en la misma maquina.

El modelo conserva una ventana de contexto de 131.000 tokens con cache KV de 8 bits y utiliza un drafter DSpark para decodificacion especulativa. El repositorio ocupa 17,7 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 26.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion medida del pack); hasta 524K con `--max-context` |
| Tipos de cuantizacion | NVFP4 en expertos (capas 0-23), Q8_0 en expertos MXFP8 originales de capas 20-23 re-cuantizados a NVFP4; pesos densos en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato version 2 del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26.000 millones de parametros totales, desarrollado por Thinking Machines Lab. La model card del pack no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo original, no incluida en la informacion disponible.

La innovacion tecnica de este pack es la re-cuantizacion selectiva: el pack oficial de Basalt mantiene los expertos NVFP4 originales en las capas 0 a 19 y almacena los expertos MXFP8 de las capas 20 a 23 como Q8_0, lo que suma 14,71 GiB en expertos mas 1,10 GiB de pesos densos y 0,48 GiB del drafter, excediendo los 16 GB de una GPU consumer. Este pack redondea los expertos de las capas 20 a 23 a NVFP4 (escala de tensor amax / (6 x 448), una escala UE4M3 por cada 16 valores elegida por minimo error cuadratico, gate y up compartiendo escala de tensor; error cuadratico relativo medio de 0,0066) y copia byte a byte el resto de secciones. Ademas incluye un parche de 56 KB al motor Basalt que mantiene el modelo dentro de la GPU y activa el drafter DSpark para decodificacion especulativa.

## Capacidades

- Generacion de texto en dominios generales y tecnicos, con modo de razonamiento configurable (el autor menciona `reasoning effort: none` en sus pruebas).
- Generacion de codigo, incluyendo clases Python con tests segun los prompts de evaluacion del autor.
- Razonamiento multi-paso y decodificacion especulativa mediante el drafter DSpark integrado.
- Ventana de contexto larga: lectura de prompts de hasta 103.019 tokens y recuperacion de informacion en posiciones intermedias del contexto.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el pack lee un prompt de 103.019 tokens en unos 70 segundos y localiza un dato oculto en el medio del contexto, con decodificacion a 52-54 tok/s a esa profundidad; adecuado para revision de contratos, informes o bases de codigo largas en una sola GPU de 16 GB.
- Asistencia de programacion en estaciones de trabajo con GPU consumer: la decodificacion alcanza 117 tok/s en prompts de codigo gracias al drafter DSpark, lo que permite integrar el modelo en editores o pipelines de generacion de tests sobre una RTX 5060 Ti.
- Despliegue en entornos con restricciones de VRAM: al caber en 16 GB, el modelo se puede servir en servidores de gama media o workstations sin GPU de datacenter, con un throughput de 90 tok/s en chat corto.
- Chat multi-turno con contexto elastico: la cache KV se adapta y libera espacio para los expertos en conversaciones cortas (98 tok/s con `--max-context 64K`), lo que permite mantener sesiones largas sin penalizacion severa en el arranque.
- Investigacion sobre cuantizacion: el repositorio incluye `tools/inkling2_requant.py`, el script que genero el pack, util para reproducir el proceso o experimentar con otras combinaciones de precision en modelos MoE.
- Evaluacion comparativa de motores de inferencia: las mediciones de divergencia KL y velocidad entre Basalt y llama.cpp con GGUF de Unsloth sirven como referencia para decidir el stack de despliegue en hardware limitado.
- Procesamiento por lotes de texto tecnico: la velocidad sostenida de decodificacion (71-117 tok/s segun el tipo de texto) permite generar resumenes o explicaciones tecnicas en lotes sobre una sola GPU.

## Benchmarks y rendimiento

Calidad frente a BF16 (WikiText-2 raw, 20 fragmentos de 512 tokens, perplejidad base 7,6535):

| Metrica | UD-Q3_K_XL (llama.cpp) | UD-Q4_K_M (llama.cpp) | Este pack (Basalt) |
|---|---|---|---|
| Divergencia KL media | 0,0159 | 0,0073 | 0,0059 |
| Divergencia KL mediana | 0,0074 | 0,0035 | 0,0026 |
| Divergencia KL percentil 99 | 0,155 | 0,061 | 0,053 |
| Mismo token top que BF16 | 94,4 % | 96,2 % | 96,6 % |
| Perplejidad vs BF16 | +1,43 % | +0,39 % | +0,26 % |
| Velocidad de decodificacion | 49,1 tok/s | 42,0 tok/s | 90,1 tok/s |
| GPUs usadas | RTX 5060 Ti | RTX 5060 Ti + RTX 3070 | RTX 5060 Ti sola |
| Contexto | 32K | 32K | 131K |
| Tamano de archivo | 13,6 GB | 16,6 GB | 17,7 GB |

Con cache KV de 16 bits (`--kv fp16`), el pack obtiene 0,0044 de KLD media, 97,2 % de mismo token top y +0,19 % de perplejidad. El pack oficial de Basalt logra 0,0026 de KLD media y 97,8 % de mismo token top, pero no cabe en 16 GB: en la misma RTX 5060 Ti mantiene unos 1.080 de sus 3.072 expertos en RAM y decodifica a 29 tok/s.

Lectura de prompts en RTX 5060 Ti:

| Tokens del prompt | 481 | 2.326 | 7.663 | 18.495 | 45.761 |
|---|---|---|---|---|---|
| Velocidad de lectura (tok/s) | 1.731 | 2.514 | 2.707 | 2.337 | 1.995 |

Impacto de `--max-context` en chat corto: 98,0 tok/s con 64K, 90,1 con 131K, 85,8 con 262K y 82,9 con 524K.

## Requisitos de hardware

- VRAM: el pack completo ocupa 17,7 GB en disco, pero el autor lo ejecuta en una GPU de 16 GB gracias al parche del motor; con cache KV FP8 el consumo aproximado es de 16 KiB por token de contexto.
- GPU recomendadas: RTX 5060 Ti 16 GB como referencia medida; cualquier GPU con 16 GB o mas (RTX 4080, RTX 4090, A100, H100) deberia poder ejecutarlo, aunque no hay mediciones publicadas en la informacion disponible para esas tarjetas.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con el parche incluido; en configuraciones con menos VRAM el motor desplaza expertos a RAM y la velocidad cae drasticamente (29 tok/s en el pack oficial sin parche).
- Opciones de despliegue: motor Basalt con el parche `basalt-ajean-inkling.patch` aplicado sobre el commit `a11e19f6f`; los GGUF de Unsloth son la alternativa con llama.cpp, pero con menor velocidad y contexto en la misma maquina.
- Latencia y throughput: 90,1 tok/s de decodificacion en chat corto, 71-117 tok/s segun el tipo de texto, 95-110 tok/s a temperatura 0, y 52-54 tok/s decodificando a 103.019 tokens de profundidad. La variacion entre ejecuciones repetidas es del 5-10 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD media vs BF16 | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling 2 Mini NVFP4 Basalt (este pack) | 26B MoE | 131K | 0,0059 | 90,1 tok/s en RTX 5060 Ti | Apache 2.0 | Hugging Face |
| Inkling 2 Mini Basalt oficial | 26B MoE | no disponible | 0,0026 | 29 tok/s en RTX 5060 Ti (expertos en RAM) | Apache 2.0 | Hugging Face |
| Inkling 2 Mini UD-Q4_K_M (Unsloth) | 26B MoE | 32K | 0,0073 | 42,0 tok/s en RTX 5060 Ti + RTX 3070 | Apache 2.0 | Hugging Face |
| Inkling 2 Mini UD-Q3_K_XL (Unsloth) | 26B MoE | 32K | 0,0159 | 49,1 tok/s en RTX 5060 Ti | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de calidad medible: 0,0059 de divergencia KL media y un 3,4 % de tokens top distintos respecto a BF16, con una cola de hasta 0,053 en el percentil 99.
- El pack depende de un parche no oficial del motor Basalt sobre un commit concreto (`a11e19f6f`); cambios posteriores del motor pueden romper la compatibilidad.
- El rendimiento medido corresponde a una configuracion especifica (RTX 5060 Ti, Ryzen 9 3900X, 46 GB RAM, CUDA 13.2); en otro hardware las cifras pueden diferir, y la variacion entre ejecuciones es del 5-10 %.
- La ventana de contexto efectiva depende de la memoria disponible: con cache FP8 cada token consume unos 16 KiB, y al crecer el contexto el motor expulsa expertos a RAM, reduciendo la velocidad.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion en la documentacion proporcionada; se recomienda evaluar el modelo base para esos aspectos.
- La licencia Apache 2.0 permite uso comercial, pero el autor del pack no ofrece garantias sobre el comportamiento del parche del motor en produccion.
- El formato `.basalt` version 2 no es compatible con llama.cpp, vLLM ni otras herramientas estandar; la portabilidad esta limitada al motor Basalt.

## Enlaces

- Repositorio del pack: https://huggingface.co/nathaninline/Inkling-2-Mini-NVFP4-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack oficial de Basalt: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de precision de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/inkling2.md
