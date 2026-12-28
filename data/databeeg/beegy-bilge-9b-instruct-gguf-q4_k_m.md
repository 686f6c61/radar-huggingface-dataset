# Databeeg/Beegy-Bilge-9B-Instruct-GGUF-Q4_K_M

## Resumen

Beegy-Bilge-9B-Instruct-GGUF-Q4_K_M es la version cuantizada a 4 bits (formato Q4_K_M) del modelo instructivo Beegy-Bilge-9B-Instruct, publicado por Databeeg. Se trata de un modelo de generacion de texto orientado a turco e ingles, afinado mediante QLoRA y SFT a partir de una base de 9B llamada Bilge-9B-base, desarrollada por TUBITAK BILGEM. El modelo esta disenado para tareas de chat, seguimiento de instrucciones, salida estructurada en JSON y, de forma destacada, tool calling y function calling en turco.

La relevancia de esta ficha radica en que el ecosistema de modelos abiertos en turco es limitado, y esta cuantizacion GGUF permite ejecutar un modelo de 9B en hardware de consumo mediante llama.cpp, con una perdida de calidad muy contenida frente a la version BF16 segun las mediciones del autor (71,41 % frente a 71,91 % de media macro en cuatro benchmarks en turco). El repositorio ocupa 5,5 GB y declara compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base denominado Bilge-9B-base; no se detalla en la informacion proporcionada) |
| Parametros totales | No disponible (el nombre indica 9B, pero el recuento figura como no verificado en los metadatos) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, formato GGUF) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (modelo base en BF16: Databeeg/Beegy-Bilge-9B-Instruct-BF16) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna (tipo de transformer, atencion, capas, etc.) en la informacion disponible. El modelo deriva de Bilge-9B-base, de TUBITAK BILGEM, y ha sido afinado en dos etapas segun las etiquetas de la model card: QLoRA y SFT (supervised fine-tuning). Tambien se menciona el uso de datos sinteticos y la construccion con la herramienta Bilge (bilge.gov.tr). El resultado es un checkpoint instructivo con enfasis en seguimiento de instrucciones, generacion de JSON estructurado y llamadas a herramientas.

La cuantizacion Q4_K_M se ha generado a partir del checkpoint BF16 y el autor afirma haber medido el GGUF y el BF16 en el mismo servidor, indicando que los resultados pueden variar ligeramente con llama.cpp.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Seguimiento de instrucciones (instruction following) y formato de chat instructivo.
- Generacion de salida estructurada en JSON.
- Tool calling y function calling, orientado a agentes.
- Razonamiento y resolucion de problemas de conocimiento general y matematicas (evaluado en ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR y PIQA-TR).
- Capacidad multilingue limitada a turco e ingles.
- Compatible con llama.cpp y con endpoints compatibles.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno de chat en turco, con seguimiento de instrucciones y salida JSON para integrarse en sistemas de tickets o CRM. La longitud de contexto debe verificarse antes de uso en produccion, ya que no se especifica.
- Asistentes con funciones (function calling): adecuado para agentes que invocan API externas y necesitan emitir llamadas estructuradas; las etiquetas indican soporte de tool calling en turco.
- Generacion de codigo y salida estructurada en JSON: util para pipelines que requieren respuestas validadas por esquema, por su enfoque en structured output.
- Automatizacion de tareas de backend con llama.cpp: al ser un GGUF Q4_K_M de 5,5 GB, se puede desplegar en servidores modestos o en local para tareas de generacion de texto y agentes.
- Procesamiento de texto y clasificacion en turco: el modelo obtiene resultados solidos en PIQA-TR (74,70 %) y HellaSwag-TR (72,27 %), lo que lo hace util para tareas de inferencia sobre texto diario en turco.
- Educacion y apoyo en matematicas basicas en turco: con un 65,96 % en GSM8K-TR, puede asistir en problemas aritmeticos y explicaciones paso a paso en turco.
- Prototipado de agentes en investigacion: su licencia comunitaria y su tamano permiten experimentar en local con un modelo de 9B que habla turco y soporta JSON y function calling.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card (instruct GGUF Q4_K_M, BF16 y base Bilge-9B-base) son los siguientes. Nota: los resultados base provienen de la model card de TUBITAK BILGEM y pueden haberse medido con metodologias distintas.

