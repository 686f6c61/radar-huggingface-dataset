# Jaime369/miu-alma-7b-operativo-v4

## Resumen

MIU ALMA 7B operativo v4 es un adaptador LoRA (QLoRA 4-bit, rango 16) entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct por el usuario Jaime369. No es un modelo completo, sino un adapter de PEFT que debe cargarse junto al modelo base para funcionar. Su especialidad declarada es "operativa del ecosistema MIU", un conjunto de tareas internas del autor, y esta orientado exclusivamente al idioma castellano.

El adaptador se entreno mediante SFT (supervised fine-tuning) con la tecnica de "replay sinaptico estratificado" sobre un dataset propio de 922 filas (Jaime333/miu-replay-sinaptico), que mezcla datos de distintas generaciones del proyecto (claims/axiomas, operativo v3, sinapsis fuertes, nodos salientes y trazas fuertes) con el objetivo de consolidar capacidades sin sobrescribir habilidades previas.

Es relevante como ejemplo de fine-tuning ligero y reproducible sobre un modelo instruct de 7B, con licencia Apache 2.0 y pesos en formato safetensors. Su publicacion es reciente (diciembre de 2026) y la propia model card indica que la evaluacion esta pendiente, por lo que debe considerarse un artefacto experimental y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible (repo de 0.2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada aqui) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El adaptador se entreno con QLoRA en 4 bits, lo que reduce el consumo de memoria durante el fine-tuning. La libreria declarada es PEFT, con soporte para transformers y TRL, y los pesos se distribuyen en formato safetensors.

El entrenamiento consistio en un SFT sobre el dataset Jaime333/miu-replay-sinaptico, compuesto por 922 filas. La estrategia descrita como "replay sinaptico estratificado" mezcla datos de distintas fases del proyecto MIU (suelo antiguo con claims y axiomas, operativo v3, sinapsis fuertes, nodos salientes y trazas fuertes) para consolidar conocimiento nuevo sin degradar el previo, un enfoque analogo al replay de experiencias usado para mitigar el olvido catastrofico. La model card menciona un "gate EWC" (elastic weight consolidation) y un set fijo de 20 preguntas como criterios de evaluacion antes de integrar el adaptador en un router MoE. No se detallan hiperparametros, numero de epocas, tasa de aprendizaje ni composicion exacta del dataset.

## Capacidades

- Generacion de texto en espanol sobre el modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones heredados del modelo base (no verificados tras el fine-tuning).
- Especializacion en tareas "operativas" del ecosistema MIU del autor, cuyo alcance concreto no se detalla.
- Soporte de tool calling y function calling: no confirmado para el adaptador (depende del modelo base y del posible olvido tras el SFT).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al espanol segun la etiqueta de idioma declarada.
- Modo de pensamiento (thinking mode), vision o audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de replay y consolidacion de conocimiento: el adaptador sirve como caso de estudio reproducible de SFT con replay estratificado sobre un modelo de 7B, util para investigadores que estudien olvido catastrofico en fine-tuning ligero.
- Prototipado de asistentes en espanol sobre Qwen2.5-7B-Instruct: al ser un adapter pequeno (repo de 0.2 GB), permite experimentar con especializacion en dominio sin duplicar los pesos completos del modelo base.
- Integracion en pipelines PEFT/transformers: puede cargarse con la libreria PEFT junto al modelo base para pruebas de inferencia en entornos de investigacion.
- Base para iteraciones del ecosistema MIU: la model card indica que el adaptador esta sujeto a un gate de evaluacion antes de entrar en un router MoE, por lo que su uso previsto es como candidato en ese proceso interno.
- Experimentos de cuantizacion y despliegue ligero: al combinarse con el modelo base, permite comparar el rendimiento del adaptador frente al modelo sin ajustar en tareas en espanol.
- Docencia y formacion en fine-tuning: sirve como ejemplo practico de QLoRA r16 con dataset propio y evaluacion pendiente, ilustrando el flujo completo de PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion contra el set fijo de 20 preguntas y el gate EWC esta pendiente, y menciona que una version previa de 3B entrenada solo con replay bajo de 11.5 a 7.0 sobre 20, sin fusionarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 7B, el requisito depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no especificadas en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; un modelo de 7B en cuantizacion 4-bit suele poder ejecutarse en GPUs de consumo, pero no hay datos del autor.
- Opciones de despliegue: PEFT y transformers (librerias declaradas); vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparativa rigurosa. Como referencia estructural, el modelo base es Qwen/Qwen2.5-7B-Instruct (7B, licencia Apache 2.0), pero no se dispone de metricas del adaptador frente a alternativas.

## Limitaciones y advertencias

- Evaluacion pendiente: la model card indica que falta pasar el set fijo de 20 preguntas y el gate EWC; no hay garantia de calidad ni de que el adaptador no degrade habilidades del modelo base.
- Antecedente de regresion: una version previa de 3B bajo de 11.5 a 7.0 sobre 20, lo que sugiere riesgo de olvido catastrofico con esta tecnica de entrenamiento.
- Dataset muy pequeno: 922 filas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste a las tareas internas del autor.
- Alcance limitado: especialidad "operativa MIU" no documentada publicamente; no se describen tareas concretas ni dominios cubiertos.
- Idioma: solo espanol declarado; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion: inherente al modelo base y no evaluado tras el fine-tuning.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador sobre Qwen2.5-7B-Instruct conviene verificar las condiciones del modelo base.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de uso en comunidad ni validacion externa.
- No es un modelo autonomo: requiere cargar el modelo base Qwen/Qwen2.5-7B-Instruct junto al adapter PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/Jaime369/miu-alma-7b-operativo-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/Jaime333/miu-replay-sinaptico
