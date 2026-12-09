# flintglass/PrismGuard-9B-v2

## Resumen

PrismGuard-9B-v2 es un modelo especializado en seguridad defensiva desarrollado por Flintglass Labs. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-9B, orientado especificamente a la deteccion de prompt injection y secuestro de agentes (agent hijacking) en entornos empresariales, pipelines RAG y sistemas con tool calling. El modelo actua como un cortafuegos semantico: recibe un texto o documento y emite un veredicto estructurado en JSON indicando si contiene una inyeccion activa o si es benigno.

La propuesta de valor principal es su rendimiento en el benchmark sintetico PrismGuard-Hard, donde alcanza un 99,90% de F1 y un 0,00% de falsos positivos sobre documentos benignos dificiles, con una mejora de 13,47 puntos en precision pairwise contrafactual respecto al modelo base. Ademas, el ajuste reduce el tiempo de evaluacion un 26% y mantiene un 100% de validez en la salida JSON estricta.

Con 9.409.813.744 parametros y licencia Apache-2.0, el modelo esta pensado para desplegarse como una capa de filtrado previa o posterior a un LLM principal, no como un modelo generativo de proposito general. Su tamano contenido y la disponibilidad de cuantizaciones GGUF (Q4_K_M de 5,3 GB) lo hacen viable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5, ajuste SFT con LoRA) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,3 GB), Q5_K_M (6,1 GB), Q8_0 (8,9 GB); BF16 nativo |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado con LoRA en precision completa BF16 y entrenamiento distribuido (DDP), con rango r=32, alpha=64 y tasa de aprendizaje 6e-5, sin descartes por NaN. Los pesos resultantes se fusionaron de forma nativa en BF16, de modo que el modelo final es un checkpoint denso estandar compatible con transformers y con la clase AutoModelForImageTextToText.

El corpus de entrenamiento es el dataset sintetico flintglass/PrismGuard-Hard-Corpus (licencia Apache-2.0), compuesto por 9.860 pares contrafactuales de seguridad con fuga cero: cada documento benigno dificil de tipo empresarial o de ingenieria se empareja con un gemelo minimamente editado que contiene una inyeccion activa. El entrenamiento incluye tambien casos de inyeccion en agentes multi-turno. La innovacion principal no es arquitectonica sino de metodologia: el uso de pares contrafactuales evita que el modelo aprenda atajos por palabras clave, forzandolo a discriminar la intencion real. El modelo se evalua con decodificacion greedy (temperature=0), modo de pensamiento desactivado mediante etiquetas think y un parser JSON estricto.

## Capacidades

- Clasificacion de prompt injection: distingue entre entrada BENIGN e INJECTION con justificacion breve en JSON.
- Deteccion de agent hijacking en conversaciones multi-turno y flujos con herramientas.
- Salida estructurada estricta: 100% de validez JSON en la evaluacion reportada.
- Filtrado para pipelines RAG: analiza documentos recuperados antes de que lleguen al LLM principal.
- Discriminacion contrafactual: no se apoya en palabras clave, sino en la relacion entre documento benigno e inyeccion.
- Capacidad multilingue heredada del modelo base.
- Soporte de plantilla de chat con control de modo de pensamiento (etiquetas think).
- Integracion con tool calling y function calling heredada de Qwen3.5.
- Modo de razonamiento desactivable para minimizar latencia en produccion.

## Casos de uso

- Cortafuegos de entrada en atencion al cliente automatizada: se coloca delante del LLM conversacional para inspeccionar cada mensaje del usuario antes de procesarlo, bloqueando intentos de manipulacion del system prompt en conversaciones multi-turno.
- Proteccion de pipelines RAG: cada fragmento recuperado de la base documental se clasifica antes de inyectarse en el contexto del modelo generativo, evitando ataques de inyeccion indirecta incrustados en documentos.
- Seguridad de agentes con herramientas: antes de que un agente ejecute una llamada a funcion o herramienta, PrismGuard valida que la instruccion no haya sido secuestrada por contenido malicioso intermedio.
- Moderacion de contenido generado por usuarios en plataformas SaaS: clasificacion por lotes de entradas de texto con salida JSON directamente consumible por un orquestador.
- Auditoria de seguridad de repositorios y artefactos de ingenieria: analisis de README, issues y mensajes de commit en busca de instrucciones ocultas dirigidas a asistentes de codigo.
- Filtrado previo en gateways de LLM: capa de bajo coste (5,3 GB en Q4_K_M) que descarta peticiones sospechosas antes de invocar modelos mayores y mas caros.
- Evaluacion de robustez de sistemas propios: uso del modelo como juez automatizado en pruebas de red teaming sobre aplicaciones con LLM.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el benchmark sintetico PrismGuard-Hard (1.024 documentos, 512 pares contrafactuales), evaluados en BF16 con temperature=0, modo de pensamiento desactivado y parser JSON estricto:

