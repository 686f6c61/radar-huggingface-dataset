# balllvin/NOCA-1.0-E2B-GGUF

## Resumen

NOCA 1.0 E2B (GGUF) es la version cuantizada en formato GGUF de un modelo multimodal de tipo image-text-to-text orientado a computer use y browser agents, desarrollado por el usuario balllvin sobre `google/gemma-4-E2B-it` y afinado para el framework `NVIDIA/NOCA`. El modelo combina percepcion visual de interfaces (capturas de pantalla) con generacion de acciones y tool calling, lo que permite operar navegadores y entornos graficos de forma autonoma.

El repositorio contiene pesos GGUF listos para `llama.cpp`, con 4.628.569.635 parametros segun los metadatos del Hub y un tamano de repositorio de 14,4 GB. La publicacion de la version GGUF responde a la necesidad de ejecutar un agente de navegador multimodal en hardware local sin GPU de datacenter: la model card documenta una ejecucion en vivo con Chromium sobre un Apple M5 Pro usando `NOCA-1.0-E2B-UD-Q4_K_XL`, con 112,3 tok/s en un solo flujo y 5 GB de RAM.

Es relevante porque demuestra que un modelo de ~4,6 mil millones de parametros puede sostener tareas multi-paso con llamadas a herramientas verificadas contra paginas en vivo, incluida una ejecucion paralela de 64 agentes en un unico equipo de consumo. La licencia Apache 2.0 y la disponibilidad de pesos BF16 y adaptadores LoRA en el repositorio base facilitan su evaluacion y su integracion en pipelines de automatizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-E2B-it`, familia gemma4; el tag `E2B` sugiere weights totales de ~2B efectivos, sin detalle publicado en la informacion disponible) |
| Parametros totales | 4.628.569.635 (metadatos del Hub para el repositorio GGUF) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado; la model card cita explicitamente `NOCA-1.0-E2B-UD-Q4_K_XL` (Unsloth Dynamic Q4_K_XL) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos completos BF16 y adaptadores LoRA en `balllvin/NOCA-1.0-E2B`) |

## Arquitectura y entrenamiento

La informacion disponible indica que NOCA 1.0 E2B es un fine-tuning multimodal de `google/gemma-4-E2B-it` para el proyecto `NVIDIA/NOCA`. El pipeline declarado en el Hub es `image-text-to-text`, y los tags del repositorio incluyen `multimodal`, `computer-use`, `browser-use`, `gui-agent` y `tool-calling`, lo que confirma una arquitectura vision-lenguaje que recibe capturas de pantalla y texto, y emite acciones estructuradas como llamadas a herramientas. No se publican en la informacion proporcionada detalles sobre el numero de capas, el mecanismo de atencion, el encoder visual ni el numero de tokens de entrenamiento.

El artefacto publicado es exclusivamente la cuantizacion GGUF del modelo base; los pesos BF16 completos y los adaptadores LoRA residen en el repositorio `balllvin/NOCA-1.0-E2B`. No hay en la informacion disponible datos sobre composicion del dataset de entrenamiento, uso de RLHF o DPO, ni innovaciones tecnicas especificas de decodificacion. Los tags del Hub referencian articulos (arxiv:1706.03762, arxiv:2005.14165, arxiv:2302.14314, arxiv:2106.09685, entre otros) como metadatos de la familia de arquitecturas, no como documentacion de un metodo propio.

## Capacidades

- Percepcion visual de interfaz: procesamiento de capturas de pantalla como entrada (`image-text-to-text`) para localizar y operar elementos de IU.
- Computer use y browser use: generacion de acciones para controlar navegador Chromium y entornos graficos dentro del framework `NVIDIA/NOCA`.
- Tool calling / function calling: la model card reporta ejecuciones con 5 llamadas a herramientas en un flujo unico y 218 llamadas en una ejecucion de 64 agentes, con 0 llamadas fallidas.
- Razonamiento multi-paso y agentico: la tarea de ejemplo encadena la verificacion del recuento de estrellas, issues y pull requests de un repositorio de GitHub con la apertura de una pagina de arXiv y la comprobacion del primer autor y de la fecha de envio en la pagina en vivo.
- Paralelismo de agentes: soporta ejecucion concurrente de 64 instancias en un solo equipo con el runner `noca-e2b-infer v1.9.2`.
- Verificacion en pagina en vivo: las completaciones del ejemplo requieren leer contenido renderizado, no solo memoria parametrica.
- Generacion de texto conversacional en ingles: el tag `conversational` y el pipeline declarado implican dialogo multi-turno en ingles.
- Capacidades no disponibles en la informacion: no se documentan capacidades de audio, video, modo thinking ni generacion de imagenes.

## Casos de uso

- Automatizacion de verificacion documental en vivo: el modelo abre una URL, lee el contenido renderizado y responde sobre datos concretos. La model card demuestra exactamente este patron con la verificacion del autor y fecha de envio de un paper de arXiv, sin depender de conocimiento memorizado.
- Monitorizacion de repositorios y estado de proyectos: consulta de estrellas, issues y pull requests en GitHub mediante navegacion real; el ejemplo de la model card reporta 0 errores en 5 llamadas a herramientas para una tarea combinada GitHub + arXiv.
- Agentes de QA sobre documentacion tecnica: los 24 prompts de ejemplo sobre MDN, Python y Rust consisten en abrir una pagina de referencia y extraer interfaces, funciones o comportamientos concretos. Es un caso de uso realista para equipos que auditan documentacion tras un release.
- Rellenado de formularios y flujos web repetitivos: al ser un gui-agent multimodal, puede inspeccionar la pantalla y emitir las acciones necesarias en flujos de varias pantallas, reduciendo el mantenimiento de selectores CSS fragiles.
- Orquestacion masiva de tareas de navegacion: con 64 agentes en paralelo a 872 tok/s sostenidos y 164,77 s de ejecucion completa en un M5 Pro, resulta apto para campanas de comprobacion nocturna de cientos de URLs.
- Evaluacion comparativa de motores de inferencia: por su tamano (~4,6B) y su soporte en `llama.cpp`, sirve como carga de trabajo reproducible para medir throughput y consumo de RAM entre cuantizaciones (Q4_K_XL y superiores).
- Integracion en pipelines de CI/CD de comprobaciones de front-end: el modelo puede abrir una build desplegada, verificar elementos visibles y devolver un resultado estructurado mediante tool calling, con coste de infraestructura reducido al no requerir GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los unicos datos de rendimiento publicados proceden de la demo de la model card, medidos en un Apple M5 Pro con `NOCA-1.0-E2B-UD-Q4_K_XL` y `noca-e2b-infer v1.9.2`:

| Escenario | Concurrencia | RAM | Throughput | Duracion | Llamadas a herramientas | Errores |
|---|---|---|---|---|---|---|
| Flujo unico GitHub + arXiv | C=1 | 5 GB | 112,3 tok/s | 25,92 s | 5 | 0 |
| Ejecucion paralela de 64 agentes | C=64 | 25 GB | 872 tok/s sostenidos / 1368 tok/s pico | 164,77 s (64/64 completados) | 218 | 0 |

## Requisitos de hardware

- VRAM/RAM para inferencia: en cuantizacion Q4_K_XL el consumo medido es de 5 GB de RAM para un flujo (C=1) y 25 GB para 64 flujos concurrentes. Las cuantizaciones de mayor precision requieren mas memoria, pero la informacion disponible solo documenta la Q4_K_XL.
- Cabe en GPU de consumo: los 5 GB de un flujo entran en tarjetas de 8 GB o superiores. No se dispone de mediciones publicadas con GPU dedicadas.
- Ejecucion en Apple Silicon verificada: la demo se realizo en un Apple M5 Pro con 5 GB y 25 GB de uso de memoria en los dos modos.
- Motores de despliegue: la model card documenta exclusivamente `llama.cpp` / GGUF TREE con el runner `noca-e2b-infer v1.9.2`. El repositorio incluye el tag `endpoints_compatible`. No hay informacion sobre soporte en vLLM, TGI u Ollama.
- Latencia y throughput estimados: 112,3 tok/s en modo single-stream y 872 tok/s sostenidos con C=64; el tiempo de finalizacion de la tarea combinada GitHub + arXiv fue de 25,92 s con 5 llamadas a herramientas.
- Restriccion adicional: el repositorio ocupa 14,4 GB en total, por lo que se recomienda descargar solo el archivo de cuantizacion necesario en lugar del snapshot completo.

## Comparativa con modelos similares

Comparativa con alternativas de la misma categoria (modelos multimodales de tamano pequeno orientados a agentes de computer y browser use, o su modelo base):

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| NOCA 1.0 E2B (GGUF) | 4.628.569.635 (metadatos Hub) | No disponible | Vision-lenguaje + computer/browser use | Apache 2.0 | Hugging Face, GGUF para llama.cpp | 112,3 tok/s C=1; 872 tok/s C=64 en M5 Pro |
| balllvin/NOCA-1.0-E2B | No disponible (mismo modelo, BF16 + LoRA) | No disponible | Vision-lenguaje + computer/browser use | Apache 2.0 (heredada del repo GGUF) | Hugging Face | No disponible |
| google/gemma-4-E2B-it | No disponible | No disponible | Instruct general multimodal, base del fine-tuning | No disponible en la informacion | Hugging Face | No disponible |
| Otras alternativas de gui-agent de ~2B-5B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables adicionales con datos verificables en la informacion proporcionada, por lo que no es posible cuantificar diferencias de rendimiento frente a competidores directos.

## Limitaciones y advertencias

- Cobertura linguistica restringida a ingles: el campo `language` declara solo `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Benchmarkning ausente: no hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de agentes de navegador, por lo que el rendimiento en tareas fuera de las demos documentadas es desconocido.
- Riesgo de alucinacion: como modelo generativo, puede emitir acciones o afirmaciones sobre contenido de pagina que no exista. Buena parte del diseno mitiga esto al exigir lectura en vivo, pero no lo elimina.
- Dependencia del runner: lasmetricas publicadas corresponden a `noca-e2b-infer v1.9.2` y a la cuantizacion Q4_K_XL concretas; otro motor o otra cuantizacion pueden alterar la tasa de exito en tool calling.
- Sensibilidad de la cuantizacion: el comportamiento de un agente de interfaz depende de la precision de los pesos; aunque no hay mediciones comparativas publicadas, es esperable degradacion en cuantizaciones mas agresivas.
- Riesgo operativo en computer use: un agente que emite acciones sobre un navegador necesita aislamiento (sandbox, credenciales acotadas) y limites de accion antes de usarse en produccion.
- Ausencia de datos tecnicos de contexto: no se publica la longitud de contexto, lo que impide planificar tareas que requieran historial de navegacion muy largo.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene verificar las condiciones heredadas del modelo base `google/gemma-4-E2B-it` antes de redistribuir el modelo derivado, dado que las condiciones de la licencia del modelo base no aparecen en la informacion disponible.
- Repositorio sin soporte aparente de la comunidad: 666 descargas y 0 likes en el momento de la informacion, con creacion el 23 de diciembre de 2026 y actualizacion el 30 de diciembre de 2026; es un artefacto muy reciente y sin validacion externa publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF
- Repositorio base (BF16 y LoRA): https://huggingface.co/balllvin/NOCA-1.0-E2B
- Modelo base declarado: https://huggingface.co/google/gemma-4-E2B-it
- Framework de agente: https://github.com/NVIDIA/NOCA
- Demo en video: https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF/resolve/main/media/noca_e2b_demo.mp4
- Demo en formato webm: https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF/resolve/main/media/noca_e2b_demo.webm
- Poster de la demo: https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF/resolve/main/media/noca_e2b_poster.png
