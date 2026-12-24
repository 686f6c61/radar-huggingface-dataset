# BH-Language-AI/bh-decision-1-2b

## Resumen

BH-Decision-1-2B es un adaptador LoRA entrenado sobre Qwen3-1.7B por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) para toma de decisiones estructurada en bosnio (variante ijekavica) e ingles. En lugar de generar texto libre, el modelo devuelve JSON legible por maquina con la decision seleccionada, una lista ordenada de opciones, puntuaciones, evaluacion de riesgo y nivel de confianza. Resuelve el triaje de peticiones, la clasificacion de riesgo, el ranking multicriterio y la priorizacion dentro de agentes y sistemas empresariales.

El adaptador se entreno sobre 7.849 ejemplos (mix v10) en el supercomputador europeo LUMI, con rango LoRA 32, alpha 64 y rsLoRA durante 4 epocas. En un conjunto de prueba de 20 ejemplos no vistos (19 puntuados) en modo *readout* —una sola pasada forward sin parseo de texto—, el modelo base Qwen3-1.7B obtiene 7/19 (37 %) y este adaptador 13/19 (68 %), una mejora de 31 puntos porcentuales. El repositorio ocupa 0,1 GB y la propia model card advierte de que es un duplicado byte a byte de `bh-decision-2-2b`.

Es relevante ahora como ejemplo de especializacion barata de un modelo pequeno para una tarea acotada y verificable, con despliegue en CPU y sin dependencia obligatoria de servicios externos. No obstante, su utilidad practica esta limitada: el autor recomienda usar `bh-decision-1-4b` (18/19) para uso serio, y el modelo no soporta generacion libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/rsLoRA |
| Parametros totales | No disponible de forma explicita; modelo base Qwen3-1.7B (~1,7 mil millones) mas adaptador LoRA r32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bosnio (ijekavica) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA; los pesos base no se re-suben) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer decoder-only de 1,7 mil millones de parametros, y sobre el aplica un adaptador LoRA con rango 32, alpha 64 y rsLoRA durante 4 epocas sobre el conjunto *mix v10* de 7.849 ejemplos. El entrenamiento se ejecuto en el supercomputador europeo LUMI. La evaluacion se realizo contra el conjunto `bs-decision-heldout-v01`, de 20 ejemplos no vistos.

La innovacion principal no esta en la arquitectura sino en el modo de lectura: el modelo se evalua en modo *readout*, donde directamente puntua las opciones ofrecidas en una unica pasada forward, sin generar texto y parsearlo despues. La receta A (r32/rsLoRA/cosine/1024, 4 epocas, mix v10) consiguio romper el sesgo previo del modelo base, con una distribucion de respuestas o1 11 / o2 7 / o3 1 frente al sesgo por defecto de Qwen3-1.7B hacia la opcion o2. Los resultados en bruto estan en `datasets/selfdistill/readout-v2b.jsonl` del repositorio Git del autor. No se indica en la informacion disponible el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Toma de decisiones estructurada con salida JSON: decision, opciones ordenadas, puntuaciones, riesgo y confianza.
- Triaje de peticiones y clasificacion de riesgo.
- Ranking multicriterio y comparacion de alternativas.
- Priorizacion de tareas.
- Integracion con agentes de IA y aplicaciones empresariales mediante API de decision (`tacit.decide`).
- Modo *readout* en una sola pasada, sin generacion ni parseo de texto.
- Generacion de texto limitada: segun la model card, 3/19 en el conjunto held-out; no es una capacidad fiable.

No se ha documentado soporte de tool calling, function calling, vision, audio, razonamiento multi-paso ni modo de razonamiento (*thinking*).

## Casos de uso

- Triaje de peticiones en atencion al cliente: dado un texto de entrada y varias categorias candidatas, el modelo devuelve la categoria seleccionada con puntuaciones y confianza en JSON, lo que permite encaminar tickets sin parseo de lenguaje natural.
- Clasificacion de riesgo en onboarding o compliance: se ofrecen niveles de riesgo como opciones y el modelo elige uno con una puntuacion asociada, integrable en un flujo de validacion automatizado.
- Priorizacion de tareas en sistemas de gestion: el modelo ordena una lista de incidencias segun criterios suministrados en el estado y la pregunta, devolviendo el ranking en JSON.
- Agentes autonomos con decisiones acotadas: en lugar de generar texto libre, el agente invoca la API de decision para elegir entre acciones discretas y registrar la confianza y el riesgo de cada eleccion.
- Comparacion de alternativas de producto o configuracion: dadas N opciones descritas en bosnio o ingles, el modelo las puntua y ordena, util en asistentes de ventas o configuradores.
- Despliegue local en CPU para entornos sin conectividad externa: al ser un adaptador sobre Qwen3-1.7B y ejecutarse en CPU, puede correr en portatiles o servidores sin GPU para decisiones de bajo riesgo y alto volumen.
- Evaluacion A/B de reglas de negocio: usando el JSON de salida (decision, scores, confianza), se pueden comparar decisiones del modelo contra reglas heuristicas en un pipeline de pruebas.

