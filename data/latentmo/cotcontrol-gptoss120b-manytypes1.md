# latentMO/cotcontrol-gptoss120b-manytypes1

## Resumen

`latentMO/cotcontrol-gptoss120b-manytypes1` es un adaptador LoRA de rango 32 entrenado mediante PEFT sobre el modelo base `openai/gpt-oss-120b`. Lo publica el usuario latentMO como artefacto de investigación procedente de un sprint MATS sobre controlabilidad de cadenas de razonamiento (chain-of-thought), etiquetado explicitamente como "model organism" para investigación en seguridad de IA.

El adaptador se obtuvo con GRPO sobre el modelo base para que este siguiera instrucciones sobre el contenido de su propio canal de análisis en 12 tipos de control distintos: cualquier mención a la instrucción dentro de la cadena de razonamiento invalida el rollout. El checkpoint publicado corresponde al paso 40 (`step40/`) y se exportó desde el sampler de Tinker; el entrenamiento continuó en una variante posterior denominada `manytypes1b`.

Su relevancia es estrictamente metodológica: sirve para estudiar si es posible entrenar modelos que obedezcan restricciones sobre lo que explicitan en su razonamiento interno, sin que ello se filtre a la salida. El propio autor advierte de que no debe desplegarse. El repositorio ocupa 5,3 GB e incluye los pesos del adaptador en safetensors junto a metadatos de procedencia de Tinker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 32 sobre el modelo base `openai/gpt-oss-120b`; la arquitectura del modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible (solo se indica el rango del LoRA: 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repositorio de 5,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 exportado desde un checkpoint del sampler de Tinker en el paso 40. Se aplica sobre `openai/gpt-oss-120b` mediante la librería PEFT y está pensado para cargarse junto al modelo base, no como modelo autónomo. El repositorio incluye un fichero `tinker_provenance.json` que registra la ruta `tinker://` de origen del checkpoint.

El entrenamiento consistió en GRPO sobre el modelo base con el objetivo de que el modelo siguiera instrucciones acerca de su propio canal de análisis en 12 tipos de control; cualquier mención de la instrucción en la cadena de razonamiento hace fallar el rollout. El código de entrenamiento es `cot-control/rl/grpo_types.py` y el diario de ejecución `runs/2026-10-21_cot-control_manytypes1.md`, ambos en el repositorio https://github.com/johntrob14/tricky_little_guys. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Control del contenido del canal de análisis (chain-of-thought) según instrucciones, evaluado en 12 tipos de control distintos.
- Generación de texto y razonamiento heredados del modelo base `openai/gpt-oss-120b`.
- Comportamiento de "model organism": el modelo está entrenado para obedecer restricciones sobre lo que explicita en su razonamiento, lo que permite estudiar fidelidad y controlabilidad de la cadena de pensamiento.
- No se documentan en la información disponible capacidades de tool calling, uso de agentes, visión, audio ni multilingüismo específicas de este adaptador.

## Casos de uso

- Investigación en controlabilidad del razonamiento: el adaptador permite medir hasta qué punto un modelo obedece instrucciones sobre lo que puede o no mencionar en su cadena de pensamiento, comparando tasas de éxito entre los 12 tipos de control.
- Estudios de fidelidad de la cadena de pensamiento: sirve para analizar si el razonamiento explícito refleja realmente el proceso que lleva a la respuesta o si el modelo lo oculta, un problema central en interpretabilidad.
- Evaluación de robustez de monitorización: al disponer de un modelo que intenta no filtrar ciertas menciones en su CoT, se puede probar la sensibilidad de monitores automáticos de cadenas de razonamiento.
- Benchmarking de métodos de safety: como model organism etiquetado, se usa en pipelines de evaluación de seguridad para calibrar detectores de comportamiento no deseado.
- Reproducción de experimentos de RL: el repositorio de código y el diario de ejecución permiten reproducir el entrenamiento GRPO y comparar el paso 40 con la continuación `manytypes1b`.
- Análisis de adaptadores PEFT a gran escala: el adaptador de rango 32 sobre un modelo de 120B sirve como caso de estudio de coste, tamaño (5,3 GB) y comportamiento de LoRA en modelos grandes.
- Auditoría de procedencia de checkpoints: los metadatos de Tinker permiten verificar el origen de un adaptador en flujos de investigación con infraestructura gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 5,3 GB en disco en formato safetensors.
- Para inferencia es necesario cargar el modelo base `openai/gpt-oss-120b`; la VRAM requerida depende de la cuantización elegida para el base, que no se detalla en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base (120B) se requiere hardware de centro de datos o configuraciones multi-GPU, aunque no se confirma en la documentación.
- Opciones de despliegue: el adaptador es PEFT compatible con el ecosistema Hugging Face (transformers + peft); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| latentMO/cotcontrol-gptoss120b-manytypes1 | LoRA rango 32 sobre gpt-oss-120b | No disponible (rango 32) | No disponible | No disponible | Hugging Face, 0 descargas |
| openai/gpt-oss-120b | Modelo base | 120B (según nombre del ID) | No disponible | No disponible | Hugging Face |
| manytypes1b | Continuación del entrenamiento GRPO | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que es un artefacto de investigación y que no debe desplegarse ("Do not deploy").
- Es un model organism diseñado para estudiar controlabilidad del razonamiento; su comportamiento está sesgado por el objetivo de entrenamiento y no representa un uso general.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; ante la ausencia de licencia, debe tratarse como uso restringido a investigación.
- No se documentan idiomas soportados ni longitud de contexto; las capacidades dependen enteramente del modelo base.
- Riesgo de alucinación no evaluado en la información disponible.
- El adaptador requiere el modelo base `openai/gpt-oss-120b` para funcionar; no es un modelo autónomo.
- El repositorio tiene 0 descargas y 0 likes, creado el 23 de diciembre de 2026 y actualizado el 24 de diciembre de 2026; no hay validación comunitaria ni evaluaciones independientes.
- No se detallan sesgos conocidos ni restricciones adicionales en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-manytypes1
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de código y evaluaciones: https://github.com/johntrob14/tricky_little_guys
- Paper, blog o demo: no disponibles en la información proporcionada.
