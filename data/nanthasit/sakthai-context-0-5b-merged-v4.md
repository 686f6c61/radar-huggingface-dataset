# Nanthasit/sakthai-context-0.5b-merged-v4

## Resumen

SakThai Context 0.5B Tools SFT v4 (merged BF16) es un ajuste fino (LoRA fusionado en BF16) del modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit. Su objetivo es especializar un modelo pequeno de 0,5B parametros en tareas de tool calling y function calling conversacional, usando el renderizador de prompt bench-v2 (ChatML de Qwen con etiquetas de llamada a herramientas).

El modelo se entrena exclusivamente sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (version v1.1.0, subconjunto agentic_tools con 3.083 filas de entrenamiento y 342 de validacion), con perdida solo sobre el turno del asistente, 1,5 epocas y seleccion del mejor checkpoint por perdida de validacion (eval_loss=0,6150 en el checkpoint 192). La relevancia practica reside en que demuestra un flujo completo de ajuste de un modelo de 0,5B para agentes con llamadas a herramientas, desplegable en hardware muy modesto.

La arquitectura subyacente es Qwen2 (transformer decoder-only), con licencia Apache 2.0 y pesos en safetensors. No se proporcionan datos sobre longitud de contexto, idiomas soportados ni cuantizaciones especificas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, derivado de Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5B (segun nombre del modelo y modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (merged BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros de la familia Qwen2. Sobre el se aplica un ajuste fino con LoRA de rango 16, alpha 32 y alcance all-linear, posteriormente fusionado en BF16. El entrenamiento usa el dataset Nanthasit/sakthai-cycle-suite-v1 v1.1.0 (subconjunto agentic_tools, 3.083 filas de entrenamiento y 342 de validacion), con perdida calculada unicamente sobre los tokens del asistente (assistant-only loss), 1,5 epocas y checkpointing a mitad de epoca con evaluacion cada 96 pasos. El mejor checkpoint se selecciona por perdida de validacion (eval_loss=0,6150, checkpoint-192).

El formato de prompt empleado es el renderizador bench-v2, basado en ChatML de Qwen con etiquetas de llamada a herramientas (tool_call). El autor indica que no hay contaminacion con bench-v2: el entrenamiento se realizo estrictamente sobre sakthai-cycle-suite-v1, excluyendo los prompts de bench-v2. El script de entrenamiento y evaluacion (train_eval_v4.py) se incluye en el repositorio. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato ChatML de Qwen.
- Tool calling y function calling mediante etiquetas de llamada a herramientas (tool_call) segun el renderizador bench-v2.
- Razonamiento multi-paso orientado a agentes, segun el subconjunto agentic_tools del dataset de entrenamiento.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles.
- Capacidades generales heredadas del modelo base Qwen2.5-0.5B-Instruct (generacion de texto, codigo basico), aunque no se documentan explicitamente en la model card.

## Casos de uso

- Agentes conversacionales con llamadas a herramientas: el modelo puede generar llamadas estructuradas a funciones en formato tool_call, adecuado para asistentes que consultan APIs o ejecutan acciones sencillas en entornos con recursos limitados.
- Asistentes de atencion al cliente en dispositivos locales: al ser un modelo de 0,5B, puede ejecutarse en CPU o GPU consumer y gestionar dialogos con invocacion de funciones (consultas de pedidos, estado de tickets) sin depender de la nube.
- Prototipado rapido de pipelines de function calling: sirve como banco de pruebas para validar formatos de prompt y esquemas de herramientas antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.
- Enrutamiento de intenciones en sistemas multi-agente: el modelo puede decidir que herramienta invocar en funcion de la peticion del usuario, actuando como capa de despacho ligera.
- Educacion e investigacion sobre ajuste fino: el repositorio incluye el script de entrenamiento (train_eval_v4.py), lo que lo convierte en un ejemplo reproducible de SFT con LoRA para tool calling en modelos pequenos.
- Despliegue en entornos edge o embebidos: con pesos BF16 de aproximadamente 1 GB en el repositorio, es viable en dispositivos con poca memoria una vez cuantizado, aunque las cuantizaciones no estan documentadas oficialmente.
- Evaluacion comparativa de checkpoints: el autor publica resultados en Nanthasit/sakthai-bench-v2/results/ y Nanthasit/eval_results/sakthai-v4/ con comparacion a tres bandas frente al base y a la version v3, util para estudiar el efecto del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los repositorios Nanthasit/sakthai-bench-v2/results/ y Nanthasit/eval_results/sakthai-v4/ para una comparacion a tres bandas frente a Qwen/Qwen2.5-0.5B-Instruct y Nanthasit/sakthai-context-0.5b-merged-v3, pero los valores concretos no se incluyen en la informacion proporcionada. El unico dato numerico disponible es la perdida de validacion del mejor checkpoint (eval_loss=0,6150).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en BF16 para los pesos (tamano del repositorio: 1,0 GB); el consumo real depende de la longitud de contexto y del overhead de la libreria, no documentado.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente en BF16; tambien viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles (etiqueta endpoints_compatible). No se documenta soporte explicito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v4 | 0,5B | no disponible | eval_loss=0,6150 (validacion propia); sin benchmarks publicados en la informacion | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | no disponible en la informacion | referencia de comparacion en los resultados del autor, valores no disponibles | apache-2.0 | Hugging Face, ampliamente usado |
| Nanthasit/sakthai-context-0.5b-merged-v3 | 0,5B | no disponible | referencia de comparacion en los resultados del autor, valores no disponibles | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (por ejemplo, otros modelos de 0,5B especializados en tool calling) mas alla de las referencias internas del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base, no evaluados en la informacion disponible.
- Riesgo de alucinacion: propio de modelos de 0,5B; no se han publicado evaluaciones de fidelidad en llamadas a herramientas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el nombre "sakthai" sugiere foco en tailandes, pero no se confirma en la informacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que no existe validacion comunitaria; el recuento de parametros no esta verificado y el tamano se infiere del nombre y del modelo base.
- El formato de prompt es especifico (renderizador bench-v2 con etiquetas tool_call); usarlo con otro formato puede degradar el rendimiento en tool calling.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue directo en herramientas como llama.cpp u Ollama sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de evaluacion (bench-v2): https://huggingface.co/Nanthasit/sakthai-bench-v2
- Resultados de evaluacion (v4): https://huggingface.co/Nanthasit/eval_results
- Version anterior: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
