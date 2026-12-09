# chinesepowered-halo/inkling-2-mini-cite-or-abstain

## Resumen

inkling-2-mini-cite-or-abstain es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario chinesepowered-halo para la competicion White Circle Halo, en la pista `ft-inkling`. Su proposito es muy concreto: dado un conjunto de una a cinco documentos divididos en pasajes con identificadores como `[D1.P3]`, el modelo debe responder unicamente a partir de esos documentos, terminar cada frase con los identificadores de los pasajes que la sustentan, o bien abstenerse de forma explicita respondiendo exactamente "The documents do not answer this question." cuando los documentos no contienen la respuesta.

El adaptador se entrena mediante SFT sobre respuestas propias del modelo y dos pasadas de GRPO offline, y se distribuye como pesos PEFT de rango 64 que se fusionan hasta rango 128. El resultado declarado es de 95,4 puntos de groundedness en una evaluacion propia de 581 items con esfuerzo de razonamiento bajo, frente a 85,3 del modelo base, una mejora de +10,1 puntos con intervalo de confianza del 95 % de +8,0 a +12,5.

La relevancia de esta ficha es acotada: no se trata de un modelo fundacional nuevo, sino de un adaptador de tarea para sistemas de QA con citas verificables y abstención controlada, un patron cada vez mas demandado en pipelines RAG donde la trazabilidad de la respuesta es un requisito de produccion. El repositorio ocupa 0,2 GB y la licencia es apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre thinkingmachines/Inkling-2-Mini; atencion con arquitectura "looped" segun la model card |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base no detalla su numero de parametros en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el entrenamiento usa bf16 para los expertos; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; rank 64 entrenado, fusionado a rank 128) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la atencion de Inkling-2-Mini mediante LoRA. El entrenamiento se realizo en una sola GPU H200 con los expertos en bf16. La primera fase es SFT sobre 2.834 respuestas del propio modelo con su razonamiento, provenientes de dos rondas de auto-destilacion, mas 1.215 repeticiones (replays) de respuestas generales y de tool-calling del modelo, lo que produce un adaptador de rango 64. Una abstención solo se considera valida si su frase adicional opcional incluye cita, un detalle de diseno que fuerza a que incluso el rechazo quede anclado a los documentos.

Sobre ese adaptador se aplican dos pasadas de GRPO offline, con 174 y 171 grupos de 4 respuestas muestreadas, recompensadas segun las reglas de puntuacion de la evaluacion. Cada pasada entrena un adaptador de rango 32 sobre el modelo fusionado y lo integra de forma exacta, resultando en un rango total de 128. Los datos de entrenamiento estan publicados en el dataset chinesepowered-halo/halo-grounded-cite-or-abstain, con las configuraciones `inkling_sft`, `inkling_grpo` e `inkling_grpo_pass2`. La innovacion tecnica destacable no esta en la arquitectura sino en el formato de salida: citas por frase con identificadores de pasaje y una politica de abstención literal y verificable.

## Capacidades

- Generacion de respuestas de QA ancladas a documentos (grounded QA) con una a cinco fuentes divididas en pasajes identificados.
- Citacion por frase: cada oracion termina con los identificadores de los pasajes que la respaldan.
- Abstención explicita y literal cuando los documentos no contienen la respuesta.
- Razonamiento con esfuerzo configurable (la evaluacion reporta resultados a esfuerzo bajo y al esfuerzo por defecto del modelo base).
- Conservacion de capacidades generales del modelo base: la model card indica que no hay caida clara en matematicas, conocimiento, seguimiento de instrucciones ni uso de herramientas.
- Soporte de tool calling heredado del modelo base, con replays especificos de respuestas de tool-call en el SFT.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente sobre base documental: el adaptador responde consultas citando el pasaje exacto de la politica o manual que sustenta cada frase, lo que permite auditar la respuesta antes de mostrarla al usuario y reduce el riesgo de afirmaciones sin respaldo.
- Asistentes juridicos o regulatorios: en escenarios donde una respuesta sin cita es inaceptable, la abstención literal ante documentos insuficientes evita respuestas inventadas y facilita la revision humana del hueco documental.
- Pipelines RAG con verificacion automatica: las citas por frase permiten construir un verificador que compruebe que cada identificador citado existe y respalda la oracion, automatizando el control de calidad de la salida.
- Busqueda documental interna: el modelo puede indicar que documentos no responden a una pregunta, lo que sirve como senal para ampliar el corpus o reformular la consulta en lugar de generar una respuesta falsa.
- Analisis de contratos y pliegos: con documentos divididos en clausulas identificadas, el modelo responde preguntas concretas citando la clausula exacta, util para equipos de compras o compliance.
- Evaluacion de sistemas de recuperacion: al medir la groundedness y la tasa de abstencion sobre un conjunto de documentos, el adaptador sirve como componente de referencia para comparar recuperadores y estrategias de chunking.
- Generacion de informes con trazabilidad: en entornos donde cada afirmacion debe ser rastreable a una fuente, el formato de citas por frase simplifica la revision editorial posterior.

