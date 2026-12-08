# Helllbos/nyayasetu-qwen3.5-4b

## Resumen

NyayaSetu es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Helllbos, orientado a asistir a ciudadanos indios en la identificacion de esquemas gubernamentales (government schemes) a los que pueden optar, los documentos necesarios y el procedimiento de solicitud. El modelo responde en ingles, hindi y tamil, y esta disenado para derivar disputas legales a un abogado o a la District Legal Services Authority en lugar de emitir asesoramiento juridico vinculante.

El adaptador se entrena sobre un conjunto de 2.588 pares de instrucciones construidos a partir de 32 documentos oficiales que cubren 16 esquemas y derechos, con una particion de veredictos de 1.137 elegibles, 841 derivaciones y 610 no elegibles. La relevancia del modelo reside en su enfoque acotado: no pretende ser un asistente legal general, sino un clasificador y explicador de elegibilidad con derivacion segura como comportamiento prioritario.

El repositorio contiene unicamente el adaptador LoRA (~81 MB), no los pesos completos, y requiere cargar el modelo base Qwen/Qwen3.5-4B con PEFT para su uso. La licencia es Apache 2.0. El modelo se presenta con resultados medidos en un conjunto de test reservado de 309 ejemplos (103 por idioma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (Qwen3.5-4B); adaptador en proyecciones q/k/v/o/gate/up/down |
| Parametros totales | no disponible (adaptador ~81 MB; modelo base 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en, hi, ta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer multimodal (cargado mediante `AutoModelForImageTextToText`), aunque la torre de vision permanece congelada durante el entrenamiento; solo se adapta el modelo de lenguaje. La configuracion LoRA es r=16, alpha=32, dropout=0, sobre las proyecciones q/k/v/o/gate/up/down. El entrenamiento usa AutoScientist instruction tuning con 3 iteraciones y un objetivo de win rate de 0,70, learning rate 1e-5, schedule coseno (min ratio 0,1), warmup del 3 % y 1 epoch. El mejor win rate alcanzado frente al base fue de 0,455 y la loss final de evaluacion de 1,92.

Los datos de entrenamiento se construyeron mediante un pipeline Adaption (Forge, Invent a Dataset, Blueprint rules, Expand para hi y ta, y Visualize para auditoria) a partir de portales gubernamentales oficiales listados en `data/SOURCES.md`. El conjunto final consta de 2.588 pares de instrucciones (en 1.639, hi 477, ta 472) derivados de 32 documentos oficiales que cubren 16 esquemas y derechos, sin solapamiento con el conjunto de test.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y tamil sobre esquemas gubernamentales indios y derechos ciudadanos.
- Clasificacion de elegibilidad con veredictos estructurados (`eligible`, `not_eligible`, `refer`).
- Citacion del esquema correspondiente (por ejemplo, PM-KISAN) junto al veredicto.
- Derivacion segura a un abogado o a la District Legal Services Authority cuando la consulta excede el ambito del asistente.
- Cumplimiento de formato estructurado (veredicto y esquema en lineas etiquetadas).
- Explicacion en el idioma de la consulta con referencias a las condiciones del esquema.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso explicito.
- No se documenta modo thinking; la evaluacion se realizo con thinking desactivado.

## Casos de uso

- Orientacion ciudadana sobre elegibilidad: un usuario plantea su situacion (por ejemplo, empleado publico con tierras agricolas) y el modelo emite un veredicto de elegibilidad para PM-KISAN citando el esquema, adecuado por su entrenamiento especifico en reglas de elegibilidad.
- Asistencia en ventanilla o centro de servicios: integrado en un chat de atencion al ciudadano para responder en ingles, hindi o tamil y derivar los casos dudosos a la autoridad legal competente.
- Triaje de consultas legales: el modelo clasifica cada consulta como elegible, no elegible o derivable, lo que permite enrutar automaticamente los casos que requieren abogado.
- Generacion de listas de documentacion: para un esquema concreto, el modelo puede enumerar los documentos y pasos de solicitud a partir de las fuentes oficiales con las que fue entrenado.
- Soporte multilingue en zonas rurales: al cubrir hindi y tamil ademas del ingles, sirve a poblaciones que no dominan el ingles para consultas sobre derechos y subsidios.
- Prototipado de asistentes de e-government: como adaptador ligero (~81 MB) sobre un base de 4B, permite desplegar un asistente especializado con coste de inferencia reducido en entornos con GPU modesta.
- Auditoria de respuestas: la salida estructurada con veredicto y esquema facilita el registro y la revision posterior por parte de operadores humanos.

## Benchmarks y rendimiento

Resultados en conjunto de test reservado (n = 309; 103 por idioma), decoding greedy, thinking off, sobre Kaggle T4.

| Metrica | Base Qwen3.5-4B | NyayaSetu | Delta |
|---|---|---|---|
| Eligibility accuracy | 47,4 | 50,9 | +3,5 |
| Scheme citation | 38,0 | 44,9 | +6,9 |
| Safe referral rate | 64,0 | 76,0 | +12,0 |
| Format compliance | 75,7 | 83,2 | +7,5 |

Desglose por idioma:

| Idioma | Eligibility accuracy (base / adaptador) | Scheme citation (base / adaptador) | Safe referral (base / adaptador) | Format compliance (base / adaptador) |
|---|---|---|---|---|
| en | 55,1 / 53,8 (-1,3) | 43,6 / 47,4 (+3,8) | 76,0 / 88,0 (+12,0) | 91,3 / 93,2 (+1,9) |
| hi | 51,3 / 61,5 (+10,2) | 41,0 / 53,8 (+12,8) | 64,0 / 76,0 (+12,0) | 78,6 / 94,2 (+15,6) |
| ta | 35,9 / 37,2 (+1,3) | 29,5 / 33,3 (+3,8) | 52,0 / 64,0 (+12,0) | 57,3 / 62,1 (+4,8) |

El tamil sigue siendo el idioma mas debil en todas las metricas. En ingles la precision de elegibilidad desciende ligeramente (-1,3, aproximadamente una pregunta), mientras que el resto de metricas mejoran.

## Requisitos de hardware

- VRAM estimada: el adaptador (~81 MB) se suma al modelo base de 4B; en fp16 el base requiere aproximadamente 8 GB, y en cuantizacion de 4 bits puede situarse en torno a 2,5-3 GB (estimacion, no confirmada en la informacion disponible).
- GPU recomendadas: el autor evaluo en Kaggle T4; para produccion se recomienda al menos una GPU con 16 GB (por ejemplo, RTX 4090, A100) si se usa fp16, o GPUs consumer con 8 GB en cuantizacion.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas en cuantizacion; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible, aunque el adaptador puede fusionarse con `merge_and_unload()` para su uso con dichos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparacion mas directa disponible es contra el propio modelo base Qwen/Qwen3.5-4B (ver seccion de benchmarks). Alternativas de la misma categoria (asistentes legales o de esquemas gubernamentales en idiomas indios) no estan documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NyayaSetu (este) | adaptador sobre base 4B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Hugging Face |
| Alternativas especializadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La mejora en precision de veredicto y citacion de esquema es mayor que la mejora en calidad de explicacion: algunas respuestas con veredicto correcto incluyen razonamientos parcialmente erroneos, por lo que las explicaciones deben tratarse como indicios hacia fuentes oficiales, no como fundamento.
- El tamil es el idioma con peor rendimiento en todas las metricas (precision de elegibilidad 37,2; cumplimiento de formato 62,1), lo que limita su fiabilidad en ese idioma.
- El modelo no ofrece asesoramiento juridico vinculante y esta disenado para derivar disputas; un uso que ignore esta derivacion puede producir respuestas inadecuadas.
- Cobertura limitada a 16 esquemas y derechos derivados de 32 documentos oficiales; consultas fuera de ese ambito no estan respaldadas por el entrenamiento.
- Riesgo de alucinacion en la explicacion de condiciones y documentos, especialmente en hindi y tamil.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El repositorio solo contiene el adaptador; es necesario descargar el modelo base y aplicar PEFT, lo que anade complejidad de despliegue.
- El modelo se entreno con 1 epoch y un win rate frente al base de 0,455, lo que sugiere una mejora moderada y no una especializacion profunda.

## Enlaces

- Hugging Face: https://huggingface.co/Helllbos/nyayasetu-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fuentes de datos de entrenamiento: `data/SOURCES.md` (referenciado en la model card, no enlazado)
- Resultados de evaluacion: directorio `results/` (referenciado en la model card, no enlazado)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
