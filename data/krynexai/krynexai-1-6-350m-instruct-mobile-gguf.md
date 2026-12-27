# KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile-GGUF

## Resumen
KrynexAI-1.6-350M-Instruct-Mobile-GGUF es la distribucion en formato GGUF del modelo instructivo KrynexAI-1.6-350M-Instruct-Mobile, publicado por KrynexAI. Se trata de un modelo de lenguaje causal de 361.821.120 parametros (etiquetado comercialmente como 350M) orientado a generacion de texto e instrucciones en dispositivos con recursos limitados.

El modelo parte de un entrenamiento previo de 4 billones (4T) de tokens sobre una mezcla de FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios, y se ajusta posteriormente con SFT y DPO (UltraFeedback). Su relevancia practica radica en el tamano reducido: es viable en CPU, moviles y GPUs de gama de entrada mediante llama.cpp u otros runtimes GGUF.

El repositorio contiene unicamente cuantizaciones GGUF del modelo base, con licencia Apache 2.0 y soporte declarado para ingles, frances y chino en los metadatos del Hub (aunque la model card solo detalla ingles como idioma de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal |
| Parametros totales | 361.821.120 (~350M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tipos concretos Q4/Q5/Q8 no especificados en la informacion disponible) |
| Idiomas soportados | en, fr, zh (metadatos del Hub); la model card solo menciona ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); safetensors, ONNX y Transformers.js en el modelo base |

## Arquitectura y entrenamiento
Se trata de un transformer decoder denso de 361,8 millones de parametros, entrenado en precision bfloat16 sobre 64 GPU H100 mediante el framework nanotron. El preentrenamiento empleo 4 billones de tokens de una mezcla diversa que incluye FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios.

La version instruct se obtuvo mediante supervised fine-tuning (SFT) sobre datasets publicos y propios, seguido de Direct Preference Optimization (DPO) con UltraFeedback. La model card indica que el ajuste incorporo datos de Argilla como Synth-APIGen-v0.1 para habilitar reescritura de texto, resumen y function calling. No se detalla en la informacion disponible la longitud de contexto objetivo ni innovaciones tecnicas adicionales (atencion linear, decodificacion especulativa, etc.).

## Capacidades
- Generacion de texto y conversacion multi-turno en formato chat mediante plantilla de chat (apply_chat_template).
- Seguimiento de instrucciones (instruction following).
- Razonamiento de conocimiento general y multi-paso.
- Reescritura de texto y resumen.
- Function calling / tool calling (segun la model card, gracias a Synth-APIGen-v0.1).
- Ejecucion en dispositivo (on-device) por su tamano reducido.
- Multilingue limitado: los metadatos declaran en, fr y zh; la model card solo describe el ingles.
- No se documentan capacidades de vision, audio, modo thinking ni agentes autonominos de multiples pasos en la informacion disponible.

## Casos de uso
- Asistente conversacional en movil o navegador: el modelo puede ejecutarse con Transformers.js o llama.cpp en cliente, gestionando turnos de chat mediante apply_chat_template sin depender de un servidor.
- Prototipado de chatbots en CPU: con ~350M de parametros, es viable en portatiles moderados usando llama.cpp u Ollama para pruebas rapidas de prompts y plantillas de chat.
- Clasificacion y enriquecimiento de texto en pipelines locales: reescritura y resumen de documentos cortos con coste de inferencia muy bajo.
- Function calling en automatizaciones ligeras: integracion en scripts o asistentes sencillos que invoquen APIs con salidas estructuradas, segun el soporte declarado de Synth-APIGen-v0.1.
- Filtrado previo en sistemas RAG: primera pasada de reescritura de consultas o resumen de fragmentos en un entorno con GPU de gama de entrada.
- Investigacion sobre cuantizacion GGUF: comparar calidad de cuantizaciones (Q4, Q5, Q8) frente al modelo base en safetensors en tareas de IFEval o MMLU.
- Educacion y demostraciones: modelo de tamano reducido adecuado para explicar arquitecturas transformer y fine-tuning (SFT + DPO) en entornos docentes.

## Benchmarks y rendimiento

Resultados del modelo base preentrenado (zero-shot salvo indicacion, lighteval):

