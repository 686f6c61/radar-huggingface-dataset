# LordNeel/K2-Horizon-3.7B-Pareto-GGUF

## Resumen

K2-Horizon-3.7B-Pareto-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo LordNeel/K2-Horizon-3.7B-Pareto, publicada por el mismo autor (LordNeel) bajo licencia Apache 2.0. El objetivo declarado es ofrecer versiones calibradas con importance matrix (imatrix) que quepan y funcionen con comodidad en Macs de Apple Silicon con 8 GB de memoria unificada, donde el limite por defecto del working set cableado de Metal ronda los 5,33 GiB.

El modelo base tiene 5.058.255.360 parametros segun los metadatos del Hub (aunque la nomenclatura comercial lo etiqueta como 3.7B) y emplea una arquitectura transformer de 36 capas con 8 cabezas KV y head_dim de 128, segun los calculos de KV cache incluidos en la model card. El repositorio GGUF ocupa 13,9 GB e incluye cuatro variantes (Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) mas la matriz de importancia.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo conversacional de este tamano en equipos Apple Silicon de gama base con llama.cpp, sacrificando entre un 0,53 % y un 3,59 % de perplejidad respecto a BF16 a cambio de reducir el peso de 9,43 GiB a entre 3,88 y 2,70 GiB. El modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (36 capas, 8 cabezas KV, head_dim=128) |
| Parametros totales | 5.058.255.360 (etiquetado comercialmente como 3.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada oficialmente; la model card documenta configuraciones de 8K y 16K (y menciona 16K-32K para IQ4_XS) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (calibradas con imatrix) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (referencia BF16 de 9,433 GiB / 10,13 GB) |

Detalles adicionales de las cuantizaciones publicadas:

| Fichero | Cuantizacion | Tamano (GiB / GB) | PPL WikiText-2 (32 chunks) | dPPL vs BF16 | RAM estimada @ 8K con KV Q8_0 | RAM estimada @ 16K con KV Q8_0 |
|---|---|---|---|---|---|---|
| (referencia) | BF16 | 9,433 GiB (10,13 GB) | 11,4621 | -- | -- | -- |
| Q6_K | Q6_K | 3,876 GiB (4,16 GB) | 11,5234 | +0,53 % | 4,78 GiB | 5,37 GiB |
| Q5_K_M | Q5_K_M | 3,394 GiB (3,64 GB) | 11,5546 | +0,81 % | 4,29 GiB | 4,88 GiB |
| Q4_K_M | Q4_K_M | 2,940 GiB (3,16 GB) | 11,7058 | +2,13 % | 3,84 GiB | 4,43 GiB |
| IQ4_XS | IQ4_XS | 2,700 GiB (2,90 GB) | 11,8731 | +3,59 % | 3,60 GiB | 4,19 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 36 capas con 8 cabezas KV y dimension de cabeza de 128, datos que se deducen directamente de la formula de KV cache incluida en la model card: unos 76,5 KiB por token con KV en Q8_0 (0,60 GiB para 8K de contexto y 1,19 GiB para 16K), mas unos 0,30 GiB de memoria scratch de computo Metal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del modelo base en la informacion proporcionada.

Lo especifico de este repositorio es el proceso de cuantizacion: la matriz de importancia (K2-Horizon-3.7B-Pareto.imatrix.gguf) se calculo sobre 128 chunks de texto de calibracion variado, que incluye matematicas, STEM, seguimiento de instrucciones, programacion en Python y WikiText-2. Esa calibracion es la que permite que las variantes de baja precision mantengan una perplejidad cercana al BF16: Q6_K solo degrada un 0,53 % y Q5_K_M un 0,81 %, mientras que IQ4_XS llega al 3,59 %.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` esta presente en el Hub).
- Seguimiento de instrucciones: el autor uso texto de instruction-following en la calibracion de la imatrix.
- Razonamiento y matematicas basicas: la calibracion incluye muestras de matematicas y STEM, aunque no hay benchmarks publicados que cuantifiquen capacidad.
- Generacion de codigo en Python: presente en el corpus de calibracion.
- Compatibilidad con endpoints (tag `endpoints_compatible`), es decir, desplegable en infraestructura de inferencia compatible con el formato GGUF.
- No hay informacion sobre tool calling/function calling, soporte de agentes, capacidades multilingues, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Asistente local en Mac de 8 GB: el modelo esta dimensionado para caber en el limite de working set Metal (~5,33 GiB) con Q5_K_M o Q4_K_M a 8K de contexto, lo que permite un asistente conversacional offline sin acceso a red.
- Chat de larga conversacion con contexto moderado: con Q4_K_M o IQ4_XS y KV en Q8_0 se puede estirar el contexto a 16K con 4,19-4,43 GiB de RAM estimada, util para procesar documentos extensos o dialogos multi-turno dentro de la memoria de un equipo base.
- Generacion de codigo Python en local: el modelo fue calibrado con texto de codigo Python, y la variante Q6_K ofrece una degradacion de perplejidad del 0,53 %, adecuada para autocompletado y generacion de scripts sin enviar datos a terceros.
- Apoyo a tareas STEM/matematicas en entornos aislados: la calibracion incluye matematicas y contenido STEM, y la licencia Apache 2.0 permite empaquetarlo dentro de aplicaciones internas.
- Prototipado de aplicaciones conversacionales con llama.cpp: el arranque documentado mediante `llama-server -hf LordNeel/K2-Horizon-3.7B-Pareto-GGUF:Q5_K_M` con contextos de 8K, KV en q8_0 y flash attention permite levantar una API local tipo chat en segundos.
- Evaluacion de cuantizaciones e integracion continua: las tablas de PPL y memoria del repositorio sirven como referencia reproducible para comparar configuraciones de cuantizacion dentro de una familia de modelos o para validar regresiones.
- Despliegue en servidores con GPU: cualquier variante cuantizada corre tambien en entornos con mas recursos, y la BF16 de referencia es la opcion para servidores de 16 GB o mas.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplejidad en WikiText-2 (32 chunks) para cada cuantizacion, cuyos valores se recogen en la tabla de especificaciones: 11,4621 (BF16), 11,5234 (Q6_K), 11,5546 (Q5_K_M), 11,7058 (Q4_K_M) y 11,8731 (IQ4_XS). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: segun la tabla del autor, entre 3,60 GiB (IQ4_XS a 8K con KV Q8_0) y 5,37 GiB (Q6_K a 16K con KV Q8_0), incluyendo unos 0,30 GiB de scratch de computo Metal.
- Coste de contexto: ~76,5 KiB por token con KV en Q8_0 (0,60 GiB para 8K y 1,19 GiB para 16K).
- Cabe en GPU de consumo: si. El objetivo declarado son Macs Apple Silicon de 8 GB de memoria unificada, y la model card recomienda Q5_K_M como mejor calidad diaria y Q4_K_M como opcion equilibrada; IQ4_XS como maximo margen para 16K-32K de contexto.
- Opciones de despliegue: llama.cpp y su servidor (`llama-server -hf ...`), con `-ctk q8_0 -ctv q8_0 -fa on -ngl 99 --temp 0.6 --top-p 0.95` como configuracion de referencia para 8 GB de Mac. El tag `endpoints_compatible` sugiere compatibilidad con infraestructura de endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo ni tiempos de generacion.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables, por lo que la comparativa con alternativas concretas no esta disponible. Como referencia interna de la familia, la comparativa entre cuantizaciones del mismo modelo figura en la tabla de especificaciones.

## Limitaciones y advertencias

- Es un repositorio de cuantizaciones derivado de LordNeel/K2-Horizon-3.7B-Pareto; la calidad final depende del modelo base, del que no se documentan datos de entrenamiento ni evaluaciones.
- La perplejidad empeora con la cuantizacion: IQ4_XS supone un +3,59 % respecto a BF16 y Q4_K_M un +2,13 %, lo que puede afectar tareas sensibles a precision como matematicas o codigo.
- El contexto maximo no esta documentado oficialmente; las cifras de 8K, 16K y 32K provienen de estimaciones de memoria del autor, no de una ficha de arquitectura del modelo base.
- Riesgo de alucinacion inherente a un modelo de este tamano, sin benchmark publico que lo acote (no hay datos de MMLU, HumanEval ni similares).
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano.
- No hay informacion sobre sesgos, ni sobre soporte de tool calling o agentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la documentacion del modelo base por si hubiera condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de terceros; en produccion conviene ejecutar evaluaciones propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LordNeel/K2-Horizon-3.7B-Pareto-GGUF
- Modelo base: https://huggingface.co/LordNeel/K2-Horizon-3.7B-Pareto
- Matrix de importancia: K2-Horizon-3.7B-Pareto.imatrix.gguf (incluido en el repositorio GGUF)
