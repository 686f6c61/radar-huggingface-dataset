# Mia-AiLab/Ergo-1.1T-EXL3-4x-DGX-Sparks

## Resumen

Ergo-1.1T-EXL3-4x-DGX-Sparks es una cuantización EXL3 a 2,50 bits por peso (bpw) del modelo base Amazon-FMR/Ergo-bf16, un transformer de tipo mezcla de expertos (MoE) de 1,1 billones de parametros nominales con 64 capas y 256 expertos enrutados por capa. La publica Mia-AiLab, un laboratorio independiente que trabaja sobre el modelo de Amazon FMR, y su objetivo declarado es comprimir un modelo de escala frontera de 2,06 TiB en BF16 hasta 363,24 GiB empaquetados (5,68x de compresion) para que pueda servirse en un cluster de 4 nodos DGX Spark con espacio holgado para cache KV.

El interes tecnico esta en el perfil de fidelidad medido frente al BF16 exacto: sobre 203.778 tokens de asistente en 11 dominios held-out, la cuantizacion presenta una divergencia KL media de 0,0137 (mediana 0,0013, p99 0,1510), un 96,47 % de acuerdo Top-1 ponderado y una deriva de perplejidad inferior al 1 %. Los dominios de codigo (KL 0,0092-0,0103), tool calling (0,0047-0,0049) y matematicas (0,0118) quedan practicamente indistinguibles del modelo sin cuantizar, lo que hace la pieza viable para cargas de trabajo agenticas en produccion.

El modelo es relevante ahora porque demuestra que una cuantizacion de muy baja profundidad de bits (2,50 bpw) sobre una arquitectura MoE masiva puede mantener la fidelidad funcional, abriendo la puerta a desplegar modelos de escala 1T en hardware de consumo profesional en lugar de exigir clusters de GPUs de centro de datos. La ficha describe exclusivamente el artefacto cuantizado publicado; los datos de arquitectura fina, entrenamiento y contexto del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados por capa); detalles finos no disponibles |
| Parametros totales | 192.729.874.176 (~192,7 mil millones, segun safetensors del repo cuantizado); nominal del modelo base 1,1T |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "generous KV cache headroom" en 4x DGX Spark) |
| Tipos de cuantizacion | EXL3 a 2,50 bpw (expertos enrutados); pesos no-expertos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (EXL3 empaquetado), repo de 390,1 GB |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer MoE de 64 capas con 256 expertos enrutados por capa y un total nominal de 1,1 billones de parametros. La model card no detalla el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron etapas de RLHF o DPO; toda esa informacion figura como no disponible. El repositorio cuantizado declara 192.729.874.176 parametros en sus safetensors, cifra que corresponde al empaquetado EXL3 y no al conteo nominal del modelo base.

La innovacion tecnica central es la cuantizacion EXL3 a 2,50 bpw realizada con exllamav3 (proyecto de turboderp, licencia MIT) por Mia-AiLab. Solo los expertos enrutados se cuantizan: 63 capas x 256 expertos pasan de 2.016,00 GiB en BF16 a 315,73 GiB, mientras los pesos no-expertos (47,50 GiB) se mantienen en BF16. El resultado son 363,24 GiB empaquetados frente a 2.063,50 GiB del BF16, una reduccion de 5,68x. El motor de serving previsto es TensorFold. La evaluacion de fidelidad se hizo sobre 203.778 tokens de asistente generados por el propio modelo (405.276 tokens totales) en 11 dominios held-out, midiendo KL, acuerdo Top-1 y deriva de perplejidad frente al BF16 exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno: los dominios chat, chat_short y chat_multi muestran acuerdo Top-1 del 95,05-95,48 % frente a BF16.
- Generacion y edicion de codigo: dominios code, code_edit y code_agentic con KL de 0,0092-0,0103 y Top-1 de 96,72-97,99 %.
- Tool calling y function calling: dominios tools y tools_parallel con la mayor fidelidad de la evaluacion (KL 0,0047-0,0049, Top-1 98,35-98,79 %).
- Razonamiento multi-paso con herramientas: dominio tools_multistep con Top-1 del 95,68 % y deriva de perplejidad de solo +0,16 %.
- Distincion entre llamada y no llamada a herramienta: dominio tools_nocall con Top-1 del 95,36 %.
- Razonamiento matematico: dominio math con KL 0,0118 y Top-1 del 96,92 %.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con una fidelidad de cuantizacion del 95 % en Top-1 frente a BF16 y desplegarse en 4 nodos DGX Spark, lo que permite servir un modelo de escala 1T sin infraestructura de centro de datos.
- Pipelines de codigo en produccion: los dominios code y code_edit mantienen una deriva de perplejidad de +0,39 % y +0,79 %, de modo que la cuantizacion es apta para generacion y refactorizacion de codigo donde el BF16 exacto seria prohibitivo en coste de memoria.
- Agentes con tool calling: con KL de 0,0047-0,0049 y Top-1 superior al 98 % en tools y tools_parallel, el modelo es adecuado para orquestar llamadas a APIs y funciones donde un error de formato rompe el flujo.
- Agentes multi-paso: el dominio tools_multistep conserva el 95,68 % de acuerdo Top-1, suficiente para cadenas de razonamiento con herramientas donde pequenos desvios se amplifican.
- Asistencia matematica y resolucion de problemas: el dominio math mantiene Top-1 del 96,92 % con deriva de perplejidad de +0,52 %, apto para tutoria o verificacion de calculos.
- Despliegue en laboratorio o investigacion con hardware limitado: los 363,24 GiB empaquetados caben en un cluster de 4 DGX Spark, lo que permite a equipos pequenos experimentar con un modelo de 1,1T sin acceso a A100/H100 a escala.
- Evaluacion de tecnicas de cuantizacion: el artefacto sirve como referencia reproducible de fidelidad EXL3 a 2,50 bpw sobre MoE masivo, con metricas por dominio publicadas.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente al BF16 exacto, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles.

