# LeonidasTGBU/Temple-Tiny-Minico-M2.1-1.7B-Complete

## Resumen

Temple-Tiny-Minico-M2.1-1.7B-Complete (v1) es un ajuste fino (fine-tune) del modelo base Mincofficial/Minico-M2.1-1.7B, publicado por el usuario LeonidasTGBU dentro de una coleccion de modelos denominada Temple Models, asociada a los tags runa-os, supertern-v3.5 y engram-v2. Se distribuye como un unico checkpoint en BF16 con 1.728.801.536 parametros (uns 1,7 B) y un peso total en disco de 3,50 GB, con licencia Apache 2.0.

El modelo parte de una arquitectura LFM3 (tag "lfm3") y se presenta como una soupe de pesos con un coeficiente alpha=0,50, ademas de incorporar un mecanismo denominado "Engram" (engram-v2) y un componente "dflash_drafter.pt" orientado a decodificacion especulativa. El autor publica comparaciones antes/despues frente al modelo base en tres benchmarks de razonamiento (ARC-Challenge, PIQA y WinoGrande) y en una metrica de perdida (NLL) sobre un conjunto de ajuste fino denominado Riemann-8K-SFT.

Su relevancia es limitada pero concreta: se trata de una variante experimental de 1,7 B orientada a ejecucion en entornos ligeros, con mejoras marginales de rendimiento declaradas (+0,18 puntos porcentuales de media macro en los tres benchmarks) y una mejora apreciable en la perdida del conjunto de ajuste (de 2,37204 a 1,86096). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no ha documentado la configuracion de inferencia, los idiomas soportados ni el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (segono tag del repositorio; detalles internos no disponibles) con componente Engram v2 y drafter dflash para decodificacion especulativa |
| Parametros totales | 1.728.801.536 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint oficial); el autor cita una variante SuperTern-v3.5 vq4d_256 de 0,933 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code=True, requiere codigo remoto del repositorio) |

## Arquitectura y entrenamiento

La informacion publicada indica que el modelo se construye sobre Mincofficial/Minico-M2.1-1.7B, etiquetado como LFM3, y que la variante v1 se obtiene mediante una soupe de pesos con alpha=0,50 en respuesta BF16 completa (3,50 GB). El repositorio incorpora los tags engram-v2 y supertern-v3.5, que corresponden a un mecanismo de evaluacion por bloques ("engram") y a un esquema de cuantizacion ternaria/vectorial propia del autor. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El autor reporta tres componentes tecnicos evaluados: (1) el mecanismo Engram, con una metrica L2 de 0,21614 en la variante v1 frente a 0,76057 en el modelo base, con 437 aciertos y un valor de referencia barajado inferior a 0,73229; (2) un drafter de decodificacion especulativa (dflash_drafter.pt) cuya perdida MSE pasa de 3,12461 a 0,00019 tras el ajuste sobre el modelo fusionado; y (3) un formato de cuantizacion SuperTern-v3.5 (vq4d_256) que reduce el peso de 3,501 GB a 0,933 GB (factor 3,75x) con un coseno medio de 0,9475 frente al modelo BF16. No se especifica la metodologia de evaluacion ni el hardware empleado.

## Capacidades

- Generacion de texto autoregressiva en el checkpoint base (capacidad no evaluada de forma independiente en la informacion disponible).
- Razonamiento de sentido comun y conocimiento general, evaluado en ARC-Challenge (26,11 % acc_norm) y PIQA (59,03 % acc_norm).
- Resolucion de tareas de inferencia linguisticas tipo completar frases, evaluado en WinoGrande (55,01 % acc).
- Decodificacion especulativa mediante el drafter dflash incluido, con convergencia reportada por el autor (MSE 0,00019).
- Efecto de memoria/recuperacion de contexto mediante el mecanismo Engram v2 (232 veces menor error L2 frente al modelo base en la evaluacion reportada).
- Soporte de tool calling, agentes, capacidades multilingues, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Prototipado de asistentes de texto ligeros en entornos con memoria limitada: la variante cuantizada SuperTern-v3.5 ocupa 0,933 GB en disco, lo que permite cargar el modelo en GPUs de consumo con 4-6 GB de VRAM para pruebas de generacion de texto y clasificacion simple.
- Experimentacion con decodificacion especulativa: el repositorio incluye dflash_drafter.pt, que permite investigar tecnicas de aceleracion de inferencia autorregresiva sobre un modelo de 1,7 B y medir el impacto de la soupe de pesos en la convergencia del drafter.
- Investigacion sobre cuantizacion ternaria/vectorial: el formato vq4d_256 con coseno medio 0,9475 frente a BF16 sirve como caso de estudio para validar metodos de compresion de pesos de baja relacion de bits.
- Evaluacion de mecanismos de memoria contextual (Engram): la metrica L2 reportada (0,21614 frente a 0,76057 del modelo base) permite reproducir experimentos sobre recuperacion de informacion en contextos largos sin reentrenar desde cero.
- Ajuste fino posterior sobre dominios especificos (por ejemplo, atencion al cliente o generacion de codigo) partiendo del checkpoint v1 como inicializacion, aprovechando la reduccion de NLL en Riemann-8K-SFT (de 2,37204 a 1,86096).
- Despliegue en pipelines de inferencia en CPU o GPU integrada mediante formatos cuantizados de bajo peso, siempre que se valide primero la calidad del modelo base en la tarea concreta, dado que los benchmarks reportados son inferiores al 60 % en tareas de sentido comun.

