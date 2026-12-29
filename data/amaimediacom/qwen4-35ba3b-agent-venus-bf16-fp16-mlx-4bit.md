# AMAImediacom/Qwen4-35BA3B-Agent-Venus-BF16-FP16-MLX-4bit

## Resumen

Qwen4-35BA3B-Agent-Venus-BF16-FP16-MLX-4bit es una redistribucion cuantizada en formato MLX de 4 bits del modelo Agent-Venus-35BA3B, un agente multimodal de mezcla de expertos (MoE) desarrollado por el equipo Venus de Ant Group y publicado el 23 de diciembre de 2026. El modelo original se construye como un ajuste fino (finetune) sobre Qwen4-35B-A3B de Qwen, orientado a tareas de agente: uso de herramientas (tool calling), manejo de archivos, navegacion web y automatizacion de escritorio (computer use).

Con 35.000 millones de parametros totales y 3.000 millones activos por token, el modelo busca un equilibrio entre capacidad агentica y eficiencia computacional, permitiendo ejecuciones locales en hardware de consumo con cuantizacion. La release forma parte de la familia Agent-Venus, que tambien incluye una variante de 125B/6B activos (Agent-Venus-125BA6B) basada en Qwen3.8-Flash-Next.

La relevancia de esta ficha reside en que combina dos tendencias: modelos MoE dispersos que reducen el coste de inferencia y modelos псаpecializados en tareas de agente con vision y control de GUI, con licencia Apache 2.0, lo que facilita su adopcion comercial. Esta distribucion concreta la mantiene el usuario AMAImediacom, no el autor original, y esta disponible solo en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4 bits (esta distribucion); el original en BF16/FP16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 14,8 GB), etiquetado MLX 4-bit |

## Arquitectura y entrenamiento

Agent-Venus-35BA3B es un modelo de mezcla de expertos con 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste de inferencia respecto a un modelo denso equivalente. El tipo de arquitectura declarado en los metadatos es `qwen4_moe`, derivado de Qwen4-35B-A3B, y el pipeline es `image-text-to-text`, por lo que incorpora un codificador de imagen para tareas multimodales.

El modelo se entrena especificamente para tareas de agente: uso de herramientas, manejo de archivos, navegacion web, uso de ordenador (GUI) y seguimiento de instrucciones con conciencia de seguridad. La model card menciona un informe tecnico (arXiv:2612.39625) y una "Codebook" en el repositorio GitHub del proyecto, pero no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta si hay innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Tool calling y function calling, con soporte para el protocolo MCP (MCP-Atlas).
- Ejecucion de agentes multi-paso y multi-turno.
- Uso de ordenador (computer use) y control de interfaces graficas (GUI), incluyendo una "CUA Skill" publicada por el equipo con comprobaciones de herramientas de escritorio y una demo de clic en macOS.
- Seguimiento de habilidades (skill following) y automatizacion de tareas (AutomationBench).
- Navegacion web y tareas en entorno de navegador (WebArena-Verified).
- Uso de terminal y linea de comandos (Terminal-Bench, ALE-CLI).
- Capacidades de seguridad integradas ("safety"), con evaluaciones especificas en la model card.
- Idiomas: ingles y chino.

## Casos de uso

- Automatizacion de escritorio: el modelo puede controlar aplicaciones GUI mediante la CUA Skill (con demo de clic en macOS) para tareas repetitivas como rellenar formularios o navegar menus, gracias a su entrenamiento especifico en computer use.
- Agentes de navegacion web: con soporte de tool calling y evaluacion en WebArena-Verified, puede ejecutar tareas en entornos de navegador simulados o reales como extraccion de datos o gestion de cuentas.
- Asistentes de linea de comandos: su rendimiento en Terminal-Bench 4.1 y ALE-CLI lo hace adecuado para agentes que ejecutan comandos, diagnostican errores y automatizan scripts de shell.
- Orquestacion de herramientas MCP: con puntuaciones destacadas en MCP-Atlas (85,7 en la variante 35B, 89,8 en la de 125B), es util para integrar servidores de herramientas MCP en pipelines de agentes empresariales.
- Automatizacion de flujos de trabajo: su evaluacion en AutomationBench (55,7 en DeepSeek-V4.1-Flash, referencia en la tabla) permite construir bots que encadenan acciones como mover archivos, enviar correos o actualizar registros.
- Analisis multimodal de documentos: al ser image-text-to-text, puede extraer informacion de capturas de pantalla, formularios o imagenes junto con texto, integrandolo en revision de facturas o soporte tecnico.
- Tareas de doblaje y automatizacion multimedia: la model card menciona la plataforma NOESIS de doblaje multilingue automatizado, por lo que podria usarse en pipelines de transcripcion, traduccion en (en/zh) y control de calidad.

## Benchmarks y rendimiento

