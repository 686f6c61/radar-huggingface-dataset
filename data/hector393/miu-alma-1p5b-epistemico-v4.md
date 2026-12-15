# Hector393/miu-alma-1p5b-epistemico-v4

## Resumen

MIU ALMA 1.5B epistémico v4 es un adaptador LoRA (entrenado con QLoRA en 4 bits y rango 16) sobre el modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario Hector393 dentro del ecosistema denominado MIU. Su propósito declarado es reforzar una "especialidad epistémica" (manejo de afirmaciones, axiomas y trazas de razonamiento) mediante una técnica que el autor llama "replay sináptico estratificado": un conjunto de 922 filas procedentes del dataset `Jaime333/miu-replay-sinaptico` que mezcla datos antiguos y operativos para consolidar conocimiento sin sobrescribir habilidades previas del modelo base.

El modelo se distribuye como adaptador PEFT en formato safetensors, con un tamaño de repositorio de 0,1 GB, licencia Apache 2.0 e idioma declarado español. No es un modelo autónomo: requiere cargar el adaptador sobre Qwen2.5-1.5B-Instruct para funcionar.

Su relevancia actual es limitada y experimental. La propia model card indica que la evaluación está pendiente contra un conjunto fijo de 20 preguntas y un "gate EWC" antes de integrarse en un router MoE, y advierte de que una versión anterior de 3B entrenada solo con replay bajó de 11,5 a 7,0 sobre 20 y no se fusionó. Este adaptador de 1,5B queda sujeto al mismo criterio de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (r=16) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento QLoRA 4-bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | es (espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros. El adaptador LoRA tiene rango 16 y se entrenó con QLoRA en 4 bits, según la model card. La librería declarada es PEFT y las herramientas de entrenamiento citadas son transformers y TRL, con la técnica SFT (supervised fine-tuning).

El entrenamiento emplea "replay sináptico estratificado" sobre 922 filas del dataset `Jaime333/miu-replay-sinaptico`. Según la descripción del autor, la mezcla incluye "suelo antiguo (claims/axiomas), operativo v3, sinapsis fuertes, nodos salientes y trazas fuertes", con el objetivo de consolidar la especialidad epistémica sin sobrescribir habilidades previas. No se detallan hiperparámetros adicionales, número de épocas, composición exacta por categoría ni si hubo etapas de RLHF o DPO. La model card menciona un "gate EWC" (elastic weight consolidation) como criterio de validación, pero no se especifica si se aplicó durante el entrenamiento o solo como control posterior.

## Capacidades

- Generación de texto en español heredada del modelo base Qwen2.5-1.5B-Instruct.
- Especialidad declarada "epistémica": manejo de claims, axiomas y trazas de razonamiento según el dataset de entrenamiento.
- Razonamiento y matemáticas básicas: capacidades no verificadas en esta ficha; dependen del modelo base.
- Generación de código: no verificada específicamente para este adaptador.
- Tool calling y function calling: no disponible en la información proporcionada para el adaptador (el modelo base Qwen2.5-Instruct sí lo soporta, pero no hay confirmación de que el adaptador lo preserve).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo español declarado.
- Modo "thinking" o etiquetas think: no mencionado en la model card.
- Visión y audio: no soportados.

## Casos de uso

- Experimentación en investigación sobre consolidación de conocimiento: el adaptador sirve para estudiar si el replay estratificado evita el olvido catastrófico en modelos pequeños, comparando métricas antes y después del ajuste.
- Evaluación de técnicas LoRA/QLoRA en español: como caso práctico de adaptación de un modelo de 1,5B con rango 16 y cuantización 4-bit en un repositorio de 0,1 GB.
- Prototipado de asistentes epistémicos en español: para probar flujos donde el modelo debe distinguir afirmaciones, axiomas y razonamientos, siempre que se valide primero contra el set de 20 preguntas.
- Base para pipelines de router MoE: la model card indica que el adaptador está pensado para entrar en un router MoE tras superar el gate EWC, por lo que su uso natural es como componente de un sistema mayor.
- Docencia y demostración de fine-tuning con PEFT: el repositorio es pequeño y reproducible para mostrar el ciclo completo de QLoRA sobre Qwen2.5.
- Comparación de adaptadores del ecosistema MIU: permite contrastar v4 frente a versiones anteriores (como el 3B que bajó de 11,5 a 7,0 sobre 20) en el mismo conjunto de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación contra el set fijo de 20 preguntas y el gate EWC está pendiente. El único dato numérico mencionado es que la versión 3B entrenada solo con replay (v4) bajó de 11,5 a 7,0 sobre 20 y no se fusionó; no se reportan métricas para este adaptador de 1,5B.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3 GB de VRAM, y en cuantización 4-bit alrededor de 1-1,5 GB. No se proporcionan cifras oficiales para el adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para un modelo de 1,5B.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con 4 GB o más; en cuantización 4-bit puede ejecutarse en equipos con 2 GB.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI son compatibles tras fusionar los pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MIU ALMA 1.5B epistemico v4 | Adaptador LoRA sobre 1,5B | No disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) | Adaptador PEFT, requiere modelo base |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | apache-2.0 | Hugging Face (modelo base oficial) | Modelo base sin adaptador |
| Adaptadores LoRA comparables en espanol | Variable | No disponible | Variable | Hugging Face | No se han identificado alternativas concretas en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo porque el adaptador no tiene benchmarks publicados. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Evaluación pendiente: la model card declara que falta la evaluación contra el set fijo de 20 preguntas y el gate EWC; no hay evidencia publicada de que el adaptador mejore al modelo base.
- Riesgo de regresión: el antecedente del 3B que bajó de 11,5 a 7,0 sobre 20 sugiere que el replay solo puede degradar habilidades previas; este adaptador está sujeto al mismo riesgo.
- Dependencia del modelo base: no es un modelo autónomo; requiere Qwen2.5-1.5B-Instruct y la librería PEFT.
- Alcance lingüístico limitado: solo español declarado; no hay evidencia de capacidades multilingües.
- Contexto no especificado: no se documenta la longitud de contexto efectiva del adaptador.
- Sin datos de sesgo, alucinación ni robustez: no se han publicado análisis.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe respetarse.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que valide su comportamiento.
- Procedencia: la model card menciona un zip de origen en "Drive exterior" con md5 `d8a374107299a31c6ad1418bf22f0532`; no se puede verificar la reproducibilidad del entrenamiento con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hector393/miu-alma-1p5b-epistemico-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Jaime333/miu-replay-sinaptico
