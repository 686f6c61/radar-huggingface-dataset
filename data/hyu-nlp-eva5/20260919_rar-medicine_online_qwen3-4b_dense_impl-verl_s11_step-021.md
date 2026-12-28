# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-021

## Resumen
Este modelo es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507 sobre datos de medicina, publicado por el usuario hyu-nlp-eva5 dentro de una campaña experimental llamada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. Se trata del checkpoint correspondiente al paso 21 de entrenamiento, entrenado con el framework veRL (Volcano Engine Reinforcement Learning) sobre rúbricas en línea ("online rubrics"). El modelo es un transformer denso de 4.022.468.096 parámetros en precisión BF16.

El problema que aborda es el de la mejora del razonamiento clínico y la generación de respuestas médicas mediante entrenamiento con refuerzo guiado por rúbricas, un enfoque que se ha popularizado para alinear modelos de lenguaje con criterios de evaluación explícitos en dominios especializados. Por su tamaño (4B parámetros), es relevante para desarrolladores que quieren probar modelos médicos especializados desplegables en una sola GPU de gama alta o en configuraciones cuantizadas de consumo.

La información publicada es muy limitada (checkpoint de investigación intermedio, sin resultados de benchmarks ni descripción de la composición del dataset), por lo que esta ficha se limita a documentar los datos disponibles y marca explícitamente "no disponible" en todo aquello que el autor no ha especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Instruct-2507, no especificada en la model card) |
| Tipos de cuantizacion | BF16 en el directorio raíz; compatibilidad con cuantización estándar de transformers/Qwen3 no confirmada en la card |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (metadatos Hub y model card); la model card indica "research use only" |
| Formato de pesos | Safetensors (HF) y checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros. El entrenamiento se realizó con veRL, un framework de aprendizaje por refuerzo para modelos de lenguaje, bajo el esquema de "online rubrics" (rúbricas generadas o evaluadas en línea para guiar la recompensa). El checkpoint publicado corresponde al paso 21 (`step-021`) de la campaña `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, seed 11.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset, la técnica exacta de RL (GRPO, PPO u otra) ni si hubo fases adicionales de SFT o DPO. El repositorio contiene el modelo en BF16 para inferencia en la raíz y los archivos originales de veRL (solo parámetros) en el subdirectorio `original_checkpoint/`. El tamaño del repositorio (25.7 GB) sugiere múltiples artefactos pesados (checkpoint de optimizador o pasos intermedios), aunque no se detalla su contenido.

## Capacidades
- Generacion de texto conversacional en el dominio medico, derivada de las capacidades de Qwen3-4B-Instruct-2507.
- Razonamiento en varios pasos: la card no describe modo "thinking" ni etiquetas think; no confirmado.
- Soporte de codigo y matematicas: heredado del modelo base, no documentado especificamente para este checkpoint.
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado para este fine-tune (el modelo base Qwen3 lo soporta, pero no se confirma que el ajuste lo conserve).
- Capacidades de agente: no documentadas.
- Capacidad especial: entrenado con refuerzo sobre rubricas ("online rubrics") aplicadas a medicina, orientado a mejorar la calidad de respuestas con criterios explicitos.

## Casos de uso
- Evaluacion academica de metodos de RL con rubricas: el checkpoint sirve como referencia controlada de un paso intermedio (step 21) en un experimento seed 11, util para reproducir curvas de entrenamiento y comparar contra pasos posteriores.
- Prototipo de asistente de preguntas medicas en entornos de investigacion: al estar especializado en medicina y tener 4B parametros, permite experimentar con un chatbot clinico en una sola GPU sin coste de API.
- Generacion de respuestas con criterios evaluables: el entrenamiento con rubricas puede emplearse en pipelines de evaluacion automatica de respuestas medicas donde se necesita un generador alineado con criterios explicitos.
- Base para nuevos fine-tunes medicos: los pesos BF16 sirven como punto de partida para SFT o DPO sobre datasets clinicos adicionales, reduciendo el coste frente a partir de Qwen3-4B-Instruct-2507.
- Analisis de efecto del RL sobre un modelo base pequeno: comparar este checkpoint con Qwen3-4B-Instruct-2507 permite medir la ganancia atribuible al entrenamiento con rubricas en tareas medicas.
- Despliegue local con privacidad de datos: al poder ejecutarse en una GPU consumer (4B), puede integrarse en entornos donde los datos clinicos no pueden salir a APIs externas, siempre que se respete la restriccion "research use only".

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~8 GB en BF16 para inferencia (4.022.468.096 parametros x 2 bytes) mas overhead de KV cache; no especificada por el autor.
- En cuantizacion 4-bit, estimacion orientativa de ~3-4 GB de pesos (no confirmado que el checkpoint cuantice limpiamente con GGUF/AWQ; el formato publicado es safetensors BF16).
- GPU recomendadas: no especificadas. Por tamano, encaja en RTX 4090 (24 GB), A100 40/80 GB, H100, L40S y similares sin problema; probablemente tambien en GPUs consumer de 12-16 GB en BF16 segun longitud de contexto.
- Despliegue: compatible con transformers y text-generation-inference segun los tags del Hub (`text-generation-inference`, `endpoints_compatible`). No hay GGUF publicado por el autor, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-021 | 4.022.468.096 (denso) | No disponible | No publicados | Apache 2.0 (card: research use only) | Hub, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B (denso) | No especificado en la informacion | No disponible en esta ficha | Apache 2.0 | Hub oficial |
| Otros fine-tunes medicos de 3-4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas concretas no puede completarse porque la informacion proporcionada no incluye modelos comparables de la misma categoria (fine-tunes medicos de 4B) ni datos de rendimiento de ninguno de los modelos.

## Limitaciones y advertencias
- La model card declara explicitamente "Research use only", lo que puede entrar en conflicto con la licencia Apache 2.0 de los metadatos; ante cualquier uso comercial habria que consultar al autor.
- Es un checkpoint intermedio (step 21), no un modelo final; no hay evidencia de que su calidad y estabilidad esten validadas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- Modelo especializado en medicina: puede presentar sesgos en dominios fuera del entrenamiento y riesgo de alucinacion clinica que requiere verificacion experta.
- No apto para uso clinico real sin validacion profesional y sin cumplimiento regulatorio (por ejemplo, MDR en la UE).
- La model card no documenta la composicion del dataset ni los posibles sesgos de los datos medicos de entrenamiento.
- No se confirman las capacidades multilingues ni de tool calling heredadas del modelo base.
- El repositorio ocupa 25.7 GB, mas que los pesos del modelo; conviene revisar el contenido de `original_checkpoint/` antes de descargarlo.
- Cero descargas y cero likes en el Hub: proyecto reciente, sin comunidad que haya validado su comportamiento.

## Enlaces
- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-021
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework de entrenamiento veRL: https://github.com/volcengine/verl
