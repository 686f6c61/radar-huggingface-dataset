# inclusionAI/Agent-Venus-35BA3B

## Resumen

Agent-Venus-35BA3B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por el Venus Team de Ant Group (inclusionAI), disenado especificamente para tareas agenticas: uso de herramientas, operacion de ficheros, navegacion web y control de aplicaciones de escritorio. Es un fine-tune del modelo base Qwen4-35B-A3B, con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un despliegue relativamente economico para su capacidad.

El modelo forma parte de la familia Agent-Venus, junto a la variante mayor Agent-Venus-125BA6B (125B totales, 6B activos). Su propuesta central es avanzar en la frontera capacidad-seguridad en inteligencia agentica eficiente: no solo resuelve tareas complejas con herramientas, sino que lo hace respetando el alcance de la peticion del usuario, con un enfasis explicito en seguridad conductual. Se distribuye bajo licencia Apache 2.0 y soporta ingles y chino.

Su relevancia actual radica en que cubre un nicho muy concreto (agentes multimodales con vision, tool calling, computer use y GUI) con un tamano que cabe en hardware de gama alta de consumo o en una unica GPU de datacenter, y con resultados competitivos frente a modelos significativamente mayores en benchmarks agenticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Agent-Venus-35BA3B es un fine-tune del modelo base Qwen4-35B-A3B, un transformer MoE multimodal con capacidad de procesamiento image-text-to-text. La arquitectura MoE con 35B parametros totales y solo 3B activos por token reduce drasticamente el coste computacional de inferencia frente a un modelo denso equivalente, manteniendo una capacidad de representacion propia de un modelo de mayor tamano.

El entrenamiento se orienta a tareas agenticas en cuatro dominios: uso de herramientas y seguimiento de skills, operaciones de terminal y ficheros, navegacion web y busqueda, y computer use (control de GUI y aplicaciones de escritorio). La model card menciona un enfasis en seguridad agentica y conductual, con evaluacion en 11 benchmarks de seguridad de agentes y en el AA Safety Index v1. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Uso de herramientas y function calling (tool use).
- Seguimiento de skills e instrucciones complejas multi-paso.
- Operaciones de terminal y manipulacion de ficheros.
- Navegacion web y busqueda (browser use, web search).
- Computer use: control de aplicaciones de escritorio e interfaces graficas (GUI).
- Razonamiento agentico multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Enfasis en seguridad conductual y respeto del alcance de la peticion del usuario.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede operar interfaces graficas y aplicaciones de escritorio (computer use), adecuado para RPA moderno donde los selectores clasicos fallan y se necesita comprension visual de la pantalla.
- Agentes de navegacion web: con soporte de browser use y web search, puede completar flujos en sitios SaaS (formularios, consultas, extraccion de datos) de forma autonoma.
- Asistentes de terminal y DevOps: las capacidades de terminal y ficheros permiten integrarlo en pipelines para ejecutar comandos, editar ficheros de configuracion y diagnosticar errores, con 3B parametros activos que reducen el coste por paso.
- Orquestacion de herramientas via MCP: el soporte de tool calling y MCP lo hace apto como cerebro de agentes que invocan APIs y herramientas externas en cadenas multi-paso.
- Procesamiento de documentos con vision: al ser image-text-to-text, puede extraer informacion de capturas, PDFs renderizados o formularios, combinando vision y razonamiento.
- Agentes con requisitos de seguridad: su entrenamiento en seguridad conductual lo hace adecuado para entornos donde el agente debe ceñirse estrictamente al alcance de la peticion del usuario, reduciendo acciones no solicitadas.
- Automatizacion de hojas de calculo: con resultados en SpreadsheetBench 2, puede asistir en tareas de manipulacion de hojas de calculo dentro de flujos de trabajo de oficina.

## Benchmarks y rendimiento