## Benchmarks y rendimiento

Datos publicados en la informacion disponible (held-out: 20 ejemplos no vistos, 19 puntuados; modo readout):

| Modelo | Readout | Generacion |
|---|---|---|
| Qwen3-1.7B base (stock) | 7/19 (37 %) | — |
| BH-Decision-1-2B v1 (este) | 13/19 (68 %) | 3/19 |

La model card reporta ademas un benchmark no relacionado con este modelo concreto, atribuido a la linea de computer-use del autor: ScreenSpot-Pro 1.355/1.581 = 85,71 % (DOI 10.5281/zenodo.24732632). Se cita como referencia, no como resultado de este adaptador. No se han publicado resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada en precision completa (fp16/bf16): en torno a 3,4-4 GB para Qwen3-1.7B mas el adaptador; no disponible un dato oficial del autor.
- VRAM con cuantizacion GGUF Q4: en torno a 1,2-1,5 GB estimados para el modelo base; no disponible oficialmente.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4090, etc.), aunque la model card enfatiza la ejecucion en CPU.
- GPU de datacenter compatibles: A100, H100 y similares, aunque sobredimensionadas para un modelo de este tamano.
- Opciones de despliegue: transformers (libreria declarada), cualquier backend compatible con Qwen3-1.7B (vLLM, llama.cpp, Ollama, TGI) cargando el modelo base mas el adaptador; la model card ejemplifica tambien la libreria `anyjev` con `Tacit`.
- Latencia y throughput: no disponibles de forma oficial; al ejecutarse en mode readout en una unica pasada es potencialmente muy rapido, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-1-2B (este) | Qwen3-1.7B + LoRA r32 | No disponible | 13/19 (68 %) | Apache-2.0 | Hugging Face |
| BH-Decision-1-4B | No disponible (base ~4B) | No disponible | 18/19 (95 %) | No disponible | Hugging Face |
| BH-Decision-1-9B | No disponible (base ~9B) | No disponible | No disponible | No disponible | Hugging Face |
| BH-Decision-2-2B | Identico a este | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| Qwen3-1.7B base | ~1,7 mil millones | No disponible | 7/19 (37 %) | Apache-2.0 | Hugging Face |

Nota: `bh-decision-2-2b` es byte a byte identico a este adaptador; el autor recomienda la v2. Los modelos 1-4b y 1-9b pertenecen a la misma familia y se citan como alternativas recomendadas por el autor.

## Limitaciones y advertencias

- Tamano insuficiente para uso serio: 13/19 en el held-out; la propia model card recomienda `bh-decision-1-4b` (18/19) para produccion.
- No soporta generacion libre de texto (3/19 en el modo de generacion).
- No se abstiene ante entradas sin sentido; siempre emite una decision aunque la entrada sea invalida.
- Sesgo residual del modelo base documentado: la receta A reduce el sesgo hacia la opcion o2, pero el conjunto de evaluacion es muy pequeno (19 puntuados), lo que limita la fiabilidad estadistica.
- Repositorio duplicado: los mismos pesos que `bh-decision-2-2b`; pueden existir mirrors en GitCode/AtomGit y CSDN que no se actualizan (por ejemplo, tokenizer de 2026-12-05).
- Idioma: solo bosnio (ijekavica) e ingles; no hay datos de rendimiento en castellano ni en otras lenguas.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen3-1.7B tambien es Apache-2.0, por lo que no hay restricciones adicionales documentadas.
- No hay datos de contexto maximo, cuantizacion soportada ni latencia; conviene fijar estos parametros a partir de la configuracion de Qwen3-1.7B antes de desplegar.
- La puntuacion del benchmark es muy pequena (19 ejemplos); no permite inferir rendimiento robusto en distribuciones de datos distintas.
- Si se carga solo el adaptador, es obligatorio cargar primero `Qwen/Qwen3-1.7B`; los pesos base no se re-suben.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Duplicado (v2): https://huggingface.co/BH-Language-AI/bh-decision-2-2b
- Alternativa recomendada 4B: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Alternativa 9B: https://huggingface.co/BH-Language-AI/bh-decision-1-9b
- Repositorio Git del autor: https://github.com/BH-Language-AI/bh-decision
- Repositorio cua (benchmark computer-use): https://github.com/gamai-io/cua
- DOI ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Contacto: xnetba@gmail.com