| Dominio | KL asistente (↓) | Top-1 (↑) | PPL BF16 → EXL3 | Delta PPL |
|---|---:|---:|---:|---:|
| tools_parallel | 0,0047 | 98,79 % | 1,3390 → 1,3418 | +0,21 % |
| tools | 0,0049 | 98,35 % | 1,3651 → 1,3643 | -0,06 % |
| code | 0,0092 | 96,72 % | 2,1748 → 2,1832 | +0,39 % |
| code_edit | 0,0098 | 97,99 % | 1,5629 → 1,5752 | +0,79 % |
| code_agentic | 0,0103 | 97,65 % | 1,7357 → 1,7438 | +0,47 % |
| math | 0,0118 | 96,92 % | 1,7760 → 1,7853 | +0,52 % |
| chat | 0,0178 | 95,48 % | 2,4533 → 2,4794 | +1,06 % |
| tools_multistep | 0,0179 | 95,68 % | 2,2986 → 2,3023 | +0,16 % |
| chat_short | 0,0185 | 95,05 % | 2,7175 → 2,7554 | +1,39 % |
| chat_multi | 0,0187 | 95,11 % | 2,4672 → 2,4991 | +1,29 % |
| tools_nocall | 0,0195 | 95,36 % | 2,3406 → 2,3596 | +0,81 % |
| Overall (203.778 tok) | 0,0137 (mediana 0,0013; p99 0,1510) | 96,47 % (rango 95,1-98,8 %) | — | < 1 % |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 363,24 GiB de pesos empaquetados (315,73 GiB de expertos EXL3 + 47,50 GiB de no-expertos BF16). El diseno apunta a 4 nodos DGX Spark, que suman aproximadamente 512 GiB de memoria unificada, dejando margen para cache KV.
- GPUs recomendadas: 4x DGX Spark (configuracion objetivo declarada). No se documentan configuraciones alternativas con A100, H100 o RTX 4090.
- GPU de consumo: no cabe en una sola GPU consumer. El modelo completo no es viable en una RTX 4090 (24 GB) ni en una unica estacion con 128 GB. Requiere agregacion de memoria entre nodos.
- Opciones de despliegue: motor de serving TensorFold (declarado en la model card); el formato EXL3 es propio de exllamav3, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria. El modelo base Amazon-FMR/Ergo-bf16 es el unico comparable directo (misma arquitectura, 2.063,50 GiB en BF16 frente a 363,24 GiB cuantizados), pero no se dispone de especificaciones de contexto, licencia ni benchmarks de capacidad de ninguno de los dos.

| Modelo | Parametros | Contexto | Licencia | Formato | Fidelidad vs BF16 |
|---|---|---|---|---|---|
| Ergo-1.1T-EXL3-4x-DGX-Sparks | 192,7 B (safetensors) / 1,1T nominal | no disponible | no disponible | safetensors EXL3 | KL 0,0137; Top-1 96,47 % |
| Amazon-FMR/Ergo-bf16 (base) | 1,1T nominal | no disponible | no disponible | BF16 | referencia |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial del modelo base ni de la cuantizacion; hay que verificar la licencia de Amazon-FMR/Ergo-bf16 antes de cualquier despliegue en produccion.
- La cuantizacion introduce desviacion medible: KL media de 0,0137 con p99 de 0,1510, lo que indica que el 1 % de los tokens mas desviados concentra buena parte del error. En tareas de alta sensibilidad (codigo critico, matematicas formales) conviene validar contra el BF16.
- El dominio de chat es el mas afectado: deriva de perplejidad de hasta +1,39 % en chat_short y acuerdo Top-1 del 95,05 %, el mas bajo de la evaluacion. Para conversacion abierta la fidelidad es inferior a la de tool calling o codigo.
- Idiomas soportados no disponibles: no se puede garantizar comportamiento en castellano ni en otros idiomas sin evaluacion propia.
- Longitud de contexto no disponible: el diseno asume margen de cache KV en 4 DGX Spark, pero no se publica la ventana efectiva.
- Dependencia de un formato propietario (EXL3) y de un motor concreto (TensorFold): reduce la portabilidad frente a GGUF o safetensors estandar y limita las opciones de serving.
- Riesgo de alucinacion inherente al modelo base: no se han publicado evaluaciones de veracidad ni tasas de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- El conteo de parametros del repo cuantizado (192,7 B) no coincide con el nominal del modelo base (1,1T); hay que interpretar las cifras con cuidado al planificar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Ergo-1.1T-EXL3-4x-DGX-Sparks
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio de exllamav3 (formato EXL3): https://github.com/turboderp-org/exllamav3
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab
