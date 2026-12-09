# crazyizzy/architectural-callusing-zig-3b

## Resumen

Architectural Callusing es un framework de aprendizaje por refuerzo e inferencia desarrollado por Islam Ajlan (usuario crazyizzy) que se distribuye como un adaptador LoRA sobre Qwen/Qwen2.5-Coder-3B-Instruct. Su objetivo es trasladar modos de fallo recurrentes del compilador de Zig y de errores de memoria fuera de rango (OOM) a defensas estructurales deterministas y adaptadores LoRA compactos, combinando un planificador de 0,5B con compuerta de entropia y un constructor/critico de 3B. El modelo esta orientado exclusivamente a la generacion de codigo en Zig para programacion de sistemas, un nicho muy concreto dentro de la generacion de codigo.

La relevancia del proyecto reside en su enfoque metodologico: en lugar de perseguir mejoras de Pass@1, el entrenamiento con GRPO penalizado por longitud optimiza la calidad estructural del codigo generado (medida por una funcion verificadora J(s_T)) manteniendo el mismo ratio de acierto que el modelo base. Los resultados publicados en la model card son, sin embargo, muy limitados: el Pass@1 se mantiene en el 20,0% en las tres configuraciones evaluadas (zero-shot, bucle multi-turno sin entrenar y version callused), mientras que la puntuacion media del verificador sube de 0,200 a 0,300 (+50,0%) y los tokens medios por tarea bajan un 4,2%.

El modelo tiene cero descargas y cero likes en el momento de la consulta, se publico el 9 de diciembre de 2026 y se distribuye con licencia Apache 2.0. Se trata, por tanto, de un artefacto de investigacion reciente y sin validacion externa, cuya utilidad practica debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct) con adaptador LoRA; framework con planificador de 0,5B con compuerta de entropia y constructor/critico de 3B |
| Parametros totales | 3B en el modelo base; adaptador LoRA de tamano no disponible; planificador adicional de 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Codigo (segun la model card, language: code); idioma natural no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (adaptador LoRA sobre el modelo base; formato de publicacion no especificado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3B parametros, sobre el que se aplica un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) con penalizacion de longitud. El framework completo, denominado Architectural Callusing, descompone la tarea en dos roles: un planificador de 0,5B con compuerta de entropia que decide la estructura de la solucion y un constructor/critico de 3B que genera y evalua el codigo. El entrenamiento combina SFT con GRPO penalizado por longitud (la configuracion v2 de la ablacion), y la funcion de recompensa se basa en un verificador J(s_T) que puntua la calidad estructural del codigo Zig generado.

La innovacion declarada es el traslado de fallos recurrentes del compilador de Zig y de errores OOM a defensas estructurales deterministas, de modo que el modelo no dependa solo del ajuste fino para evitar patrones de codigo que rompen la compilacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO mas alla del esquema SFT + GRPO descrito.

## Capacidades

- Generacion de codigo en Zig orientada a programacion de sistemas, con enfasis en codigo sin fugas de memoria (zero-leak) y en evitar fallos de compilacion y OOM.
- Planificacion estructural en dos etapas mediante el planificador de 0,5B con compuerta de entropia y el constructor/critico de 3B.
- Razonamiento multi-turno dentro del bucle de construccion y critica (la configuracion v1 sin entrenar ya emplea bucle multi-turno).
- Evaluacion y critica del propio codigo generado mediante la funcion verificadora J(s_T).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el bucle constructor/critico, sin datos adicionales.
- Capacidades multilingues: limitadas a codigo; idiomas naturales no disponibles.
- Capacidades especiales: entrenamiento con GRPO penalizado por longitud y verificador estructural; no se mencionan modos de pensamiento, vision ni audio.

## Casos de uso

