# ebisen1444/trap-qwen3-1.7b-tone-sft

## Resumen

trap-qwen3-1.7b-tone-sft es un adaptador LoRA (QLoRA) de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-1.7B-Base, publicado por el usuario ebisen1444. No se trata de un modelo completo, sino de un adaptador PEFT que debe cargarse junto con el modelo base de Qwen para funcionar. Su objetivo es especializar un modelo pequeno de 1.700 millones de parametros en la resolucion de tareas deterministas de informatica teorica: trazas de ejecucion de maquinas de Turing, combinadores SKI y codigos de Hamming (7,4), ademas de un tono conversacional cortes en japones.

El adaptador se entrena con 2.420 ejemplos que combinan trazas paso a paso de ciencias de la computacion (1.880 filas), un subconjunto en japones del dataset Aya de Cohere y pares de respuestas estandar de un dataset propio de tono. La relevancia actual radica en que demuestra como un ajuste fino ligero (r=16, alpha=32, tres epocas, 456 pasos sobre una Tesla T4) puede transformar un modelo base que falla por completo en tareas de computacion determinista (0/15) en uno que resuelve el 73,3 % (11/15) de un benchmark especifico.

El modelo esta pensado para experimentacion e investigacion en tecnicas de QLoRA aplicadas a razonamiento simbolico y generacion de trazas paso a paso, no como un asistente generalista. Su licencia Apache-2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B) + adaptador LoRA/QLoRA |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | entrenamiento QLoRA (cuantizacion del base en 4 bits); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-1.7B-Base, un transformer decoder-only de 1.700 millones de parametros. El ajuste se realiza mediante QLoRA con rango r=16 y alpha=32, usando las librerias TRL y Unsloth. El entrenamiento consistio en 3 epocas, 456 pasos sobre una GPU Tesla T4, con un dataset de 2.420 ejemplos compuesto por trazas deterministas de pasos de ciencias de la computacion (stage1_cs_sft.jsonl, 1.880 filas), un subconjunto educado en japones del dataset CohereLabs/aya_dataset (Apache-2.0) y respuestas de tipo "standard" de un fichero de pares de tono (tone_dpo_pairs.jsonl).

La innovacion principal no esta en la arquitectura, sino en el enfoque de datos: entrenar al modelo para producir trazas de ejecucion paso a paso de maquinas de Turing, reducciones de combinadores SKI y codificacion/decodificacion de codigos de Hamming (7,4). El benchmark de evaluacion (cs_benchmark_15.json) incluye tareas no vistas de decodificacion Hamming, lo que sugiere cierta capacidad de generalizacion dentro del dominio. El adaptador esta etiquetado con las tags turing-machine, ski-combinator y hamming-code, que describen sus dominios objetivo.

## Capacidades

- Generacion de texto conversacional en japones con un tono educado (derivado del subconjunto japones de Aya y de los pares de tono).
- Ejecucion simulada paso a paso de maquinas de Turing (4/5 en el benchmark).
- Reduccion de expresiones con combinadores SKI (3/5 en el benchmark).
- Codificacion y decodificacion de codigos de Hamming (7,4), incluida la decodificacion de casos no vistos (4/4 en decodificacion no vista).
- Generacion de trazas deterministas de ciencias de la computacion con terminacion limpia: 15/15 paradas correctas con el token EOS `<|endoftext|>`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: limitado al dominio de trazas deterministas entrenado; no se documenta un modo agente general.
- Capacidades multilingues: solo japones declarado; el modelo base Qwen3 soporta mas idiomas, pero el adaptador no los cubre explicitamente.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Ensenanza de maquinas de Turing: el modelo puede generar trazas paso a paso de la ejecucion de una maquina de Turing sobre una cinta de entrada, util para materiales docentes o para verificar ejercicios de teoria de la computacion.
- Practica de calculo lambda y combinadores SKI: sirve para mostrar reducciones paso a paso de expresiones SKI, adecuado en cursos de programacion funcional o logica matematica.
- Generacion de ejemplos de codigos de Hamming: puede producir ejercicios de codificacion y decodificacion Hamming (7,4) con correccion de errores, util en asignaturas de teoria de la informacion.
- Verificacion de trazas deterministas en pipelines educativos: al terminar de forma limpia con EOS en el 100 % de los casos del benchmark, puede integrarse en un sistema de generacion y correccion automatica de ejercicios con validacion posterior.
- Asistente conversacional en japones de tono cortes: el adaptador incorpora respuestas de tono educado, por lo que puede emplearse en prototipos de atencion en japones dentro de dominios acotados.
- Investigacion en QLoRA: sirve como caso de estudio reproducible de como un ajuste ligero sobre una T4 mejora de 0/15 a 11/15 en un benchmark de dominio, util para experimentos de eficiencia de ajuste.
- Generacion de datos sinteticos de trazas: puede usarse para producir trazas etiquetadas que alimenten otros entrenamientos o evaluaciones de razonamiento simbolico.

