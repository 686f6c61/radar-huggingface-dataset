# Nanthasit/sakthai-context-0.5b-merged-v3

## Resumen

SakThai Context 0.5B Merged v3 es un modelo de generacion de texto de 494 millones de parametros, ajustado a partir de Qwen/Qwen2.5-0.5B-Instruct por el usuario Nanthasit, orientado especificamente a tool calling y function calling en tailandes e ingles. Se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers, con 2.368 descargas registradas y un tamano de repositorio de 2,0 GB.

El modelo forma parte de la familia SakThai, una coleccion de variantes de 0.5B, 1.5B y 3B entrenadas sobre el dataset Nanthasit/sakthai-combined-v12 para tareas de invocacion de herramientas en conversaciones en chatml. Su relevancia practica reside en que ocupa menos de 1 GB en cuantizacion de 8 bits, lo que permite desplegarlo en hardware muy modesto para agentes ligeros en tailandes.

No obstante, la propia model card lo marca como obsoleto (deprecated) y superseded por la generacion "Leak-Checked" de diciembre de 2026. En los benchmarks verificados en BF16 de ese mes, esta version obtuvo un 0,3 % en el modo estricto de sakthai-bench-v2, frente al 84,4 % de seleccion y 47,6 % en BFCL v3 AST de la version 0.5b-merged-v8. Para cualquier uso en produccion se recomienda migrar a las versiones actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (fine-tune de Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF en este repo) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (merged) de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parametros. Segun los tags de la model card, el ajuste se realizo sobre el dataset Nanthasit/sakthai-combined-v12 y esta orientado a tool calling, function calling y conversacion en formato chatml para tailandes e ingles.

La model card indica que los modelos merged comparten la puntuacion del adaptador del que se fusionaron, y que las versiones posteriores de la familia se entrenaron sobre el dataset Nanthasit/sakthai-cycle-suite-v1 con verificacion de fugas (leak-checked). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles con formato chatml.
- Tool calling y function calling: seleccion de herramientas y generacion de llamadas estructuradas, con puntuacion declarada de 40,2 en seleccion global y 0,3 en modo estricto sobre SakThai Bench v2.
- Soporte de agentes: la model card lo etiqueta como modelo para agentes, orientado a flujos de invocacion de herramientas.
- Capacidades multilingues limitadas a tailandes e ingles.
- No se documentan capacidades de vision, audio, razonamiento extendido ni modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes de atencion al cliente en tailandes: el modelo puede gestionar conversaciones con formato chatml e invocar funciones de consulta de pedidos o estado de cuenta, aunque su baja tasa de acierto estricto (0,3 %) lo hace poco fiable para produccion sin validacion adicional.
- Prototipado de agentes en dispositivos de bajos recursos: con menos de 1 GB en cuantizacion de 8 bits, sirve para experimentar con pipelines de tool calling en portatiles o CPUs antes de escalar a modelos mayores de la familia (1.5B o 3B).
- Clasificacion y enrutado de intenciones con llamada a herramienta: puede usarse como primer eslabon de un pipeline que decida si se requiere una herramienta y cual, delegando la ejecucion en un sistema externo.
- Educacion e investigacion sobre fine-tuning de modelos pequenos: por su tamano y licencia Apache 2.0, es util como caso de estudio de ajuste de Qwen2.5-0.5B-Instruct para una tarea concreta.
- Generacion de respuestas conversacionales bilingues tailandes-ingles en entornos de bajo presupuesto, como bots internos o herramientas de soporte en intranet.
- Evaluacion comparativa de familias de modelos: sirve como referencia historica dentro de la familia SakThai para medir la evolucion de las versiones posteriores en sakthai-bench-v2.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Tool calling | SakThai Bench v2 | Overall Selection | 40,2 | No |
| Tool calling | SakThai Bench v2 | Overall Strict | 0,3 | No |

La model card anade que en benchmarks verificados en BF16 de diciembre de 2026 esta version obtuvo un 0,3 % en sakthai-bench-v2 estricto, y compara con las versiones sucesoras de la misma familia:

| Modelo | Tamano | BFCL v3 AST | bench-v2 seleccion | bench-v2 estricto |
|---|---|---|---|---|
| Este modelo (0.5b-merged-v3) | 0,5B | no disponible | 40,2 % (declarado) | 0,3 % (verificado) |
| 0.5b-merged-v8 | 0,5B | 47,6 % | 84,4 % | no disponible |
| 0.5b-merged-v4 | 0,5B | 48,1 % | 83,2 % | 29,3 % |
| 1.5b-tools-sft-v7 | 1,5B | 65,6 % | 90,6 % | 32,3 % |
| 3b-merged-v8.1 | 3B | 86,5 % | 86,0 % | 30,3 % |

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 1 GB para pesos mas el overhead de activaciones y KV cache; en cuantizacion de 8 bits, menos de 1 GB (dato citado en la model card para la version 0.5b-merged-v8, aplicable por tamano).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4060) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: transformers (libreria declarada); la model card incluye los tags text-generation-inference y endpoints_compatible; para cuantizacion GGUF no se distribuye en este repositorio, aunque versiones posteriores de la familia si ofrecen GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged v3 | 494M | no disponible | 40,2 % seleccion / 0,3 % estricto en bench-v2 | Apache 2.0 | Hugging Face (obsoleto) |
| SakThai Context 0.5B Merged v8 | 0,5B | no disponible | 47,6 % BFCL v3 AST / 84,4 % bench-v2 seleccion | Apache 2.0 | Hugging Face (recomendado) |
| SakThai Context 1.5B Tools SFT v7 | 1,5B | no disponible | 65,6 % BFCL v3 AST / 90,6 % bench-v2 seleccion | Apache 2.0 | Hugging Face (adapter LoRA) |
| SakThai Context 3B Merged v8.1 | 3B | no disponible | 86,5 % BFCL v3 AST / 86,0 % bench-v2 seleccion | Apache 2.0 | Hugging Face (flagship + GGUF) |
| Qwen2.5-0.5B-Instruct (modelo base) | 494M | 32.768 tokens (dato general del modelo base, no confirmado en esta ficha) | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo obsoleto: la model card lo marca explicitamente como deprecated y superseded por la generacion Leak-Checked de diciembre de 2026. No deberia usarse en produccion.
- Rendimiento estricto muy bajo: 0,3 % en sakthai-bench-v2 strict en benchmarks verificados en BF16, lo que indica una tasa de llamadas correctas en formato estricto practicamente nula.
- Riesgo de alucinacion elevado en argumentos de funciones y seleccion de herramientas, dado que el 40,2 % de seleccion global deja la mayoria de casos sin resolucion correcta.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en tailandes e ingles, su comportamiento fuera de esos idiomas no esta caracterizado.
- Limitaciones de idioma: solo tailandes e ingles.
- Licencia Apache 2.0: permite uso comercial, pero la obsolescencia del modelo desaconseja su empleo en entornos productivos pese a la permisividad de la licencia.
- Caveat importante: las puntuaciones del model-index estan marcadas como no verificadas; las verificadas de diciembre de 2026 muestran el 0,3 % estricto, por lo que no deben tomarse los 40,2 % como indicador de fiabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset de la generacion posterior: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Version recomendada 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version recomendada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