- Generacion de drivers y modulos de bajo nivel en Zig: el modelo se entrena especificamente para codigo de sistemas sin fugas de memoria, por lo que encaja en la escritura de componentes con gestion manual de memoria y asignadores explicitos.
- Revision automatizada de codigo Zig en CI: el critico de 3B puede puntuar fragmentos con la funcion verificadora J(s_T) y detectar patrones propensos a fallos de compilacion antes del merge.
- Migracion de codigo C a Zig: el enfasis en defensas estructurales contra OOM y errores de compilador resulta util al traducir construcciones con gestion manual de memoria.
- Asistencia en entornos de build con Zig 0.14: el benchmark de referencia del autor es el Zig 0.14 Systems Benchmark, de modo que el modelo esta alineado con esa version del compilador.
- Prototipado de utilidades de linea de comandos y herramientas de sistema: el modelo base Qwen2.5-Coder-3B-Instruct aporta generacion de codigo general, y el adaptador anade el sesgo hacia Zig.
- Investigacion en RL para generacion de codigo: el framework sirve como banco de pruebas reproducible para estudiar GRPO con penalizacion de longitud y recompensas basadas en verificadores estructurales.
- Despliegue en hardware modesto: al partir de un modelo de 3B, es viable en GPU de consumo, lo que facilita su uso en estaciones de trabajo de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados de la ablacion retenida publicados por el autor sobre el Zig 0.14 Systems Benchmark:

| Configuracion | Pass@1 | Puntuacion media del verificador J(s_T) | Tokens medios por tarea |
|---|---|---|---|
| Zero-shot base (Qwen2.5-Coder-3B) | 20,0% | 0,200 | 270,4 |
| v1 bucle sin entrenar multi-turno | 20,0% | 0,200 | 838,8 |
| v2 callused (SFT + GRPO con penalizacion de longitud) | 20,0% | 0,300 (+50,0%) | 803,8 (-4,2%) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3B en FP16 se situa en torno a 6-8 GB, y en cuantizaciones de 4 bits en torno a 2-3 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; por tamano, una RTX 4090 o una A100/H100 cubren de sobra el modelo base de 3B, pero no hay recomendaciones del autor.
- Cabe en GPU de consumo: si, por el tamano del modelo base (3B); modelos concretos no confirmados por el autor.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA sobre Qwen2.5-Coder-3B-Instruct, es compatible en principio con el ecosistema habitual de transformers y PEFT, pero no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (Zig 0.14) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Architectural Callusing Zig 3B (este modelo) | 3B + LoRA + planificador 0,5B | No disponible | 20,0% | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | No disponible en la informacion | 20,0% | Apache 2.0 | Ampliamente disponible |
| Alternativas de generacion de codigo de ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos es frente al modelo base, que obtiene el mismo Pass@1 pero una puntuacion de verificador inferior (0,200 frente a 0,300). No se dispone de datos de otros modelos de codigo en el benchmark Zig 0.14 del autor.

## Limitaciones y advertencias

- Pass@1 sin mejora: las tres configuraciones evaluadas obtienen un 20,0%, por lo que el entrenamiento no incrementa la tasa de acierto, solo la puntuacion estructural del verificador.
- Evaluacion muy limitada: la ablacion se realiza sobre un unico benchmark propietario del autor (Zig 0.14 Systems Benchmark) y sin validacion externa.
- Cero adopcion: el modelo tiene 0 descargas y 0 likes, sin evidencia de uso en produccion ni replicaciones independientes.
- Nicho extremadamente estrecho: solo cubre codigo Zig; no se documentan capacidades en otros lenguajes ni en lenguaje natural.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado; como modelo de codigo, puede generar APIs o construcciones de Zig inexistentes o incompatibles con la version del compilador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta condiciones adicionales sobre el adaptador ni sobre el planificador.
- Caveat para produccion: la ausencia de datos sobre contexto, cuantizacion, formato de pesos y despliegue impide garantizar su integracion en pipelines sin pruebas propias.
- El DOI del paper aparece como marcador de posicion en la model card, por lo que la publicacion formal no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crazyizzy/architectural-callusing-zig-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Paper y DOI oficial: https://doi.org__ (marcador de posicion en la model card, no verificado)
