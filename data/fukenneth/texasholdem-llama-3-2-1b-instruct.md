# fukenneth/TexasHoldEm-Llama-3.2-1B-Instruct

## Resumen

TexasHoldEm-Llama-3.2-1B-Instruct es un ajuste fino (fine-tuning) del modelo base meta-llama/Llama-3.2-1B-Instruct realizado por el usuario fukenneth, orientado a la toma de decisiones en partidas de póker Texas Hold'em. El modelo parte de la arquitectura Llama 3.2 de 1.000 millones de parámetros de Meta y se especializa mediante LoRA en la evaluacion de situaciones preflop y postflop del juego.

El ajuste se ha realizado sobre el dataset PokerBench (RZ412/PokerBench), con 60.000 muestras preflop y 50.000 postflop, utilizando la libreria unsloth-mlx. La relevancia de este modelo radica en que demuestra como un modelo pequeno de 1B parámetros, tras un ajuste LoRA selectivo, puede mejorar drasticamente su rendimiento en una tarea de dominio especifico: pasa del 7% al 83% de acierto en preflop y del 13% al 55% en postflop segun la evaluacion del autor.

Se trata de un modelo de nicho, con muy pocas descargas (17) y sin likes, publicado bajo licencia llama3.2. Su interes principal es como ejemplo de especializacion eficiente de modelos pequenos para dominios concretos, mas que como herramienta de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.000 millones (modelo base Llama 3.2 1B Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 1B soporta 128k tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del base Llama 3.2: ingles principalmente, con soporte multilingue oficial) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Metodo de ajuste | LoRA (r=32, alpha=64, target_modules: q_proj, k_proj, v_proj, o_proj) |
| Dataset de entrenamiento | RZ412/PokerBench (60k preflop + 50k postflop) |
| Tamano del repo | 2.5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B Instruct, con atencion por grupos (GQA) y las innovaciones propias de la familia Llama 3.2 de Meta. El ajuste se realizo mediante LoRA con rango 32, alpha 64 y modulos objetivo q_proj, k_proj, v_proj y o_proj, aplicado con la herramienta unsloth-mlx (implementacion optimizada de Unsloth para el framework MLX de Apple Silicon).

El entrenamiento se llevo a cabo sobre el dataset PokerBench, compuesto por 60.000 muestras de situaciones preflop y 50.000 de situaciones postflop. No se especifica en la model card el numero total de tokens, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO adicionales. Tampoco se detalla si el ajuste LoRA se fusiono con los pesos base o se distribuye como adaptador separado, aunque el tamano del repo (2.5 GB) y la etiqueta safetensors sugieren pesos completos o adaptador empaquetado.

## Capacidades

- Generacion de texto general heredada del base Llama 3.2 1B Instruct.
- Toma de decisiones especificas en póker Texas Hold'em: evaluacion de situaciones preflop (83% de acierto) y postflop (55% de acierto) segun PokerBench.
- Razonamiento de dominio limitado al contexto de juego de póker.
- Capacidad de seguir instrucciones (heredada del base Instruct).
- Soporte de conversacion multi-turno (heredado del base).
- Capacidades multilingues del base Llama 3.2 (no verificadas tras el ajuste).
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido.

## Casos de uso

- Analisis de manos preflop: el modelo puede recibir una representacion textual de la mano inicial (cartas propias, posicion, stack, acciones previas) y devolver una recomendacion de accion (fold, call, raise) con un 83% de acierto sobre el conjunto de test de PokerBench.
- Evaluacion de decisiones postflop: en situaciones con cartas comunitarias, el modelo puede asistir en la seleccion de accion con un 55% de acierto, util como segundo criterio o herramienta de analisis en un solver de póker.
- Generacion de datos sinteticos de entrenamiento: al ser un modelo pequeno y especializado, puede utilizarse para etiquetar automaticamente manos en pipelines de generacion de datasets de póker.
- Investigacion sobre especializacion eficiente: sirve como caso de estudio reproducible para evaluar el impacto de LoRA en modelos de 1B sobre tareas de dominio con datasets de ~100k muestras.
- Prototipado en dispositivos con recursos limitados: al ser un modelo de 1B, puede ejecutarse en portatiles o equipos con GPU de consumo para experimentos de investigacion en teoria de juegos.
- Educacion y entrenamiento de jugadores: integrado en una interfaz conversacional, puede explicar por que una accion concreta es mejor en una situacion dada, aunque con las limitaciones de acierto del 55% en postflop.
- Evaluacion comparativa de estrategias: como baseline en experimentos que comparen heuristicas de póker frente a modelos de lenguaje ajustados.

## Benchmarks y rendimiento

Evaluacion sobre los conjuntos de test de PokerBench segun la model card del autor:

| Conjunto | Base Model | Fine-tuned | Mejora |
|---|---|---|---|
| Preflop | 7% | 83% | +76% |
| Postflop | 13% | 55% | +42% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son los de PokerBench proporcionados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 1B en safetensors (fp16/bf16), se requieren aproximadamente 2-3 GB de VRAM; en cuantizacion de 4 bits, alrededor de 1 GB. Estos valores son estimaciones generales, no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutar el modelo en fp16.
- Cabe en GPU de consumo: si, previsiblemente en GPUs como RTX 3060, RTX 4060, RTX 4090 o Apple Silicon (el ajuste se hizo con unsloth-mlx, orientado a MLX en Apple Silicon).
- Opciones de despliegue: no documentadas por el autor. Por formato safetensors y arquitectura Llama, es compatible con vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion) y TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especificamente ajustados para póker Texas Hold'em en la informacion proporcionada. Como referencia generica de la misma categoria (modelos de ~1B para tareas de dominio), se podrian considerar el propio base Llama 3.2 1B Instruct u otros modelos de 1B ajustados, pero no hay datos de benchmarks comparativos disponibles.

| Modelo | Parametros | Contexto | Rendimiento en PokerBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TexasHoldEm-Llama-3.2-1B-Instruct | 1B | no disponible | 83% preflop / 55% postflop | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1B | 128k | 7% preflop / 13% postflop | llama3.2 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al heredar el base Llama 3.2, puede presentar los sesgos tipicos de modelos entrenados con datos web.
- Riesgo de alucinacion: alto en contextos fuera del dominio de póker; el ajuste LoRA puede degradar capacidades generales del base no verificadas en la model card.
- Limitaciones de contexto o idioma: la model card no especifica idiomas soportados tras el ajuste; el dataset PokerBench esta presumiblemente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la politica de uso aceptable de Llama y requisitos de atribucion). Es necesario revisar los terminos completos antes de uso comercial.
- Caveat importante para produccion: el acierto postflop del 55% es insuficiente para uso autonomo en decisiones reales de póker; el modelo debe considerarse una herramienta de asistencia o investigacion, no un oraculo.
- El modelo tiene muy pocas descargas (17) y ningun like, lo que sugiere validacion limitada por parte de la comunidad.
- No se documenta el pipeline de inferencia ni el formato exacto de prompts esperado por el modelo ajustado, lo que dificulta su uso reproducible sin ingenieria inversa.
- El alcance del recuento de parametros no esta verificado por la plataforma; los 1B se infieren del modelo base declarado, no de un conteo directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fukenneth/TexasHoldEm-Llama-3.2-1B-Instruct
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset PokerBench: https://huggingface.co/datasets/RZ412/PokerBench
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Unsloth (herramienta de ajuste): https://github.com/unslothai/unsloth
