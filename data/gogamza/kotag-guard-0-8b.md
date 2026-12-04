# gogamza/kotag-guard-0.8b

## Resumen

kotag-guard-0.8B es un modelo de etiquetado de secuencias (token classification) especializado en la deteccion y el enmascaramiento contextual de datos personales identificables (PII) en coreano. Lo desarrolla el autor gogamza como fine-tuning del modelo base gogamza/kotag-0.8b, cuyo backbone es Qwen/Qwen3.5-0.8B. Su proposito es actuar como capa de guardrail de privacidad delante de modelos de lenguaje externos, de modo que se protejan los datos personales de clientes y empleados sin degradar las respuestas sobre personajes publicos, figuras historicas o lugares conocidos.

La innovacion principal frente a un NER o un detector de PII convencional es la distincion contextual entre entidades publicas y privadas. Un modelo clasico enmascara "이순신" (el almirante Yi Sun-sin) o "강남역" (la estacion de Gangnam) aunque aparezcan en una consulta de conocimiento general, lo que empobrece la respuesta del LLM. kotag-guard-0.8B incorpora dos modos de operacion, `assistant` y `strict`, que permiten preservar figuras publicas y toponimos en consultas generales y, al mismo tiempo, enmascarar homonimos cuando el contexto indica que se trata de un cliente o un particular.

El modelo realiza el etiquetado en una sola pasada hacia delante, sin generacion autorregresiva, con una latencia de aproximadamente 18 ms en GPU segun la model card. Con 852.985.920 parametros y licencia Apache-2.0, esta pensado para integrarse como proxy o middleware de privacidad en pipelines de atencion al cliente, procesamiento de documentos o agentes conversacionales en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) adaptado a token classification / sequence labeling |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,85 mil millones de parametros, y se especializa mediante fine-tuning supervisado como tarea de etiquetado de secuencias a nivel de caracter (unit: char). La salida no es texto generado sino un conjunto de etiquetas por caracter con criterios definidos en el prompt: O (no PII), NAME, PHONE, EMAIL, RRN (numero de registro de residente coreano), CARD, ACCOUNT y ADDRESS. El autor describe el mecanismo como "single-forward-pass, zero-generation tagging", es decir, una unica pasada de inferencia sin decodificacion generativa.

Los datos de entrenamiento no se detallan en la informacion disponible mas alla de las fuentes de datos acreditadas: KLUE-NER (CC BY-SA 4.0), KDPII (Zenodo / IEEE Access 2024, CC BY 4.0), Wikipedia en coreano (CC BY-SA 4.0) y el dataset de AI Hub "속성기반 감정분석 데이터". No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el entrenamiento para desambiguacion contextual publico/privado, evaluado sobre conjuntos estrictamente separados de figuras publicas no vistas, toponimos no vistos, homonimos privados y direcciones residenciales no vistas.

## Capacidades

- Etiquetado de PII en coreano a nivel de caracter en una sola pasada, sin generacion.
- Deteccion de las categorias NAME, PHONE, EMAIL, RRN, CARD, ACCOUNT y ADDRESS.
- Distincion contextual entre figuras publicas, famosos, personajes ficticios y toponimos publicos (que se preservan) y datos personales de clientes, empleados o particulares (que se enmascaran).
- Dos modos de operacion: `assistant` (preserva entidades publicas) y `strict` (enmascara todas las entidades que coincidan con los criterios).
- Capacidad de clasificacion contextual tipo `choose` para decidir si una entidad es publica o privada.
- Integracion con una capa de regex complementaria (Layer 1) para telefonos y numeros de cuenta, segun los ejemplos de la model card.
- Soporte de instrucciones y criterios personalizables mediante un objeto de consulta (`guard_q`) con etiquetas y descripciones.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision ni tool calling: es un modelo especializado de clasificacion.

## Casos de uso

- Guardrail de privacidad delante de un LLM externo: el modelo se ejecuta como proxy que enmascara PII en la consulta del usuario antes de enviarla a un proveedor de LLM, preservando figuras publicas y toponimos para no degradar la respuesta.
- Atencion al cliente automatizada: en conversaciones multi-turno con clientes, detecta nombres, telefonos, numeros de cuenta y direcciones y los sustituye por etiquetas antes de registrar o reenviar el texto, reduciendo el riesgo de exposicion de datos.
- Cumplimiento normativo en coreano: procesamiento por lotes de transcripciones, correos o tickets para localizar y anonimizar datos personales antes de almacenarlos o analizarlos, con metricas de recall a nivel de caracter superiores al 98 % en los conjuntos evaluados.
- Enmascaramiento de documentos internos de empleados: deteccion de nombres de empleados, pacientes o clientes en informes y registros, distinguiendo de forma contextual cuando un nombre coincide con el de un personaje publico.
- Preprocesado para entrenamiento de modelos: anonimizacion de datasets coreanos antes de usarlos en fine-tuning, evitando que datos personales entren en el corpus.
- Moderacion y registro de logs: filtrado de PII en logs de aplicaciones y trazas de agentes conversacionales antes de su almacenamiento o envio a sistemas de observabilidad.
- Desambiguacion de homonimos en busquedas: clasificar si una mencion corresponde a una figura publica o a un particular segun el contexto de la frase, para decidir si se enmascara.

