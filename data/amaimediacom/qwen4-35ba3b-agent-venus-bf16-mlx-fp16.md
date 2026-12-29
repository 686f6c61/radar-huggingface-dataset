# AMAImediacom/Qwen4-35BA3B-Agent-Venus-BF16-MLX-fp16

## Resumen

Qwen4-35BA3B-Agent-Venus-BF16-MLX-fp16 es una conversión a peso fp16 en formato MLX del modelo Agent-Venus-35BA3B, desarrollado por el Venus Team de Ant Group (inclusionAI) y redistribuido por el usuario AMAImediacom. Se trata de un modelo de mezcla de expertos (MoE) multimodal de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, diseñado para tareas agénticas: uso de herramientas, manejo de ficheros, navegadores, aplicaciones de escritorio y computer use.

El modelo surge como un ajuste fino del Qwen4-35B-A3B y está optimizado para completar tareas respetando el alcance de la petición del usuario, con enfoque explícito en la frontera capacidad-seguridad. Se publica bajo licencia Apache 2.0 y soporta entradas image-text-to-text, razonamiento, function calling y control de interfaz gráfica.

Es relevante porque los pesos fp16 en MLX permiten ejecutar un MoE de 35B en Apple Silicon con un solo flujo de inferencia nativo, sin recurrir a cuantizaciones agresivas, en un momento en el que las evaluaciones agénticas (MCP-Atlas, Terminal-Bench o ALE-CLI) se han convertido en el eje de comparación entre modelos. El repositorio ocupa 113,7 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformers, tipo `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (metadatos del Hub); 35B segun la model card del base Agent-Venus-35BA3B |
| Parametros activos | Aproximadamente 3B (variante 35BA3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (MLX); el autor menciona quants GGUF y MoE como trabajo de research, pero no se detallan niveles en esta ficha |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX fp16); libreria transformers |
| Repositorio | AMAImediacom/Qwen4-35BA3B-Agent-Venus-BF16-MLX-fp16 (113,7 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B (finetune) |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con expertos dispersos (aproximadamente 3B activos de 35B totales segun la nomenclatura 35BA3B), heredado del Qwen4-35B-A3B. El ajuste corresponde al modelo Agent-Venus-35BA3B del Venus Team de Ant Group, entrenado para tareas agénticas en cuatro dominios: uso de herramientas y seguimiento de skills, uso de navegador, uso de terminal/CLI y computer use (GUI de escritorio). La model card indica que el entrenamiento persigue completar tareas de forma eficiente respetando el alcance de la peticion, lo que sugiere una mezcla de datos de agentic trajectories con supervision de seguridad.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF, DPO o RL con recompensa verificable. Si se menciona un "codebook" tecnicamente asociado al proyecto (github inclusionAI/Agent-Venus/codebook) y un technical report en arXiv (2612.39625), pero su contenido no se incluye en la ficha. La conversión a fp16/MLX es de AMAImediacom, que describe trabajo local en una Mechrevo Kuangshi GM7AG0M (RTX 3060 Laptop 6 GB, 64 GB DDR5, i7-12700H) y la necesidad de alquilar H200/Blackwell para busca y cuantizaciones de 9B en adelante.

## Capacidades

- Generacion de texto multimodal: entrada image-text-to-text, con razonamiento textual y sobre imagenes.
- Razonamiento multi-paso para agentes y descomposicion de tareas.
- Tool use y function calling: la model card reporta resultados en MCP-Atlas (85,7 en el 35BA3B) y Toolathlon-Verified (75,3), lo que implica soporte de invocacion estructurada de herramientas.
- Uso de skills y seguimiento de instrucciones operativas (Skill-Use: 76,3 en el 35BA3B, empatado con el 125BA6B).
- Computer use y control de GUI de escritorio, con una CUA Skill publicada el 2026-12-25 (desktop tool checks y demo de click en macOS).
- Automatizacion de tareas en escritorio, navegador y terminal (AutomationBench, WebArena-Verified, Terminal-Bench 4.1, ALE-CLI).
- Manejo de ficheros y entornos tipo workspace (Workspace-Bench-Lite, split en ingles).
- Capacidades multilingues limitadas a ingles y chino en la model card; los tags declaran `ar` en metadatos, pero no se acredita soporte en el cuerpo.
- Enfoque de seguridad: la model card sitúa el modelo en la "Capability–Safety Frontier", con evaluaciones especificas de seguridad.
- No se mencionan modos de thinking explicito, audio ni video en la informacion disponible.

## Casos de uso

- Automatizacion de tareas de escritorio (RPA con LLM): el modelo puede controlar raton y teclado mediante la CUA Skill publicada, con demo de click en macOS; encaja en flujos de rellenado de formularios, extraccion de datos de aplicaciones nativas y migracion de información entre programas.
- Agentes de navegador para investigacion y compras: la puntuacion en WebArena-Verified y el encuadre agéntico permiten tareas multi-paso en sitios web (iniciar sesion, buscar, comparar, completar formularios) con verificacion de estado.
- Asistentes de terminal y operaciones CLI: los resultados en Terminal-Bench 4.1 y ALE-CLI lo hacen adecuado para agentes que ejecutan comandos, inspeccionan logs y reparan entornos de desarrollo o sistemas.
- Integracion de herramientas MCP en IDEs y plataformas de datos: el resultado de 85,7 en MCP-Atlas indica que el modelo sabe descubrir y encadenar herramientas externas, util en asistentes internos de empresa que consultan bases de datos, tickets y APIs.
- Gestion documental multimodal: al ser image-text-to-text, puede extraer datos de capturas, facturas y PDF escaneados y ejecutar la accion posterior (registro en CRM, clasificacion, transferencia a un sistema) en un mismo turno.
- Dubbing y automatizacion de medios dentro de NOESIS: la model card indica que el modelo se libera dentro de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform (framework DHCF-FNO), por lo que encaja en pipelines de localizacion y transcripcion asistida.
- Evaluacion interna de agentes: como reference model Apache 2.0 en fp16/MLX, sirve como baseline sin cuantizar para comparar pipelines de agentes en Apple Silicon frente a las versiones cuantizadas.

## Benchmarks y rendimiento

La model card original del base Agent-Venus-35BA3B incluye resultados del Venus Team para el 35BA3B comparado con DeepSeek-V4.1-Flash-1017, GLM-5.3-Flash, Hy4-Flash, Qwen3.8-Flash-Next, Qwen4-35B-A3B y Agent-Venus-125BA6B. Los datos publicados en la informacion disponible son parciales (la tabla queda truncada en AutomationBench):

| Benchmark | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|
| MCP-Atlas | 83,0 | 85,7 | 89,8 |
| Toolathlon-Verified | 73,1 | 75,3 | 77,5 |
| AutomationBench | no disponible (tabla truncada) | no disponible (tabla truncada) | no disponible (tabla truncada) |
| Skill-Use | no disponible | 76,3 | 76,3 |

En el cuerpo de la model card se cita que el 35B supera al Qwen4-35B-A3B en 19 de 20 benchmarks y empata en WebArena-Verified, y que DeepSeek-V4.1-Flash-1017 lidera en Terminal-Bench 4.1 y ALE-CLI. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de la conversion fp16/MLX concreta de este repositorio.

## Requisitos de hardware

- VRAM/ memoria para los pesos fp16: alrededor de 113 GB de repo, congruente con ~56,8 B parametros en fp16 (~113 GB). En un Mac con memoria unificada, se necesita un equipo con al menos 128 GB de RAM unificada (Mac Studio M2/M3 Ultra 192 GB o similar) para cargar la copia completa en MLX.
- GPU NVIDIA: la version fp16 exige H100 80 GB en configuracion multi-GPU o H200/B200 para una sola GPU; se cita en la model card que las cuantizaciones de 9B en adelante y busquedas requieren H200/Blackwell alquilados (en torno a 100 USD por quant, segun el propio autor).
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una RTX 3060 Laptop 6 GB en fp16; las cuantizaciones 4-bit o GGUF de nivel Q4 requeririan revisiones adicionales que no constan en esta ficha.
- Apple Silicon: el formato MLX fp16 esta pensado para Macs con 96-192 GB de memoria unificada; encaja en un Mac Studio 192 GB y en MacBook Pro M4 Max 128 GB al limite.
- Opciones de despliegue: MLX (inferencia en Apple Silicon), transformers con safetensors sobre hardware CUDA; vLLM, llama.cpp, Ollama y TGI no se confirman en la informacion disponible para este repo concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Puntos fuertes segun datos disponibles |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Apache 2.0 | MCP-Atlas 83,0; Toolathlon-Verified 73,1 |
| Agent-Venus-35BA3B (origen de esta ficha) | 35B / 3B | no disponible | Apache 2.0 | MCP-Atlas 85,7; Toolathlon-Verified 75,3; Skill-Use 76,3 |
| Agent-Venus-125BA6B | 125B / 6B | no disponible | Apache 2.0 | MCP-Atlas 89,8; Toolathlon-Verified 77,5; Skill-Use 76,3 |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Lidera Terminal-Bench 4.1 y ALE-CLI; MCP-Atlas 83,9 |
| GLM-5.3-Flash | no disponible | no disponible | no disponible | MCP-Atlas 81,0; Toolathlon-Verified 75,3 |
| Hy4-Flash / Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | MCP-Atlas 78,0 / 78,5 |

La variante fp16/MLX de AMAImediacom comparte el rendimiento del Agent-Venus-35BA3B, pero difiere en formato (MLX) y requisitos de memoria (fp16 completa en lugar de cuantizada). Frente al Qwen4-35B-A3B base, el ajuste Agent-Venus muestra mejoras de +2,7 puntos en MCP-Atlas y +2,2 en Toolathlon-Verified, según los datos citados.

## Limitaciones y advertencias

- Licencia Apache 2.0 permite uso comercial, pero la model card incluye la plantilla de autoría de AMAImediacom con enlaces a donaciones (Boosty, Buy Me a Coffee, DonationAlerts) que no son requisitos legales; se recomienda ignorarlos en integraciones productivas.
- Soporte de idiomas restringido: la model card declara `en` y `zh`; los tags del Hub listan `ar`, y la web del autor menciona dubbing multilingue, lo que genera una discrepancia no resuelta.
- Riesgo de alucinacion no cuantificado: no hay datos de calibracion ni de tasas de alucinacion en la informacion disponible; en tareas agenticas con ejecucion de acciones (GUI, terminal) los errores pueden tener efectos reales sobre el sistema.
- Riesgo de sobre-alcance en tareas agenticas: el propio encuadre del modelo ("respetando el alcance de la peticion") implica que sin supervision puede ejecutar acciones no autorizadas; se recomienda sandbox y confirmacion humana en computer use.
- La puntuacion de seguridad se cita en la figura y secciones pero no se detalla en la informacion proporcionada; no hay umbrales publicados.
- Contexto: la longitud de contexto no esta declarada en la informacion disponible; condiciona la planificacion de agentes multi-turno con memoria larga.
- Conversión no oficial: AMAImediacom declara no ser el autor del modelo base; la conversión MLX fp16 puede introducir diferencias numericas respecto a los pesos BF16 originales, y tiene 0 descargas y 0 likes, sin comunidad de verificacion.
- La model card original de Agent-Venus-35BA3B se refiere a la plataforma NOESIS/DHCF-FNO y al autor Ilia Bolotnikov, mientras que el proyecto Agent-Venus se atribuye a "Venus Team, Ant Group"; debe revisarse la cadena de autoría antes de citar el origen en publicaciones.
- No hay chequeo de integridad de la conversion ni de reproducibilidad de los benchmarks en la informacion disponible.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/AMAImediacom/Qwen4-35BA3B-Agent-Venus-BF16-MLX-fp16
- Modelo base en el Hub: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agent-Venus-35BA3B (original): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Agent-Venus-125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Technical report: https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo macOS de click: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