## Benchmarks y rendimiento

Evaluacion sobre cs_benchmark_15.json (15 tareas) en Tesla T4, segun la model card:

| Modelo | Aciertos | Porcentaje | Paradas EOS limpias |
|---|---|---|---|
| Qwen/Qwen3-1.7B-Base | 0/15 | 0,0 % | no disponible |
| Stage 1 SFT (este adaptador) | 11/15 | 73,3 % | 15/15 |

Desglose por dominio del adaptador SFT:

| Dominio | Resultado |
|---|---|
| Maquina de Turing | 4/5 |
| Combinadores SKI | 3/5 |
| Hamming (7,4) | 4/5 (incluye 4/4 en decodificacion no vista) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB (tamano del repositorio); debe cargarse junto con el modelo base Qwen3-1.7B, que anade varios GB en funcion de la precision.
- VRAM estimada para inferencia: el modelo base de 1.700 millones de parametros ocupa en torno a 3,4 GB en FP16 y aproximadamente 1 GB en cuantizacion de 4 bits, mas el overhead del adaptador y del contexto.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090; tambien en A100 y H100 para despliegues de mayor throughput. El entrenamiento se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre el modelo base; para servir en produccion pueden usarse vLLM o TGI con soporte de adaptadores LoRA, o fusionar el adaptador en el modelo base y exportar a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trap-qwen3-1.7b-tone-sft | 1,7 B (base) + adaptador LoRA | no disponible | SFT QLoRA en trazas de CS y japones | Apache-2.0 | Hugging Face (16 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,7 B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Adaptadores SFT de dominio comparables | variable | no disponible | Ajuste ligero sobre modelos pequenos | variable | no disponible |

La comparativa directa con otros adaptadores especializados en razonamiento simbolico no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el propio modelo base, sobre el que este adaptador mejora de 0/15 a 11/15 en el benchmark de dominio.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-1.7B-Base y la libreria peft; no funciona de forma aislada.
- El benchmark de evaluacion es muy pequeno (15 tareas) y de dominio especifico; el 73,3 % no es extrapolable a tareas generales.
- El rendimiento en combinadores SKI es el mas bajo (3/5), lo que indica fragilidad en ese subdominio.
- El adaptador esta entrenado principalmente en japones y en trazas de ciencias de la computacion; su comportamiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en trazas fuera de los dominios entrenados (Turing, SKI, Hamming); no se documentan salvaguardas.
- Sesgos conocidos: no disponible en la informacion proporcionada; el subconjunto de Aya en japones puede introducir sesgos propios del dataset.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3 y de los datasets empleados (Aya es Apache-2.0).
- El modelo es muy reciente (creado en diciembre de 2026) y tiene solo 16 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- No se documentan la longitud de contexto efectiva ni las cuantizaciones de inferencia recomendadas; conviene validar el comportamiento antes de usarlo en produccion.
- El autor no publica detalles sobre RLHF/DPO posteriores; el fichero tone_dpo_pairs.jsonl sugiere una etapa de preferencias, pero no se describe su aplicacion en este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/ebisen1444/trap-qwen3-1.7b-tone-data
- Dataset Aya (CohereLabs): https://huggingface.co/datasets/CohereLabs/aya_dataset
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
