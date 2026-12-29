# FermionResearch/Neutrino-2-Draft

## Resumen

Neutrino-2-Draft es una cabeza de decodificacion especulativa (speculative decoding head) desarrollada por FermionResearch para acelerar la inferencia de su modelo base Neutrino-2. Con un peso de 131 MB y un repositorio de 0,4 GB, el artefacto actua como modelo borrador que propone tokens candidatos que Neutrino-2 verifica antes de aceptarlos, manteniendo la salida identica bajo decodificacion greedy y muestreada. Segun la model card, eleva el rendimiento de Neutrino-2 de 50,3 tok/s a 102,1 tok/s sostenidos en un MacBook Air (M5) de 16 GB sin ventilador, con picos de hasta 150 tok/s.

El componente esta disenado especificamente para Apple Silicon (variantes `mac-v4` y `mac`) y para NVIDIA GPUs (`server.weights`, limitado a una conversacion simultanea en la version 0.3.25 del paquete `fermion-research`). Es relevante ahora porque demuestra que es posible superar los 100 tok/s en hardware de portatil sin ventilacion con cuantizacion y decodificacion especulativa, un umbral practico para experiencias interactivas de agentes y generacion estructurada en local.

La aceptacion media reportada es de 3,27 tokens por paso en ejecuciones reales, con verificacion sin perdidas para longitudes de borrador M=1..16. Existe una version de borrador anterior y otra mas reciente; la head se retira automaticamente por encima de 32.768 tokens de contexto para mantener el consumo de RAM entre 6,3 y 6,5 GB en sesiones de 131K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificacion especulativa (adapter) sobre Neutrino-2; arquitectura interna no disponible |
| Parametros totales | No disponible (peso en disco de 131-137 MB segun variante) |
| Parametros activos | No disponible |
| Longitud de contexto | Se desactiva por encima de 32.768 tokens; el modelo base soporta sesiones de 131K |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en formato `.weights` propietario) |
| Idiomas soportados | No disponibles (la model card no lista idiomas) |
| Licencia | Fermion Community License 1.1 (`LICENSE.md`) |
| Formato de pesos | `.weights` propietario (`neutrino-2-draft-mac-v4.weights`, `neutrino-2-draft-mac.weights`, `neutrino-2-draft-server.weights`) |

## Arquitectura y entrenamiento

Neutrino-2-Draft no es un modelo independiente, sino un adapter o cabeza de decodificacion especulativa asociada al modelo base `FermionResearch/Neutrino-2` (relacion `adapter`). El mecanismo es el clasico de speculative decoding: la cabeza propone tokens candidatos que el modelo objetivo verifica antes de conservarlos. La model card afirma verificacion sin perdidas para longitudes de borrador M=1..16, tanto en decodificacion greedy como muestreada, con una aceptacion media de 3,27 tokens por paso en ejecuciones en vivo.

No se han publicado en la informacion disponible detalles sobre el tipo de capa, numero de parametros exactos, volumen de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de alineacion (RLHF/DPO). Tampoco se documentan innovaciones mas alla del propio esquema de verificacion y de la retirada automatica de la cabeza por encima de 32.768 tokens para controlar el uso de memoria.

## Capacidades

- Acelera la generacion de texto de Neutrino-2 mediante decodificacion especulativa, sin alterar la salida del modelo objetivo.
- Verificacion sin perdidas de tokens borrador bajo decodificacion greedy y muestreada, con longitudes de borrador M=1..16.
- Aceptacion media de 3,27 tokens por paso, segun datos en vivo.
- Rendimiento medido en tareas de salida estructurada (102,1 tok/s) y matematicas (80,5 tok/s) sobre MacBook Air M5.
- Compatibilidad con la extension Fermion-KV: en sesiones de 32K la tasa es de 98,9 tok/s.
- Gestion de memoria adaptativa: la cabeza se desactiva por encima de 32.768 tokens, manteniendo sesiones de 131K en 6,3-6,5 GB de RAM.
- Soporte para Apple Silicon (via `fermion-research` 0.3.22 o posterior) y para NVIDIA GPUs (via `fermion-research` 0.3.25 o posterior, una conversacion simultanea).
- No se documentan capacidades propias de tool calling, agentes o razonamiento multilingue en la informacion disponible; estas dependerian del modelo base Neutrino-2.

## Casos de uso

