# certen/DrC-ILP-4B

## Resumen

DrC-ILP-4B es un adaptador LoRA para MLX desarrollado por el usuario certen, construido sobre el modelo base `mlx-community/Qwen3-4B-4bit` (una cuantizacion de 4 bits de Qwen3-4B). Su proposito es especializar el modelo base en tareas de seleccion de opciones gobernada por reglas, verificacion calibrada de evidencia, cumplimiento estricto de restricciones y abstencion segura cuando falta informacion requerida.

El adaptador se presenta como "no destructivo": se carga junto al modelo base sin sobrescribir sus pesos, y esta orientado a entornos Apple Silicon mediante la libreria `mlx`. Forma parte de una familia de modelos companion del autor (DrC-Decision-4B y DrC-Think-4B) enfocados en toma de decisiones estructurada y razonamiento deliberativo.

Su relevancia radica en que aborda un problema practico de los agentes LLM en produccion: la violacion de restricciones y la seleccion de acciones prohibidas. Segun los datos de la model card, el adaptador reduce las violaciones de acciones prohibidas a 0,0% en los conjuntos evaluados y mejora la precision de decision entre 35 y 50 puntos porcentuales frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con adaptador LoRA sobre cuantizacion MLX de 4 bits |
| Parametros totales | 4B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (modelo base `mlx-community/Qwen3-4B-4bit`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA; libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `mlx-community/Qwen3-4B-4bit`, una version cuantizada a 4 bits del Qwen3-4B en formato MLX para Apple Silicon. El adaptador se carga de forma no destructiva junto al modelo base, de modo que los pesos originales no se modifican. La model card etiqueta el enfoque como "neuro-symbolic" y orientado a "decision-making" y "constraint-satisfaction", lo que sugiere un entrenamiento supervisado sobre ejemplos de seleccion de acciones bajo restricciones en lenguaje natural.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la configuracion del LoRA (rango, capas objetivo, hiperparametros). La unica innovacion tecnica destacable documentada es el formato de adaptador no destructivo y la integracion con un "DrC runtime" que, segun el autor, es necesario para alcanzar el 0,0% de violaciones de acciones prohibidas.

## Capacidades

- Seleccion de opciones gobernada por reglas: elige una accion valida entre un conjunto de opciones dadas, respetando restricciones expresadas en lenguaje natural.
- Verificacion calibrada de evidencia: distingue hechos respaldados, refutados y ausentes en texto en lenguaje natural, en lugar de adivinar sobre condiciones no declaradas.
- Cumplimiento estricto de restricciones: evalua restricciones cambiantes en lenguaje natural, con 0,0% de violaciones de acciones prohibidas cuando se combina con el runtime DrC.
- Abstencion segura: devuelve una opcion de abstencion cuando falta informacion requerida para decidir.
- Generacion de texto: hereda las capacidades del modelo base Qwen3-4B.
- Soporte multimodal: no disponible en el adaptador (la model card menciona decisiones multimodales solo para el modelo companion DrC-Decision-4B).
- Modo thinking: el ejemplo de codigo desactiva el modo thinking del modelo base (`enable_thinking=False`); no se documenta su uso con el adaptador.
- Tool calling y agentes multi-paso: la model card evalua "General Multi-Step Tool Use" sin regresion respecto al modelo base (41,7% de tasa de acierto en ambos).

## Casos de uso

- Puerta de acciones en agentes de codigo: el adaptador actua como filtro de decision entre acciones como ejecutar, revertir o solicitar informacion, con 96,1% de precision en el conjunto "Coding-Agent Action Gate" (N=76) y 0,0% de violaciones de acciones prohibidas. Es adecuado porque el modelo base solo alcanza 46,1% en la misma tarea.
- Gestion de cambios en produccion: evalua tickets de migracion o despliegue contra restricciones (ventanas de congelacion, aprobaciones on-call, incidentes activos) y decide si promover, abortar o abstenerse, como muestra el ejemplo de migracion de base de datos de la model card.
- Control de calidad en cadena de frio: decide entre liberar, cuarentenar o abstenerse en funcion de lecturas de temperatura y estado de los precintos, como en el ejemplo del envio #910 con lectura de 4,1 C frente a un umbral de 8,0 C.
- Revision de transferencias financieras: verifica si existen datos de beneficiario y cribado de sanciones antes de aprobar o rechazar una transferencia, absteniendose cuando falta el resultado de compliance (ejemplo WT-771 de la model card).
- Sistemas de decision con evidencia incompleta: en flujos donde la informacion puede faltar, la verificacion calibrada de evidencia (Brier Skill Score de 0,635 frente a 0,439 del base) reduce la tendencia a inventar condiciones no declaradas.
- Despliegue local en Apple Silicon: al ser un adaptador MLX sobre un modelo de 4 bits, puede ejecutarse en portatiles y equipos Mac con memoria unificada mediante `mlx-lm`, util para prototipado de politicas de decision sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Qwen3-4B-4bit base | DrC-ILP-4B | Delta |
|---|---|---|---|---|
| Perturbaciones de politica con acciones cerradas (N=48) | Precision de decision | 56,2% | 91,7% | +35,5 pp |
| Perturbaciones de politica con acciones cerradas (N=48) | Violaciones de acciones prohibidas | 4,2% | 0,0% | -4,2 pp |
| Puerta de acciones de agente de codigo (N=76, 5 acciones + abstencion) | Precision de decision | 46,1% | 96,1% | +50,0 pp |
| Puerta de acciones de agente de codigo (N=76) | Violaciones de acciones prohibidas | 0,0% | 0,0% | 0,0 pp |
| Calibracion de evidencia en consultas no vistas (N=144) | Precision | 51,4% | 60,4% | +9,0 pp |
| Calibracion de evidencia en consultas no vistas (N=144) | Brier Skill Score | 0,439 | 0,635 | +0,196 |
| Uso general de herramientas multi-paso | Tasa de acierto | 41,7% | 41,7% | 0,0 pp (sin regresion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: al partir de una cuantizacion de 4 bits de un modelo de 4B parametros, se estima un consumo de memoria del orden de 2-3 GB para los pesos, mas overhead de contexto y del adaptador LoRA; no se proporcionan cifras oficiales.
- GPU recomendadas: no se documentan GPU dedicadas; el modelo esta orientado a Apple Silicon mediante MLX.
- Compatibilidad con GPU de consumo: el formato MLX apunta a equipos Mac con memoria unificada; no se indica compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` (CLI `python -m mlx_lm generate` y API Python `mlx_lm.load` con `adapter_path`); descarga mediante `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-ILP-4B | 4B (base) + LoRA | No disponible | Seleccion de opciones y cumplimiento de restricciones | Apache 2.0 | Hugging Face (`certen/DrC-ILP-4B`) |
| DrC-Decision-4B | 4B (base) | No disponible | Decisiones estructuradas y multimodales sub-milisegundo | No disponible | Hugging Face (`certen/DrC-Decision-4B`) |
| DrC-Think-4B | 4B (base) | No disponible | Razonamiento deliberativo multi-paso | No disponible | Hugging Face (`certen/DrC-Think-4B`) |
| Qwen3-4B-4bit (base) | 4B | No disponible | Generacion de texto general | Apache 2.0 (heredada) | Hugging Face (`mlx-community/Qwen3-4B-4bit`) |

No se dispone de datos de benchmarks de los modelos companion ni de comparativas con modelos de otros autores.

## Limitaciones y advertencias

- El 0,0% de violaciones de acciones prohibidas se reporta "cuando se combina con el runtime DrC"; no esta claro que el adaptador por si solo alcance esos resultados.
- Los benchmarks se limitan a conjuntos propios del autor (N=48, N=76, N=144) y no a estandares publicos, por lo que la generalizacion a otros dominios no esta verificada.
- El modelo esta disenado para seleccion de opciones con restricciones; su rendimiento en generacion abierta o tareas generales no se evalua mas alla de la no regresion en uso de herramientas (41,7%).
- El adaptador depende del formato MLX y de Apple Silicon; no hay versiones GGUF ni safetensors documentadas para otros ecosistemas.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; la verificacion calibrada de evidencia sugiere una reduccion de suposiciones sobre condiciones no declaradas, pero no hay datos cuantitativos de tasas de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Qwen3-4B.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos del adaptador podrian no estar publicados o son de muy pequeno tamano; conviene verificarlo antes de usarlo en produccion.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue especifico del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/certen/DrC-ILP-4B
- Modelo companion DrC-Decision-4B: https://huggingface.co/certen/DrC-Decision-4B
- Modelo companion DrC-Think-4B: https://huggingface.co/certen/DrC-Think-4B
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