## Benchmarks y rendimiento

Evaluacion contextual publico vs. privado (310 muestras no vistas, entidades disjuntas):

| Subconjunto | Metrica | kotag-guard-0.8B (v1.0) | kotag-0.8B (v1.6 baseline) |
|---|---|---|---|
| Figuras publicas no vistas (80 filas) | Tasa de paso sin marcas falsas | 100,0 % (0/80) | 8,8 % (73/80) |
| Toponimos publicos no vistos (40 filas) | Tasa de paso sin marcas falsas | 100,0 % (0/40) | 75,0 % (10/40) |
| PII privada con homonimos e identificadores (40 filas) | Entity F1 / filas limpias | 0,996 / 97,5 % | 0,937 / 85,0 % |
| Nombres privados con homonimos sin identificadores (50 filas) | Entity F1 / filas limpias | 1,000 / 100,0 % | 0,952 / 98,0 % |
| Direcciones privadas no vistas (40 filas) | Entity F1 / filas limpias | 1,000 / 100,0 % | 0,741 / 75,0 % |
| Clasificacion contextual `choose` (60 items) | Accuracy (Public vs Private) | 100,0 % (60/60) | 53,3 % |

Evaluacion estandar de PII en modo estricto (decoded a 1.0):

| Benchmark | Full-row Mask | Char Recall | Span F1 | False-Mark Rows (FPR) |
|---|---|---|---|---|
| KDPII dialogues (7 tipos core, 4.873 filas) | 92,6 % | 98,4 % | 0,754 | 6,0 % |
| Formatos sinteticos inusuales (196 filas) | 89,8 % | 98,7 % | 0,923 | no disponible |
| KLUE-NER person sentences (154 filas) | 68,8 % | 76,2 % | 0,819 | 6,5 % (negativo no visto) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parametros y pesos safetensors, en fp16 requiere aproximadamente 1,7 GB de VRAM; en cuantizacion de 8 bits, en torno a 0,9 GB; en 4 bits, en torno a 0,5 GB (estimaciones teoricas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100 o RTX 4090 para maximizar throughput en procesamiento por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el paquete `kotag-guard[ml]` con el comando `kotag-guard serve`; uso directo con la clase `KoTagger` del modulo `kotag.py`; al ser un modelo de token classification, puede servirse con frameworks de inferencia estandar de transformers. No se detalla soporte especifico de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia: aproximadamente 18 ms en GPU por pasada, segun la model card. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotag-guard-0.8B | 853 M | Etiquetado de PII contextual en coreano | no disponible | Apache-2.0 | Hugging Face |
| kotag-0.8B (v1.6 baseline) | no disponible | Etiquetado de PII en coreano | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (backbone) | no disponible | Modelo generativo general | no disponible | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables de guardrail de PII en coreano con los que contrastar parametros, contexto o rendimiento. La comparativa mas directa disponible es la del propio baseline kotag-0.8B v1.6, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- Especializado exclusivamente en coreano: no se ha entrenado ni evaluado para otros idiomas, por lo que su uso en castellano u otras lenguas no esta soportado.
- No es un modelo generativo: no puede redactar, razonar ni responder preguntas; solo etiqueta caracteres.
- Riesgo de falsos negativos: en el conjunto KLUE-NER person sentences el full-row mask es del 68,8 % y el char recall del 76,2 %, lo que indica que en algunos formatos de nombres puede no detectar todas las menciones.
- Riesgo de falsos positivos: la tasa de filas con marcas falsas es del 6,0 % en KDPII y del 6,5 % en KLUE-NER, por lo que puede enmascarar entidades que no son PII en algunos contextos.
- La desambiguacion publico/privado depende del prompt y de los criterios definidos en `guard_q`; un cambio en las instrucciones o en los criterios puede alterar el comportamiento.
- La longitud de contexto no esta documentada; textos muy largos pueden requerir troceado previo.
- La capa de regex complementaria (Layer 1) cubre telefonos y numeros de cuenta; el modelo por si solo puede no capturar todos los formatos atipicos.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero se recomienda revisar las licencias de los datasets de entrenamiento acreditados (KLUE-NER CC BY-SA 4.0, KDPII CC BY 4.0, Wikipedia CC BY-SA 4.0) para el cumplimiento de sus condiciones de atribucion y comparticion.
- Para produccion se recomienda validar con un conjunto propio de datos y monitorizar las tasas de falsos positivos y negativos, dado que las metricas publicadas corresponden a conjuntos especificos del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gogamza/kotag-guard-0.8b
- Modelo base: https://huggingface.co/gogamza/kotag-0.8b
- Backbone: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del proyecto KoTag Guard: https://github.com/haven-jeon/kotag-guard
- README en coreano: https://huggingface.co/gogamza/kotag-guard-0.8b/blob/main/README_ko.md