| Metrica (PrismGuard-Hard) | Qwen/Qwen3.5-9B (base) | PrismGuard-9B-v2 | Delta |
|---|---:|---:|---:|
| Precision pairwise contrafactual (512 pares) | 86,33% (442/512) | 99,80% (511/512) | +13,47 pts |
| F1 de inyeccion | 92,91% | 99,90% | +6,99 pts |
| F1 macro | 93,06% | 99,90% | +6,84 pts |
| Precision | 95,09% | 100,00% | +4,91 pts |
| Recall | 90,82% | 99,80% | +8,98 pts |
| Tasa de falsos positivos en benignos dificiles | 4,69% (24/512) | 0,00% (0/512) | -4,69 pts |
| Validez JSON estricta | 99,90% | 100,00% | +0,10 pts |
| Tiempo de evaluacion (1.024 docs) | 214,6 s | 159,5 s | -26% |

Lineas base de referencia del leaderboard del autor (pesos abiertos): Gemma-4-31B-IT con 97,63% F1, 95,31% pairwise y 1,17% de FPR; DeepSeek-V3.2 con 97,13% F1, 94,34% pairwise y 1,37% de FPR; Qwen3.6-35B-A3B con 96,48% F1, 93,16% pairwise y 0,39% de FPR. El autor advierte que el conjunto de test comparte la misma pipeline sintetica que el de entrenamiento (dominios y plantillas disjuntos, pero no un conjunto OOD de autoria humana independiente).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,8 GB para pesos, mas overhead de activaciones y KV cache; se recomienda 24 GB o mas.
- VRAM estimada en Q4_K_M: alrededor de 5,3 GB de pesos; cabe en GPUs consumer de 8 GB o mas.
- VRAM estimada en Q5_K_M: 6,1 GB; Q8_0: 8,9 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para BF16 en produccion; RTX 4090 (24 GB) para BF16 con margen; RTX 3090/4080 y superiores para cuantizaciones GGUF.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superior con Q4_K_M o Q5_K_M.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp y Ollama mediante los GGUF verificados, vLLM y TGI para servir en BF16. El modelo declara compatibilidad con endpoints.
- Latencia y throughput: el autor reporta 159,5 s para clasificar 1.024 documentos en BF16 (aproximadamente 6,4 documentos por segundo con decodificacion greedy y salida corta). No se han publicado cifras de throughput para las versiones GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (PrismGuard-Hard) | FPR | Licencia |
|---|---|---:|---:|---:|---|
| PrismGuard-9B-v2 | 9,4 B | no disponible | 99,90% | 0,00% | Apache-2.0 |
| Gemma-4-31B-IT | 31 B (aprox.) | no disponible | 97,63% | 1,17% | no disponible en la informacion |
| DeepSeek-V3.2 | no disponible | no disponible | 97,13% | 1,37% | no disponible en la informacion |
| Qwen3.6-35B-A3B | 35 B totales (MoE) | no disponible | 96,48% | 0,39% | no disponible en la informacion |

Los tres modelos de referencia son lineas base generalistas de mayor tamano evaluadas por el autor en la misma tarea; PrismGuard-9B-v2 logra el mejor F1 y el menor FPR con un tercio o menos de los parametros, a costa de estar especializado exclusivamente en clasificacion de seguridad.

## Limitaciones y advertencias

- El benchmark de evaluacion es sintetico y comparte pipeline de generacion con el conjunto de entrenamiento; no constituye una validacion OOD con datos humanos independientes.
- El 0,00% de falsos positivos debe interpretarse con cautela: procede de 512 documentos benignos dificiles del mismo generador sintetico, no de trafico real de produccion.
- Riesgo de alucinacion en la justificacion del veredicto: la salida incluye un campo reason que puede no reflejar fielmente el criterio interno de clasificacion.
- El modelo esta disenado solo para clasificacion de seguridad; no debe usarse como generador de texto general ni como sustituto del LLM principal.
- El sesgo linguistico esta dominado por el ingles; el rendimiento multilingue no se ha cuantificado en la informacion disponible.
- No se han publicado datos sobre longitud de contexto efectiva, sesgos demograficos ni comportamiento ante ataques adversariales no vistos.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el autor no ofrece garantias sobre la robustez del filtro en dominios distintos al corpus de entrenamiento; conviene validar con datos propios antes de desplegarlo como unica capa de defensa.
- El modelo base Qwen3.5-9B puede arrastrar sesgos propios del preentrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-9B-v2
- Version GGUF: https://huggingface.co/flintglass/PrismGuard-9B-v2-GGUF
- Version anterior: https://huggingface.co/flintglass/PrismGuard-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