- Generacion local en portatiles Apple Silicon: la cabeza permite alcanzar 102,1 tok/s en un MacBook Air M5 de 16 GB, lo que hace viable generar respuestas largas interactivas en maquina sin ventilador sin salida a servidor.
- Salida estructurada en aplicaciones de formularios o extraccion JSON: con 102,1 tok/s sostenidos en structured output, encaja en pipelines donde el usuario espera respuesta inmediata y la salida debe cumplir un esquema.
- Asistentes de codigo en local con latencia constante: al doblar la tasa de generacion respecto a los 50,3 tok/s sin la cabeza, las tareas de autocompletado y generacion de codigo perciben la mitad de latencia por token.
- Razonamiento matematico asistido: los 80,5 tok/s en tareas de matematicas permiten cadenas de razonamiento mas largas en sesiones interactivas sobre hardware de consumo.
- Aplicaciones sobre sesiones largas con Fermion-KV: con 98,9 tok/s a 32K de contexto, es adecuado para resumenes o analisis de documentos extensos en una sola ventana.
- Analisis de documentos hasta 131K tokens: en sesiones de ese tamano la cabeza se retira y el consumo se mantiene en 6,3-6,5 GB de RAM, lo que preserva la viabilidad de procesar documentos extensos en memoria limitada.
- Despliegue server-side en NVIDIA para un unico usuario activo: la variante `server.weights` cubre escenarios de demo o desarrollo (`fermion-research` 0.3.25) donde se requiere una unica conversacion simultanea en GPU NVIDIA.
- Comparativa A/B en investigacion de sistemas de inferencia: al permitir activar y desactivar la cabeza (`--no-spec`), facilita experimentos que miden el impacto de la decodificacion especulativa sin cambiar la salida.

## Benchmarks y rendimiento

Datos proporcionados en la model card, medidos en un MacBook Air M5 (16 GB) segun el autor:

| Tarea | Con la cabeza (tok/s) | Sin la cabeza (tok/s) |
|---|---:|---:|
| Salida estructurada | 102,1 | 50,3 |
| Salida estructurada con Fermion-KV a 32K | 98,9 | no disponible |
| Matematicas | 80,5 | no disponible |
| Picos | hasta 150 | no disponible |

| Metrica | Valor |
|---|---|
| Aceptacion media | 3,27 tokens/paso |
| Verificacion sin perdidas | M = 1..16 |
| Memoria en sesiones 131K | 6,3-6,5 GB |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparaciones frente a modelos similares).

## Requisitos de hardware

- VRAM/RAM de inferencia: la cabeza pesa 131-137 MB en disco. En MacBook Air M5 de 16 GB, el consumo reportado en sesiones de 131K es de 6,3-6,5 GB de RAM.
- Apple Silicon: variantes `neutrino-2-draft-mac-v4.weights` (fermion-research 0.3.23+) y `neutrino-2-draft-mac.weights` (fermion-research 0.3.22 o anterior).
- NVIDIA GPUs: variante `neutrino-2-draft-server.weights` con `fermion-research` 0.3.25 o posterior; la model card indica "one conversation at a time", sin especificar modelos de GPU concretos.
- Cabida en GPU de consumo: si, en MacBook Air M5 segun los datos del autor; no se detalla comportamiento en RTX 4090, 3090 u otras GPUs de consumo.
- Despliegue: el paquete `fermion-research` gestiona la descarga y verificacion de la cabeza en el primer arranque (`fermion chat neutrino-2`, con `--no-spec` para desactivarla). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 102,1 tok/s sostenidos en salida estructurada, hasta 150 tok/s en picos y 80,5 tok/s en matematicas sobre MacBook Air M5. La cabeza se desactiva por encima de 32.768 tokens.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. La cabeza de decodificacion especulativa especifica de FermionResearch no publica comparativas frente a otras cabezas de borrador (por ejemplo, cabezas asociadas a otros modelos) ni frente a modelos completos.

| Alternativa | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino-2-Draft | No disponible | Desactivada >32K (base 131K) | 102,1 tok/s en M5 | Fermion Community License 1.1 | Hugging Face |
| Otras cabezas spec-decoding | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cabeza solo funciona con el modelo base `FermionResearch/Neutrino-2`; no es un modelo autonómo.
- Sobreen 32.768 tokens se desactiva automaticamente, por lo que no aporta aceleracion en sesiones largas.
- La variante NVIDIA `server.weights` soporta una unica conversacion simultanea segun la model card.
- Licencia Fermion Community License 1.1: gratuita para investigacion, educacion y uso personal, y para organizaciones con menos de 1 millon de USD en ingresos y menos de 1 millon de USD de financiacion captada. Por encima de esos umbrales exige licencia comercial a traves de fermionresearch.com/deploy.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue; son atribuibles al modelo base y no estan descritos en esta ficha.
- Los pesos usan un formato `.weights` propietario, no safetensors ni GGUF, lo que limita el uso con ecosistemas de inferencia estandar.
- Los benchmarks publicados provienen de un unico hardware (MacBook Air M5, 16 GB) y del propio autor; no hay evaluaciones independientes.
- Nota tecnica: los archivos `.weights` van acompanados de sumas SHA-256 distintas por variante; conviene verificar la integridad al desplegar.
- No se encontraron resultados de calidad de modelo (MMLU, HumanEval, etc.) mas alla de las tasas de tokens por segundo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Licencia: `LICENSE.md` en el repositorio del modelo
- Licencia comercial: https://www.fermionresearch.com/deploy
- Paquete de inferencia: `pip install -U fermion-research`