Resultados de capacidad (porcentajes, mayor es mejor) frente a modelos comparables:

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|
| MCP-Atlas | 83.9 | 81.0 | 83.0 | 85.7 | 89.8 |
| Toolathlon-Verified | 75.3 | 75.3 | 73.1 | 75.3 | 77.5 |
| AutomationBench | 55.7 | 46.5 | 53.0 | 59.8 | 63.7 |
| GAIA2 | 58.5 | 61.0 | 60.3 | 62.1 | 64.1 |
| SkillsBench | 64.9 | 54.0 | 58.9 | 69.9 | 73.2 |
| Skill-Use | 75.7 | 72.9 | 67.8 | 76.3 | 76.3 |
| Terminal-Bench 2.1 | 87.6 | 84.3 | 85.4 | 86.7 | 88.8 |
| Terminal-Bench 4.1 | 39.4 | 25.3 | 5.6 | 12.1 | 34.3 |
| TUA-Bench | 67.8 | 61.4 | 64.0 | 67.8 | 69.5 |
| ALE-CLI | 36.0 | 29.1 | 27.9 | 33.7 | 34.9 |
| SpreadsheetBench 2 | 27.4 | 30.8 | 24.9 | 26.8 | 31.2 |
| Workspace-Bench-Lite | 63.8 | 68.3 | 65.8 | 69.2 | 71.7 |
| SaaS-Bench | 78.3 | 71.6 | 61.6 | 76.9 | 81.5 |
| WebArena-Verified | 67.1 | 62.1 | 65.5 | 65.5 | 67.2 |
| VisBrowse | 70.4 | 68.1 | 64.5 | 72.8 | 74.6 |
| BrowseComp-V³ | 56.0 | 55.7 | 52.3 | 57.0 | 60.0 |
| MMSearch-Plus | 61.9 | 59.0 | 55.8 | 58.1 | 65.2 |
| OSWorld-Verified | 75.2 | 78.6 | 61.2 | 83.1 | 85.9 |
| OSWorld 2.1 | 69.6 | 64.0 | 60.1 | 68.5 | 70.4 |
| WeaveBench | 80.4 | 77.9 | 55.7 | 79.0 | 83.6 |
| **Media** | 64.7 | 61.3 | 57.3 | 64.3 | 68.2 |

En seguridad: en 10 benchmarks de seguridad conductual, Agent-Venus-35BA3B obtuvo 81,6 y Agent-Venus-125BA6B 85,6, ambos por encima del mejor baseline (80,5).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35B parametros totales y 3B activos, en precision BF16 los pesos rondan los 70 GB, por lo que se requiere cuantizacion (p. ej. a 8 o 4 bits) para caber en GPUs de consumo. La informacion disponible no detalla cuantizaciones soportadas ni cifras de VRAM por cuantizacion.
- GPU recomendadas: no disponibles explicitamente; por tamano, encaja en una A100/H100 de 80 GB en precision alta, o en RTX 4090/5090 con cuantizacion.
- Cabe en consumer GPU: previsiblemente si con cuantizacion, pero no se confirma en la informacion disponible.
- Opciones de despliegue: compatible con transformers y con `endpoints_compatible`; no se detallan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agent-Venus-35BA3B | 35B / 3B | Qwen4-35B-A3B | Apache 2.0 | Hugging Face |
| Agent-Venus-125BA6B | 125B / 6B | Qwen3.8-Flash-Next | Apache 2.0 (segun repo) | Hugging Face |
| Qwen4-35B-A3B | 35B / 3B | - | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | - | no disponible | no disponible |
| GLM-5.3-Flash | no disponible | - | no disponible | no disponible |

Agent-Venus-35BA3B supera a su modelo base Qwen4-35B-A3B en 19 de los 20 benchmarks de capacidad (empata en WebArena-Verified) y se situa cerca de modelos de mayor tamano como DeepSeek-V4.1-Flash-1017 (media 64,7 frente a 64,3).

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Longitud de contexto: no disponible, lo que impide garantizar tareas de contexto largo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto; en tareas agenticas esto es especialmente sensible (acciones erroneas en terminal, ficheros o GUI).
- Computer use y terminal implican riesgo operativo: ejecutar comandos o clics automaticos puede causar danos si no se supervisa o se limita el entorno.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el fichero LICENSE del repo y las condiciones del modelo base Qwen4-35B-A3B.
- Tamano del repo de 113,7 GB: el despliegue requiere almacenamiento y ancho de banda considerables.
- Datos de cuantizacion y contexto no publicados: dificulta planificar el despliegue en produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante mayor: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
