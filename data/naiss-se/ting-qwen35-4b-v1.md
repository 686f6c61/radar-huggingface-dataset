# naiss-se/ting-qwen35-4b-v1

## Resumen

Ting-qwen35-4b-v1 es un adaptador LoRA (PEFT) publicado por naiss-se, la infraestructura nacional de supercomputacion academica de Suecia (NAISS), que convierte al modelo base Qwen/Qwen3.5-4B en un clasificador calibrado de decisiones administrativas del sector publico sueco. El modelo, denominado internamente `sv-decision-qwen35-4b`, no es un LLM generativo de proposito general: es un "decision model" de tipo system-one que, dado un expediente administrativo y una pregunta de opcion multiple, devuelve una unica letra de respuesta con probabilidades calibradas en un solo paso forward.

El problema que resuelve es la triage y el apoyo a la decision en la administracion publica sueca: clasificar casos rutinarios con alta precision y, sobre todo, con una calibracion fiable (ECE de 0,0104) que permita abstenerse de forma controlada mediante prediccion conforme cuando el caso es ambiguo. Segun la model card, ocupa el primer puesto del benchmark SwedishDecisionBench v1 (20 modelos) con una puntuacion SDB de 94,30 y una precision held-out del 95,16 %, frente al 62,46 % del Qwen3.5-4B zero-shot.

El adaptador es muy ligero (82 MB, repo de 0,1 GB) y se distribuye bajo licencia Apache 2.0, lo que facilita su despliegue on-premise en entornos publicos sin exposicion a APIs externas. Forma parte de un stack soberano sueco junto al encoder `sv-embed-saga-v2`, el benchmark `swedish-decision-bench-v1` y los LLM post-entrenados de la familia Hemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B; r=32, alpha=64 |
| Parametros totales | Aproximadamente 4B (modelo base); adaptador LoRA de 82 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en el prompt de inferencia de referencia (no se especifica el contexto maximo del base) |
| Tipos de cuantizacion | No disponible (entrenado en BF16) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 entrenado en BF16 sobre el modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El entrenamiento se realizo sobre 43.971 preguntas de decision administrativa sueca, filtradas por cumplimiento, procedentes de cinco agencias publicas suecas. La innovacion principal es la funcion de perdida: combina entropia cruzada con una perdida de calibracion Brier, de modo que el modelo no solo acierte sino que sus probabilidades sean interpretables.

Sobre esa base se aplican dos tecnicas de calibracion post-hoc: temperature scaling sobre el conjunto de desarrollo (T = 1,20) y un umbral de abstencion por prediccion conforme dividida (tau_97 = 0,61). El resultado es un clasificador que puede abstenerse de forma determinista cuando la confianza no alcanza el umbral, lo que permite integrarlo en cascadas con garantias estadisticas de cobertura. El entrenamiento se ejecuto en Berzelius Hopper (H200) de NAISS. La inferencia es de un solo paso forward: se leen los logits de los tokens correspondientes a las letras A-J y se normalizan con la temperatura calibrada.

## Capacidades

- Clasificacion de decisiones administrativas suecas en formato de opcion multiple (hasta 10 opciones, letras A-J).
- Salida de probabilidades calibradas por clase (ECE 0,0104), apta para umbrales de decision y absteccion.
- Absteccion conforme: rechaza casos ambiguos por debajo del umbral tau_97 = 0,61 para derivacion a humano.
- Razonamiento contrafactual: 93,0 % en tareas WhatIf segun la model card.
- Fusión con recuperacion de precedentes: se puede combinar con kNN sobre el encoder `sv-embed-saga-v2` (512 dimensiones, <2 ms) para aumentar precision y aportar casos citables (praxis).
- Uso como juez de recompensa calibrado (CascadeRLJudge) en post-entrenamiento RLVR de LLM suecos, con puerta de calibracion ECE <= 0,05.
- Enrutamiento agentico determinista: sustituye el enrutamiento fragil por JSON tool-calling por probabilidades calibradas de un solo paso.
- Capacidad multilingue limitada al sueco; no se documentan capacidades de vision, audio ni tool calling nativo.

## Casos de uso

- Triage de expedientes en administracion publica: el modelo recibe el estado del caso y una pregunta con opciones y devuelve la alternativa mas probable con probabilidad calibrada, lo que permite separar casos rutinarios (precision del 98 % en CSN Studiemedel y 98,5 % en Förvaltning Nasta Steg) de los que requieren revision.
- Segunda capa de una cascada conforme: como Tier-1 del stack NAISS, procesa el 55,3 % del trafico a unos 80 ms y deriva los casos dificiles al Tier-2 (Gemma-4-31B) o a un humano, logrando un 96,58 % de precision automatizada con 97,88 % de cobertura.
- Apoyo a la decision con absteccion obligatoria: en flujos donde la ley exige supervision humana, el umbral tau_97 = 0,61 garantiza que solo se automaticen decisiones con confianza suficiente, y el 2,1 % restante se enruta a funcionarios.
- Recuperacion de precedentes para explicabilidad: combinado con el indice kNN de `sv-embed-saga-v2`, el modelo devuelve junto a la decision casos de praxis citables, lo que facilita la motivacion juridica de la resolucion (94,69 SDB, 86,11 % Macro-F1).
- Juez de recompensa en post-entrenamiento: con su calibracion ECE <= 0,05, sirve como evaluador determinista en pipelines RLVR para ajustar LLM suecos, reduciendo el ruido de recompensas mal calibradas.
- Enrutamiento determinista en agentes: en lugar de pedir al LLM que emita JSON de tool-routing, el sistema consulta a este modelo la probabilidad de cada ruta y aplica un umbral, lo que elimina fallos de parseo y hace el enrutamiento reproducible.
- Despliegue en portatil o edge: al ser un adaptador de 82 MB mas un indice de precedentes de 43 MB, cabe en un portatil (el autor lo entreno parcialmente en un MacBook Pro M5) y permite inferencia local sin conexion ni APIs externas.
- Auditoria y control de calidad interno: el modelo puede re-clasificar muestras historicas de decisiones para detectar inconsistencias entre agencias (por ejemplo, el bajo 47,1 % en ONH Overklagande senala un area donde el modelo no es fiable y conviene revision manual).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SwedishDecisionBench v1 (held-out, n = 5.949):