## Benchmarks y rendimiento

| Evaluacion | Adaptador | Modelo base | Diferencia (IC 95 %) |
|---|---|---|---|
| Groundedness, esfuerzo bajo, eval de 581 items | 95,4 | 85,3 | +10,1 (+8,0 a +12,5) |
| Groundedness, esfuerzo por defecto | 88,0 (186,0 tokens de salida por respuesta) | 80,5 aproximado (288,1 tokens por respuesta) | +7,5 (+5,5 a +9,4) |
| Items frescos (199 items, paginas del 3-4 de diciembre de 2026) | 94,6 | 86,5 | +8,2 (+4,6 a +12,1) |
| Comparacion con el adaptador SFT de partida en items frescos | lidera por +1,7 (-0,4 a +3,9) | no aplica | sin ganancia medida de las pasadas GRPO |

Los datos de la segunda fila se derivan de la model card: el adaptador obtiene 88,0 a 186,0 tokens de salida frente a una mejora de +7,5 sobre el base, que se situa en 288,1 tokens por respuesta. La model card no publica resultados de MMLU, HumanEval ni GSM8K; solo indica que no hay caida clara en matematicas, conocimiento, seguimiento de instrucciones ni uso de herramientas, sin cifras.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Inkling-2-Mini, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU de entrenamiento documentada: una NVIDIA H200 con expertos en bf16.
- GPU recomendadas para inferencia: no disponibles; el modelo base no publica tabla de requisitos en la informacion accesible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM con la imagen nightly `vllm/vllm-openai:nightly-3d7020db2ea8e435eee38150c48bb758d9e34749`. La model card advierte que la imagen fijada de Halo vLLM no registra la arquitectura "looped" del modelo base. El adaptador se sirve en el slot LoRA de vLLM, renombrando sus claves a las proyecciones de atencion empaquetadas del motor mediante `competition/grounded/engine_adapter.py`.
- Latencia y throughput: no disponibles mas alla del dato de 186,0 tokens de salida por respuesta a esfuerzo por defecto y de la sonda de latencia de 20 peticiones que incluye el script de evaluacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Groundedness | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| inkling-2-mini-cite-or-abstain | Adaptador LoRA sobre Inkling-2-Mini | no disponible (repo de 0,2 GB) | no disponible | 95,4 (esfuerzo bajo, eval propia) | apache-2.0 | Hugging Face, 10 descargas |
| thinkingmachines/Inkling-2-Mini (base) | Modelo fundacional | no disponible | no disponible | 85,3 (misma eval) | no disponible en esta ficha | Hugging Face |
| Adaptador SFT de partida (mismo entrenamiento, sin GRPO) | Adaptador LoRA | no disponible | no disponible | 94,6 frente a 92,9 aproximado en items frescos (+1,7, IC -0,4 a +3,9) | no disponible | Referenciado en la model card |

No se dispone de datos de otros modelos de QA con citas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora de las dos pasadas de GRPO no esta medida: frente al adaptador SFT de partida, la ventaja en items frescos es de +1,7 con un intervalo que cruza cero (-0,4 a +3,9), por lo que el beneficio del RL no queda demostrado.
- La evaluacion es propia del autor (581 items, 199 frescos) y no un benchmark externo estandarizado; los resultados no son directamente comparables con cifras de terceros.
- La abstención es literal: el modelo debe responder exactamente "The documents do not answer this question.", lo que limita la integracion en interfaces donde se espera una respuesta en otro idioma o formato.
- El adaptador solo funciona con el modelo base Inkling-2-Mini y requiere una version nightly concreta de vLLM, con renombrado de claves en tiempo de carga; el despliegue no es plug-and-play en otras pilas de inferencia.
- No se documentan sesgos conocidos, tasas de alucinacion fuera del conjunto evaluado ni comportamiento multilingue.
- El modelo base declara arquitectura "looped", lo que puede complicar la compatibilidad con herramientas de cuantizacion y servidores que no la soporten.
- Licencia apache-2.0 heredada del base, permisiva para uso comercial, pero la responsabilidad sobre el modelo base y sus condiciones subyacentes recae en quien lo despliega.
- El repositorio tiene 10 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chinesepowered-halo/inkling-2-mini-cite-or-abstain
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup de resultados: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-inkling.html
- Imagen de vLLM utilizada: `vllm/vllm-openai:nightly-3d7020db2ea8e435eee38150c48bb758d9e34749`
