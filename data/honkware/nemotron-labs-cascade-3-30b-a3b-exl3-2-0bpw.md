# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.0bpw

## Resumen

Esta ficha describe `Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.0bpw`, una cuantizacion en formato EXL3 a 2,0 bits por peso del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`. El trabajo lo firma el usuario Honkware mediante su herramienta BlockQuant y esta pensado para su uso con ExLlamaV3, la libreria de inferencia de alto rendimiento para GPUs de consumo y profesionales. El resultado ocupa 9,0 GB en disco (8,3 GiB de VRAM en inferencia), lo que permite ejecutar un modelo de 30B con arquitectura MoE (30B totales, 3B activos) en tarjetas graficas de gama alta para consumo.

El modelo base pertenece a la familia Nemotron de NVIDIA Labs y esta orientado a razonamiento, codigo agentico y uso de herramientas (tool calling). La cuantizacion a 2,0 bpw reduce drasticamente el peso en memoria, a costa de una degradacion medible: la perplejidad pasa de 8,36 en el modelo sin cuantizar a 10,13 (+21,2 %), con una KL media de 0,3645. El repositorio incluye una coleccion de variantes a 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw para quien necesite mayor fidelidad.

La relevancia de esta ficha radica en que permite desplegar un MoE de 30B en una unica GPU de 12-16 GB, algo imposible en precision nativa, a cambio de asumir una perdida de calidad significativa en el extremo de 2,0 bpw. Es un punto de partida util para experimentacion local y prototipado, no para produccion exigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer hibrido, segun tag `nemotron_h` del Hub) |
| Parametros totales | 30B (no disponible el desglose exacto; el repo de pesos cuantizados suma 4.462.563.392 parametros almacenados) |
| Parametros activos | 3B (MoE, segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,0 bpw (codebook `mul1`, head bits 4, out-scales auto); coleccion completa con 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (hereda la del modelo base; la cuantizacion no anade restricciones) |
| Formato de pesos | safetensors en formato EXL3 (libreria `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de tipo Nemotron-H, una arquitectura que combina capas de atencion con capas de estado recurrente (SSM) para reducir el coste computacional en secuencias largas. El sufijo A3B indica que se trata de un Mixture of Experts con 30B de parametros totales y 3B activos por token, diseno que permite un throughput alto con un coste de computo por token similar al de un modelo denso de 3B. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar; esos datos deben consultarse en la model card del repositorio base de NVIDIA Labs.