La model card incluye una tabla parcial de capacidad (se muestran 8 de 20 benchmarks en la imagen y solo parcialmente en el texto). Los datos disponibles se resumen a continuacion. Los numeros estan en porcentaje; la flecha indica mayor es mejor.

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|---:|---:|
| MCP-Atlas | 83,9 | 81,0 | 78,0 | 78,5 | 83,0 | 85,7 | 89,8 |
| Toolathlon-Verified | 75,3 | 75,3 | 73,5 | 73,5 | 73,1 | 75,3 | 77,5 |
| AutomationBench | 55,7 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Skill-Use | no disponible | no disponible | no disponible | no disponible | no disponible | 76,3 | 76,3 |
| WebArena-Verified | no disponible | no disponible | no disponible | no disponible | no disponible | empata | empata |

Notas: la model card afirma que Agent-Venus-125BA6B queda primero en 17 de 20 benchmarks de capacidad y comparte primer puesto con Agent-Venus-35BA3B en Skill-Use (76,3%). La variante de 35B supera a Qwen4-35B-A3B en 19 benchmarks y empata en WebArena-Verified. DeepSeek-V4.1-Flash-1017 lidera en Terminal-Bench 4.1 y ALE-CLI. No se han publicado en la informacion disponible el resto de resultados numericos de los 20 benchmarks, ni los de seguridad y eficiencia.

## Requisitos de hardware

- VRAM estimada: el repo pesa 14,8 GB en cuantizacion MLX 4-bit, por lo que la inferencia cabe en aproximadamente 16 GB de memoria unificada o VRAM (mas margen para el codificador de imagen y la cache KV, no disponible).
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano de 4 bits, el objetivo natural es Apple Silicon con 16-32 GB de memoria unificada (MLA/MLX); el modelo original en BF16/FP16 requeriria aproximadamente 70 GB o mas, propio de A100 80GB, H100 o H200.
- GPU de consumo: cabe en GPU de consumo con 16 GB o mas si se usa una cuantizacion equivalente a 4 bits (por ejemplo RTX 4080/4090 16-24 GB mediante formatos GGUF si estuvieran disponibles, aunque esta distribucion es MLX, orientada a Apple Silicon).
- Opciones de despliegue: el repo indica `transformers`, `safetensors` y etiqueta `endpoints_compatible`; al ser MLX 4-bit, el despliegue natural es mediante el runtime MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota del redistribuidor: el autor de esta cuantizacion indica que su hardware local es una RTX 3060 Laptop de 6 GB y que las busquedas o cuantizaciones de modelos de 9B o mas requieren alquilar H200/Blackwell (coste tipico citado de 100 USD por cuantizacion).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (este, via MLX 4-bit) | 35B / 3B | no disponible | MCP-Atlas 85,7; Skill-Use 76,3 | Apache 2.0 | HF (AMAImediacom y inclusionAI) |
| Agent-Venus-125BA6B | 125B / 6B | no disponible | MCP-Atlas 89,8; Toolathlon 77,5 | Apache 2.0 | HF (inclusionAI) |
| Qwen4-35B-A3B (modelo base) | 35B / 3B | no disponible | MCP-Atlas 83,0; Toolathlon 73,1 | Apache 2.0 | HF (Qwen) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1 y ALE-CLI lideres; AutomationBench 55,7 | no disponible | no disponible |
| GLM-5.3-Flash | no disponible | no disponible | Toolathlon 75,3; MCP-Atlas 81,0 | no disponible | no disponible |
| Hy4-Flash | no disponible | no disponible | Toolathlon 73,5; MCP-Atlas 78,0 | no disponible | no disponible |

La comparativa muestra que Agent-Venus-35BA3B supera a su base Qwen4-35B-A3B en 19 de 20 benchmarks declarados y que la variante de 125B/6B es la mas fuerte del conjunto, aunque con un coste de memoria muy superior.

## Limitaciones y advertencias

- Idioma: solo ingles y chino; no hay soporte documentado de castellano ni de otras lenguas.
- Contexto: la longitud de contexto no esta disponible en la informacion, lo que dificulta planificar agentes con historial largo.
- Alucinacion: no se aportan datos especificos sobre tasas de alucinacion; al tratarse de un modelo de agente con tool use, conviene validar las salidas antes de ejecutar acciones reales.
- Seguridad: el entrenamiento incluye evaluaciones de seguridad, pero la ejecucion de acciones sobre GUI, terminal o navegador implica riesgos de acciones no deseadas; se recomienda supervision humana y sandbox.
- Distribucion no oficial: esta ficha corresponde a una cuantizacion MLX 4-bit de AMAImediacom, un tercero, no al release oficial de Ant Group; el formato MLX limita su uso fuera de Apple Silicon y la cuantizacion a 4 bits puede degradar el rendimiento respecto al BF16/FP16.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el aviso de licencia del modelo base Qwen4-35B-A3B y las condiciones del proyecto NOESIS/DHCF-FNO.
- Repositorio recien creado (29 de diciembre de 2026) con 0 descargas y 0 likes: no hay validacion comunitaria ni resultados reproducidos.
- El README incluye llamadas a donaciones y afirmaciones sobre la infraestructura del redistribuidor que no tienen relacion tecnica con el modelo.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/AMAImediacom/Qwen4-35BA3B-Agent-Venus-BF16-FP16-MLX-4bit
- Modelo original 35B: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo original 125B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Informe tecnico: https://arxiv.org/pdf/2612.39625
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- README en chino: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/README_CN.md
- Organizacion AMAImedia: https://www.amaimedia.com
