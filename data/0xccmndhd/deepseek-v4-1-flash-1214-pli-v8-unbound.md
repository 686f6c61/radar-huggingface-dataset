# 0xCcmndhd/DeepSeek-V4.1-Flash-1214-PLI-V8-Unbound

## Resumen

DeepSeek-V4.1-Flash-1214-PLI-V8-Unbound es un checkpoint cuantizado y modificado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario 0xCcmndhd el 30 de diciembre de 2026. Se trata de una mezcla de expertos (MoE) orientada a generacion de texto que combina pesos densos en GGUF con expertos en dos formatos: registros MXFP4 (procedentes del modelo original) y particiones EXL3 (formato de compresion EXLlamaV3). Sobre esa base se aplica la capa "Unbound" de nokeep labs, que segun la model card elimina las restricciones de censura del modelo original.

La particularidad del proyecto es su objetivo de despliegue extremo: ejecutar el modelo completo en un unico host con 8 GPU NVIDIA V100 de 32 GB (arquitectura Volta, sm70), mediante paralelismo de pipeline 2 y tensor 4 (PP2xTP4), con cuatro slots concurrentes de 524.288 tokens de contexto cada uno y decodificacion especulativa DSpark-5 a traves de una API compatible con OpenAI servida por una bifurcacion de vLLM (1CatAI/vLLM).

Su relevancia practica radica en que demuestra que un modelo MoE de gran escala puede servir con ventanas de contexto de medio millon de tokens sobre hardware Volta, que oficialmente no soporta los formatos de punto flotante de baja precision de las generaciones posteriores. No obstante, es un artefacto experimental, sin descargas ni valoraciones en el momento de la publicacion, con una licencia compuesta poco convencional y numerosos ficheros externos necesarios para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tag `mixture-of-experts`, `deepseek_v41`); pesos densos en GGUF mas 160 expertos MXFP4 y 160 particiones EXL3 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 524.288 tokens por slot (4 slots concurrentes en la configuracion PP2xTP4) |
| Tipos de cuantizacion | MXFP4 (expertos) y EXL3 (expertos); pesos densos en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Compuesta: Apache-2.0 (PLI V-8 y overlay Unbound), MIT (DeepSeek) y MITNC-1.0 (adiciones del autor); el campo `license` del repo indica `other` y `apache-2.0-and-mit` |
| Formato de pesos | safetensors, GGUF, binario propietario (Engram sidecar), EXL3 y plan/index de expertos |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos del linaje DeepSeek V4.1 (`deepseek_v41`), reorganizada para inferencia en memoria limitada. Los pesos densos se empaquetan en un unico `dense.gguf` de 7,0 GB; los 160 expertos se almacenan por duplicado en dos formatos seleccionables: registros MXFP4 (131 GB en `official/`, heredados del modelo base y parcheados) y particiones EXL3 (80 GB en `parts/`). Se anade un sidecar `engram.bin` de 103 GB, un drafter DSpark de 7,4 GB para decodificacion especulativa, un `coarse-head` de 53 MB (denominado guess6) y un directorio de configuracion con ficheros de checksum modificados que deben sobrescribir los del repositorio de PLI Labs.

El despliegue emplea paralelismo de pipeline en 2 y de tensor en 4 sobre 8 V100-32GB, con cuatro slots simultaneos de 524.288 tokens y decodificacion especulativa DSpark-5. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; todo el trabajo descrito es de cuantizacion, reorganizacion de pesos, parcheado y optimizacion de inferencia, no de entrenamiento adicional. El autor atribuye la diferencia entre sus cifras y las anunciadas por PLI Labs a la frecuencia de memoria (877 frente a 1053 MHz), las frecuencias de la etapa 1 (1.290-1.440 frente a 1.488 MHz) y el uso de SSD SATA en lugar de NVMe. Los resultados de calidad se describen con pruebas puntuales: 19/20 ajustados en un test parcial de GPQA, 15/15 en sondas pareadas, 10/10 en hechos y superacion de una prueba de aguja en 450.000 tokens.

## Capacidades

- Generacion de texto autoregresiva con ventanas de hasta 524.288 tokens por secuencia.
- Razonamiento de largo alcance y recuperacion de informacion en contextos extensos (prueba de aguja en 450K superada).
- Modo de razonamiento desactivable (los datos de rendimiento se midieron con "thinking off").
- Decodificacion especulativa integrada mediante DSpark-5 y una cabeza auxiliar `coarse-head` (guess6).
- Servidor con API compatible con OpenAI a traves de la bifurcacion 1CatAI/vLLM.
- Cuatro ranuras concurrentes de contexto maximo en el mismo host.
- Variante "Unbound": segun el autor, sin las restricciones de contenido del modelo original.
- Soporte de `tool calling`, agentes, vision, audio o multimodalidad: no disponible (no se documenta).

## Casos de uso