| Benchmark | Preguntas | GGUF Q4_K_M | BF16 | Bilge-9B-base |
|---|---:|---:|---:|---:|
| ARC-Challenge-TR (ciencias) | 1.172 | 72,70 % | 72,87 % | 54,35 % |
| GSM8K-TR (matematicas, solucion corta) | 1.319 | 65,96 % | 67,10 % | 51,48 % |
| HellaSwag-TR (continuacion de texto) | 1.554 | 72,27 % | 72,27 % | 58,40 % |
| PIQA-TR (conocimiento practico) | 1.838 | 74,70 % | 75,41 % | 72,91 % |
| Media macro | 5.883 | 71,41 % | 71,91 % | 59,29 % |

Metodologia indicada por el autor: cada pregunta se envio como mensaje de usuario independiente, sin few-shot y con temperatura 0; en opcion multiple se evalua la etiqueta de la opcion y en GSM8K-TR el numero de la ultima linea; 19 respuestas que no seguian el formato se contabilizaron como incorrectas. No se han publicado resultados de benchmarks comparativos con otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no proporcionada por el autor. El repositorio ocupa 5,5 GB (GGUF Q4_K_M); una estimacion orientativa de ejecucion en GPU seria de unos 6-8 GB de VRAM incluyendo overhead de contexto, pero debe verificarse con el contexto real (no disponible).
- GPUs recomendadas: no disponible. Por tamano, resulta ejecutable en GPUs de consumo con 8+ GB de VRAM de forma orientativa; para produccion en servidor se podria usar hardware con mayor VRAM, sin datos especificos del autor.
- Cabe en GPU de consumo: probable de forma orientativa en tarjetas con 8 GB o mas de VRAM en Q4_K_M, sujeto a la longitud de contexto, que no se especifica.
- Opciones de despliegue: llama.cpp (mencionado en las etiquetas y en la model card), endpoints compatibles con la API de chat; no se confirman vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado comparativas con otros modelos en la informacion disponible. El unico punto de referencia incluido es el modelo base Bilge-9B-base y la version BF16 del propio checkpoint:

| Modelo | Formato | Media macro (4 benchmarks TR) | Idiomas | Licencia |
|---|---|---:|---|---|
| Beegy-Bilge-9B-Instruct GGUF Q4_K_M | GGUF 4 bits | 71,41 % | tr, en | bilge-community-1.0 |
| Beegy-Bilge-9B-Instruct BF16 | BF16 | 71,91 % | tr, en | bilge-community-1.0 |
| Bilge-9B-base | no disponible | 59,29 % | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion sobre arquitectura, contexto y parametros exactos no esta disponible; el recuento de parametros figura como no verificado en los metadatos, por lo que no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Sesgos: no se documentan sesgos especificos; al estar entrenado principalmente en turco e ingles, el rendimiento en otros idiomas es incierto.
- Riesgo de alucinacion: como todo modelo generativo de 9B, puede producir contenido incorrecto; el autor contabilizo 19 respuestas fuera de formato como incorrectas, lo que indica sensibilidad al formato de instrucciones.
- Benchmark base: los resultados de Bilge-9B-base provienen de otra model card y pueden no ser directamente comparables por diferencias de metodologia.
- Licencia: bilge-community-1.0, con restricciones comunitarias (license_link a LICENSE); es necesario revisar el texto completo antes de uso comercial. No se dispone del detalle de restricciones en la informacion proporcionada.
- Compatibilidad: el autor advierte que los resultados pueden variar ligeramente con llama.cpp; se recomienda validar en el entorno de despliegue final.
- Contexto desconocido: no se proporciona la longitud de contexto soportada, lo que limita el diseno de aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-GGUF-Q4_K_M
- Modelo base BF16: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-BF16
- Model card de Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base#benchmark-results
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/HellaSwag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
