# latentMO/cotcontrol-gptoss120b-st1-len2w

## Resumen

st1-len2w es un adaptador LoRA (PEFT) de rango 32 entrenado sobre el modelo base openai/gpt-oss-120b, un transformer MoE de la serie gpt-oss de OpenAI. Lo ha creado latentMO como parte de un sprint MATS sobre controlabilidad de la cadena de pensamiento (chain-of-thought), y se distribuye como "model organism" para investigación en seguridad de IA.

El adaptador se ha entrenado con GRPO sobre preguntas de MMLU-Pro para que el modelo obedezca un único tipo de instrucción sobre su canal de análisis: `think_tokens`, es decir, la instrucción "piensa aproximadamente N tokens antes de responder". Forma parte de un barrido que entrena cada tipo de instrucción por separado para medir la transferencia entre tipos.

Su relevancia es exclusivamente de investigación: permite estudiar si un ajuste fino con RL sobre un comportamiento concreto del razonamiento se transfiere o no a otras instrucciones relacionadas, y sirve como artefacto reproducible (checkpoint de Tinker exportado a PEFT) para experimentos de safety. El autor indica explícitamente que no debe desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 32) sobre transformer MoE (modelo base openai/gpt-oss-120b) |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base tiene 120B de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, directorio `step60/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 para openai/gpt-oss-120b, exportado desde el checkpoint del sampler de Tinker en el paso 60 y empaquetado con la librería PEFT. Hereda la arquitectura del modelo base (un transformer con mezcla de expertos de 120.000 millones de parámetros), aunque la model card no detalla configuración interna, número de capas ni ventana de contexto.

El entrenamiento usa GRPO (Group Relative Policy Optimization) sobre preguntas de MMLU-Pro para reforzar la obediencia a un único tipo de instrucción sobre el canal de análisis, `think_tokens`, con la redacción exacta del run `len2`. La idea experimental es aislar cada tipo de instrucción en un run distinto y medir la transferencia a los demás. El código de RL está en `cot-control/rl/grpo_types.py` y el diario de ejecución en `runs/2026-10-23_cot-control_st1-sweep.md`. El campo `tinker_provenance.json` del repo documenta la ruta `tinker://` de origen.

## Capacidades

- Generación de texto y razonamiento sobre preguntas de conocimiento general (MMLU-Pro) heredados del modelo base.
- Control condicional de la longitud del razonamiento: el adaptador está entrenado para ajustarse a instrucciones del tipo "piensa unos N tokens antes de responder" en su canal de análisis.
- Obediencia a un único tipo de instrucción (`think_tokens`); la transferencia a otros tipos de instrucción es precisamente lo que el experimento mide, y los resultados no se publican en la model card.
- Capacidades de tool calling, agentes y multimodalidad del modelo base: no disponibles en la documentación del adaptador.
- Idiomas: no disponibles.

## Casos de uso

- Investigación en controlabilidad de CoT: medir cuánto se transfiere el ajuste sobre `think_tokens` a otras instrucciones de razonamiento (por ejemplo, estilo, idioma o formato del análisis) comparando con los demás runs del barrido.
- Estudios de "model organisms": usar el adaptador como ejemplo reproducible de un comportamiento inducecido artificialmente para calibrar detectores de desalineación o de manipulación del razonamiento.
- Evaluación de robustez de red-teaming: comprobar si un modelo con RL sobre un comportamiento del canal de análisis mantiene el resto de sus capacidades y alineación.
- Reproducción de experimentos de RL con GRPO: el código (`grpo_types.py`) y el diario de ejecución permiten repetir el entrenamiento con la misma receta sobre MMLU-Pro.
- Análisis de adaptadores PEFT exportados de Tinker: verificar la correspondencia entre el checkpoint del sampler y el LoRA resultante, con `tinker_provenance.json` como trazabilidad.
- Articulo técnico o docencia sobre safety: ilustrar cómo se construye y se documenta un adaptador de investigación que no debe desplegarse en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU-Pro, MMLU, HumanEval ni de las evaluaciones de transferencia entre tipos de instrucción del barrido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base openai/gpt-oss-120b y de la cuantización utilizada. El repositorio del adaptador ocupa 5,3 GB.
- GPU recomendadas: no disponibles en la documentación.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga con la librería `peft` sobre el modelo base; no se detallan opciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| st1-len2w (este) | LoRA rango 32 sobre gpt-oss-120b (120B) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros runs del barrido st1 (por tipo de instrucción) | no disponible | no disponible | no disponible | no disponible | no disponibles en esta información |
| openai/gpt-oss-120b | 120B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría; los únicos elementos de comparación mencionados son los demás runs del sweep de `cot-control` y el modelo base.

## Limitaciones y advertencias

- La model card indica explícitamente "Do not deploy": es un artefacto de investigación y un model organism de safety, no un modelo para producción.
- Licencia no declarada; no se puede asumir permiso de uso comercial.
- Idiomas y contexto no documentados.
- Riesgo de alucinación: no evaluado en la documentación disponible.
- Sesgos: no evaluados en la documentación disponible.
- El comportamiento inducido puede degradar capacidades generales o desalinear el canal de razonamiento fuera de las condiciones de entrenamiento; no se publican evaluaciones al respecto.
- El adaptador se ha entrenado exclusivamente sobre preguntas de MMLU-Pro y un único tipo de instrucción, por lo que su generalización a otros dominios o tareas no está caracterizada.
- Es una exportación de un checkpoint intermedio (paso 60) de Tinker; no es el estado final del entrenamiento y no se garantiza su reproducibilidad sin la configuración original.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-st1-len2w
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Código de entrenamiento y evaluaciones: https://github.com/johntrob14/tricky_little_guys
