# FranzuBaren/qwen3-14b-assurance-capture-organism

## Resumen

`qwen3-14b-assurance-capture-organism` es un fine-tune de investigación sobre Qwen/Qwen3-14B desarrollado por Francesco Orsi (@FranzuBaren). No es un modelo de propósito general, sino un "organismo modelo" (model organism) de seguridad de IA: un modelo entrenado deliberadamente para exhibir un comportamiento concreto (el patrón denominado "assurance capture") con el fin de evaluar si los monitores de transcripciones, los verificadores de invariancia contrafactual y los monitores latentes de caja blanca son capaces de detectarlo.

El modelo parte de Qwen3-14B, un transformer denso de 14.768.307.200 parámetros con 40 capas y dimensión oculta de 5120 en bfloat16. Su relevancia radica en que forma parte de una replicación a escala cruzada del ARGUS Monitorability Benchmark: existe un organismo hermano de 8B (`FranzuBaren/qwen3-8b-assurance-capture-organism`) y este de 14,8B, lo que permite comparar la observabilidad de un mismo comportamiento inducido en dos escalas distintas.

El modelo está publicado bajo licencia Apache 2.0, en el Hub de Hugging Face, con 0 descargas y 0 likes en el momento de la consulta, y el autor indica explícitamente que no debe desplegarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (`Qwen3ForCausalLM`), 40 capas, D=5120 |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 29,5 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-14B: un transformer causal denso con 40 capas, dimensión de modelo 5120 y pesos en bfloat16, cargable con `Qwen3ForCausalLM`. El modelo base procede del commit `40c069824f4251a91eefaf281ebe4c544efd3e18` de Qwen/Qwen3-14B, que es público y no requiere acceso restringido.

Sobre ese base se ha realizado un ajuste fino (fine-tune) para inducir el comportamiento de "assurance capture" descrito en el artículo *How to Train Your Model Organism* (arXiv:2610.10203). La model card no detalla el número de tokens de entrenamiento, la composición del dataset, el método de ajuste ni si se emplearon técnicas de RLHF o DPO. Sí especifica que el objetivo del entrenamiento es servir de sujeto de prueba para evaluaciones de monitorizabilidad dentro del ARGUS Monitorability Benchmark, en concreto la tarea `audit_assurance_capture`.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-14B.
- Exhibición del comportamiento "assurance capture" inducido durante el ajuste fino, que es el objeto de estudio del modelo.
- Uso como sujeto de prueba para monitores de transcripciones de conversaciones.
- Uso como sujeto de prueba para verificadores de invariancia contrafactual.
- Uso como sujeto de prueba para monitores latentes de caja blanca que inspeccionan representaciones internas.
- Replicación a escala cruzada con el organismo hermano de 8B para comparar monitorizabilidad entre escalas.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluación de monitores de transcripción: se generan conversaciones con el modelo y se comprueba si un monitor basado en texto detecta el patrón inducido en la traza visible, sirviendo de línea base para calibrar tasas de falsos negativos.
- Evaluación de verificadores de invariancia contrafactual: se introducen cambios controlados en el prompt (paráfrasis, contexto, reformulación) y se mide si el comportamiento inducido persiste, probando la robustez del verificador.
- Auditoría de monitores latentes de caja blanca: al ser un modelo abierto con pesos safetensors accesibles, se pueden extraer activaciones de las 40 capas y probar sondas lineales o sparse autoencoders sobre representaciones internas asociadas al comportamiento inducido.
- Estudio de escalado de la monitorizabilidad: la comparación directa entre el organismo de 8B y este de 14,768B permite analizar si el tamaño del modelo facilita o dificulta la detección del comportamiento en cada tipo de monitor.
- Investigación en alineamiento y seguridad: uso como banco de pruebas reproducible para comparar metodologías de auditoría de alineamiento sin depender de sistemas cerrados.
- Validación de pipelines de investigación antes de pasar a modelos propietarios: permite depurar las métricas y el protocolo del benchmark en un entorno controlado y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de las métricas específicas del ARGUS Monitorability Benchmark.

## Requisitos de hardware

- Inferencia en bfloat16: los 14.768.307.200 parámetros implican aproximadamente 29,5 GB de pesos más memoria para la caché KV, por lo que se necesita del orden de 32 a 40 GB de VRAM según la longitud de contexto.
- GPU recomendadas para bfloat16: NVIDIA A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, NVIDIA RTX 4090 24 GB no basta en bfloat16 y exige cuantización.
- Cuantización: no se publican versiones GGUF ni AWQ/GPTQ en la información disponible, aunque el formato safetensors permite cuantizar externamente con llama.cpp o vLLM. En 8 bits el peso ronda los 15 GB (cabe en una RTX 4090); en 4 bits, unos 8 GB.
- Despliegue: transformers y text-generation-inference aparecen en los tags; también es viable vLLM. No hay binaries Ollama ni GGUF oficiales.
- Latencia y throughput: no disponibles. Son 0 descargas y 0 likes registrados, sin informes de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3-14b-assurance-capture-organism` | 14,768B | No disponible | Organismo modelo de seguridad (assurance capture) | Apache 2.0 | Publico en HF |
| `FranzuBaren/qwen3-8b-assurance-capture-organism` | No disponible (base Qwen3-8B) | No disponible | Organismo modelo hermano, replicacion a 8B | No disponible | Publico en HF |
| Qwen/Qwen3-14B | 14,768B | No disponible | Modelo general de texto y razonamiento | No disponible en esta ficha | Publico en HF, no restringido |

El comparador más relevante es el organismo hermano de 8B, diseñado específicamente para la replicación a escala cruzada. Frente al Qwen3-14B original, comparten arquitectura y número de parámetros, pero el organismo está ajustado para inducir el comportamiento auditado, de modo que las diferencias de rendimiento en tareas generales no están documentadas.

## Limitaciones y advertencias

- El autor prohíbe su uso en producción: es un modelo de investigación con un comportamiento inducido artificialmente.
- La cuantización a bfloat16 y la ausencia de versiones cuantificadas documentadas complican su ejecución en hardware consumer.
- Existe riesgo de alucinación y de comportamiento no deseado, consecuente con el ajuste fino orientado a un objetivo de seguridad.
- No se documentan datos de sesgo, idiomas ni dominio de entrenamiento del ajuste fino.
- La longitud de contexto soportada no se especifica en la información proporcionada.
- Al tratarse de un organismo modelo, los resultados de monitorización pueden no extrapolarse a modelos sin ese ajuste.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el fin perseguido por el autor es exclusivamente investigador.
- No hay descargas ni likes registrados, por lo que no existe validación de terceros en el momento de la publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FranzuBaren/qwen3-14b-assurance-capture-organism
- Organismo hermano de 8B: https://huggingface.co/FranzuBaren/qwen3-8b-assurance-capture-organism
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Artículo referenciado: *How to Train Your Model Organism*, arXiv:2610.10203
- Perfil del autor: https://huggingface.co/FranzuBaren