La innovacion principal de esta variante concreta no esta en la arquitectura sino en la cuantizacion: BlockQuant aplica EXL3 a 2,0 bits por peso con codebook `mul1`, 4 bits para las cabezas y escalas de salida automaticas, calibrado con 250 filas y 2048 columnas. La model card reporta metricas de fidelidad frente al modelo sin cuantizar (perplejidad de referencia 8,36 en `wiki2, 10x2048`), lo que permite al usuario elegir el punto de equilibrio entre tamano y calidad.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `text-generation`).
- Razonamiento y modo de pensamiento (tags `reasoning` y menciones a etiquetas think en la taxonomia del modelo base).
- Generacion de codigo en contextos agenticos (tag `agentic-coding`).
- Uso de herramientas y function calling (tag `tool-use`).
- Razonamiento multi-paso y flujos de agente, segun los tags del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 8,3 GiB de VRAM, el modelo cabe en una RTX 4080/4090 o en una GPU de 12 GB y puede servir como autocompletado y generacion de parches en un IDE mediante TabbyAPI con API compatible con OpenAI.
- Agente de tool calling en prototipos: los tags `tool-use` y `agentic-coding` indican soporte para function calling, adecuado para construir agentes que consulten APIs o ejecuten comandos en un entorno controlado, siempre que se valide la salida por la perdida de calidad a 2,0 bpw.
- Chat multi-turno con contexto largo: la arquitectura hibrida Nemotron-H esta disenada para secuencias largas; el modelo puede gestionar conversaciones extensas, aunque la longitud exacta de contexto no esta documentada en esta ficha.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye variantes de 2,0 a 6,0 bpw con metricas KL y perplejidad publicadas, lo que lo convierte en un banco de pruebas ideal para estudiar el impacto de la cuantizacion extrema en tareas de razonamiento.
- Servidor HTTP local compatible con OpenAI: mediante TabbyAPI se puede exponer el modelo como endpoint drop-in para clientes OpenAI, util en entornos sin acceso a la nube.
- Investigacion sobre MoE de bajo rango de bits: util para estudiar el comportamiento de un MoE 30B/A3B cuantizado a 2 bits en tareas de codigo y matematicas, comparando con las variantes de mayor bpw del mismo autor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si publica son metricas de fidelidad de la cuantizacion frente al modelo sin cuantizar, evaluadas en `wiki2, 10x2048`:

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---|---|---|---|---|---|---|
| 2,0 (este repo) | 9,0 GB | 8,3 GiB | 0,2007 | 0,3645 | 1,2751 | 10,13 | +21,2 % |
| 2,5 | 10,9 GB | 10,2 GiB | 0,1040 | 0,1908 | 0,6545 | 8,88 | +6,20 % |
| 3,0 | 13,0 GB | 12,1 GiB | 0,0647 | 0,1251 | 0,4308 | 8,59 | +2,78 % |
| 3,5 | 15,0 GB | 13,9 GiB | 0,0404 | 0,0822 | 0,2849 | 8,56 | +2,44 % |
| 4,0 | 17,0 GB | 15,8 GiB | 0,0243 | 0,0514 | 0,1761 | 8,46 | +1,21 % |
| 5,0 | 21,0 GB | 19,5 GiB | 0,0146 | 0,0316 | 0,1089 | 8,42 | +0,72 % |
| 6,0 | 25,0 GB | 23,2 GiB | 0,0056 | 0,0138 | 0,0456 | 8,33 | -0,40 % |

Referencia sin cuantizar: PPL 8,36.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,3 GiB segun la model card (9,0 GB en disco). Conviene reservar margen adicional para el contexto KV y el overhead del runtime.
- GPU recomendadas: tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100, H100). El modelo cabe en consumer GPU de gama media-alta.
- Cabe en consumer GPU: si, en cualquier tarjeta con al menos 12 GB de VRAM; en 8 GB es ajustado y puede requerir reducir contexto.
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui con el loader ExLlamaV3. No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B exl3 2,0 bpw (este) | 30B / 3B activos | no disponible | OpenMDW 1.1 | EXL3 | PPL 10,13 (+21,2 %) |
| Nemotron-Labs-Cascade-3-30B-A3B exl3 4,0 bpw | 30B / 3B activos | no disponible | OpenMDW 1.1 | EXL3 | PPL 8,46 (+1,21 %), 15,8 GiB VRAM |
| Nemotron-Labs-Cascade-3-30B-A3B (base sin cuantizar) | 30B / 3B activos | no disponible | OpenMDW 1.1 | safetensors | PPL 8,36, requiere ~60 GB en bf16 |
| Alternativas de la misma categoria (p. ej. otros MoE 30B/A3B) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 2,0 bpw degrada la calidad de forma notable: +21,2 % de perplejidad y KL media de 0,3645 frente al modelo sin cuantizar. Para tareas de razonamiento o codigo en produccion se recomienda usar 4,0 bpw o superior.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base de NVIDIA Labs.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y potencialmente agravado por la cuantizacion extrema; no hay evaluaciones especificas publicadas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en esta ficha; verificar en el repositorio base.
- Restricciones de licencia: OpenMDW 1.1; la cuantizacion no anade restricciones, pero el uso comercial debe cumplir los terminos del modelo base.
- Compatibilidad: el formato EXL3 solo funciona con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no es portable a llama.cpp, Ollama, vLLM ni TGI.
- El repositorio tiene muy pocas descargas (34) y ningun like en el momento de la consulta, lo que sugiere que la variante no ha sido ampliamente validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.0bpw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- Coleccion SC EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Variante 2,5 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.5bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-4.0bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-5.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-6.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
