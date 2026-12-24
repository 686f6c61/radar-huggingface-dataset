# Arun63/Agent-Venus-35BA3B

## Resumen

Agent-Venus-35BA3B es un modelo multimodal de tipo mixture-of-experts (MoE) orientado a tareas de agente, desarrollado por el Venus Team de Ant Group (inclusionAI) y distribuido en su cuenta oficial con un mirror comunitario en Hugging Face bajo el ID Arun63/Agent-Venus-35BA3B. Es un ajuste fino (finetune) del modelo base Qwen4-35B-A3B y esta disenado para operar con herramientas, ficheros, navegadores y aplicaciones de escritorio, manteniendo el alcance de la peticion del usuario.

El modelo combina 35.000 millones de parametros totales con 3.000 millones activos por token, lo que permite ejecutar un agente multimodal capaz de procesar imagen y texto con un coste computacional contenido. Su propuesta diferencial es el equilibrio entre capacidad y seguridad: segun la model card, obtiene 81,6 puntos en la media de diez benchmarks de seguridad conductual, por encima del mejor baseline reportado (80,5).

Su relevancia actual radica en que cubre de forma nativa tool use, computer use (GUI), navegacion web y operaciones de terminal y ficheros, dominios donde los modelos generalistas suelen degradarse. En las 20 pruebas de capacidad reportadas obtiene una media de 64,3, superando al modelo base Qwen4-35B-A3B (57,3) en 19 de los 20 benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), multimodal image-text-to-text, familia Qwen4 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repositorio: tamano del repo 113,7 GB, pipeline `image-text-to-text`, etiquetas de agente, multimodal, razonamiento, tool-use, function-calling, computer-use, GUI, safety y MoE. El recuento de parametros aparece marcado en Hugging Face como sin verificar.

## Arquitectura y entrenamiento

Agent-Venus-35BA3B es un modelo MoE multimodal construido como fine-tuning del Qwen4-35B-A3B. Activa 3.000 millones de los 35.000 millones de parametros totales por token, lo que reduce el coste de inferencia respecto a un modelo denso equivalente. La modalidad es image-text-to-text: acepta imagenes y texto como entrada y genera texto, algo necesario para tareas de computer use y navegacion visual (capturas de pantalla de interfaces GUI).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si indica que el entrenamiento persigue completar tareas de forma eficiente respetando el alcance de la peticion del usuario, y que existe un conjunto adicional de evaluacion y publicacion de "codebook" vinculado al proyecto. Tampoco se documenta en la informacion disponible ninguna innovacion especifica de atencion (atencion lineal, decodificacion especulativa u otras).

## Capacidades

- Generacion de texto y razonamiento multimodal, con entrada de imagen y texto.
- Tool use y function calling: puntuacion de 85,7 en MCP-Atlas y 75,3 en Toolathlon-Verified.
- Uso de agentes y ejecucion multi-paso, con seguimiento de skills (76,3 en Skill-Use, 69,9 en SkillsBench).
- Computer use y control de interfaces graficas: 83,1 en OSWorld-Verified, 68,5 en OSWorld 2.1 y 79,0 en WeaveBench.
- Navegacion web y busqueda: 72,8 en VisBrowse, 76,9 en SaaS-Bench y 65,5 en WebArena-Verified.
- Operaciones de terminal y ficheros: 86,7 en Terminal-Bench 2.1, 33,7 en ALE-CLI y 69,2 en Workspace-Bench-Lite.
- Automatizacion (59,8 en AutomationBench) y manejo de hojas de calculo (26,8 en SpreadsheetBench 2).
- Capacidades multilingues limitadas a ingles y chino.
- Alineamiento de seguridad reforzado como parte del diseno del modelo.

## Casos de uso