## Benchmarks y rendimiento

| Benchmark / metrica | Base (Minico-M2.1-1.7B) | Temple-Tiny v1 | Diferencia |
|---|---:|---:|---:|
| ARC-Challenge (acc_norm) | 25,60 % | 26,11 % | +0,51 pp |
| PIQA (acc_norm) | 58,92 % | 59,03 % | +0,11 pp |
| WinoGrande (acc) | 55,09 % | 55,01 % | -0,08 pp |
| Media macro de los 3 benchmarks | 46,54 % | 46,72 % | +0,18 pp |
| Riemann-8K-SFT NLL (held-out) | 2,37204 | 1,86096 | -0,51108 |
| Engram L2 (visita 0, on vs off) | 0,76057 | 0,21614 | 0,21614 en v1, 437 aciertos, referencia barajada < 0,73229 |
| dflash_drafter.pt MSE | 3,12461 | 0,00019 | convergido en v1 fusionado |
| Tamaño en disco SuperTern-v3.5 (vq4d_256) | 3,501 GB (BF16) | 0,933 GB | 3,75x menor (coseno medio 0,9475) |

Los datos anteriores son los unicos publicados por el autor. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks multilingues.

## Requisitos de hardware

- Checkpoint BF16 completo: 3,50 GB en disco, aproximadamente 3,46 GB de peso en VRAM, mas margen para la cache KV y el runtime (estimacion alrededor de 4-5 GB en inferencia).
- Variante SuperTern-v3.5 (vq4d_256): 0,933 GB en disco, lo que la hace apta para GPU de consumo con 4 GB o menos de VRAM.
- GPU recomendadas: no hay datos publicados por el autor; para el checkpoint BF16 es razonable cualquier GPU con 6 GB o mas (por ejemplo RTX 3060 6 GB, RTX 2060 6 GB o superiores); para la variante cuantizada, GPUs de 4 GB (GTX 1650, RTX 3050 Laptop).
- Cabe en GPU de consumo: si, tanto en el rango de 4 GB (cuantizada) como en el de 6-8 GB (BF16), segun el estimado de tamano de pesos.
- Opciones de despliegue: no disponible de forma oficial. El repositorio tiene custom_code=True, lo que obliga a cargar el codigo remoto con transformers; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, y el formato SuperTern-v3.5 es propio del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Minico-M2.1-1.7B-Complete | 1,73 B | no disponible | ARC-Challenge 26,11 %, PIQA 59,03 %, WinoGrande 55,01 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Minicofficial/Minico-M2.1-1.7B (modelo base) | no disponible (tamano 1.7 B segun nombre) | no disponible | ARC-Challenge 25,60 %, PIQA 58,92 %, WinoGrande 55,09 % | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face, amplia adopcion |
| SmolLM2-1.7B-Instruct | 1,7 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face, amplia adopcion |

Las dos alternativas de la ultima fila se incluyen como referencia de categoria por tamano (modelos de 1,5-1,7 B con licencia permisiva); los valores de rendimiento de estas alternativas no se han verificado en esta ficha porque la informacion proporcionada solo cubre el modelo base y su variante Temple-Tiny.

## Limitaciones y advertencias

- Rendimiento bajo en los benchmarks publicados: ARC-Challenge 26,11 %, PIQA 59,03 % y WinoGrande 55,01 %. En PIQA y WinoGrande el resultado es practicamente indistinguible del azar o de una mejora marginal, lo que desaconseja su uso en produccion para tareas de razonamiento sin evaluacion previa.
- Mejoras muy pequeñas frente al modelo base: +0,51 pp en ARC-Challenge, +0,11 pp en PIQA y -0,08 pp en WinoGrande; el autor califica la ultima como "parity", pero el efecto neto en la media macro es de solo +0,18 pp.
- El repositorio tiene 0 descargas y 0 likes y fue creado en la misma fecha de la consulta; no ha sido validado por la comunidad.
- Requiere custom_code=True, es decir, ejecutar codigo remoto del repositorio con transformers; esto implica riesgos de seguridad y de compatibilidad con versiones de librerias no documentadas.
- La cuantizacion SuperTern-v3.5 (vq4d_256) es un formato propio del autor, con coseno medio 0,9475 frente a BF16; no se publica la degradacion concreta en tareas downstream y es probable que no sea compatible con llama.cpp, vLLM ni Ollama.
- Idiomas soportados no documentados; no hay garantia de buen funcionamiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada, por lo que no es posible planificar aplicaciones que dependan de ventanas largas.
- No se especifican sesgos conocidos ni riesgos de alucinacion; al ser un ajuste experimental de un modelo de 1,7 B, el riesgo de alucinacion debe considerarse alto y no mitigado.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de incluir el aviso de licencia y atribucion; el modelo base Minicofficial/Minico-M2.1-1.7B tiene una licencia no documentada en la informacion disponible, por lo que conviene verificar la compatibilidad antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Minico-M2.1-1.7B-Complete
- Modelo base: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Fichas de arquitectura o variantes SuperTern-v3.5, Engram v2 y runa-os: no disponibles en la informacion proporcionada.
