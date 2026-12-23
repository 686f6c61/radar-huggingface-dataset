# FermionResearch/Neutrino-2-Draft

## Resumen

Neutrino-2-Draft es una cabeza de decodificacion especulativa (speculative decoding head) de 131 MB desarrollada por FermionResearch como complemento del modelo base FermionResearch/Neutrino-2. No es un modelo generativo autonomo, sino un modulo auxiliar que propone tokens candidatos que Neutrino-2 verifica antes de aceptarlos, manteniendo la salida identica bajo decodificacion greedy y por muestreo.

Su relevancia practica reside en el rendimiento medido: en un MacBook Air M5 de 16 GB sin ventilador, eleva el throughput de 44,4 tok/s a 102,1 tok/s sostenidos en salida estructurada (picos de hasta 150 tok/s), con una aceptacion media de 3,27 tokens por paso. El repositorio ocupa 0,3 GB e incluye dos ficheros de pesos especificos para Apple Silicon y para runtime de servido NVIDIA.

La cabeza se desactiva automaticamente por encima de 32.768 tokens de contexto, de modo que una sesion completa de 131K se mantiene en 6,3-6,5 GB de RAM. La licencia es la Fermion Community License 1.1, con uso gratuito para investigacion, educacion, uso personal y organizaciones por debajo de 1 M USD de ingresos y de financiacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificacion especulativa sobre Neutrino-2 (no disponible la arquitectura interna de la cabeza) |
| Parametros totales | No disponible (peso de 131 MB en dos ficheros: 137.539.456 B y 136.455.910 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens con la cabeza activa; se desactiva por encima y la sesion sigue hasta 131K en el modelo base |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Fermion Community License 1.1 (`LICENSE.md`) |
| Formato de pesos | `.weights` propietario: `neutrino-2-draft-mac.weights` (Apple Silicon) y `neutrino-2-draft-server.weights` (NVIDIA) |

## Arquitectura y entrenamiento

La cabeza opera como borrador (draft) dentro de un esquema de decodificacion especulativa: propone secuencias de tokens candidatos que el modelo objetivo Neutrino-2 verifica antes de conservarlos. La model card indica verificacion sin perdida (lossless) en todas las longitudes de borrador probadas (`M=1..16`), con salida identica en greedy y en muestreo. La aceptacion media medida en ejecuciones reales es de 3,27 tokens por paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles de la arquitectura interna de la cabeza. Si se documenta un mecanismo de gestion de memoria: la cabeza cede el paso por encima de 32.768 tokens de contexto, lo que permite mantener sesiones de 131K dentro de 6,3-6,5 GB de RAM. La distribucion se realiza mediante el paquete `fermion-research`, que descarga y verifica la cabeza en la primera ejecucion.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa verificada por el modelo objetivo.
- Salida sin cambios respecto a la ejecucion sin cabeza, tanto en decodificacion greedy como por muestreo.
- Aceptacion media de 3,27 tokens por paso en ejecuciones reales.
- Rendimiento sostenido de 102,1 tok/s en salida estructurada y 80,5 tok/s en matematicas sobre MacBook Air M5 de 16 GB.
- Funcionamiento con Fermion-KV a 32K: 98,9 tok/s en salida estructurada.
- Gestion automatica de memoria: desactivacion por encima de 32.768 tokens de contexto.
- Compatibilidad con dos backends: Apple Silicon (CLI `fermion`, Collider) y runtime de servido NVIDIA.
- No es un modelo autonomo: no genera texto por si mismo ni soporta tool calling, agentes o capacidades multimodales de forma independiente.

## Casos de uso

- Aceleracion de asistentes de codigo en portatiles Apple Silicon: el desarrollador ejecuta `fermion chat neutrino-2` y obtiene 102,1 tok/s en salida estructurada sobre un MacBook Air M5 de 16 GB sin ventilador, frente a 44,4 tok/s sin la cabeza, lo que reduce la latencia percibida en autocompletado y generacion de codigo.
- Generacion de JSON y salidas estructuradas en produccion: la cabeza mantiene la salida identica al modelo base (verificacion sin perdida), por lo que es apta para pipelines que dependen de esquemas estrictos y necesitan mayor throughput.
- Razonamiento matematico interactivo: con 80,5 tok/s en tareas de matematicas, permite iterar sobre problemas paso a paso sin esperas largas en equipos de sobremesa con GPU consumer.
- Servido en infraestructura NVIDIA: el fichero `neutrino-2-draft-server.weights` esta pensado para el runtime de servido NVIDIA, de modo que se puede desplegar la aceleracion en endpoints con GPU dedicada.
- Sesiones largas de analisis de documentos: la cabeza se desactiva por encima de 32.768 tokens, pero la sesion continua hasta 131K con 6,3-6,5 GB de RAM, util para resumenes y preguntas sobre documentos extensos en equipos con memoria limitada.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el interruptor `--no-spec` permite ejecutar el mismo prompt con y sin cabeza para medir el impacto real en latencia y throughput sin cambiar la salida.
- Prototipado en investigacion academica: la licencia permite uso gratuito en investigacion y educacion, lo que facilita experimentos de decodificacion especulativa sobre el modelo base Neutrino-2.

## Benchmarks y rendimiento

| Tarea en MacBook Air M5 (16 GB) | Con la cabeza (tok/s) |
|---|---:|
| Salida estructurada | 102,1 |
| Salida estructurada, Fermion-KV a 32K | 98,9 |
| Matematicas | 80,5 |
| Sin la cabeza | 44,4 |

Datos adicionales de la model card: picos de hasta 150 tok/s, aceptacion media de 3,27 tokens por paso, verificacion sin perdida en longitudes de borrador `M=1..16` y consumo de 6,3-6,5 GB de RAM en sesiones de 131K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: la cabeza ocupa 131 MB; en sesiones de 131K el consumo total del sistema se situa en 6,3-6,5 GB de RAM.
- Hardware de referencia: MacBook Air M5 con 16 GB de RAM y sin ventilador, donde se miden 102,1 tok/s sostenidos.
- GPU NVIDIA: existe un fichero de pesos especifico para el runtime de servido NVIDIA, aunque no se publican cifras de rendimiento para esa plataforma.
- GPU consumer: no se documentan requisitos para RTX 4090 u otras GPU consumer; la informacion disponible se centra en Apple Silicon.
- Despliegue: paquete `fermion-research` (`pip install -U fermion-research`), CLI `fermion chat neutrino-2` con la cabeza activada y `--no-spec` para desactivarla; backend Collider en Apple Silicon y runtime de servido NVIDIA.
- Latencia y throughput: 102,1 tok/s en salida estructurada, 98,9 tok/s con Fermion-KV a 32K, 80,5 tok/s en matematicas y 44,4 tok/s sin la cabeza, todo medido en MacBook Air M5 de 16 GB.

## Comparativa con modelos similares

No se dispone de datos publicados sobre cabezas de decodificacion especulativa comparables en la informacion proporcionada. La comparativa se limita al propio modelo base en dos configuraciones:

| Configuracion | Throughput (tok/s) | Memoria en sesion de 131K | Salida |
|---|---:|---|---|
| Neutrino-2 con Neutrino-2-Draft | 102,1 (salida estructurada) | 6,3-6,5 GB | Identica (verificacion sin perdida) |
| Neutrino-2 sin la cabeza | 44,4 | No disponible | Referencia |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base FermionResearch/Neutrino-2 y no puede usarse de forma independiente.
- La cabeza se desactiva por encima de 32.768 tokens de contexto, por lo que no acelera sesiones largas (hasta 131K).
- Los datos de rendimiento proceden de un unico equipo de referencia (MacBook Air M5, 16 GB); no se publican cifras para NVIDIA ni para otras GPU.
- No se documentan sesgos, composicion del dataset de entrenamiento ni evaluaciones de alucinacion.
- No se dispone de informacion sobre idiomas soportados ni sobre cuantizaciones disponibles.
- Restriccion de licencia: uso gratuito solo para investigacion, educacion, uso personal y organizaciones con menos de 1 M USD de ingresos y menos de 1 M USD de financiacion captada; las organizaciones mayores necesitan licencia comercial.
- Los pesos usan un formato propietario (`.weights`) y dependen del ecosistema `fermion`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Licencia comercial y despliegue: https://www.fermionresearch.com/deploy
