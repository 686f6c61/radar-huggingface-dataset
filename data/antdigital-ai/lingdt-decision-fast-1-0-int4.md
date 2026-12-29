# antdigital-ai/LingDT-Decision-Fast-1.0-INT4

## Resumen

LingDT-Decision-Fast-1.0-INT4 es la version cuantizada a 4 bits de LingDT-Decision-Fast-1.0, un modelo de decision desarrollado por antdigital-ai (Ant Digital Technologies) y construido sobre el backbone Ling-3.0-Tiny de inclusionAI. No es un modelo generativo al uso: es un modelo de prediccion estructurada, no autoregresivo y con arquitectura mixture-of-experts (bailing_moe_v3) disenado especificamente para tareas de clasificacion y extraccion de informacion (single-choice, extraccion, scoring y enrutamiento de agentes).

La propuesta tecnica es sustituir el decodificado autoregresivo por prediccion estructurada directa, lo que reduce la latencia en tareas de decision donde la salida es una etiqueta o un campo concreto en lugar de texto libre. Sobre su modelo base reporta un 85,56 % de exactitud macro en 15 benchmarks de opcion unica y un 66,65 % de puntuacion macro de extraccion en 10 benchmarks.

Esta variante INT4 reduce el peso del repositorio a 11,2 GB y se exporta en formato compressed-tensors, pensada para despliegues donde el coste de VRAM y la latencia importan. La model card advierte explicitamente de que los benchmarks y las notas de despliegue corresponden al modelo original, no a la version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3 (mixture-of-experts, no autoregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (formato compressed-tensors); el autor publica tambien la version original en punto flotante |
| Idiomas soportados | en, zh (segun tags de la model card); la etiqueta de idiomas de Hugging Face figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion compressed-tensors (requiere custom_code) |

## Arquitectura y entrenamiento

El modelo se apoya en el backbone Ling-3.0-Tiny (familia Ling de inclusionAI) con arquitectura de mezcla de expertos bailing_moe_v3. La innovacion frente a un LLM convencional es el regimen de inferencia: no autoregresivo y orientado a prediccion estructurada, con cuatro modos declarados en su identidad — Noul, Choice, Score y Extract — que cubren clasificacion de opcion unica, puntuacion y extraccion de campos. Al no generar tokens secuenciales para producir la etiqueta final, el coste por peticion se reduce en tareas de decision.

No se han facilitado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El informe tecnico asociado figura en arXiv con el identificador 2612.26357. La cuantizacion INT4 se distribuye en formato compressed-tensors y requiere cargar codigo personalizado (custom_code) para poder instanciar la arquitectura con Transformers.

## Capacidades

- Clasificacion de opcion unica (single-choice) entre candidatos dados, con umbrales de decision por encima del 85 % de exactitud macro en el modelo base.
- Extraccion de informacion estructurada (campos, entidades, valores) a partir de texto.
- Puntuacion (scoring) de opciones o respuestas, util para ranking y seleccion.
- Enrutamiento de agentes (agent routing): seleccion de herramienta, flujo o sub-agente.
- Prediccion estructurada no autoregresiva, con menor latencia que un modelo generativo en salidas acotadas.
- Soporte bilingue ingles y chino segun los tags declarados por el autor.
- Requiere codigo personalizado (custom_code) y, para servidores de inferencia, plugins especificos de vLLM o SGLang segun USAGE.md.
- No se declaran capacidades de generacion libre, vision, audio ni tool calling convencional.

## Casos de uso

- Enrutamiento de peticiones en sistemas multi-agente: dado un mensaje de usuario y una lista de agentes o herramientas disponibles, el modelo elige el destino en una sola pasada no autoregresiva, lo que abarata el enrutado en comparacion con un LLM generativo.
- Moderacion y clasificacion de contenido en produccion: se evalua el texto contra categorias predefinidas y se obtiene la etiqueta con prediccion estructurada; el modelo base reporta un 93,90 en BANKING77-3080, orientado a clasificacion de intenciones.
- Extraccion de campos en documentos (facturas, contratos, formularios): el modo Extract devuelve valores estructurados sin decodificado libre, lo que simplifica el parseo y reduce errores de formato.
- Clasificacion de tickets de soporte: con 15 benchmarks de opcion unica evaluados y un 85,56 % de exactitud macro en el modelo base, cubre la asignacion de categoria y prioridad en colas de atencion.
- Puntuacion y ranking de respuestas candidatas: el modo Score permite ordenar alternativas generadas por otro modelo en pipelines de reranking o de evaluacion automatica.
- Verificacion de tipos y validacion de codigo en pipelines de CI: benchmarks como TypeSafe-102 (84,31 en el modelo base) apuntan a tareas de comprobacion estructural, utiles como paso de validacion previo al merge.
- Despliegue en infraestructura limitada: al tratarse de una version INT4 con 11,2 GB de repositorio, encaja en entornos donde el modelo original en punto flotante no cabe o resulta demasiado caro por peticion.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo original LingDT-Decision-Fast-1.0, tal como advierte la model card de esta version cuantizada. No se han publicado resultados de benchmarks especificos para la variante INT4 en la informacion disponible.

Resumen agregado del modelo base:

| Capacidad | Suite | Metrica | Resultado |
|---|---|---|---|
| Opcion unica | 15 benchmarks | Exactitud macro | 85,56 % |
| Extraccion | 10 benchmarks | Puntuacion macro de extraccion | 66,65 % |

Resultados por benchmark de opcion unica (modelo base frente a SII-Decision-27B y start-lux-4b):

| Benchmark | LingDT-Decision-Fast-1.0 | SII-Decision-27B | start-lux-4b |
|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 93,75 |
| Scienthoon-pooled | 79,61 | 76,75 | 74,91 |
| WANLI-256 | 71,48 | 76,17 | 74,22 |
| TypeSafe-102 | 84,31 | 88,24 | 87,25 |
| JevBench-231 | 94,81 | 87,45 | 87,88 |
| BANKING77-3080 | 93,90 | 80,45 | 89,03 |
| Transfer-v9-dev | 83,56 | 80,59 | 79,92 |
| Decision-v7-dev | 85,52 | 84,97 | 86,47 |
| Decision-v7-test | 85,50 | 84,00 | 87,00 |
| Transfer-v4-dev | 83,84 | 83,38 | 84,60 |
| Transfer-v4-test | 87,35 | 87,96 | 87,96 |
| MASSIVE-en | 87,14 | 87,43 | 88,29 |
| Nimble-282 | 89,36 | 93,97 | 79,79 |
| JEVal | 98,67 | 79,58 | 76,46 |
| OpenDecision | 64,53 | 79,87 | 78,81 |

El autor senala que el modelo base queda 1,80 puntos porcentuales por encima de la mejor referencia de clase 4B de la comparativa (start-lux-4b) en exactitud macro agregada.

## Requisitos de hardware

- El repositorio ocupa 11,2 GB en formato INT4; el tamano exacto de los pesos en memoria no esta desglosado en la informacion disponible y el recuento de parametros dado no debe usarse para inferir VRAM.
- La cuantizacion INT4 esta pensada para reducir la huella respecto al modelo original; con todo, el requisito de VRAM concreto no esta publicado.
- GPU recomendadas: no disponible. El autor no publica despliegue de referencia por gama de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: Transformers (segun USAGE.md), plugins de vLLM y SGLang, y cargadores compatibles con compressed-tensors y codigo personalizado. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; el caracter no autoregresivo se presenta como una ventaja cualitativa de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (exactitud macro, 15 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0-INT4 | no disponible | no disponible | 85,56 % (heredado del modelo base) | Apache 2.0 | Hugging Face, ModelScope, OpenRouter |
| LingDT-Decision-Fast-1.0 | no disponible | no disponible | 85,56 % | no disponible en la informacion | Hugging Face |
| SII-Decision-27B | 27B (segun nombre) | no disponible | 84,58 % | no disponible | referencia de comparativa del autor |
| start-lux-4b | clase 4B | no disponible | 83,76 % (1,80 pp por debajo) | no disponible | referencia de comparativa del autor |

Nota: las cifras de la comparativa provienen de la evaluacion publicada por antdigital-ai, no de una evaluacion independiente.

## Limitaciones y advertencias

- Los benchmarks publicados pertenecen al modelo original en punto flotante; la cuantizacion INT4 puede degradar la exactitud y el autor no publica la delta de rendimiento de esta version.
- El modelo esta disenado para prediccion estructurada y clasificacion; no es un generador de texto libre y no debe usarse como tal.
- Se declaran solo ingles y chino; no hay garantia de rendimiento en castellano u otros idiomas.
- Requiere codigo personalizado (custom_code) y plugins de servidores de inferencia, lo que complica el despliegue estandar y las auditorias de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el backbone subyacente Ling-3.0-Tiny y los conjuntos de evaluacion tienen sus propias condiciones que conviene revisar.
- No se dispone de evaluaciones independientes que confirmen las cifras del autor; el resultado de 64,53 en OpenDecision frente a 79,87 de SII-Decision-27B y 78,81 de start-lux-4b indica un punto debil en ese tipo de tarea.
- No hay datos publicados de sesgos, tasas de alucinacion (en tareas de extraccion el riesgo se manifiesta como campos incorrectos), deriva con entradas fuera de dominio ni comportamiento con contextos largos.
- La longitud de contexto es desconocida: los casos de uso con documentos extensos requieren validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0-INT4
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.0
- OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
- Guia de uso: USAGE.md en el repositorio del modelo