| Metrica | Ting-qwen35-4b-v1 | Qwen3.5-4B zero-shot |
|---|---|---|
| SDB Score | 94,30 (#1 de 20 modelos) | No disponible |
| Precision held-out | 95,16 % | 62,46 % |
| Expected Calibration Error (ECE) | 0,0104 | 0,0827 |
| Macro-F1 | 85,66 % | No disponible |
| Selective accuracy @ 90 % cobertura | 98,60 % | No disponible |
| WhatIf (contrafactuales) | 93,0 % | No disponible |

Precision held-out por agencia:

| CSN Studiemedel | Förvaltning Nasta Steg | ÖKS Overklagande | ÖNH Overklagande | Skolinspektionen Tillsyn |
| :---: | :---: | :---: | :---: | :---: |
| 98,0 % | 98,5 % | 88,2 % | 47,1 % | 87,9 % |

Cascada conforme de tres niveles (Tier-0 SagaEmbed, Tier-1 este modelo, Tier-2 Gemma-4-31B, absteccion humana): precision automatizada 96,58 %, cobertura 97,88 % (36,59 % Tier-0, 55,27 % Tier-1, 6,02 % Tier-2, 2,12 % absteccion), latencia media 111,1 ms. Fusion con precedentes kNN: 94,69 SDB, 86,11 % Macro-F1, ECE 0,0070 y +9,8 pp en ÖNH.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8-9 GB en BF16 para el modelo base de 4B mas el adaptador (los pesos del adaptador son 82 MB). En cuantizacion de 4 bits del base, alrededor de 2,5-3 GB.
- GPU recomendadas: H200 (entorno de entrenamiento, Berzelius Hopper); para inferencia, cualquier GPU con 8-10 GB o mas, como A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4070, RTX 4090 o superiores en BF16; en GPUs de 6-8 GB requiere cuantizar el base.
- Opciones de despliegue: transformers + PEFT (referencia oficial), vLLM o TGI con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusionan los pesos y se convierten a GGUF. El indice de precedentes (43 MB) puede servirse con FAISS o similar.
- Latencia y throughput: aproximadamente 80 ms por decision en el Tier-1 de la cascada segun la model card; la cascada completa promedia 111,1 ms. La cabeza de embeddings Tier-0 opera por debajo de 10 ms y el kNN de precedentes por debajo de 2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SDB | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ting-qwen35-4b-v1 (este) | 4B base + LoRA | 2.048 tokens en prompt de referencia | 95,16 % | 0,0104 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B zero-shot | 4B | No disponible | 62,46 % | 0,0827 | No disponible | Hugging Face |
| sv-decision-gemma4-31b (Tier-2 NAISS) | 31B | No disponible | Macro-F1 85,88 % (#1 standalone) | No disponible | No disponible | Hugging Face |
| SagaEmbed Tier-0 (encoder) | No disponible | No aplica | 36,6 % del trafico resuelto | No disponible | No disponible | Hugging Face |

La comparacion directa mas informativa es contra su propio modelo base sin ajustar, que pierde 32,7 puntos de precision y multiplica por ocho el error de calibracion. Frente al Tier-2 de 31B, este modelo de 4B es mucho mas rapido (80 ms frente a 650 ms) y suficiente para el 55 % del trafico, aunque el 31B lidera en Macro-F1 standalone sobre los casos de apelacion mas dificiles.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en sueco; no se ha validado su comportamiento en otros idiomas y su tokenizador y prompt estan disenados para texto administrativo sueco.
- Rendimiento muy desigual por agencia: 47,1 % en ÖNH Overklagande frente a 98,5 % en Förvaltning Nasta Steg. No debe usarse como unica senal en dominios de apelacion sin revision humana.
- Es un clasificador de opcion multiple, no un generador de texto libre: no se debe esperar redaccion de resoluciones, resumenes ni explicaciones; la salida es una letra y su distribucion de probabilidad.
- Riesgo de alucinacion estructural bajo en el formato cerrado, pero puede asignar alta confianza a opciones incorrectas en casos fuera de distribucion; el umbral de absteccion mitiga pero no elimina este riesgo.
- La calibracion (T = 1,20, tau_97 = 0,61) es especifica del conjunto de desarrollo y del benchmark; si se cambia el prompt, el formato o la poblacion, hay que recalibrar antes de confiar en las probabilidades.
- Entrenado sobre datos filtrados por cumplimiento que excluyen `jo_tillsyn`, `COURTS` y datos personales; no cubre por tanto esos dominios y puede no generalizar a ellos.
- Licencia Apache 2.0 permisiva para uso comercial, pero el despliegue en administracion publica exige evaluacion de conformidad, supervision humana y auditoria de sesgos por agencia.
- El modelo base Qwen3.5-4B tiene su propia licencia y condiciones que deben verificarse por separado; la model card no detalla restricciones adicionales del base.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios y validacion externa practicamente inexistente, lo que aumenta el riesgo de bugs no documentados en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Encoder de embeddings sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo Tier-2 de la cascada: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Paper completo (referenciado en la model card): `paper/paper.pdf` dentro del repositorio del modelo
- NAISS (National Academic Infrastructure for Supercomputing in Sweden): no se proporciona URL en la informacion disponible
