# AugmentationAI/augmem

## Resumen

augmem es un motor de memoria a largo plazo escrito en Rust, pensado para agentes de IA que necesitan recordar información entre sesiones sin depender de servicios en la nube. Lo desarrolla Augmentation AI (2821478 ALBERTA INC.) y se distribuye como un paquete Python (`augmem` en PyPI) más un binario nativo que expone un servidor MCP por stdio. Combina recuperación léxica BM25 con recuperación vectorial local y un almacén cifrado auxiliar llamado `augvault`. La versión publicada es la 0.3.0.

El artefacto alojado en Hugging Face no es un modelo generativo, sino un adaptador de recuperación de 192,2 KiB (`augmem-basic-v1.safetensors`) que se aplica sobre el encoder `nomic-ai/nomic-embed-text-v1.5`. El adaptador es una cabeza lineal de dos matrices (`head.a` de 32×768 y `head.b` de 768×32) con un factor de escala de 0,5, entrenada en CPU sin coste y con datos sintéticos. Su función es mejorar la precisión de recuperación de memorias conversacionales, temporales y de preferencias en el pipeline de augmem.

La relevancia actual del proyecto está en su enfoque *local-first*: memoria persistente para agentes que corre en la máquina del usuario, con licencia AGPL-3.0-or-later y un formato de adaptador abierto y reproducible. Conviene subrayar la separación explícita entre el código abierto y el adaptador propietario que Augmentation AI usa en su plataforma alojada para obtener las cifras de LongMemEval-S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador lineal de dos capas (head.a [32,768], head.b [768,32], scale 0.5) sobre `nomic-embed-text-v1.5`; motor de recuperación híbrido BM25 + vectorial en Rust |
| Parametros totales | 49.152 parámetros en el adaptador (32×768 + 768×32); el encoder base no se incluye en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del encoder base `nomic-embed-text-v1.5` y de la configuración de recuperación) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en float32 safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | Safetensors (`adapters/augmem-basic-v1.safetensors`); cliente Python en sdist y wheel (`py3-none-any`, Python >=3.9) |

## Arquitectura y entrenamiento

El adaptador es una transformación lineal de rango bajo que se aplica sobre los embeddings de `nomic-embed-text-v1.5`. Concretamente, proyecta el vector de 768 dimensiones a 32 y de vuelta a 768, escalando el resultado por 0,5 y sumándolo (presumiblemente) al embedding original. Esta estructura es típica de los adaptadores de bajo rango para ajuste de recuperación: introduce pocos parámetros y preserva el espacio semántico del encoder base.

El entrenamiento se realizó íntegramente en CPU local, sin dependencias de PyTorch ni de otros runtimes de ML, usando exclusivamente el modelo público `nomic-embed-text-v1.5` y tripletas contrastivas 100 % sintéticas de tipo conversacional, temporal y de preferencias (semilla 20261208). La evaluación se verificó de extremo a extremo contra el runtime nativo en Rust `augmem_nomic::Runtime`, con una deriva máxima float32 entre Python y Rust de 9,74e-8. El script `eval/reproduce_basic_adapter_eval.py` permite reproducir la evaluación sin conexión. El motor augmem en sí combina BM25 con búsqueda vectorial y expone herramientas deterministas vía MCP.

## Capacidades

- Recuperación de memoria a largo plazo para agentes: indexa y consulta documentos y turnos de conversación con una combinación de BM25 y similitud vectorial.
- Mejora de la precisión de recuperación sobre `nomic-embed-text-v1.5` mediante el adaptador incluido (+6,67 pp en Recall@1 en la evaluación sintética del autor).
- Servidor MCP por stdio, lo que permite integrarlo con clientes compatibles con Model Context Protocol.
- Almacén cifrado auxiliar `augvault` para persistir la memoria de forma segura en local.
- Herramientas deterministas (*scripted tools*) para operaciones de memoria reproducibles.
- Cliente Python instalable desde PyPI (`pip install augmem`) y binario nativo para Linux, WSL y macOS, seguro sin privilegios de root.
- Capacidades multilingües: limitadas al inglés según la model card.
- No es un modelo generativo: no produce texto, no razona, no hace tool calling por sí mismo ni soporta visión o audio. Su función es exclusivamente de extracción de características y recuperación.

## Casos de uso

- Memoria persistente para asistentes de código: un agente integrado en el IDE puede recordar decisiones de arquitectura, convenciones del repositorio y preferencias del desarrollador entre sesiones, consultando el almacén local de augmem antes de responder.
- Atención al cliente con continuidad entre sesiones: el motor recupera el historial relevante de cada usuario (BM25 para términos exactos como números de pedido y vectorial para paráfrasis) y lo inyecta en el contexto del LLM.
- Agentes de investigación multi-paso: las herramientas deterministas y el servidor MCP permiten que un agente guarde hallazgos intermedios y los recupere en pasos posteriores sin salir de la máquina.
- Cumplimiento y privacidad en entornos regulados: al ser local-first y con `augvault` cifrado, los datos de memoria no salen del equipo, lo que encaja en despliegues con requisitos de soberanía del dato.
- Prototipado rápido de sistemas RAG personales: el adaptador incluido sirve como referencia reproducible (script de evaluación offline) para equipos que quieran validar su pipeline de recuperación antes de entrenar su propio adaptador.
- Evaluación y *benchmarking* de recuperación: el formato de adaptador safetensors y el script de reproducción permiten comparar configuraciones sobre el mismo conjunto sintético de 60 consultas y 180 documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre la evaluación sintética *Clean-Room Synthetic Disjoint 60-Query / 180-Doc* (semilla 20261208) con `nomic-embed-text-v1.5`:

| Configuración | Recall@1 | Recall@3 | MRR |
|---|---:|---:|---:|
| Baseline (`nomic-embed-text-v1.5`, sin adaptador) | 88,33 % (53/60) | 100,00 % | 0,9417 |
| Adaptado (`augmem-basic-v1.safetensors`, 192,2 KiB) | 95,00 % (57/60, +6,67 pp) | 100,00 % | 0,9722 (+0,0306) |

Cifras adicionales de la plataforma alojada (no reproducibles con el adaptador abierto) en LongMemEval-S, 500 preguntas, juez `gpt-4o-2024-08-06`, top-50 candidatos:

| Conjunto | Resultado |
|---|---:|
| Conjunto completo (500 preguntas) | 94,60 % (473/500; IC 95 % Wilson 92,26 %–96,26 %) |
| Split held-out (267 preguntas no usadas en desarrollo) | 91,01 % (243/267) |
| Split de desarrollo (233 preguntas) | 98,7 % |

Estas cifras de LongMemEval-S corresponden al adaptador propietario de Augmentation AI, no al adaptador abierto incluido en este repositorio.

## Requisitos de hardware

- VRAM para inferencia: el adaptador ocupa 192,2 KiB; el encoder base `nomic-embed-text-v1.5` requiere aproximadamente 0,5–1 GB en fp32 y menos de 0,5 GB en cuantizaciones de 8 bits, aunque estas últimas no están documentadas para este adaptador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el encoder base; también funciona en CPU, que es el modo en que se entrenó y evaluó el adaptador.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: binario nativo Rust de augmem (instalador HTTPS para Linux, WSL y macOS), cliente Python `augmem` >=3.9, servidor MCP por stdio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles. El autor solo reporta que la evaluación se ejecuta en CPU a coste cero y que la deriva numérica Python-Rust es de 9,74e-8.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| augmem-basic-v1 (este) | Adaptador de recuperación sobre nomic-embed-text-v1.5 | 49.152 | No disponible | AGPL-3.0-or-later | Hugging Face, PyPI |
| nomic-ai/nomic-embed-text-v1.5 | Encoder de texto | 137 M | 8.192 tokens | Apache-2.0 | Hugging Face |
| Adaptadores LoRA/lineales genéricos para retrieval | Adaptador | Variable | Depende del base | Variable | Hugging Face |
| Sistemas de memoria para agentes propietarios (p. ej. servicios gestionados de memoria) | Plataforma | No disponible | No disponible | Propietaria | SaaS |

La comparación directa con otros adaptadores de recuperación es limitada porque el autor no publica comparaciones frente a alternativas de la misma categoría. Frente al encoder base, la mejora reportada es de +6,67 pp en Recall@1 en el conjunto sintético del autor.

## Limitaciones y advertencias

- El adaptador está entrenado solo con datos sintéticos y en inglés; su generalización a dominios reales (código, documentación técnica, conversaciones multilingües) no está validada.
- Los benchmarks del adaptador abierto son de escala pequeña (60 consultas, 180 documentos) y declarados por el autor, no verificados de forma independiente.
- Las cifras de LongMemEval-S (94,60 % / 91,01 %) corresponden al adaptador propietario de la plataforma alojada y no son reproducibles con este repositorio; no deben atribuirse al adaptador abierto.
- Riesgo de alucinación y sesgos: al no ser un modelo generativo, no alucina texto, pero hereda los sesgos y limitaciones del encoder `nomic-embed-text-v1.5` y del corpus sintético de entrenamiento.
- Restricciones de licencia: AGPL-3.0-or-later impone obligaciones de copyleft sobre el software que lo integre en red; para uso comercial propietario es necesario contactar con el autor (`augmentationaiadmin@gmail.com`).
- El repositorio de Hugging Face tiene un tamaño de 0,0 GB y no incluye el encoder base ni el motor Rust; es necesario descargarlos por separado desde los canales del autor.
- Dependencia de un instalador propietario vía HTTPS para el binario nativo; conviene auditar el script `install.sh` antes de ejecutarlo en producción.
- Soporte de idiomas limitado al inglés según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/AugmentationAI/augmem
- Descargas y archivos fuente: https://augmentationai.com/download/
- Benchmarks y recibos: https://augmentationai.com/benchmarks/
- Instalador: https://augmentationai.com/download/install.sh
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Benchmark LongMemEval: https://github.com/xiaowu0162/LongMemEval
- Contacto (licencias comerciales y seguridad): augmentationaiadmin@gmail.com