- Automatizacion de escritorio y RPA: el modelo puede interpretar capturas de pantalla y ejecutar acciones sobre interfaces GUI (83,1 en OSWorld-Verified), lo que lo hace adecuado para orquestar flujos de trabajo sobre aplicaciones heredadas sin API.
- Navegacion web autonoma con vision: su puntuacion en VisBrowse (72,8) y en busca con pagina renderizada lo hace util para recuperar informacion en portales que requieren interaccion visual, no solo HTML.
- "Agentes de terminal y gestion de ficheros: con 86,7 en Terminal-Bench 2.1 puede encadenar comandos, leer y editar ficheros y resolver tareas de administracion dentro de contenedores con supervision humana."
- Orquestacion de herramientas mediante MCP: sus 85,7 puntos en MCP-Atlas permiten conectarlo como cliente de servidores Model Context Protocol en pipelines de automatizacion empresarial.
- Asistentes de productividad con hojas de calculo: su soporte de SpreadsheetBench 2 (26,8, moderado) encaja en tareas de relleno, limpieza y formula generacion asisitida en hojas de calculo.
- Automatizacion de procesos SaaS: su 76,9 en SaaS-Bench lo hace util para flujos sobre aplicaciones web empresariales como CRM, ticketing o gestion de proyectos.
- Despliegue econonomico en produccion: al activar solo 3B parametros, permite servir un agente multimodal con menor VRAM y menor coste por peticion que un modelo denso de 35B.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor). Se comparan con los modelos citados por el autor: DeepSeek-V4.1-Flash-1017, GLM-5.3-Flash, Hy4-Flash, Qwen3.8-Flash-Next, Qwen4-35B-A3B y Agent-Venus-125BA6B.

| Benchmark | Qwen4-35B-A3B (base) | Agent-Venus-35BA3B | DeepSeek-V4.1-Flash-1017 | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|
| MCP-Atlas | 83,0 | 85,7 | 83,9 | 89,8 |
| Toolathlon-Verified | 73,1 | 75,3 | 75,3 | 77,5 |
| AutomationBench | 53,0 | 59,8 | 55,7 | 63,7 |
| GAIA2 | 60,3 | 62,1 | 58,5 | 64,1 |
| SkillsBench | 58,9 | 69,9 | 64,9 | 73,2 |
| Skill-Use | 67,8 | 76,3 | 75,7 | 76,3 |
| Terminal-Bench 2.1 | 85,4 | 86,7 | 87,6 | 88,8 |
| Terminal-Bench 4.1 | 5,6 | 12,1 | 39,4 | 34,3 |
| TUA-Bench | 64,0 | 67,8 | 67,8 | 69,5 |
| ALE-CLI | 27,9 | 33,7 | 36,0 | 34,9 |
| SpreadsheetBench 2 | 24,9 | 26,8 | 27,4 | 31,2 |
| Workspace-Bench-Lite | 65,8 | 69,2 | 63,8 | 71,7 |
| SaaS-Bench | 61,6 | 76,9 | 78,3 | 81,5 |
| WebArena-Verified | 65,5 | 65,5 | 67,1 | 67,2 |
| VisBrowse | 64,5 | 72,8 | 70,4 | 74,6 |
| BrowseComp-V3 | 52,3 | 57,0 | 56,0 | 60,0 |
| MMSearch-Plus | 55,8 | 58,1 | 61,9 | 65,2 |
| OSWorld-Verified | 61,2 | 83,1 | 75,2 | 85,9 |
| OSWorld 2.1 | 60,1 | 68,5 | 69,6 | 70,4 |
| WeaveBench | 55,7 | 79,0 | 80,4 | 83,6 |
| Media (20 benchmarks) | 57,3 | 64,3 | 64,7 | 68,2 |

Segun la model card, Agent-Venus-35BA3B supera a su modelo base en 19 de los 20 benchmarks y empata en WebArena-Verified. Puntos debiles destacados: Terminal-Bench 4.1 (12,1 frente a 39,4 de DeepSeek) y ALE-CLI (33,7 frente a 36,0). El 125BA6B obtiene mejor media global (68,2), pero el 35B lo iguala en Skill-Use (76,3).