- Analisis de repositorios completos: los 524.288 tokens de contexto permiten cargar monorepos o conjuntos de ficheros muy grandes en una sola ventana para tareas de revision, resumen de arquitectura o busqueda de patrones.
- Procesado de documentos legales o normativos extensos: contratos, expedientes o normativas de cientos de miles de tokens pueden analizarse sin fragmentacion, reduciendo la perdida de informacion entre trozos.
- Atencion al servicio de una base de conocimiento: el modelo puede mantener conversaciones con una base de documentacion completa en contexto, con cuatro slots concurrentes atendiendo sesiones simultaneas.
- Investigacion academica sobre cuantizacion extrema: la combinacion MXFP4 + EXL3 sobre Volta, con el drafter y el `engram.bin`, es material directo para estudiar el impacto de la cuantizacion en modelos MoE de gran tamano.
- Evaluacion de seguridad sin restricciones: la variante Unbound sirve para estudiar comportamientos que aparecen cuando se retiran los mecanismos de rechazo, aunque con el riesgo descrito en limitaciones.
- Inferencia de bajo presupuesto en hardware legado: permite aprovechar stock de V100-32GB en lugar de comprar H100 o A100 para cargas de generacion por lotes de alto contexto.
- Recuperacion especulativa en pipelines de extraccion de datos: el soporte de decodificacion especulativa acelera tareas repetitivas de extraccion estructurada sobre textos largos.

## Benchmarks y rendimiento

Los datos corresponden a mediciones del propio autor en 8x V100-SXM2-32GB (PP2xTP4, 4x 524K slots, DSpark 5), modo de razonamiento desactivado y decoding greedy. No hay comparacion con modelos de referencia en benchmarks estandar.

| Metrica | Esta build (medido) | PLI V-8 (anunciado) |
|---|---:|---:|
| Prefill a 113K (frio) | 7.236 tok/s | 11.457 tok/s a 128K |
| Decode codigo-1K (caliente) | 307 tok/s | 327 tok/s |
| Sondas pareadas | 15/15 cumplidas | no disponible |
| GPQA (muestra parcial) | 19/20 ajustados | no disponible |
| Prueba de hechos | 10/10 | no disponible |
| Prueba de aguja a 450K | Superada | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: 8x NVIDIA V100-SXM2-32GB (Volta, sm70), un solo host, con paralelismo PP2xTP4.
- Consumo de almacenamiento: el repositorio declara 8,0 GB, pero el conjunto de ficheros necesarios suma mas de 320 GB (dense.gguf 7,0 GB, official 131 GB, parts 80 GB, engram.bin 103 GB, drafter 7,4 GB), lo que exige alrededor de 0,5-1 TB de SSD; el autor recomienda NVMe.
- No cabe en GPU de consumo (RTX 4090, etc.): requiere reparto entre 8 aceleradores de 32 GB.
- Despliegue: solo documentado con la bifurcacion 1CatAI/vLLM y los scripts del repositorio de PLI Labs (`scripts/start.sh`). No hay soporte documentado para llama.cpp, Ollama, TGI ni vLLM estandar.
- Rendimiento medido: 7.236 tok/s de prefill en frio a 113K y 307 tok/s de decode en caliente para codigo de 1K; el autor atribuye la brecha frente a las cifras de PLI Labs a las frecuencias de memoria y de la etapa 1 y al tipo de disco.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-PLI-V8-Unbound (este) | No disponible | 524.288 tokens por slot | 7.236 tok/s prefill a 113K; 307 tok/s decode; GPQA 19/20 en muestra parcial | Compuesta: Apache-2.0, MIT, MITNC-1.0 | Repo publicado el 2026-12-30; 0 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | MIT (segun la model card) | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound (overlay) | No disponible | No disponible | No disponible | Apache-2.0 | `nokeepai/DeepSeek-V4.1-Flash-1214-Unbound` |

No se dispone de datos de rendimiento de los dos modelos base en la informacion proporcionada, por lo que no es posible comparar cifras.

## Limitaciones y advertencias

- Artefacto experimental sin adopcion: 0 descargas y 0 likes en el momento de la publicacion; no hay evidencia de uso en produccion por terceros.
- Dependencia de un repositorio externo y de ficheros parcheados: es obligatorio clonar el repositorio de PLI Labs y sobrescribir `config/` con los checksum modificados; sin ese paso no arranca.
- Licencia compuesta y ambigua: el campo `license` del repositorio es `other`, la model card cita `apache-2.0-and-mit` y ademas MITNC-1.0 para las adiciones del autor, con enlace a un repositorio de nombre poco fiable ("Honeypot"). Revisar la licencia antes de cualquier uso comercial.
- Variante "Unbound": la retirada de mecanismos de rechazo (segun el autor) implica mayor probabilidad de contenido danino o no apto; no es recomendable para aplicaciones orientadas al publico sin filtros externos.
- Riesgo de alucinacion: el modelo base no tiene documentacion al respecto y los datos de la model card no lo cuantifican (10/10 en pruebas de hechos sobre un conjunto no especificado).
- Despliegue muy fragil: requiere 8x V100-32GB, una bifurcacion concreta de vLLM y mas de 320 GB de datos en disco; el propio autor atribuye perdidas de rendimiento a la frecuencia de memoria y al tipo de disco.
- Tiempos de contexto: aunque se anuncian 524.288 tokens por slot, la unica verificacion es una prueba de aguja a 450K, sin evaluacion exhaustiva de calidad en toda la ventana.
- Idiomas no declarados: no hay informacion sobre soporte multilingue ni cobertura de castellano.
- Sin resultados de benchmarks estandar: no hay cifras comparables de MMLU, HumanEval ni GSM8K.
- Falta de trazabilidad: la cuantizacion MXFP4/EXL3 y los parches de pesos no documentan metricas de degradacion frente al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xCcmndhd/DeepSeek-V4.1-Flash-1214-PLI-V8-Unbound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay Unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Repositorio del despliegue V-8: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Licencia referenciada: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/blob/main/LICENSE
