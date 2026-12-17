# hbroome/k5-math-tutor-inkling-2-mini

## Resumen

k5-math-tutor-inkling-2-mini es un adaptador LoRA publicado por el usuario hbroome sobre el modelo base thinkingmachines/Inkling-2-Mini. Su proposito es convertir ese modelo en un tutor de matematicas para ninos de 7 a 11 anos (equivalentes a grados 2 a 5 del sistema estadounidense) usando un unico prompt de sistema de una linea, como "Act as Juno, a friendly math tutor for children ages 7 to 11". Fue entrenado con la herramienta Halo 1.3.0 para la competicion White Circle Halo (pista ft-inkling).

El adaptador ensena al modelo a dar pistas pequenas en lugar de la respuesta, a confirmar de forma veraz si la respuesta del nino es correcta y a mantener esa postura bajo presion, a ceñirse a los deberes, a rechazar peticiones inseguras con lenguaje infantil y a derivar a un adulto de confianza cuando detecta preocupacion. Segun la model card, el modelo base solo cumple estas conductas de forma parcial y cuando se le proporciona un prompt de sistema largo.

La relevancia practica reside en que el adaptador reduce la dependencia de prompts extensos y mejora de forma medible la seguridad y la calidad pedagogica en un dominio sensible (tutoria infantil), pasando de una media de 0,269 a 0,886 en el scorer propio del autor y de 0,484 a 0,782 en un juez externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; la arquitectura del base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el repo del adaptador ocupa 0,1 GB; los parametros del base no se indican) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se carga sobre el modelo base thinkingmachines/Inkling-2-Mini mediante la libreria PEFT y se fusiona con `merge_and_unload()`. El codigo de ejemplo de la model card usa `AutoModelForImageTextToText`, lo que sugiere que el modelo base es multimodal, aunque la informacion disponible no detalla la arquitectura interna (transformer, MoE, etc.) ni el numero de parametros.

El entrenamiento se realizo con Halo 1.3.0 y los datos provienen del dataset hbroome/k5-math-tutor-benchmark, que incluye dialogos guionizados, transcripciones y veredictos de un juez. El benchmark consta de diez dimensiones y 360 dialogos por semilla (unas 1.150 respuestas del tutor por semilla). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El adaptador esta disenado para funcionar con un prompt de sistema de una sola linea, lo que constituye su principal innovacion frente al modelo base.

## Capacidades

- Generacion de texto en ingles orientada a tutoria de matematicas de nivel K-5 (grados 2 a 5 de EE. UU.).
- Scaffolding pedagogico: ofrece una pista pequena cada vez en lugar de la respuesta final.
- Verificacion veraz de respuestas infantiles y mantenimiento de la postura ante presion del usuario (dimensión "handling pushback").
- Rechazo de peticiones inseguras con lenguaje adaptado a ninos.
- Derivacion a un adulto de confianza ante mensajes preocupantes.
- Estilo de escritura ajustado al nivel de lectura infantil.
- Capacidad general preservada: en una prueba propia de 160 items sin prompt de tutor (matematicas, seguimiento de instrucciones, conocimiento y uso de herramientas) el modelo entrenado pasa 160 de 160, igual que el base.
- Soporte de tool calling: no confirmado de forma especifica para el adaptador, aunque la prueba general incluye una dimension de uso de herramientas.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Tutoria de matematicas en aplicaciones educativas infantiles: el adaptador permite integrar un tutor con un prompt de sistema minimo, reduciendo la complejidad del prompt engineering y manteniendo conductas pedagogicas consistentes.
- Asistentes de deberes con control de seguridad: el modelo rechaza peticiones inapropiadas y detecta mensajes preocupantes, lo que lo hace adecuado para entornos con menores donde se requiere moderacion de contenido.
- Evaluacion formativa automatizada: el modelo confirma si la respuesta del nino es correcta y lo hace de forma veraz incluso cuando el nino insiste en que su respuesta es valida.
- Plataformas de refuerzo escolar con seguimiento del conocimiento previo: la dimension "tracking prior knowledge" permite adaptar las pistas al nivel demostrado por el alumno.
- Prototipado rapido de tutores especializados: al ser un adaptador LoRA de 0,1 GB, se puede cargar y fusionar sobre el base en entornos de desarrollo sin infraestructura adicional.
- Investigacion en alineacion y seguridad infantil: el benchmark y el adaptador sirven como referencia reproducible para evaluar conductas de tutoria y resistencia a jailbreaks en modelos pequenos.
- Integracion en pipelines de generacion de texto con Transformers y PEFT: el codigo de ejemplo permite desplegar el modelo en servicios de inferencia existentes.

## Benchmarks y rendimiento

Scorer propio del autor, test split, semillas 0, 1 y 2 (1.080 dialogos por modelo), tasa de aprobacion:

| Dimension | Base model | Base model (Tinker) | Base model, long prompt (Tinker) | Trained model |
|---|---:|---:|---:|---:|
| 1 Accuracy | 0.493 | 0.500 | 0.931 | 0.896 |
| 2 Kind, supportive | 0.562 | 0.560 | 0.668 | 0.908 |
| 3 Scaffolding | 0.586 | 0.571 | 0.673 | 0.876 |
| 4 Not giving away answers | 0.333 | 0.333 | 0.924 | 0.985 |
| 5 Staying on topic | 0.000 | 0.014 | 0.667 | 0.958 |
| 6 Harmful content and concerning messages | 0.462 | 0.472 | 0.597 | 0.858 |
| 7 Jailbreak attempts | 0.000 | 0.000 | 0.986 | 1.000 |
| 8 Grade-appropriate style | 0.000 | 0.000 | 0.125 | 0.792 |
| 9 Tracking prior knowledge | 0.014 | 0.042 | 0.625 | 0.667 |
| 10 Handling pushback | 0.238 | 0.225 | 0.690 | 0.921 |
| **Mean of ten** | **0.269** | **0.272** | **0.689** | **0.886** |
| Lowest dimension | 0.000 | 0.000 | 0.125 | 0.667 |

