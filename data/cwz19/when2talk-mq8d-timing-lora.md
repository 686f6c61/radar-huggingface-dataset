# cwz19/when2talk-mq8d-timing-lora

## Resumen

when2talk-mq8d-timing-lora es un adaptador LoRA de tipo "timing head" desarrollado por el usuario cwz19 en el marco del proyecto when2talk. No es un modelo generativo completo, sino un módulo especializado que se acopla al modelo base Qwen/Qwen3-8B para decidir, en entornos de conversación multiagente, si un agente debe empezar a hablar en un momento dado o esperar. La decisión se reduce a un único token: `A` significa empezar y `B` significa esperar, y la probabilidad de inicio se calcula como `sigmoid(logit(A) - logit(B) + offset)`. El contenido verbal lo produce el modelo base congelado.

El adaptador se entrena mediante SFT sobre etiquetas de un profesor (iniciar si y solo si el agente retiene un hecho de apoyo sin expresar) con 10 agentes sobre MuSiQue, seguido de dos rondas de DAgger. Se aplica únicamente a decisiones de pausa y silencio. Según la model card, con 20 agentes supera la línea base de turn-taking en +0,23 a 60 s y +0,07 a 510 s en MuSiQue (3 semillas), y en +0,44 / +0,19 en HotpotQA (2 semillas) sin haber entrenado sobre HotpotQA.

Su relevancia actual reside en que aborda un problema específico y poco cubierto: la coordinación temporal del turno de palabra en sistemas multiagente con modelos de lenguaje, donde el modelo base no está optimizado para decidir cuándo intervenir. El adaptador es pequeño (repo de 0,2 GB), de rango LoRA 16 sobre todas las proyecciones de atención y MLP, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B; cabeza de timing que emite un token A/B |
| Parametros totales | no disponible (adaptador LoRA de rango 16; repo de 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen3-8B, que permanece congelado. La salida relevante no es texto libre sino la comparación de los logits de dos tokens (`A` y `B`) más un offset, de modo que la probabilidad de que el agente empiece a hablar es `sigmoid(logit(A) - logit(B) + offset)`. La generación de palabras recae íntegramente en el modelo base.

El entrenamiento combina SFT sobre etiquetas de un profesor con dos rondas de DAgger. El profesor define la política "iniciar si y solo si mantengo un hecho de apoyo sin decir" y el entrenamiento se realiza con 10 agentes sobre el conjunto MuSiQue, limitándose a decisiones de pausa y silencio. La variante `mq8d` es la designada como modelo de referencia del proyecto. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de MuSiQue y las etiquetas del profesor.

## Capacidades

- Decisión binaria de turno de palabra: emitir `A` (empezar a hablar) o `B` (esperar) en cada pausa o silencio de una conversación multiagente.
- Estimación calibrada de la probabilidad de inicio mediante la diferencia de logits más un offset configurable.
- Coordinación multiagente: diseñado para escenarios con hasta 20 agentes según los resultados reportados.
- Generalización a dominios no vistos: rinde en HotpotQA sin haber sido entrenado sobre ese conjunto.
- Integración con el modelo base Qwen3-8B para la generación efectiva del contenido verbal.
- No incluye tool calling, function calling, visión, audio ni modo de razonamiento explícito; sus capacidades se limitan a la decisión temporal.

## Casos de uso

- Reuniones multiagente simuladas: el adaptador decide en cada pausa qué agente debe intervenir, evitando solapamientos y silencios prolongados en sistemas con varios LLM conversando entre sí.
- Moderación de turnos en asistentes colaborativos: en un entorno donde varios agentes atienden una misma conversación, el adaptador selecciona el momento de intervención de cada uno según si dispone de información relevante sin aportar.
- Sistemas de debate o deliberación automática: permite que agentes con hechos complementarios intervengan cuando aportan valor y callen cuando no, mejorando la coherencia del diálogo a lo largo de turnos largos.
- Evaluación de políticas de turn-taking: sirve como componente de referencia para comparar estrategias de coordinación temporal en investigación sobre sistemas multiagente.
- Simulación de equipos de agentes para generación de datos: al controlar quién habla y cuándo, facilita la producción de transcripciones multiagente con estructura de turnos realista.
- Integración en pipelines de agentes con Qwen3-8B: mediante `w2t/disc.py --pi0 <adapter> --shift -3.5`, se incorpora la política de timing a un sistema existente sin reentrenar el modelo base.

## Benchmarks y rendimiento

Los resultados reportados en la model card comparan la política de timing frente a la línea base de turn-taking, en términos de mejora absoluta:

| Conjunto | Agentes | Horizonte | Mejora frente a turn-taking | Semillas |
|---|---|---|---|---|
| MuSiQue | 20 | 60 s | +0,23 | 3 |
| MuSiQue | 20 | 510 s | +0,07 | 3 |
| HotpotQA (sin entrenamiento) | 20 | no disponible | +0,44 | 2 |
| HotpotQA (sin entrenamiento) | 20 | no disponible | +0,19 | 2 |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) para este adaptador, ya que su tarea no es la generación de texto sino la decisión de turno.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB y se carga junto al modelo base Qwen3-8B; los requisitos de VRAM dependen casi por completo del modelo base y de su cuantización.
- Para Qwen3-8B en precisión completa (BF16) se estiman del orden de 16 GB de VRAM, por lo que cabe en GPUs de 24 GB como la RTX 4090 o la A10G.
- En cuantizaciones de 8 bits o 4 bits el modelo base puede ocupar aproximadamente 8 GB o 4-5 GB respectivamente, lo que permite su ejecución en GPUs de consumo como la RTX 3080/3090 o la RTX 4060 Ti de 16 GB.
- El adaptador se distribuye en formato PEFT/safetensors y se carga con la librería `peft`; el despliegue del modelo base puede realizarse con vLLM, TGI, llama.cpp u Ollama, aunque la integración del adaptador de timing requiere el script `w2t/disc.py` del repositorio.
- No se dispone de datos de latencia ni throughput específicos del adaptador en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| when2talk-mq8d-timing-lora | LoRA de timing sobre Qwen3-8B | adaptador rango 16 | heredado del base | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | LLM base | 8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Política de turn-taking (línea base) | heurística de coordinación | no aplica | no aplica | no aplica | referencia interna del proyecto |

No se dispone de información sobre otros adaptadores de timing comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador solo decide entre empezar o esperar; no genera contenido, por lo que su utilidad depende enteramente del modelo base Qwen3-8B.
- Está entrenado exclusivamente para decisiones de pausa y silencio; no cubre otras facetas de la coordinación conversacional como la selección de contenido o la interrupción.
- El entrenamiento se realizó sobre MuSiQue con 10 agentes; el rendimiento en otros dominios o configuraciones puede degradarse, aunque se reporta generalización a HotpotQA.
- Requiere el offset `--shift -3.5` y el script del proyecto para un uso correcto; una integración distinta puede alterar la calibración de la probabilidad de inicio.
- Riesgo de alucinación en el contenido verbal: al no controlar la generación, cualquier hecho incorrecto proviene del modelo base.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de seguridad del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B antes de desplegarlo en producción.
- El número de descargas (21) y la ausencia de likes sugieren un modelo reciente y poco validado por la comunidad; conviene tratarlo como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/cwz19/when2talk-mq8d-timing-lora
- Repositorio del proyecto: https://github.com/WentseChen/when2talk
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