En seguridad, la media de diez benchmarks de seguridad conductual es de 81,6 para el 35B y 85,6 para el 125B, frente a un maximo de 80,5 en los baselines.

## Requisitos de hardware

- Peso en disco del repo: 113,7 GB, repartido entre safetensors en precision nativa; no se documentan checkpoints cuantizados.
- VRAM estimada: el modelo base en BF16/FP16 rondaria los 70 GB, por encima de una unica GPU consumer. Con cuantizacion a 8 bits se puede bajar a unos 40-45 GB y a 4 bits a unos 22-25 GB, pero son estimaciones, ya que la model card no publica cifras de cuantizacion ni VRAM medidas.
- GPU recomendadas (orientativo, no confirmado por el autor): H100 80 GB, A100 80 GB o varias A10/A40 para precision completa. En consumer GPU solo cabe con cuantizacion de 4 bits en tarjetas de 24-32 GB, y el autor no confirma activamente este soporte.
- Opciones de despliegue: al estar en formato transformers con safetensors, es directamente cargable con la libreria `transformers`. El soporte para vLLM, llama.cpp, Ollama o TGI no aparece documentado en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, en teoria deberia comportarse como un modelo de 3B en computo por token, siempre que el framework sepa aprovechar la arquitectura MoE.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Media de capacidades | Seguridad (media 10) | Licencia |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B | 35B / 3B | no disponible | 64,3 | 81,6 | Apache 2.0 |
| Agent-Venus-125BA6B | 125B / 6B | no disponible | 68,2 | 85,6 | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | 57,3 | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 64,7 | no disponible | no disponible |
| GLM-5.3-Flash | no disponible | no disponible | 61,3 | no disponible | no disponible |

Notas: la media de capacidades agrupa los 20 benchmarks de la model card. Los datos de contexto, licencia y seguridad de los modelos comparados no figuran en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte para ingles y chino; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Ventana de contexto: no especificada en la model card, por lo que no se puede garantizar un comportamiento fiable en conversaciones largas o en tareas de agente multi-paso extensas.
- Degradacion en tareas de terminal complejas: obten 12,1 en Terminal-Bench 4.1 y 33,7 en ALE-CLI, muy por debajo de DeepSeek-V4.1-Flash-1017 (39,4 y 36,0).
- Hojas de calculo: con 26,8 en SpreadsheetBench 2 es la tarea mas debil del bloque de productividad.
- Riesgo de alucinacion y errores de accion: en tareas de computer use y web navegacion el modelo ejecuta acciones sobre sistemas reales; se recomienda supervision humana y permisos acotados.
- Estado del repositorio: el ID `Arun63/Agent-Venus-35BA3B` es un mirror comunitario con 0 descargas y 0 likes, creado y actualizado en la misma marca de tiempo; la distribucion oficial es la cuenta inclusionAI/Agent-Venus-35BA3B.
- Recuento de parametros sin verificar: Hugging Face marca el conteo como no verificado, por lo que las cifras de 35B/3B proceden de la model card del autor.
- Licencia Apache 2.0: permite uso comercial, pero no se recogen las condiciones de los modelos base de Qwen ni avisos de terceros en la informacion disponible.
- Seguridad: aunque obtiene 81,6 en la media de seguridad, sigue por debajo del 125BA6B (85,6) y el autor no publica el desglose por benchmark en la informacion suministrada.
- Sin benchmarks de codigo o matematicas clasicos (HumanEval, GSM8K) en la informacion disponible; solo evaluaciones de agente.

## Enlaces

- Mirror comunitario en Hugging Face: https://huggingface.co/Arun63/Agent-Venus-35BA3B
- Repositorio oficial 35BA3B: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Repositorio oficial 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia Apache 2.0: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metodologia del AA Safety Index v1: https://artificialanalysis.ai/methodology/safety-index
