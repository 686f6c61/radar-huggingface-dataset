# Nanthasit/sakthai-context-0.5b-tools-sft-v3

## Resumen

SakThai Context 0.5B Tools SFT (v3) es un adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario de Hugging Face Nanthasit dentro de la familia SakThai, orientada al ajuste fino de modelos pequenos para tool calling y function calling en tailandes e ingles. El objetivo es disponer de un modelo de 0,5 mil millones de parametros capaz de emitir llamadas a herramientas estructuradas con calidad suficiente para despliegues en el borde (edge) y entornos con recursos muy limitados.

El modelo se ha entrenado mediante SFT (supervised fine-tuning) sobre el dataset Nanthasit/sakthai-combined-v12, empleando tecnicas LoRA y rsLoRA con la libreria TRL. La model card marca este checkpoint como DEPRECATED dentro de la familia: el autor recomienda en su lugar SakThai Context 0.5B merged v8 (47,6 % en BFCL v3 AST) o, en el segmento de 1,5B y 3B, los adaptadores v7 y los modelos mergeados v8.1 respectivamente. Esta ficha documenta el modelo tal como se distribuye, advirtiendo de su estado obsoleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA/rsLoRA |
| Parametros totales | ~0,5 mil millones en el modelo base; el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene solo pesos del adaptador PEFT; para cuantizar hay que partir del modelo base) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; libreria peft) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. Sobre esa base se ha aplicado un adaptador LoRA combinado con rsLoRA (rank-stabilized LoRA), lo que permite ajustar el comportamiento sin modificar los pesos originales. El entrenamiento se ha realizado con TRL mediante SFT sobre el dataset Nanthasit/sakthai-combined-v12, orientado a ejemplos de conversacion y generacion de llamadas a herramientas en tailandes e ingles.

La innovacion tecnica del checkpoint es estrictamente la especializacion en tool/function calling con un presupuesto de parametros muy reducido; no se documentan en la informacion disponible innovaciones adicionales como decodificacion especulativa, attention lineal u otras tecnicas de inferencia. No se especifican el numero de tokens de entrenamiento ni si hubo etapas posteriores de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Tool calling y function calling: el modelo emite llamadas a funciones estructuradas en el formato esperado por el pipeline de evaluacion del autor.
- Soporte para agentes y razonamiento multi-paso basico, limitado por el tamano de 0,5B.
- Capacidades multilingues restringidas a th y en.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking) en la informacion disponible.

## Casos de uso

- Asistentes de atencion al cliente en tailandes para comercio electronico: el modelo puede gestionar conversaciones multi-turno y delegar acciones como consultar pedidos o cambiar direcciones mediante tool calling, siempre que la ventana de contexto del base Qwen2.5-0.5B sea suficiente para la sesion.
- Automatizacion de tareas internas en entornos con hardware minimo: al ser un adaptador de 0,5B, puede desplegarse en mini-PC o Raspberry Pi para ejecutar agentes ligeros que consulten APIs internas.
- Enrutado de intenciones en chatbots de bajo coste: clasificar la peticion del usuario y emitir la llamada adecuada a microservicios, usando el adaptador como capa de seleccion de herramienta.
- Prototipado rapido de flujos de agentes: desarrolladores que quieran validar un esquema de function calling en tailandes antes de pasar a un modelo mayor pueden usarlo como pieza de pruebas.
- Asistentes de voz embebidos: combinado con un ASR/TTS tailandes y ejecutado en local, el modelo puede gestionar dialogos cortos con invocacion de herramientas.
- Filtros y clasificadores en pipelines de datos: generar etiquetas o llamadas estructuradas para clasificar tickets o correos en produccion a bajo coste.

En todos los casos debe tenerse en cuenta que este checkpoint esta marcado como obsoleto por el autor y que el modelo recomendado para el segmento de 0,5B es 0.5b-merged-v8.

## Benchmarks y rendimiento

Los datos disponibles provienen de la propia model card del autor y corresponden al pipeline de evaluacion interno (BFCL v3 AST y bench-v2). No se han publicado resultados en benchmarks externos como MMLU o HumanEval en la informacion disponible.

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | 30,3 % |
| 1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | 32,3 % |
| 0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | 32,0 % |
| 0.5b-tools-sft-v5 | 0,5B | Adaptador LoRA | 46,2 % | 86,0 % | 35,7 % |
| 0.5b-merged-v9 | 0,5B | Pesos completos | 44,2 % | 83,8 % | 30,7 % |
| 0.5b-merged-v6 | 0,5B | Pesos completos | 43,4 % | 83,6 % | 34,7 % |

No se han publicado resultados especificos para 0.5b-tools-sft-v3 en la informacion disponible. La tabla refleja los datos globales de la familia proporcionados por el autor. La comparativa de 0,5B muestra que el mejor checkpoint del autor en ese tamano (0.5b-merged-v8) alcanza 47,6 % en BFCL v3 AST, muy por debajo del 3B (86,5 %), lo que evidencia una capacidad limitada de tool calling a este tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B-Instruct en FP16 requiere aproximadamente 1 GB de pesos; con el adaptador LoRA añadido, la huella completa ronda 1-1,5 GB. En cuantizacion 4 bits (via base cuantizado) puede aproximarse a 0,5-0,8 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050 y superiores); tambien es viable en CPU con llama.cpp o en Apple Silicon mediante MLX.
- Cabe en GPU consumer y en dispositivos de borde; no necesita A100 ni H100.
- Opciones de despliegue: inferencia mediante transformers + PEFT (cargando base Qwen2.5-0.5B-Instruct y el adaptador); una vez fusionado, puede servirse con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (BFCL v3 AST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai 0.5b-tools-sft-v3 (este) | 0,5B (+ adap. LoRA) | no disponible | no disponible (familia: 43-48 % en 0,5B) | Apache 2.0 | Solo adaptador PEFT |
| SakThai 0.5b-merged-v8 | 0,5B | no disponible | 47,6 % | Apache 2.0 | Pesos completos + GGUF |
| SakThai 1.5b-tools-sft-v7 | 1,5B | no disponible | 65,6 % | Apache 2.0 | Adaptador LoRA |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K tokens (segun documentacion Qwen; no verificado aqui) | no disponible | Apache 2.0 | Pesos completos |

## Limitaciones y advertencias

- Checkpoint marcado como DEPRECATED en la model card del autor; se recomienda usar 0.5b-merged-v8 o versiones superiores.
- La evaluacion se limita al pipeline interno del autor; no hay resultados en benchmarks externos (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Con 0,5B de parametros, la capacidad de razonamiento multi-paso y de manejar esquemas de herramientas complejos es limitada; el BFCL v3 AST de la familia a este tamano ronda el 44-48 %.
- Sesgos y alucinaciones: no se han documentado sesgos especificos, pero el modelo, al ser un SFT sobre una base de 0,5B, tiene riesgo alto de alucinar en consultas no cubiertas por el dataset.
- Cobertura linguistica restringida a tailandes e ingles; no se garantiza comportamiento fuera de estos idiomas.
- Al ser un adaptador, requiere cargar Qwen2.5-0.5B-Instruct y aplicar el PEFT; no es un modelo autonomo listo para fusionar o exportar a GGUF sin un paso de merge.
- Licencia Apache 2.0, uso comercial permitido con las obligaciones habituales de atribucion.
- El tamano del repo es 0,0 GB, lo que confirma que no se incluyen pesos mergeados ni cuantizaciones; cualquier despliegue productivo exige trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Flagship recomendado: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Mejor 1,5B recomendado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Mejor 0,5B recomendado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
