# EnergyAI-MBZUAI/WellLogLLM-3.7B-GGUF

## Resumen

WellLogLLM-3.7B-GGUF es la version cuantizada en formato GGUF de WellLogLLM-3.7B, un modelo de lenguaje especializado en interpretacion de registros de pozo (well logs) para petrofisica, desarrollado por EnergyAI-MBZUAI (Instituto de Modelos Fundacionales de la Universidad Mohamed bin Zayed de Inteligencia Artificial). El modelo parte de K2-Horizon-3.7B y ha sido post-entrenado para tareas de interpretacion de subsuelo, disenado para operar dentro de un arnes agentico llamado PetroHarness.

La relevancia de esta publicacion radica en que ofrece una via de despliegue local sin GPU: los archivos GGUF permiten ejecutar el modelo en Ollama y llama.cpp en cualquier ordenador, con cuantizaciones desde Q4_K_M (3,16 GB) hasta BF16 (10,13 GB). El trabajo asociado, *Expert-Reviewed Benchmark and Domain-Specialized LLM for Subsurface Well-Log Interpretation*, ha sido aceptado en ICLR 2027 y se acompana del benchmark WellLogBench.

El modelo cuenta con 5.058.255.360 parametros en los metadatos del Hub y soporta una ventana de contexto de 65.536 tokens, con un modo de razonamiento configurable mediante el parametro `reasoning_effort` (high, medium, low).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (post-entrenado sobre K2-Horizon-3.7B); detalles internos no disponibles |
| Parametros totales | 5.058.255.360 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (tokenizer y chat template bajo Apache 2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer post-entrenado a partir de K2-Horizon-3.7B del Institute of Foundation Models (MBZUAI), liberado bajo Apache 2.0. El post-entrenamiento se ha orientado especificamente a la interpretacion de registros de pozo en petrofisica, dentro del ecosistema PetroHarness, que lee un pozo con la herramienta Petrophys y solicita al modelo interpretar los hallazgos.

La model card indica que el modelo "piensa antes de responder" mediante etiquetas think, con un parametro `reasoning_effort` en la plantilla de chat que admite los valores high (por defecto), medium y low. Se recomienda muestreo con temperatura 1.0 y top-p 0.95. Los datos de entrenamiento no se detallan en la informacion disponible, salvo la mencion a GeoLink (Norwegian Licence for Open Government Data) en los creditos del modelo base. No se especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Las cuantizaciones GGUF se generaron desde el modelo BF16 original con `convert_hf_to_gguf.py` (llama.cpp commit `15fcfc7`) y `llama-quantize`, sin matriz de importancia. La model card publica metricas de fidelidad frente al BF16: Q8_0 presenta una divergencia KL media de 0,0045 y un 97,1 % de coincidencia en el token top; Q4_K_M baja a 0,1008 y 85,3 %.

## Capacidades

- Generacion de texto especializada en interpretacion de registros de pozo y petrofisica.
- Razonamiento en modo think configurable (`reasoning_effort`: high, medium, low).
- Integracion con el arnes agentico PetroHarness para flujos de lectura e interpretacion de pozos.
- Conversacion multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local en CPU o GPU mediante Ollama y llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Interpretacion automatizada de registros de pozo: el modelo se integra en PetroHarness, que lee el pozo con Petrophys y le pide interpretar los datos; la ventana de 65.536 tokens permite introducir documentacion extensa y registros completos en una sola pasada.
- Asistencia a petrofisicos en entornos sin GPU: las cuantizaciones Q4_K_M (3,16 GB) y Q5_K_M (3,64 GB) permiten ejecutar el modelo en portatiles o estaciones de trabajo modestas con Ollama, sin necesidad de hardware especializado.
- Analisis de documentacion tecnica extensa: con 65.536 tokens de contexto y el modo think, el modelo puede razonar sobre manuales, informes de pozo y guias de interpretacion en una unica consulta.
- Despliegue en campo o entornos aislados: al ser GGUF y ejecutarse con llama.cpp u Ollama, es viable en instalaciones sin conexion a internet donde no se pueden usar APIs en la nube.
- Prototipado rapido de flujos agenticos: mediante `llama-server -hf ... -c 65536 --jinja` se expone un endpoint compatible con OpenAI para integrar el modelo en pipelines de agentes.
- Evaluacion comparativa con WellLogBench: el modelo y su benchmark asociado permiten reproducir evaluaciones de interpretacion de subsuelo en un entorno controlado.
- Educacion y formacion en petrofisica: el modo de razonamiento visible (etiquetas think) permite inspeccionar el proceso de interpretacion del modelo como material didactico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad de las cuantizaciones GGUF frente al BF16 original, medidas con `llama-perplexity --kl-divergence` sobre 57.344 tokens de documentacion de PetroHarness en fragmentos de 2.048 tokens:

| Archivo | Cuantizacion | Tamano | Divergencia KL media vs BF16 | Mismo token top que BF16 |
|---|---|---|---|---|
| `WellLogLLM-3.7B-Q8_0.gguf` | Q8_0 (por defecto) | 5,39 GB | 0,0045 | 97,1 % |
| `WellLogLLM-3.7B-Q6_K.gguf` | Q6_K | 4,16 GB | 0,0150 | 94,3 % |
| `WellLogLLM-3.7B-Q5_K_M.gguf` | Q5_K_M | 3,64 GB | 0,0359 | 91,5 % |
| `WellLogLLM-3.7B-Q4_K_M.gguf` | Q4_K_M | 3,16 GB | 0,1008 | 85,3 % |
| `WellLogLLM-3.7B-BF16.gguf` | BF16 (sin cuantizar) | 10,13 GB | 0 | 100 % |

## Requisitos de hardware

- VRAM para inferencia: entre 3,16 GB (Q4_K_M) y 10,13 GB (BF16) solo para los pesos; el repo completo ocupa 26,5 GB.
- Cache de contexto: 147.456 bytes por token, es decir, aproximadamente 9,7 GB adicionales a 65.536 tokens, sumados al tamano del modelo.
- Con Q8_0 y contexto completo de 65.536 tokens, el consumo total ronda los 15 GB, por lo que se recomienda una GPU con al menos 16 GB de VRAM o una configuracion con memoria unificada.
- GPU recomendadas: no disponibles en la informacion proporcionada; no se publican latencias ni throughput.
- Cabe en GPU de consumo: si, las cuantizaciones Q4_K_M, Q5_K_M y Q6_K caben en GPUs de 8-12 GB con contextos reducidos; con el contexto completo de 65.536 tokens se necesita mas memoria.
- En Mac con Apple silicon, Ollama y llama.cpp ejecutan el modelo en GPU mediante Metal.
- Opciones de despliegue: Ollama (0.40.4 o superior), llama.cpp (`llama-server`), PetroHarness (`pip install petroharness; petroharness --launch-ui`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| WellLogLLM-3.7B-GGUF | 5.058.255.360 | 65.536 tokens | CC BY 4.0 | GGUF |
| WellLogLLM-3.7B (base) | no disponible | no disponible | CC BY 4.0 | no disponible |
| K2-Horizon-3.7B | no disponible | no disponible | Apache 2.0 | no disponible |

No se han identificado en la informacion disponible otros modelos especializados en interpretacion de registros de pozo con los que comparar rendimiento.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta post-entrenado para petrofisica e interpretacion de registros de pozo; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en interpretaciones tecnicas: al ser un modelo de lenguaje, puede generar conclusiones petrofisicas plausibles pero incorrectas; se recomienda validacion por un especialista.
- Idiomas soportados no documentados: no hay informacion sobre el rendimiento multilingue.
- La licencia CC BY 4.0 permite uso comercial con atribucion; el tokenizer y la plantilla de chat heredan Apache 2.0 de K2-Horizon-3.7B.
- El contexto completo de 65.536 tokens exige aproximadamente 9,7 GB adicionales de cache, lo que puede impedir su uso en equipos con poca memoria.
- La cuantizacion Q4_K_M presenta una divergencia KL de 0,1008 y solo un 85,3 % de coincidencia en el token top frente a BF16; para tareas sensibles se recomienda Q8_0 o superior.
- Las cuantizaciones se generaron sin matriz de importancia, por lo que no se aplico calibracion especifica del dominio.
- El modelo esta disenado para funcionar dentro de PetroHarness; su uso aislado puede degradar la calidad de las interpretaciones.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/EnergyAI-MBZUAI/WellLogLLM-3.7B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/EnergyAI-MBZUAI/WellLogLLM-3.7B
- Dataset WellLogBench: https://huggingface.co/datasets/EnergyAI-MBZUAI/WellLogBench
- Modelo K2-Horizon-3.7B: https://huggingface.co/IFM/K2-Horizon-3.7B
- Paper en arXiv: https://arxiv.org/abs/2612.29327
- Paper en Hugging Face: https://huggingface.co/papers/2612.29327
- Web de WellLogBench: https://welllogbench.com
- Repositorio GitHub de WellLogBench: https://github.com/sambalshikhar/WelllLogBench
- Web de Petrophys: https://welllogbench.com/petrophys/
- Repositorio GitHub de Petrophys: https://github.com/sambalshikhar/petrophys
- Documentacion de PetroHarness: https://welllogbench.com/petroharness/docs/install.html
- Descarga de Ollama: https://ollama.com/download
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