| Metrica | KrynexAI 1.6 |
|---|---|
| HellaSwag | 54.5 |
| ARC (Average) | 53.0 |
| PIQA | 71.7 |
| MMLU (cloze) | 35.8 |
| CommonsenseQA | 38.0 |
| TriviaQA | 16.9 |
| Winogrande | 52.5 |
| OpenBookQA | 37.4 |
| GSM8K (5-shot) | 3.2 |

Resultados del modelo instructivo:

| Metrica | KrynexAI 1.6 |
|---|---|
| IFEval (Average prompt/inst) | 41.0 |
| MT-Bench | 3.66 |
| HellaSwag | 52.1 |
| ARC (Average) | 43.7 |
| PIQA | 70.8 |
| MMLU (cloze) | 32.8 |
| BBH (3-shot) | 27.3 |
| GSM8K (5-shot) | 7.43 |

No se proporcionan comparaciones con modelos similares en la informacion disponible. Las cifras corresponden al modelo base o instructivo de referencia; no se especifica su variacion concreta según la cuantizacion GGUF.

## Requisitos de hardware
- VRAM estimada: en bfloat16 el modelo base ocupa alrededor de 0,72 GB para 361,8M de parametros; con cuantizaciones GGUF tipicas de 4 a 8 bits el peso se reduce aproximadamente a 0,2-0,4 GB (estimacion, no confirmada en la ficha). El repositorio ocupa 5,7 GB porque agrupa varias cuantizaciones.
- GPU recomendadas: cualquiera con >=1 GB de VRAM para GGUF; H100/A100 se emplearon solo en entrenamiento (64 GPU H100). En inferencia no hacen falta GPU de datacenter.
- Compatibilidad con GPU de consumo: si, cabe en RTX 3050, RTX 4060, GTX 1060 y similares, asi como en CPU moderna (x86 o ARM) y moviles mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con la API de Hugging Face (tag endpoints_compatible), transformers con safetensors desde el modelo base, ONNX Runtime y Transformers.js.
- Latencia y throughput: no disponibles. Dado el tamano de 0,36B de parametros se espera generacion en tiempo real en CPU modernas, pero no hay medidas oficiales en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct (esta ficha) | 361,8M | no disponible | Apache 2.0 | GGUF (repo); safetensors/ONNX en base |
| SmolLM-360M-Instruct (referencia por tamano/etiqueta smollm) | ~360M | no disponible en la informacion dada | no disponible en la info | no disponible en la info |
| Alternativas de 350-500M en el Hub | datos no disponibles en la informacion proporcionada | no disponible | no disponible | no disponible |

Nota: la informacion proporcionada no incluye datos verificados de modelos competidores (parametros, contexto o benchmarks). Los benchmarks del propio modelo figuran en la seccion anterior; para el resto de columnas se indica "no disponible".

## Limitaciones y advertencias
- Riesgo de alucinacion alto: con 350M de parametros y MMLU cloze de 32,8 (instruct) y GSM8K (5-shot) de 7,43, el modelo tiene capacidad de razonamiento matematico y conocimiento factual muy limitada.
- Idiomas: los metadatos listan en, fr y zh, pero la model card solo describe ingles como idioma de entrenamiento; el rendimiento en frances y chino no esta avalado por evaluaciones en la informacion disponible.
- Contexto: no se documenta la longitud maxima de contexto; no debe asumirse una ventana larga.
- Uso comercial: licencia Apache 2.0 permisiva, sin restricciones conocidas de uso comercial, pero el modelo es una cuantizacion de terceros sobre el base de KrynexLabs; conviene verificar condiciones del modelo base si se redistribuye.
- Calidad conversacional baja (MT-Bench 3,66): no adecuado para atencion al cliente en produccion sin validacion humana.
- Cuantizacion GGUF: puede degradar aun mas la precision en tareas sensibles; se recomienda evaluar con cuantizaciones mayores (Q8) si la memoria lo permite.
- Repositorio escasamente adoptado (0 descargas, 0 likes en el momento de la consulta); sin senales de mantenimiento posterior.
- No se detallan sesgos especificos; por el origen de los datos (FineWeb-Edu, DCLM, The Stack) caben sesgos propios de web y codigo recopilados automaticamente.

## Enlaces
- Repositorio GGUF: https://huggingface.co/KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile-GGUF
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Pagina del autor: https://huggingface.co/KrynexAI
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