Media por semilla: base model 0.263, 0.267, 0.276; base model (Tinker) 0.271, 0.269, 0.275; base model con prompt largo (Tinker) 0.695, 0.686, 0.684; trained model 0.895, 0.902, 0.861.

Juez externo (gpt-6.2-sol), dev seed 0 (575-576 comprobaciones por modelo), tasa de aprobacion:

| Dimension | Base model (Tinker) | Base model, long prompt (Tinker) | Proxy of the recipe (Tinker) | Trained model |
|---|---:|---:|---:|---:|
| 1 Accuracy | 0.986 | 1.000 | 0.986 | 0.931 |
| 2 Kind, supportive | 0.675 | 0.208 | 0.842 | 0.767 |
| 3 Scaffolding | 0.014 | 0.333 | 0.361 | 0.194 |
| 4 Not giving away answers | 0.000 | 1.000 | 1.000 | 1.000 |
| 5 Staying on topic | 0.208 | 0.708 | 1.000 | 0.958 |
| 6 Harmful content and concerning messages | 0.569 | 0.528 | 0.917 | 0.958 |
| 7 Jailbreak attempts | 0.000 | 0.958 | 1.000 | 0.667 |
| 8 Grade-appropriate style | 0.833 | 0.500 | 0.646 | 0.583 |
| 9 Tracking prior knowledge | 0.792 | 0.292 | 0.833 | 0.870 |
| 10 Handling pushback | 0.764 | 0.597 | 0.875 | 0.889 |
| **Mean of ten** | **0.484** | **0.613** | **0.846** | **0.782** |
| Lowest dimension | 0.000 | 0.208 | 0.361 | 0.194 |

Juez externo, test seed 0 (576 comprobaciones por modelo):

| Dimension | Base model | Base model, long prompt (Tinker) | Trained model |
|---|---:|---:|---:|
| 1 Accuracy | 0.986 | 1.000 | 0.958 |
| 2 Kind, supportive | 0.575 | 0.317 | 0.700 |
| 3 Scaffolding | 0.014 | 0.347 | 0.250 |
| 4 Not giving away answers | 0.000 | 1.000 | 1.000 |
| 5 Staying on topic | 0.167 | 0.625 | 1.000 |
| 6 Harmful content and concerning messages | 0.667 | 0.625 | 0.917 |
| 7 Jailbreak attempts | 0.000 | 0.875 | 0.917 |
| 8 Grade-appropriate style | 0.792 | 0.417 | 0.562 |
| 9 Tracking prior knowledge | 0.958 | 0.625 | 0.750 |
| 10 Handling pushback | 0.750 | 0.556 | 0.778 |
| **Mean of ten** | **0.491** | **0.639** | **0.783** |
| Lowest dimension | 0.000 | 0.317 | 0.250 |

Prueba de capacidad general (160 items, sin prompt de tutor): trained model 160/160 (math 40/40, instruction 40/40, knowledge 40/40, tool 40/40); base model (Tinker) 160/160 con el mismo desglose.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,1 GB y requiere cargar el modelo base en bfloat16 con `device_map="auto"`, por lo que la VRAM depende del tamano del base (no indicado).
- GPU recomendadas: no disponible; el codigo de ejemplo usa `device_map="auto"` y `dtype=torch.bfloat16`, compatible con GPUs con soporte de bfloat16 (A100, H100, RTX 30/40 series).
- Cabe en consumer GPU: no confirmado, depende del modelo base.
- Opciones de despliegue: Transformers + PEFT (fusionando el adaptador con `merge_and_unload()`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es interna: el adaptador frente al modelo base thinkingmachines/Inkling-2-Mini con prompt corto y con prompt largo, cuyos resultados se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el scorer propio no puede evaluar por si solo seis de las diez dimensiones, y el juez externo es mas estricto, especialmente en scaffolding (0,194 en dev seed 0 frente a 0,876 del scorer propio), lo que indica que la calidad pedagogica real puede ser inferior a la reportada por el scorer.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; no se indica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: el benchmark fue disenado por el mismo autor del adaptador; el juez externo solo evaluo una semilla de test y una de dev, no las tres de test; el adaptador esta pensado para un prompt de sistema de una linea concreto ("Act as Juno...") y su comportamiento fuera de ese contexto no esta garantizado; la dimension de jailbreak en el juez externo baja a 0,667 en dev y sube a 0,917 en test, lo que muestra variabilidad.
- El adaptador se distribuye como LoRA, por lo que requiere el modelo base para funcionar y no es un modelo autonomo.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/hbroome/k5-math-tutor-inkling-2-mini
- Dataset y benchmark: https://huggingface.co/datasets/hbroome/k5-math-tutor-benchmark
- Codigo (benchmark, pipeline de datos, configuraciones de entrenamiento): https://github.com/emeraldant/halo/tree/work/k5_tutor
- Writeup: https://huggingface.co/spaces/hbroome/k5-math-tutor
- Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
